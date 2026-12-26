"""Byte progress of a checkpoint download, for ckpt-fetch.py, the one fetch of every lane.

snapshot_download counts FILES ("Fetching 422 files: 35%"), a 53 GB safetensors the same
as a 2 KB config, and through a 22-minute switch to a 135 GB checkpoint started from the
cockpit the Load window said "Step 1 of 2", which read as frozen (2026-10-05). While a
fetch runs, this says every few seconds how many bytes of the revision's files are in the cache,
against their total as the Hub lists them: whole blobs plus the .incomplete files
snapshot_download writes into, so a fetch that resumes is counted from the files it
already holds whole (the releases pinned here start a cut-off file over).
Bytes and rates are decimal (GB, MB/s), the way the Hub states repository sizes.

The part that counts and words needs nothing. reporting() needs huggingface_hub, and runs
wherever ckpt-fetch.py runs, which loads it from beside itself: the image and video lanes'
venvs, the text lanes' pinned SGLang image and Kolibri's image, where both are mounted. It
never raises and never holds a download up: without the sizes it says so once and the
download goes on as before. A file fetched over Xet (the one repo ckpt-fetch.py lets use it)
lands whole at its end, so the count holds still while it comes.
"""
import os
import re
import stat
import threading
import time
from contextlib import contextmanager


def _field(obj, name):
    """An attribute of the Hub's dataclasses, or a key of the dicts older releases gave."""
    return obj.get(name) if isinstance(obj, dict) else getattr(obj, name, None)


# The Hub names LFS and regular Git blobs by their respective content IDs.
BLOB_ID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
PARTIAL_ID = re.compile(r"((?:[0-9a-f]{40}|[0-9a-f]{64}))(?:\.[0-9a-f]{8})?\.incomplete")


def blob_sizes(siblings):
    """{name of the file's blob in the cache: size} for the files listed. A file kept in LFS
    is stored under its sha256, any other under its git blob id, and files with the same
    content share one blob, counted once. Also returns how many files have unusable metadata."""
    out, unsized, conflicts, occurrences = {}, 0, set(), {}
    for s in siblings:
        lfs = _field(s, "lfs")
        name, size = (_field(lfs, "sha256"), _field(lfs, "size")) if lfs else (_field(s, "blob_id"), _field(s, "size"))
        if not isinstance(name, str) or not BLOB_ID.fullmatch(name) or type(size) is not int or size < 0:
            unsized += 1
        elif name in conflicts:
            unsized += 1
        elif name in out and out[name] != size:
            # One content ID cannot have two lengths. Do not pick the last size
            # or let a later duplicate restore the disputed observation.
            conflicts.add(name)
            del out[name]
            unsized += occurrences[name] + 1
        else:
            out[name] = size
            occurrences[name] = occurrences.get(name, 0) + 1
    return out, unsized


def _partials(blob_dir, entries):
    """The newest regular partial for each logical blob ID, never a link."""
    partial = {}
    for entry in entries:
        match = PARTIAL_ID.fullmatch(entry)
        if not match:
            continue
        name = match[1]
        try:
            st = os.stat(os.path.join(blob_dir, entry), follow_symlinks=False)
        except OSError:
            continue
        if not stat.S_ISREG(st.st_mode):
            continue
        prior = partial.get(name)
        # A tie gives no evidence which process is live: retain the smaller observation.
        if prior is None or (st.st_mtime_ns, -st.st_size) > (prior.st_mtime_ns, -prior.st_size):
            partial[name] = st
    return partial


def _room_scope(blob_dir):
    # Same shared store form as ple-table.py and the registry. Keep the cache's
    # lexical hub root even if its repository directory is relocated via a link.
    own = os.path.realpath(blob_dir)
    shared = os.path.realpath(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(blob_dir))), "blobs"))
    return own, shared


def _room_blob(path, name, st, scope):
    """A regular final blob in its canonical repository slot or Alzeo's shared store."""
    if not stat.S_ISREG(st.st_mode):
        return False
    own, shared = scope
    real = os.path.realpath(path)
    parent = os.path.dirname(real)
    return real == os.path.join(own, name) or (
        os.path.dirname(parent) == shared
        and re.fullmatch(r"[0-9a-f]{2}", os.path.basename(parent)) is not None
        and BLOB_ID.fullmatch(os.path.basename(real)) is not None)


