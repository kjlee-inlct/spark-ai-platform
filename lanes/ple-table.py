#!/usr/bin/env python3
"""Where the Flash FP4-Local lane's engine reads its n-gram (PLE) table from, and the copy that puts
it there.

The table of nvidia/Qwen3.8-Flash-Next-FP4-Local (26.8 GiB) lives inside seven of the checkpoint's
21 files, and vLLM reads it in place at every token, rows at random over io_uring. Read from a USB
SSD (the reference box's cache, 2026-10-19), a request alone got 15.7 tokens a second and eight
together 15.6 in all; with the same seven files on the internal NVMe, 23.4 and 77.7, and the first
token of a 1,024-token prompt came twice as fast (1.49 s against 0.75). The weights the engine loads once at boot can stay
where the cache is: only the table is read at every token. The choice of 2026-10-20: the table is
read where the cache is when the cache is on the disk of the home directory (a new box's default),
and otherwise from copies of those files in a folder of the home directory, which the unit mounts
over the cache's own, file by file. The cache itself is never touched.

    ple-table.py HF_CACHE REPO REV --home HOME [--dir DIR] [--replace BLOB REPO REV FILE] plan     what goes where, in bytes
    ple-table.py HF_CACHE REPO REV --home HOME [--dir DIR] [--replace BLOB REPO REV FILE] copy     make the copies whole
    ple-table.py HF_CACHE REPO REV --home HOME [--dir DIR] [--replace BLOB REPO REV FILE] mounts   the unit's -v arguments, one line
    ple-table.py HF_CACHE REPO REV --home HOME [--dir DIR] [--replace BLOB REPO REV FILE] named    the same line, the copies there or not
    ple-table.py HF_CACHE REPO REV --home HOME [--dir DIR] check    the folder refused or not, no checkpoint needed
    ple-table.py HF_CACHE REPO REV --home HOME [--dir DIR] --need-gb N room
                                                                   the copies' room on their disk, before any download

--dir is FLASH_LOCAL_PLE_DIR: a folder for the copies whatever disk the cache is on, or "none" to
read the table where the cache is, never a folder inside the cache, and its path one a unit can carry
(install.sh's rule). Without it, HOME/flash-local-ple
when the cache is on another disk than HOME. A copy is made as NAME.part, checked against its blob's
name (the sha256 of its content, as the Hub's cache names every large file) and only then renamed: a
copy cut short is never mounted. A copy already there is checked the same way at every copy. The
folder's .qwen38-ple-copies lists the copies this tool keeps there, and copy removes those of them no
file of the table names any more (an earlier revision's), and nothing else: a file named like a blob
that it did not make stays, whatever its name (found in review, 2026-10-20: it removed every such
file, the blobs of a model included). Exit status 2: the checkpoint is not whole in the cache.

--replace BLOB REPO REV FILE: another repository's file served over one of the checkpoint's blobs
(the retrained MTP head of diffbot's repository, over the checkpoint's own shard that holds it): the
copy made for that blob is this file, named by its own sha256, on the same disk as the table's other
copies, and the mount's target stays the checkpoint's blob, its source is replaced, no second mount.
Read where the cache is, the replaced blob gets its one mount too, its source the file in the cache
itself. Exit status 2: the replacing file is not in the cache either.
"""
import argparse
import errno
import hashlib
import json
import os
import pathlib
import pwd
import re
import shutil
import stat
import sys

BLOB = re.compile(r"^[0-9a-f]{64}$")
CONTAINER_HUB = "/root/.cache/huggingface/hub"
# the copies this tool keeps in the folder, one name a line: the only files it ever removes there
OURS = ".qwen38-ple-copies"
# install.sh's rule for every path a unit carries: in a docker -v inside a quoted bash -c line, and in
# systemd's own syntax, a space, a colon, a quote, a $ or a % broke the unit it went into
PLAIN = re.compile(r"/[A-Za-z0-9._/+@-]*")


def repository_dir(cache: pathlib.Path, repo: str) -> pathlib.Path:
    if not re.fullmatch(r"[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)?", repo) or any(
            part in (".", "..") for part in repo.split("/")):
        raise SystemExit(f"{repo!r} is not a repository name")
    return cache / "hub" / ("models--" + repo.replace("/", "--"))