def bytes_here(blob_dir, sizes, *, for_room=False):
    """Bytes of those blobs in the cache: the whole ones, and what has come of the others.
    A blob on its way is written beside its final name, as <name>.incomplete by older
    huggingface_hub releases and as <name>.<8 hex>.incomplete, one per process, by recent
    ones (1.33 on this box). Several can be there, one left by a killed fetch: the one
    written last is the live one.

    The progress display caps by the expected size. The legacy room estimate cannot
    credit a final blob of the wrong length, a foreign alias, or an already full-sized
    partial without finalization. A valid-looking smaller partial remains an estimate
    of resume progress, not proof of reusable content or allocated bytes."""
    try:
        entries = os.listdir(blob_dir)
    except OSError:
        return 0
    partial = _partials(blob_dir, entries)
    scope = _room_scope(blob_dir) if for_room else None
    n = 0
    for name, size in sizes.items():
        if not isinstance(name, str) or not BLOB_ID.fullmatch(name):
            continue
        path = os.path.join(blob_dir, name)
        try:
            st = os.stat(path)
        except OSError as e:
            # An unreadable final name should not grant room from a partial either.
            if for_room and (not isinstance(e, FileNotFoundError) or os.path.lexists(path)):
                continue
            if name in partial and (not for_room or partial[name].st_size < size):
                n += min(partial[name].st_size, size)
            continue
        if not stat.S_ISREG(st.st_mode):
            continue
        if for_room and (st.st_size != size or not _room_blob(path, name, st, scope)):
            continue
        n += min(st.st_size, size)
    return n


def repo_bytes_here(blob_dir, *, seen=None):
    """Legacy apparent-size resume estimate when revision metadata is unavailable.

    Count valid final names or the newest partial per ID, and each observed device/inode
    once. No directory/sidecar, foreign link, or superseded partial is credit. This cannot prove
    membership in the requested revision, actual allocation, content, or resumability.
    A caller aggregating repositories may share a device/inode set across observations.
    """
    try:
        entries = os.listdir(blob_dir)
    except OSError:
        return 0
    scope = _room_scope(blob_dir)
    partial = _partials(blob_dir, entries)
    final = {name for name in entries if BLOB_ID.fullmatch(name)}
    if seen is None:
        seen = set()
    total = 0
    for name in sorted(final | partial.keys()):
        if name in final:
            path = os.path.join(blob_dir, name)
            try:
                st = os.stat(path)
            except OSError:
                continue
            # A final slot wins even when invalid: do not resurrect a stale partial.
            if not _room_blob(path, name, st, scope):
                continue
        else:
            st = partial[name]
        key = (st.st_dev, st.st_ino)
        if key not in seen:
            seen.add(key)
            total += st.st_size
    return total


def cache_tree_bytes_here(root, *, seen):
    """Legacy apparent-size estimate of a runtime cache, not an HF blob directory.

    The original video preflight subtracts existing transformed/converted weights.
    Count regular files only, without following links or crossing the root device.
    A directory/inode is visited once; no credit for an unreadable observation.
    The caller shares file identities across both cache trees. This is not proof of
    target membership, complete writer output, actual allocation or reuse.
    """
    try:
        root_st = os.lstat(root)
        if not stat.S_ISDIR(root_st.st_mode):
            return 0
        stack, dirs, files, total = [root], set(), set(), 0
        while stack:
            path = stack.pop()
            st = os.lstat(path)
            if st.st_dev != root_st.st_dev:
                continue
            key = (st.st_dev, st.st_ino)
            if stat.S_ISDIR(st.st_mode) and key not in dirs:
                dirs.add(key)
                stack.extend(os.path.join(path, name) for name in os.listdir(path))
            elif stat.S_ISREG(st.st_mode) and key not in seen and key not in files:
                files.add(key)
                total += st.st_size
        if total > 2**63 - 1:
            return 0
    except OSError:
        return 0
    seen.update(files)
    return total


def say_gb(n):
    return f"{n / 1e9:.1f} GB"