def snapshot_dir(repo_dir: pathlib.Path, rev: str) -> pathlib.Path:
    if not re.fullmatch(r"[A-Za-z0-9._+-]+", rev) or rev in (".", ".."):
        raise SystemExit(f"{rev!r} is not a snapshot revision")
    return repo_dir / "snapshots" / rev


def snapshot_blob(snapshot: pathlib.Path, name: str, *, index=False, expected_sha=None) -> pathlib.Path | None:
    """Read only the repository's own blob identity, allowing its shared-store backing file.

    An entire repository can be a link to another disk. Resolve that root first, but keep
    the repository blob basename (the Hub's hash), not the shared store's physical name.
    Missing files have no blob; invalid paths are errors, not missing downloads.
    """
    if (not isinstance(name, str) or any(part in ("", ".", "..") for part in name.split("/"))
            or "\\" in name or "\x00" in name):
        raise SystemExit(f"{name!r} is not a snapshot relative path")
    repo_dir = snapshot.parent.parent
    repo_root = repo_dir.resolve()
    root = repo_root / "snapshots" / snapshot.name
    own = repo_root / "blobs"
    if (repo_dir / "blobs").resolve() != own:
        raise SystemExit(f"{repo_dir / 'blobs'} is outside its repository blob scope")
    if snapshot.resolve() != root:
        raise SystemExit(f"{snapshot} is outside its repository snapshot scope")
    link = snapshot / name
    if not link.parent.resolve().is_relative_to(root):
        raise SystemExit(f"{link} is outside its snapshot relative path scope")
    try:
        entry = link.lstat()
    except FileNotFoundError:
        return None
    if not stat.S_ISLNK(entry.st_mode):
        if index and stat.S_ISREG(entry.st_mode):  # unlike a shard
            return link
        raise SystemExit(f"{link} does not name a repository blob")
    # Like registry._hop, look at the first link before resolving the blob itself.
    hop = link.parent.resolve() / os.readlink(link)
    allowed = re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", hop.name) if index else BLOB.fullmatch(hop.name)
    if not allowed or hop.parent.resolve() != own:
        raise SystemExit(f"{link} does not name a repository blob")
    blob = own / hop.name
    if expected_sha and blob.name != expected_sha:
        raise SystemExit(f"{link} does not match the pinned sha256 {expected_sha}: fetch it again")
    real = blob.resolve()
    if real != blob:
        shared = (repo_dir.parent / "blobs").resolve()
        # Alzeo's shared store: hub/blobs/<two hex>/<hash>. Its hash may differ from
        # the repository's SHA. The first hop above is the logical copy/mount identity.
        if (real.parent.parent != shared or not re.fullmatch(r"[0-9a-f]{2}", real.parent.name)
                or not BLOB.fullmatch(real.name)):
            raise SystemExit(f"{blob} does not resolve within its repository or shared store")
    try:
        target = blob.stat()
        reached = link.stat()
    except FileNotFoundError:
        return None
    if (not stat.S_ISREG(target.st_mode) or target.st_size <= 0
            or (target.st_dev, target.st_ino) != (reached.st_dev, reached.st_ino)):
        raise SystemExit(f"{link} does not reach its repository blob file")
    return blob


def table_files(snapshot: pathlib.Path, *, quiet_missing_index=False) -> list[tuple[str, pathlib.Path]]:
    """(the file's path in the snapshot, its repository blob), for each table shard."""
    index = snapshot_blob(snapshot, "model.safetensors.index.json", index=True)
    if index is None:
        if not quiet_missing_index:
            print(f"no snapshot at {snapshot}: fetch the checkpoint first", file=sys.stderr)
        sys.exit(2)
    try:
        weight_map = json.loads(index.read_text())["weight_map"]
        if not isinstance(weight_map, dict) or any(not isinstance(f, str) for f in weight_map.values()):
            raise ValueError("invalid weight_map")
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise SystemExit(f"{index} has an invalid weight_map: {e}") from None
    names = sorted({f for t, f in weight_map.items() if ".ngram_embedding." in t})
    if not names:
        raise SystemExit(f"{index} names no n-gram table: is this the FP4-Local checkpoint?")
    out = []
    for name in names:
        blob = snapshot_blob(snapshot, name)
        if blob is None:
            print(f"{snapshot / name} is not in the cache as a blob: fetch the checkpoint first", file=sys.stderr)
            sys.exit(2)
        out.append((name, blob))
    return out


def where(args, blobs_dir: pathlib.Path) -> pathlib.Path | None:
    """The folder of the copies, or None: the table is read where the cache is."""
    if args.dir == "none":
        return None
    if args.dir:
        folder = pathlib.Path(args.dir)
    else:
        if os.stat(blobs_dir).st_dev == os.stat(args.home).st_dev:
            return None
        folder = pathlib.Path(args.home) / "flash-local-ple"
    # The default folder is also a folder used for copies, and may be a symlink.
    # Apply the same unit-path and cache boundary checks to both choices.
    if not PLAIN.fullmatch(args.dir or str(folder)):
        raise SystemExit(f"FLASH_LOCAL_PLE_DIR={folder}: the lane's unit cannot carry that path. Use an absolute"
                         " path of letters, digits and . _ / + @ - only, as for HF_CACHE.")
    cache_path = pathlib.Path(os.path.abspath(args.hf_cache))
    cache = cache_path.resolve()
    roots = [cache, (cache_path / "hub" / "blobs").resolve()]
    # An explicitly relocated repository is still cache data, not a copy folder.
    if getattr(args, "repo", None):
        roots.append(repository_dir(cache_path, args.repo).resolve())
    if getattr(args, "replace", None):
        roots.append(repository_dir(cache_path, args.replace[1]).resolve())
    resolved = folder.resolve()
    lexical = pathlib.Path(os.path.abspath(folder))
    if lexical.is_relative_to(cache_path) or any(
            lexical.is_relative_to(root) or resolved.is_relative_to(root) for root in roots):
        raise SystemExit(f"FLASH_LOCAL_PLE_DIR={folder} is inside the Hugging Face cache ({args.hf_cache}):"
                         " the copies go in a folder outside it, or FLASH_LOCAL_PLE_DIR=none reads the table"
                         " where the cache is")
    return folder


def check_slot(path: pathlib.Path, *, owner=False, directory_ok=False):
    """A copy/manifest slot is a regular file, not an alias to someone else's file."""
    try:
        st = path.lstat()
    except FileNotFoundError:
        return None
    if directory_ok and stat.S_ISDIR(st.st_mode):
        return None  # Docker may have made a directory for a missing copy
    if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or (owner and st.st_uid != os.getuid()):
        raise SystemExit(f"{path} is not a regular, single-link copy/manifest file owned as required")
    return st


def open_owned(path: pathlib.Path, *, write=False):
    """Open without following a final symlink or truncating before the fd is checked."""
    flags = os.O_NOFOLLOW | os.O_NONBLOCK
    flags |= (os.O_RDWR | os.O_CREAT) if write else os.O_RDONLY
    try:
        fd = os.open(path, flags, 0o666)
    except FileNotFoundError:
        if not write:
            return None
        raise
    except OSError as e:
        raise SystemExit(f"{path} could not be opened safely: {e.strerror}") from None
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_uid != os.getuid():
            raise SystemExit(f"{path} is not a regular, single-link file owned by this user")
        f = os.fdopen(fd, "r+b" if write else "rb")
    except BaseException:
        os.close(fd)
        raise
    return f


def check_open_slot(path: pathlib.Path, f) -> None:
    current = check_slot(path, owner=True)
    opened = os.fstat(f.fileno())
    if current is None or (current.st_dev, current.st_ino) != (opened.st_dev, opened.st_ino):
        raise SystemExit(f"{path} changed while it was open")


def kept(folder: pathlib.Path) -> set[str]:
    """The names of the copies this tool keeps in the folder."""
    f = open_owned(folder / OURS)
    if f is None:
        return set()
    with f:
        try:
            names = f.read().decode("utf-8").split()
        except UnicodeError:
            raise SystemExit(f"{folder / OURS} is not a valid copy list") from None
        check_open_slot(folder / OURS, f)
        return {n for n in names if BLOB.fullmatch(n)}


def keep_list(folder: pathlib.Path, names: set[str]) -> None:
    part = folder / (OURS + ".part")
    with open_owned(part, write=True) as f:
        f.truncate(0)
        f.write("".join(n + "\n" for n in sorted(names)).encode("utf-8"))
        f.flush()
        check_open_slot(part, f)
        check_slot(folder / OURS, owner=True)
        part.rename(folder / OURS)