def say_left(seconds):
    s = max(1, int(round(seconds)))
    if s < 90:
        return f"about {s} s"
    if s < 3600:
        return f"about {round(s / 60)} min"
    return f"about {s // 3600} h {round((s % 3600) / 60):02d}"


def progress_line(here, total, rate):
    """One line: what is here, of what, and at the rate since this fetch started, how long
    the rest takes. The percentage is floored: 100 % is said only when it is all here."""
    pct = int(100 * here / total) if total else 100
    line = f"downloading: {here / 1e9:.1f} of {say_gb(total)} ({pct} %)"
    if rate > 0 and here < total:
        line += f", {rate / 1e6:.0f} MB/s, {say_left((total - here) / rate)} left"
    return line


def _watch(blob_dir, sizes, unsized, every, stop, say):
    try:
        total = sum(sizes.values())
        t0, h0 = time.monotonic(), bytes_here(blob_dir, sizes)
        say(f"checkpoint: {len(sizes)} files, {say_gb(total)} at this revision, {say_gb(h0)} already here"
            + (f" ({unsized} files the Hub gave no size for are not counted)" if unsized else ""))
        while not stop.wait(every):
            h = bytes_here(blob_dir, sizes)
            say(progress_line(h, total, (h - h0) / max(1e-9, time.monotonic() - t0)))
        say(f"checkpoint: {bytes_here(blob_dir, sizes) / 1e9:.1f} of {say_gb(total)} here")
    except Exception as e:  # noqa: BLE001 (a progress line is never worth a download)
        say(f"progress stopped ({type(e).__name__}); the download goes on")


def _say(line):
    print(line, flush=True)


def revision_sizes(repo, revision=None, allow_patterns=None, **kw):
    """({blob: size} of the revision's files as the Hub lists them, how many it gave no size for, the folder of the blobs).
    Asks the Hub: raises when it does not answer."""
    from huggingface_hub import HfApi, constants
    from huggingface_hub.file_download import repo_folder_name
    from huggingface_hub.utils import filter_repo_objects
    info = HfApi().model_info(repo, revision=revision, files_metadata=True, **kw)
    files = list(filter_repo_objects(info.siblings or [], allow_patterns=allow_patterns,
                                     key=lambda s: _field(s, "rfilename")))
    return *blob_sizes(files), os.path.join(constants.HF_HUB_CACHE, repo_folder_name(repo_id=repo, repo_type="model"), "blobs")


@contextmanager
def reporting(repo, revision=None, allow_patterns=None, every=10.0, say=_say):
    """Say the byte progress of the block's fetch of `repo` every `every` seconds."""
    stop, thread = threading.Event(), None
    try:
        sizes, unsized, blob_dir = revision_sizes(repo, revision, allow_patterns)
        if sizes:
            thread = threading.Thread(target=_watch, args=(blob_dir, sizes, unsized, every, stop, say), daemon=True)
            thread.start()
        else:
            say("the Hub listed no file sizes for this checkpoint: the download goes on without a byte count")
    except Exception as e:  # noqa: BLE001 (no sizes, no count: never a failed download)
        say(f"the Hub did not give this checkpoint's file sizes ({type(e).__name__}): the download goes on without a byte count")
    try:
        yield
    finally:
        stop.set()
        if thread is not None:
            thread.join(timeout=5)


if __name__ == "__main__":
    # The host-side room checks need only this stdlib observation, never the Hub.
    import argparse

    parser = argparse.ArgumentParser(description="Legacy apparent-size cache estimates")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--repo-bytes", nargs="+", metavar="BLOB_DIR")
    group.add_argument("--cache-tree-bytes", nargs="+", metavar="CACHE_DIR")
    args = parser.parse_args()
    seen = set()
    if args.repo_bytes is not None:
        total = sum(repo_bytes_here(path, seen=seen) for path in args.repo_bytes)
        # Bash callers use signed 64-bit arithmetic: no unsupported credit on overflow.
        print(total if 0 <= total <= 2**63 - 1 else 0)
    else:
        # One observation per cache path, in input order, with shared inode identity.
        for path in args.cache_tree_bytes:
            print(cache_tree_bytes_here(path, seen=seen))