def file_sha256(f) -> str:
    h = hashlib.sha256()
    for chunk in iter(lambda: f.read(1 << 24), b""):
        h.update(chunk)
    return h.hexdigest()


def sha256(path: pathlib.Path) -> str:
    with open(path, "rb") as f:
        return file_sha256(f)


def existing(path: pathlib.Path) -> pathlib.Path:
    while not path.exists():
        path = path.parent
    return path


def whole_copy(copy: pathlib.Path, blob: pathlib.Path) -> bool:
    """A copy is there when it is a file of its original's size: an empty one, which the unit's
    check refuses at every start, or one cut short, was taken for there and mounted (found in
    review, 2026-10-20); its sha256 is the copy's own check, too slow for a mount line."""
    try:
        st = check_slot(copy, directory_ok=True)
        source = blob.stat()
        return (st is not None and stat.S_ISREG(source.st_mode)
                and source.st_size > 0 and st.st_size == source.st_size)
    except OSError:
        return False


def writable_folder(folder: pathlib.Path) -> None:
    """The copies' folder, made when missing; one this user cannot make or write into is said with
    what gives it back. A start of v1.37.0 that found the whole folder missing made it, as root,
    and every Load ended in a traceback, or in advice that did not fit its cause (found in review,
    2026-10-20)."""
    user = pwd.getpwuid(os.getuid()).pw_name
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise SystemExit(f"{folder} could not be made ({e.strerror}): set FLASH_LOCAL_PLE_DIR to a folder {user} can"
                         " write into, or FLASH_LOCAL_PLE_DIR=none to read the table where the cache is") from None
    if os.access(folder, os.W_OK | os.X_OK):
        return
    try:
        read_only = bool(os.statvfs(folder).f_flag & os.ST_RDONLY)
    except OSError:
        read_only = False
    if read_only:
        remedy = "its disk is mounted read-only: mount it read-write"
    elif folder.stat().st_uid != os.getuid():
        remedy = f"a start that found it missing may have made it, as root: give it back with sudo chown {user}: {folder}"
    else:
        remedy = f"it is {user}'s, without the right to write: chmod u+w {folder}"
    raise SystemExit(f"{folder} is not writable by {user}: {remedy}, then Load the lane again")


def replacement(args):
    """(the checkpoint blob replaced, the folder of the replacing repository, its blob) or None, from
    --replace BLOB REPO REV FILE: the file must be in the cache as a blob of that repository (the sha256
    of its content, as the Hub names every large file), else exit 2, as a checkpoint not fetched yet."""
    if not args.replace:
        return None
    rblob, rrepo, rrev, rfile = args.replace
    if not BLOB.fullmatch(rblob):
        raise SystemExit(f"--replace: {rblob} is not a blob name (64 hexadecimal characters)")
    rdir = repository_dir(pathlib.Path(args.hf_cache), rrepo)
    snapshot = snapshot_dir(rdir, rrev)
    blob = snapshot_blob(snapshot, rfile, expected_sha=args.replace_sha256)
    if blob is None:
        if args.replace_sha256 and args.action in ("mounts", "named"):
            # Not fetched yet, its sha256 pinned (--replace-sha256): the unit names where its next Load
            # puts the file. An update renders the unit before it (--units-only); without that mount,
            # the unit lacked nothing and the update downloaded its 4.86 GB (proof of v1.61.0,
            # 2026-12-03, against the rule that an update downloads nothing large).
            return rblob, rdir, (rdir / "blobs").resolve() / args.replace_sha256
        print(f"no {rfile} of {rrepo} @ {rrev[:12]} in {args.hf_cache}: fetch it first", file=sys.stderr)
        sys.exit(2)
    return rblob, rdir, blob


def room(args, repo_dir: pathlib.Path) -> None:
    """The room the copies need on their folder's disk, said before anything is downloaded: the copy
    refused only after the checkpoint's 102 GB were fetched (found in review, 2026-10-20). With the
    checkpoint in the cache, the copies missing; before it, --need-gb, the table's size."""
    folder = where(args, existing(repo_dir / "blobs"))
    if folder is None:
        print("the table is read where the cache is: no copy to make room for")
        return
    need = args.need_gb * 10 ** 9
    snapshot = snapshot_dir(repo_dir, args.rev)
    try:
        need = sum(b.stat().st_size for _, b in table_files(snapshot, quiet_missing_index=True) if not whole_copy(folder / b.name, b))
    except SystemExit as e:
        if e.code != 2:
            raise
        # Not downloaded yet: use the supplied estimate, not an invalid path as absence.
    free = shutil.disk_usage(existing(folder)).free
    if free < need + (1 << 30):
        raise SystemExit(f"{free // 10 ** 9} GB free under {folder}, and the copies of the n-gram table need about"
                         f" {need // 10 ** 9 + 1} GB there: free some space, set FLASH_LOCAL_PLE_DIR to a folder on a"
                         " disk with the room, or FLASH_LOCAL_PLE_DIR=none to read the table where the cache is"
                         " (slower, docs/external-disk.md)")
    print(f"room for the table's copies under {folder}: {free // 10 ** 9} GB free, about {need // 10 ** 9 + 1} GB needed")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("hf_cache")
    ap.add_argument("repo")
    ap.add_argument("rev")
    ap.add_argument("--home", required=True)
    ap.add_argument("--dir", default="")
    ap.add_argument("--replace", nargs=4, metavar=("BLOB", "REPO", "REV", "FILE"), default=None,
                    help="serve another repository's FILE over the checkpoint's blob BLOB")
    ap.add_argument("--replace-sha256", default=None, metavar="SHA256",
                    help="with --replace, FILE's pinned sha256: check its blob name; before fetch, mounts and named name where it goes")
    ap.add_argument("--need-gb", type=int, default=0)
    ap.add_argument("action", choices=("plan", "copy", "mounts", "named", "check", "room"))
    args = ap.parse_args()
    if args.replace and not BLOB.fullmatch(args.replace[0]):
        raise SystemExit(f"--replace: {args.replace[0]} is not a blob name (64 hexadecimal characters)")
    if args.replace_sha256 and (not args.replace or not BLOB.fullmatch(args.replace_sha256)):
        raise SystemExit("--replace-sha256 takes the 64 hexadecimal characters of --replace's FILE, with --replace")
    repo_dir = repository_dir(pathlib.Path(args.hf_cache), args.repo)
    snapshot = snapshot_dir(repo_dir, args.rev)
    if args.action == "check":
        # the folder chosen, refused before the installer keeps it for the runs after; no checkpoint needed
        if args.dir and args.dir != "none":
            where(args, repo_dir / "blobs")
        return
    if args.action == "room":
        room(args, repo_dir)
        return
    files = table_files(snapshot)
    rep = replacement(args)
    if rep and not any(b.name == rep[0] for _, b in files):
        raise SystemExit(f"--replace: {rep[0]} is not a selected table blob")
    # (the blob mounted over, the blob served for it): the replaced one is the other repository's file
    serving = [(b, rep[2]) if rep and b.name == rep[0] else (b, b) for _, b in files]
    folder = where(args, repo_dir / "blobs")
    # the size of what is served, which plan and copy say: mounts and named may name a file not fetched yet, of no size
    total = sum(src.stat().st_size for _, src in serving) if args.action in ("plan", "copy") else 0
    if args.action == "plan":
        if folder is None:
            print(f"in place: {len(files)} files, {total} bytes, read from {repo_dir / 'blobs'}")
            return
        missing = sum(src.stat().st_size for _, src in serving if not whole_copy(folder / src.name, src))
        print(f"copies: {len(serving)} files, {total} bytes, {missing} to copy into {folder}")
        return
    if args.action in ("mounts", "named"):
        mount = f"{CONTAINER_HUB}/{repo_dir.name}/blobs"
        if folder is None:
            # read where the cache is: the replaced blob alone gets a mount, its source the file that
            # replaces it, in the cache itself, on the same disk as the table
            if rep:
                print(f"-v {rep[1] / 'blobs' / rep[2].name}:{mount}/{rep[0]}:ro")
            return
        absent = [src.name for _, src in serving if not whole_copy(folder / src.name, src)]
        if absent and args.action == "mounts":
            print(f"{len(absent)} copies are not in {folder}: run the copy first", file=sys.stderr)
            sys.exit(1)
        print(" ".join(f"-v {folder / src.name}:{mount}/{tgt.name}:ro" for tgt, src in serving))
        return
    if folder is None:
        # Verify the replacement's content even with no copy. An explicit recipe
        # pin was checked against its logical blob name by replacement(); legacy
        # callers without it get content-vs-blob verification, not recipe identity.
        # Mount/named are intentionally render-only; no large hash there.
        if rep and sha256(rep[2]) != rep[2].name:
            raise SystemExit(f"the in-place replacement {rep[2]} does not match its sha256: fetch it again")
        print(f"the table is read in place, from {repo_dir / 'blobs'}: no copy")
        return
    writable_folder(folder)
    keep = {src.name for _, src in serving}
    ours = kept(folder)
    # Check every existing slot before changing even the manifest. An interrupted regular
    # .part can be rewritten; a link, shared inode or foreign file cannot.
    check_slot(folder / (OURS + ".part"), owner=True)
    for sha in keep | ours:
        check_slot(folder / sha, owner=True, directory_ok=True)
        check_slot(folder / (sha + ".part"), owner=True)
    for (name, _), (_, src) in zip(files, serving):
        dest = folder / src.name
        # A start of v1.37.0 with this copy missing made Docker create a folder in its place, owned by
        # root (proved on the reference box, 2026-10-20), and the rename below then failed on every
        # Load, after copying gigabytes. An empty one goes, the folder around it being the user's; one
        # holding files is no copy to overwrite (found in the series' second review, 2026-10-20).
        if dest.is_dir() and not dest.is_symlink():
            try:
                dest.rmdir()
            except OSError as e:
                if e.errno in (errno.ENOTEMPTY, errno.EEXIST):
                    raise SystemExit(f"{dest} is a folder, not a copy of {name}, and it holds files: remove it"
                                     f" (sudo rm -r {dest}), then Load the lane again") from None
                raise SystemExit(f"{dest} is a folder, not a copy of {name}, and it could not be removed"
                                 f" ({e.strerror}): remove it (sudo rmdir {dest}), then Load the lane again") from None
            print(f"removed the empty folder {src.name[:12]}... left in a copy's place", flush=True)
        # listed before it is written: a copy cut short is this tool's to finish or remove
        ours.add(src.name)
        keep_list(folder, ours)
        # a copy already there is checked again (15 s for the seven on the reference box): one that
        # changed since would feed the model wrong embeddings without a single error
        current = open_owned(dest)
        if current is not None:
            with current:
                matches = (os.fstat(current.fileno()).st_size == src.stat().st_size
                           and file_sha256(current) == src.name)
                check_open_slot(dest, current)
            if matches:
                continue
        part = folder / (src.name + ".part")
        free = shutil.disk_usage(folder).free
        if free < src.stat().st_size + (1 << 30):
            raise SystemExit(f"{free // 10**9} GB free under {folder}, {name} needs {src.stat().st_size // 10**9 + 1} GB:"
                             " free some space, or set FLASH_LOCAL_PLE_DIR")
        print(f"copying {name} ({src.stat().st_size / 10**9:.1f} GB) into {folder}", flush=True)
        # Write and verify the same checked descriptor. A fixed .part may be from an
        # interrupted copy, but never follow an alias or truncate a shared inode.
        with open_owned(part, write=True) as f:
            f.truncate(0)
            with src.open("rb") as source:
                shutil.copyfileobj(source, f, length=1 << 24)
            # on the disk before it takes its name, the folder's entry too: a power cut
            # could leave a renamed copy empty or cut short (review, 2026-10-20)
            f.flush()
            os.fsync(f.fileno())
            f.seek(0)
            matches = file_sha256(f) == src.name
            check_open_slot(part, f)
            if not matches:
                part.unlink()
                raise SystemExit(f"the copy of {name} does not match its sha256: the cache's file may be damaged"
                                 " (fetch it again), or the disk of the copy is failing")
            check_slot(dest, owner=True)
            part.rename(dest)
        fd = os.open(folder, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    for stale in sorted(ours - keep):
        for p in (folder / stale, folder / (stale + ".part")):
            if check_slot(p, owner=True, directory_ok=True) is not None:
                p.unlink()
                print(f"removed {p.name[:12]}..., a copy no file of this table names any more")
    keep_list(folder, keep)
    print(f"the table is read from {folder}: {len(serving)} files, {total / 10**9:.1f} GB, checked")


if __name__ == "__main__":
    main()
