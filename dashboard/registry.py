"""Local registry: what lives on this box (models, revisions, images).

Pure parsing/classification helpers + one filesystem scanner. The scanner
touches metadata only (never file contents) and dedups hardlinked blobs by
inode so a multi-revision model is not double-counted.
"""
from __future__ import annotations

import fnmatch
import hashlib
import json
import os
import re
import stat
import time
from contextlib import ExitStack
from pathlib import Path

# Which pin variable serves which checkpoint (kept in lockstep with
# switch-model.sh; the pin parser itself is generic).
PIN_MODELS = {
    "STOCK_REV": "RadixArk/Qwen3.8-27B-NVFP4",
    "UNC_REV": "edp1096/Huihui-RadixArk-Qwen3.8-27B-abliterated-NVFP4",
    "FP8_REV": "Qwen/Qwen3.8-27B-FP8",
    "UNCFP8_REV": "edp1096/Huihui-Qwen3.8-27B-abliterated-FP8",
    "ARETE_REV": "atakans/Arete-27B-NVFP4",
    "DAISYROSE_REV": "RadixArk/DaisyRose-27B-NVFP4",
    "FLASH_REV": "RadixArk/Qwen3.8-Flash-Next-NVFP4",
    "FLASH_NVDA_REV": "nvidia/Qwen3.8-Flash-Next-NVFP4",
    "FLASH_UNC_REV": "dealignai/Qwen3.8-Flash-Next-ABLITERATED-NVFP4",
    "DRAFT_REV": "RadixArk/Qwen3.8-27B-DSpark",
    "DRAFT2_REV": "maurienne-ai/Qwen3.8-27B-DFlash2-NVFP4-RTNcal",
    # The other lanes, each pinned by its own installer. Until 2026-10-14 their weights read
    # as "other models", with no pin and no status.
    "IMAGE_MODEL_PIN_REV": "Qwen/Qwen-Image-2.1",
    "IMAGE_TURBO_PIN_REV": "Qwen/Qwen-Image-2.1-Turbo",
    "VIDEO_MODEL_PIN_REV": "MiniMaxAI/MiniMax-H3",
    "VIDEO_TURBO_REV": "larryvrh/MiniMax-H3-Turbo-Lora",
    "KOLIBRI_FP8_REV": "Aleph-Alpha/Kolibri-1",
    "KOLIBRI_NVFP4_REV": "Quantinine/Kolibri-1-NVFP4A16-FP8",
    "NEMOTRON_BOLT_REV": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB",
    "NEMOTRON_BOLT_DRAFT_REV": "nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr",
    "NEMOTRON_SUPER_REV": "nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4",
    "NEMOTRON_SUPER_DRAFT_REV": "nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr",
    "FLASH_LOCAL_REV": "nvidia/Qwen3.8-Flash-Next-FP4-Local",
    # the MTP head diffbot retrained, one file of its repository served over the checkpoint's own (2026-12-02):
    # a pin of the lane's, so the Library lists it with the lane rather than as another model
    "FLASH_LOCAL_MTP_REV": "diffbot/Qwen3.8-Flash-Next-FP4-Local-DGX-Spark",
    "ORNITH_122B_REV": "ornith-ai/Ornith-1.5-122B-NVFP4",
    # the Unsloth GGUF lane's: Unsloth's GGUF repository (the lane serves its UD-Q4_K_XL parts or its UD-IQ3_XXS ones,
    # two targets at this one revision) and its draft's
    "FLASH_UNSLOTH_REV": "unsloth/Qwen3.8-Flash-Next-GGUF",
    "FLASH_UNSLOTH_DRAFT_REV": "ggml-org/Qwen3.8-Flash-Next-GGUF",
    # the MiniMax-H3-Image lane's: its checkpoint, and the text encoder it loads from MiniMax-H3 (the video lane's
    # model, at the revision that lane pins)
    "IMAGE_H3_MODEL_PIN_REV": "MiniMaxAI/MiniMax-H3-Image",
    "IMAGE_H3_ENCODER_PIN_REV": "MiniMaxAI/MiniMax-H3",
    # the NVIDIA Nemotron Transcribe lane's: mradermacher's GGUF repository of NVIDIA's model (its Q8_0 and its projector)
    "TRANSCRIBE_REV": "mradermacher/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF",
    # the Liquid AI LFM2.5 24B-A2B lane's: Liquid AI's FP8 and its DSpark draft
    "LFM25_REV": "LiquidAI/LFM2.5-24B-A2B-FP8",
    "LFM25_DRAFT_REV": "LiquidAI/LFM2.5-24B-A2B-DSpark",
    # the Liquid AI LFM3 lane's: Liquid AI's NVFP4
    "LFM3_REV": "LiquidAI/LFM3-1.7B-NVFP4",
    # the Inkling 2 Mini lane's: Thinking Machines' checkpoint, its DSpark draft head inside
    "INKLING_REV": "thinkingmachines/Inkling-2-Mini",
    # the Qwen4 35B-A3B lane's: RadixArk's NVFP4 (Qwen's tokenizer inside) and RadixArk's DFlash2 draft for it
    "QWEN4_35B_REV": "RadixArk/Qwen4-35B-A3B-NVFP4",
    "QWEN4_35B_DRAFT_REV": "RadixArk/Qwen4-35B-A3B-Dflash2",
    # dealignai's uncensored Qwen4-35B-A3B in its own NVFP4: its weights, Qwen's tokenizer and processor, RadixArk's draft
    "QWEN4_35B_UNC_REV": "dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4",
    # the two TensorFold lanes': Qwen's FP8 and RadixArk's DFlash2 draft (the Qwen4 35B-A3B lane's own, at the same
    # revision), Blackfrost AI's Cyber-Frost-35B-FP8 and its DFlash2 draft, and Qwen's FP8 again for the two tokenizer files
    # Cyber-Frost's view takes from it (v1.65.0)
    "QWEN4_35B_FP8_REV": "Qwen/Qwen4-35B-A3B-FP8",
    "QWEN4_35B_FP8_DRAFT_REV": "RadixArk/Qwen4-35B-A3B-Dflash2",
    "CYBER_FROST_35B_REV": "Blackfrost-AI/Cyber-Frost-35B-FP8",
    "CYBER_FROST_35B_DRAFT_REV": "Blackfrost-AI/Cyber-Frost-35B-DFlash2",
    "CYBER_FROST_35B_TOKENIZER_REV": "Qwen/Qwen4-35B-A3B-FP8",
    # the two embeddings lanes': Perplexity's pplx-embed and Mistral's Multimodal Embed
    "EMBED_REV": "perplexity-ai/pplx-embed-v1-0.6b",
    "CLIPSTRAL_REV": "mistralai/Mistral-Multimodal-Embed-1B",
    # the OCR lane's: ATH-MaaS's OvisOCR3 (v1.62)
    "OCR_REV": "ATH-MaaS/OvisOCR3",
}

# Where the pins are written: the text lanes' in the switch and the installer, every other
# lane's in its own installer.
PIN_FILES = ("switch-model.sh", "lanes/run.sh", "install.sh",
             "lanes/install-image.sh", "lanes/install-video.sh", "lanes/install-kolibri.sh", "lanes/install-nemotron.sh",
             "lanes/install-nemotron-super.sh", "lanes/install-flash-local.sh", "lanes/install-ornith-122b.sh",
             "lanes/install-flash-unsloth.sh", "lanes/install-image-h3.sh", "lanes/install-transcribe.sh", "lanes/install-lfm25.sh",
             "lanes/install-lfm3.sh", "lanes/install-inkling.sh", "lanes/install-qwen4-35b.sh", "lanes/install-embeddings.sh",
             "lanes/install-clipstral.sh", "lanes/install-ocr.sh", "lanes/install-qwen4-35b-fp8.sh",
             "lanes/install-cyber-frost-35b.sh")

PIN_RE = re.compile(r'^\s*([A-Z][A-Z0-9_]*REV)="?\$?\{?[A-Z0-9_:-]*?([0-9a-f]{40})',
                    re.MULTILINE)

# Images that belong to this stack (everything else is none of our business). The Kolibri and
# Nemotron lanes run images built on the box, which carry a tag and no digest: their builds were
# missing from Library's engine images (found on the reference box, 2026-10-16). The Flash
# FP4-Local lane runs the community b12x image its model card names, pulled by digest, the Unsloth
# GGUF lane llama.cpp's own server image, and the embeddings lane ran Hugging Face's TEI in v1.60.0. The TensorFold lanes
# run the TensorFold image this project publishes of MiaAI-Lab's recipe (v1.65.0).
ENGINE_IMAGE_RE = re.compile(
    r"^(lmsysorg/sglang|qwen38-flash|qwen38-dflash2|qwen38-sglang|qwen38-kolibri:|qwen38-nemotron:|vllm|eugr/spark-vllm-b12x"
    r"|ghcr\.io/ggml-org/llama\.cpp|ghcr\.io/huggingface/text-embeddings-inference|ghcr\.io/hasso5703/tensorfold-miaai)")


# Where a lane's unit or launcher says its Hugging Face cache is: a text lane mounts it into
# its container, the image and video lanes set HF_HOME. install.sh takes HF_CACHE.
CACHE_RE = re.compile(r"-v\s+(\S+?):/root/\.cache/huggingface\b|HF_HOME=(\S+)")


def cache_dirs(texts) -> list[str]:
    """The Hugging Face caches active unit/launcher lines name, once each.

    Full-line shell/systemd comments can quote obsolete mount examples; they
    are not cache mounts the installed lane reads.
    """
    out: list[str] = []
    for t in texts:
        for line in (t or "").splitlines():
            if line.lstrip().startswith(("#", ";")):
                continue
            for m in CACHE_RE.finditer(line):
                d = (m.group(1) or m.group(2)).strip("\"'")
                if d not in out:
                    out.append(d)
    return out


def parse_pins(text: str) -> dict[str, str]:
    """VAR=<40-hex> pairs from shell text (default-expansions included)."""
    return {m.group(1): m.group(2) for m in PIN_RE.finditer(text)}


def parse_docker_images(lines: list[str]) -> list[dict]:
    """'ref size id' rows -> engine-stack images, tagged as ours.

    The caller feeds BOTH shapes docker can print: repo:tag and repo@digest. An
    image pulled by digest has no tag at all, so `{{.Repository}}:{{.Tag}}`
    prints `<none>:<none>` for it and a digest-pinned recipe could never match
    what is on the box: the cockpit said "image missing" about the very image
    the lane was running (2026-09-08, when the flash lane moved to a digest pin).
    Rows whose reference is unusable are dropped rather than carried as noise.
    """
    rows = []
    seen = set()
    for ln in lines:
        parts = ln.split()
        if len(parts) < 3:
            continue
        ref, size, iid = parts[0], parts[1], parts[2]
        if "<none>" in ref or ref in seen:
            continue
        seen.add(ref)
        rows.append({"ref": ref, "size": size, "id": iid,
                     "engine": bool(ENGINE_IMAGE_RE.match(ref))})
    return rows


def engine_images(rows: list[dict]) -> list[dict]:
    """The images Library lists, of parse_docker_images' rows: each name an image of this stack has, and a lane's own tag
    (qwen38-pinned:<lane>-<12 hex>, lanes.sh) where it is all an image has left. `docker rmi` of its digest alone, which
    is how one tries to delete it by hand, leaves it under those tags: 36 GB uninstall.sh --list named and Library did
    not (found with discussion 78, 2026-11-30)."""
    named = {r["id"] for r in rows if r["engine"]}
    return [r for r in rows if r["engine"] or (r["ref"].startswith("qwen38-pinned:") and r["id"] not in named)]


DOCKER_SIZE_RE = re.compile(r"^([0-9.]+)\s*(B|kB|KB|MB|GB|TB|PB)$")


def parse_docker_size(text: str) -> int | None:
    """Bytes of a size as docker prints it (go-units, powers of 1000: "1.838kB", "639MB", "33.92GB", "0B"); None
    when it reads otherwise."""
    m = DOCKER_SIZE_RE.match((text or "").strip())
    if not m:
        return None
    return int(float(m.group(1)) * {"B": 1, "kB": 1e3, "KB": 1e3, "MB": 1e6, "GB": 1e9, "TB": 1e12, "PB": 1e15}[m.group(2)])


# A blob huggingface_hub is still writing has been written to within this long.
ACTIVE_S = 600


def allowed(rel: str, allow) -> bool:
    """Whether a snapshot path counts under allow patterns, as ckpt-fetch.py (and
    huggingface_hub) read them: fnmatch, case kept, a trailing / standing for the folder."""
    return not allow or any(fnmatch.fnmatchcase(rel, p + "*" if p.endswith("/") else p) for p in allow)


def _index_shards(idx: Path, *, strict=False) -> set[str] | None:
    """Read bounded, relative shard names from an untrusted HF weight index."""
    try:
        with idx.open("rb") as source:
            raw = source.read(1024 * 1024 + 1)
        if len(raw) > 1024 * 1024:
            return None
        shards = set(json.loads(raw.decode("utf-8"))["weight_map"].values())
    except OSError:
        if strict:
            raise
        return None
    except (ValueError, KeyError, TypeError, AttributeError, UnicodeError, RecursionError):
        return None
    if (not shards or any(type(s) is not str or not s or s.startswith("/")
                          or "\\" in s or "\x00" in s
                          or any(part in ("", ".", "..") for part in s.split("/"))
                          for s in shards)):
        return None
    return shards


def snapshot_complete(snap: Path, allow=None, *, strict=False) -> bool:
    """Every weight file each of the snapshot's indexes names is in it (a file appears there
    only once its blob is whole): the root index of a checkpoint, or one per component in a
    diffusers layout, whose components without one have their file (component_missing). With
    no index, a weight file at all, and the others of its split. The same answer as lanes.sh's
    ckpt_cached and ckpt-fetch.py's complete() on every pinned layout (tests/test_ckpt_whole.py).
    A snapshot folder exists before the first byte of its first file. Only what
    the allow patterns cover counts, as in ckpt-fetch.py's complete(): the video lane serves
    one partition of MiniMax-H3, and the index of another a full pull began does not make
    the lane's checkpoint incomplete (found building the models view, 2026-10-14)."""
    indexes = [p for p in snap.rglob("*.safetensors.index.json") if allowed(p.relative_to(snap).as_posix(), allow)]
    if not indexes:
        # a link counts once its blob is there, as in an index (a link to a blob gone did)
        if any(allowed(p.relative_to(snap).as_posix(), allow) and p.exists() for p in snap.rglob("*.safetensors")):
            return not component_missing(snap, allow)
        return gguf_complete(snap, allow)
    for idx in indexes:
        # An index declares local shard names, not permission to search
        # arbitrary paths outside its snapshot.
        shards = _index_shards(idx, strict=strict)
        if shards is None or not all((idx.parent / s).exists() for s in shards):
            return False
    return not component_missing(snap, allow)


# A checkpoint split in parts names them <stem>-00001-of-00014.safetensors and so on, and its index <stem>.safetensors.index.json.
SPLIT_PART_RE = re.compile(r"(.+)-\d{5}-of-(\d{5})\.safetensors")


# What a lane loads that nothing of its repository names, Inkling 2 Mini's draft head: the same table as ckpt-fetch.py's and
# lanes.sh's (tests/test_ckpt_whole.py).
# dealignai's Qwen4 checkpoint carries a copy of the draft in dflash2/, fetched with it though no unit loads it (v1.64.5)
UNINDEXED = {"models--thinkingmachines--Inkling-2-Mini": "mtp.safetensors",
             "models--dealignai--Qwen4-35B-A3B-UNCENSORED-NVFP4": "dflash2/model.safetensors"}


def component_missing(snap: Path, allow=None) -> bool:
    """What no index says is missing: the other parts of a split whose index is not there yet (it comes after them), the
    one file of a component of a diffusion repository (a model_index.json at the root), the folder of a config.json: a VAE,
    Qwen-Image 2.1 Turbo's text encoder; what that model_index.json names by itself (MiniMax-H3-Image's fused heads), and
    what UNINDEXED does."""
    def served(name):
        return [p for p in snap.rglob(name) if allowed(p.relative_to(snap).as_posix(), allow)]
    for part in served("*.safetensors"):
        m = SPLIT_PART_RE.fullmatch(part.name)
        if m and not (part.parent / (m[1] + ".safetensors.index.json")).is_file() and not all(
                (part.parent / f"{m[1]}-{i:05d}-of-{m[2]}.safetensors").exists() for i in range(1, int(m[2]) + 1)):
            return True
    extra = [UNINDEXED[snap.parent.parent.name]] if snap.parent.parent.name in UNINDEXED else []
    if (snap / "model_index.json").is_file():
        extra += re.findall(r'"([^"\\]+\.safetensors)"', (snap / "model_index.json").read_text(errors="replace"))
        for config in served("config.json"):
            files = list(config.parent.rglob("*.safetensors"))
            if config.parent != snap and not (files and all(f.exists() for f in files)):
                return True
    return any(allowed(n, allow) and not (snap / n).exists() for n in extra)


# A GGUF split in parts names them <stem>-00001-of-00004.gguf and so on (llama.cpp's llama_split_path).
GGUF_PART_RE = re.compile(r"^(.*)-(\d{5})-of-(\d{5})\.gguf$")


def gguf_complete(snap: Path, allow=None) -> bool:
    """A GGUF checkpoint (a llama.cpp lane's): no index, its files *.gguf, each in the snapshot once its blob is whole
    (gguf-fetch.py and huggingface_hub link a file only then). Complete when one is there and every split GGUF has all
    its parts: a fetch cut short between two parts left a model that llama.cpp refuses to load."""
    files = [p for p in snap.rglob("*.gguf") if allowed(p.relative_to(snap).as_posix(), allow) and p.exists()]
    if not files:
        return False
    return splits_whole(p.relative_to(snap).as_posix() for p in files)


def splits_whole(names) -> bool:
    """Every split GGUF among these names has all its parts, 1 to N of its own stem; a name that is not split counts
    whole (gguf_complete for the files of a snapshot, the cockpit for the parts an installer pins)."""
    names = set(names)
    for name in names:
        m = GGUF_PART_RE.match(name)
        if m and any(f"{m.group(1)}-{i:05d}-of-{m.group(3)}.gguf" not in names for i in range(1, int(m.group(3)) + 1)):
            return False
    return True


def pinned_paths(installer_text: str, prefix: str) -> list[str]:
    """The paths an installer pins one by one as PREFIX<n>="PATH=SHA256:SIZE", in their order: the GGUF parts a target
    of a llama.cpp lane serves of a repository that holds every quantization (install-flash-unsloth.sh's
    FLASH_UNSLOTH_PART1 to 4, and FLASH_UNSLOTH_IQ3_PART1 to 4 for its second target, v1.49)."""
    return re.findall(rf'^{re.escape(prefix)}\d+="([^"=]+)=[0-9a-f]{{64}}:\d+"$', installer_text or "", re.M)


def pinned_files(installer_text: str, names) -> list[str]:
    """The paths an installer pins each by a variable of its own named in names, NAME="PATH=SHA256:SIZE", in names'
    order: the files a llama.cpp lane serves of a repository that holds others (install-transcribe.sh's TRANSCRIBE_FILE
    and TRANSCRIBE_MMPROJ, v1.51). One not found leaves the list short."""
    out = []
    for name in names:
        m = re.search(rf'^{re.escape(name)}="([^"=]+)=[0-9a-f]{{64}}:\d+"$', installer_text or "", re.M)
        if m:
            out.append(m.group(1))
    return out


def declared_file_pins(installer_text: str, names) -> list[dict]:
    """Expected bytes from exact installer variables, never observed bytes.

    A missing or malformed declaration returns no partial manifest. The
    caller keeps its existing UNKNOWN target boundary for absent paths.
    """
    out = []
    for name in names:
        # Count every assignment, including malformed ones. A later shell
        # assignment can replace a valid pin; matching only well-formed rows
        # would silently report the stale first declaration as authoritative.
        assignments = re.findall(rf'^[ \t]*{re.escape(name)}=(.*)$', installer_text or "", re.M)
        if len(assignments) != 1:
            return []
        match = re.fullmatch(r'"([^"=]+)=([0-9a-f]{64}):([0-9]{1,20})"', assignments[0])
        if match is None:
            return []
        path, sha, size = match.groups()
        n = int(size)
        if not path or path.startswith("/") or "\\" in path or "\x00" in path \
                or any(part in ("", ".", "..") for part in path.split("/")) \
                or n <= 0 or n > (1 << 63) - 1:
            return []
        out.append({"path": path, "sha256": sha, "size_bytes": n})
    return out if len({item["path"] for item in out}) == len(out) else []


VIDEO_ALLOW_RE = re.compile(r'if \[ "\$VID_VARIANT" = "fl2va" \]; then VID_ALLOW="([^"]+)"\s*else VID_ALLOW="([^"]+)"')


def video_allow(switch_text: str, variant: str):
    """The patterns the video lane's switch fetches and serves for a variant, read from
    switch-model.sh, where they are written; None when it no longer reads that way."""
    m = VIDEO_ALLOW_RE.search(switch_text or "")
    if not m:
        return None
    return (m.group(1) if variant == "fl2va" else m.group(2)).split()


def image_h3_allow(installer_text: str):
    """The patterns the MiniMax-H3-Image lane fetches and serves of its repository, read from install-image-h3.sh, where
    they are written; None when it no longer reads that way."""
    m = re.search(r'^ALLOW="([^"]+)"', installer_text or "", re.M)
    return m.group(1).split() if m else None


def scan_hf_cache(root: Path) -> list[dict]:
    """Inventory of models--* dirs, with the existing logical revision sizes.

    disk_bytes and partial_bytes are apparent bytes (st_size) of non-partial and
    .incomplete regular blobs respectively, each deduped by device and inode.
    They can overlap if a final and partial name share one inode. allocated_bytes
    counts blocks (st_blocks * 512) across both sets once per repository; it isn't
    exclusive extent ownership or reclaimable space. blob_scan_complete reports
    whether the blob entries were observable, not revision or cache completeness.
    weight_link_scope_complete only checks the immediate snapshot-to-repo blob
    hop and its resolved storage location; it is not byte/owner verification.
    A revision counts its linked blobs once, even if several files link one blob.
    """
    out = []
    now = time.time()
    # glob can suppress a directory read error and look like an empty cache.
    for d in sorted(p for p in root.iterdir() if p.name.startswith("models--")):
        repo_id = d.name[len("models--"):].replace("--", "/")
        seen, partial_seen, alloc_seen = set(), set(), set()
        disk = partial_bytes = allocated_bytes = 0
        incomplete = active = 0
        blob_scan_complete = True
        blobs = d / "blobs"
        try:
            mode = blobs.stat().st_mode
        except FileNotFoundError:
            # A missing blobs directory in an existing repo is normal; a
            # broken link or a disappearing repository is not known empty.
            blob_scan_complete = d.is_dir() and not blobs.is_symlink()
            entries = []
        except NotADirectoryError:
            blob_scan_complete = False
            entries = []
        else:
            blob_scan_complete = stat.S_ISDIR(mode)
            # Preserve the caller's existing OSError boundary for a directory
            # that cannot be listed. Never turn that failure into an empty repo.
            entries = list(blobs.iterdir()) if blob_scan_complete else []
        for f in entries:
            partial = f.name.endswith(".incomplete")
            if partial:
                incomplete += 1
            try:
                st = f.stat()
            except OSError:
                blob_scan_complete = False
                continue
            if not stat.S_ISREG(st.st_mode):
                blob_scan_complete = False
                continue
            key = (st.st_dev, st.st_ino)
            if key not in alloc_seen:
                alloc_seen.add(key)
                allocated_bytes += st.st_blocks * 512
            if partial:
                # Keep the original recent-write heuristic, not a writer lock.
                active += now - st.st_mtime < ACTIVE_S
                if key not in partial_seen:
                    partial_seen.add(key)
                    partial_bytes += st.st_size
            elif key not in seen:
                seen.add(key)
                disk += st.st_size
        revs = []
        snaps = d / "snapshots"
        snapshot_scan_complete = True
        try:
            mode = snaps.stat().st_mode
        except FileNotFoundError:
            snapshot_scan_complete = d.is_dir() and not snaps.is_symlink()
            revisions = []
        except NotADirectoryError:
            snapshot_scan_complete = False
            revisions = []
        else:
            snapshot_scan_complete = stat.S_ISDIR(mode)
            revisions = sorted(snaps.iterdir()) if snapshot_scan_complete else []
        for rd in revisions:
            size, mine = 0, set()
            observed = True
            weight_link_scope_complete = True

            def missed(_error):
                nonlocal observed
                observed = False

            try:
                if rd.is_symlink() or not stat.S_ISDIR(rd.stat().st_mode):
                    observed = False
                else:
                    for base, dirs, files in os.walk(rd, onerror=missed):
                        # A directory symlink is not traversed by os.walk.
                        if any((Path(base) / dn).is_symlink() for dn in dirs):
                            observed = False
                        for fn in files:
                            entry = Path(base) / fn
                            if (fn.endswith((".safetensors", ".gguf", ".safetensors.index.json"))
                                    and entry.is_symlink() and not _weight_link_scoped(entry, d)):
                                weight_link_scope_complete = False
                            if fn.endswith(".safetensors.index.json"):
                                # Never parse an index whose link already
                                # points outside this repository's blob scope.
                                if not (entry.is_symlink() and not _weight_link_scoped(entry, d)):
                                    shards = _index_shards(entry, strict=True)
                                    if shards is None or any(
                                            (entry.parent / shard).is_symlink()
                                            and not _weight_link_scoped(entry.parent / shard, d)
                                            for shard in shards):
                                        weight_link_scope_complete = False
                            try:
                                st = entry.stat()
                            except OSError:
                                observed = False
                                continue
                            if not stat.S_ISREG(st.st_mode):
                                observed = False
                                continue
                            key = (st.st_dev, st.st_ino)
                            if key not in mine:
                                mine.add(key)
                                size += st.st_size
                complete = observed and weight_link_scope_complete and snapshot_complete(rd, strict=True)
            except OSError:
                observed = complete = False
            snapshot_scan_complete &= observed
            revs.append({"rev": rd.name, "bytes": size, "complete": complete,
                         "scan_complete": observed,
                         "weight_link_scope_complete": weight_link_scope_complete})
        out.append({"repo_id": repo_id, "disk_bytes": disk,
                    "incomplete": incomplete, "active": active, "revisions": revs,
                    "partial_bytes": partial_bytes, "allocated_bytes": allocated_bytes,
                    "blob_scan_complete": blob_scan_complete,
                    "snapshot_scan_complete": snapshot_scan_complete})
    return out


REV_RE = re.compile(r"^[0-9a-f]{40}$")


def _weight_link_scoped(link: Path, repo: Path) -> bool:
    """A normal HF snapshot link first names this repo's blob entry.

    The entry may itself link to the hub shared store. This metadata-only check
    deliberately makes no ownership, content, or race-free byte claim.
    """
    try:
        own = repo / "blobs"
        hop = _hop(link)
        if own.is_symlink() or hop is None or Path(hop).parent != own:
            return False
        real = Path(hop).resolve(strict=True)
        # An entire repository may be a link to another disk. The first hop
        # remains the cache's own logical blob, while its final path moves.
        own_real = repo.resolve(strict=True) / "blobs"
        shared = (repo.parent / "blobs").resolve()
        return real.parent == own_real or real.parent.parent == shared
    except (OSError, RuntimeError):
        return False


def weight_links_scoped(snap: Path, allow=None) -> bool:
    """Read-only weight/index link scope for a selected native snapshot.

    Presence, ownership and byte verification remain separate. A partial walk
    cannot certify scope; a caller should report UNKNOWN rather than complete.
    """
    if snap.is_symlink() or not snap.is_dir():
        return False
    observed = True

    def missed(_error):
        nonlocal observed
        observed = False

    for base, dirs, files in os.walk(snap, onerror=missed):
        if any((Path(base) / name).is_symlink() for name in dirs):
            return False
        for name in files:
            entry = Path(base) / name
            if not allowed(entry.relative_to(snap).as_posix(), allow):
                continue
            if name.endswith((".safetensors", ".gguf", ".safetensors.index.json")):
                if entry.is_symlink() and not _weight_link_scoped(entry, snap.parent.parent):
                    return False
            if name.endswith(".safetensors.index.json"):
                shards = _index_shards(entry)
                if shards is None:
                    return False
                for shard in shards:
                    target = entry.parent / shard
                    if target.is_symlink() and not _weight_link_scoped(target, snap.parent.parent):
                        return False
    return observed


def _entries(folder: Path) -> list[Path]:
    """List an observable directory; an actually missing directory is empty."""
    try:
        mode = folder.stat().st_mode
    except FileNotFoundError:
        if folder.is_symlink():
            raise OSError(f"broken directory link: {folder}")
        return []
    if not stat.S_ISDIR(mode):
        raise OSError(f"not a directory: {folder}")
    return sorted(folder.iterdir())


def _files(folder: Path):
    """Walk without silently skipping inaccessible or linked directories."""
    if folder.is_symlink() or not stat.S_ISDIR(folder.stat().st_mode):
        raise OSError(f"unobservable directory: {folder}")

    def fail(error):
        raise error

    for base, dirs, files in os.walk(folder, onerror=fail):
        if any((Path(base) / d).is_symlink() for d in dirs):
            raise OSError(f"linked subdirectory: {base}")
        for name in files:
            p = Path(base) / name
            if not stat.S_ISREG(p.stat().st_mode):
                raise OSError(f"not a regular file: {p}")
            yield p


def read_ref(path: Path) -> str | None:
    """A missing ref is different from a malformed/unreadable ref."""
    if path.parent.is_symlink():
        raise OSError(f"linked ref directory: {path.parent}")
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(mode):
        raise OSError(f"not a regular ref: {path}")
    rev = path.read_text(encoding="utf-8").strip()
    if not REV_RE.fullmatch(rev):
        raise ValueError(f"invalid ref: {path}")
    return rev


def _repo_refs(repo_dir: Path):
    refs = repo_dir / "refs"
    if refs.is_symlink():
        raise OSError(f"linked refs directory: {refs}")
    if _entries(refs):
        for p in _files(refs):
            rev = read_ref(p)
            if rev is None:
                raise OSError(f"ref disappeared: {p}")
            yield p.relative_to(repo_dir), rev


def _plan_blob_entries(repo_dir: Path):
    entries = _entries(repo_dir / "blobs")
    now = time.time()
    for b in entries:
        st = b.stat()
        if not stat.S_ISREG(st.st_mode):
            raise OSError(f"not a regular blob: {b}")
        if b.name.endswith(".incomplete") and now - st.st_mtime < ACTIVE_S:
            raise OSError("a download is writing to it now")
    return entries


def deletion_plan(repo_dir: Path, rev: str) -> dict:
    """Read-only stray revision plan; missing or ambiguous observations refuse."""
    try:
        return _deletion_plan(Path(repo_dir), rev)
    except (OSError, ValueError, RuntimeError) as e:
        return {"refused": f"cache observation incomplete: {e}"}


def _deletion_plan(repo_dir: Path, rev: str) -> dict:
    if not REV_RE.fullmatch(rev or ""):
        return {"refused": "not a revision hash"}
    snaps = repo_dir / "snapshots"
    target = snaps / rev
    revisions = _entries(snaps)
    if target not in revisions or not target.is_dir():
        return {"refused": "this revision is not in the cache"}
    for ref, named in _repo_refs(repo_dir):
        if named == rev:
            return {"refused": f"{ref} names it, and a load by name reads it"}
    _plan_blob_entries(repo_dir)
    blobs = (repo_dir / "blobs").resolve()
    mine, others = set(), set()
    for d in revisions:
        bucket = mine if d.name == rev else others
        for link in _files(d):
            if link.is_symlink():
                bucket.add(str(link.resolve(strict=True)))
    only = sorted(b for b in mine - others if Path(b).parent == blobs)
    # The existing stray plan reports apparent bytes, not a physical receipt.
    # An external hardlink/alias contributes no known reclaim credit.
    seen, size = set(), 0
    for b in only:
        st = os.stat(b)
        key = (st.st_dev, st.st_ino)
        if st.st_nlink == 1 and key not in seen:
            size += st.st_size
            seen.add(key)
    if folder := unwritable([target, *only]):
        return {"refused": f"this user may not change {folder}: nothing is deleted"}
    return {"snapshot": str(target), "blobs": only, "bytes": size}


def mount_of(path) -> str:
    """The mount point a path's bytes live on: the longest mount of /proc/self/mounts that holds its real path (the
    box's own disk, or the SSD a cache was moved to). What a deletion frees is said for that disk."""
    real = os.path.realpath(path)
    best = "/"
    try:
        with open("/proc/self/mounts", encoding="utf-8", errors="replace") as f:
            for ln in f:
                parts = ln.split()
                if len(parts) < 2:
                    continue
                mp = parts[1].replace("\\040", " ")
                if (real == mp or real.startswith(mp.rstrip("/") + "/")) and len(mp) > len(best):
                    best = mp
    except OSError:
        pass
    return best


def unwritable(paths) -> str | None:
    """The first folder under the given paths (themselves included, and their parents, whose entries a deletion
    removes) that this user may not change: a deletion that met one half way would leave a repository or a venv
    broken, so it is refused before anything goes. An engine that runs as root in its container can leave root's
    folders in a cache it mounts."""
    for p in paths:
        p = Path(p)
        for d in [p.parent] + ([p] if p.is_dir() and not p.is_symlink() else []):
            if not os.access(d, os.W_OK | os.X_OK):
                return str(d)
        if p.is_dir() and not p.is_symlink():
            failures = []
            for base, dirs, _files in os.walk(p, onerror=failures.append):
                for name in dirs:
                    d = os.path.join(base, name)
                    if not os.path.islink(d) and not os.access(d, os.W_OK | os.X_OK):
                        return d
            if failures:
                return str(p)
    return None


def _hop(link: Path) -> str | None:
    """The path a symbolic link names, made absolute beside it (not resolved further)."""
    try:
        return os.path.normpath(os.path.join(link.parent, os.readlink(link)))
    except OSError:
        return None


def _refs_lines(refs: Path) -> list[str] | None:
    """Bounded, no-follow read of a single-link sidecar's canonical owners."""
    try:
        fd = os.open(refs, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
        with os.fdopen(fd, "rb") as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size > (1 << 20):
                return None
            raw = stream.read((1 << 20) + 1)
            after = os.fstat(stream.fileno())
            if (len(raw) > (1 << 20) or len(raw) != before.st_size or
                    (before.st_dev, before.st_ino, before.st_mtime_ns, before.st_ctime_ns) !=
                    (after.st_dev, after.st_ino, after.st_mtime_ns, after.st_ctime_ns)):
                return None
        lines = [ln.strip() for ln in raw.decode("utf-8").splitlines() if ln.strip()]
        for ln in lines:
            parts = Path(ln).parts
            if (len(parts) != 3 or not parts[0].startswith(("models--", "datasets--", "spaces--"))
                    or parts[1] != "blobs" or parts[2] in (".", "..") or "/".join(parts) != ln):
                return None
        return lines if len(set(lines)) == len(lines) else None
    except (OSError, UnicodeDecodeError):
        return None


def _shared_owner_refs_consistent(repo: Path, shared_blob: Path, own_blob_name: str) -> bool:
    """Only an observed .refs/visible-link agreement, not immutable provenance."""
    try:
        real = shared_blob  # the caller already opened this scoped store entry without following it
        st = real.lstat()
        if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1:
            return False
        refs = _refs_lines(Path(str(real) + ".refs"))
        owner = f"{repo.name}/blobs/{own_blob_name}"
        if not refs or owner not in refs:
            return False
        store = os.path.normpath(os.path.realpath(repo.parent / "blobs"))
        return set(refs) == _visible_shared_owners(repo.parent, store).get(str(real), set())
    except (OSError, ValueError, RuntimeError):
        return False


def _visible_shared_owners(hub: Path, store: str) -> dict:
    """Compare .refs with the repository blob links visible in this cache."""
    owners: dict[str, set[str]] = {}
    for repo in _entries(hub):
        if not repo.name.startswith(("models--", "datasets--", "spaces--")):
            continue
        for blob in _entries(repo / "blobs"):
            if blob.is_symlink():
                real = str(blob.resolve(strict=True))
                if os.path.dirname(os.path.dirname(real)) == store:
                    owners.setdefault(real, set()).add(blob.relative_to(hub).as_posix())
        # A direct snapshot link (or a link via another repository) is not
        # representable by the sidecar convention. Preserve that shared blob.
        blobs = (repo / "blobs").resolve()
        for snap in _entries(repo / "snapshots"):
            for link in _files(snap):
                if not link.is_symlink():
                    continue
                real = str(link.resolve(strict=True))
                if os.path.dirname(os.path.dirname(real)) != store:
                    continue
                hop = _hop(link)
                if hop is None:
                    raise OSError(f"unreadable snapshot link: {link}")
                if Path(hop).parent.resolve() != blobs:
                    owners.setdefault(real, set()).add(link.relative_to(hub).as_posix())
    return owners


def repo_deletion_plan(repo_dir: Path, keep=None) -> dict:
    """Read-only repository plan; a failed observation cannot authorize deletion."""
    try:
        return _repo_deletion_plan(Path(repo_dir), keep)
    except (OSError, ValueError, RuntimeError) as e:
        return {"refused": f"cache observation incomplete: {e}"}


def _repo_deletion_plan(repo_dir: Path, keep=None) -> dict:
    """What deleting a repository of a Hugging Face cache removes, and the bytes that frees.

    keep: patterns (as allowed() reads them) of the snapshot paths another lane still reads in it (MiniMax-H3's
    text_encoder/, which MiniMax-H3-Image loads): those links, the blobs they reach and what names those blobs stay.
    Each real file is counted and removed once: the repository's own blob, or the blob of the cache's shared store
    (hub/blobs/<xx>/<sha256>) a repository blob links to. The snapshot's files that are real files, not links to a
    blob (a config an installer rewrote, the original it kept as .pre-yarn), are counted and removed too. Bytes are
    counted in blocks, each inode once, as hub_bytes counts the disks line of the same view. A shared blob goes only
    when every line of its .refs is a repository blob that goes: another repository's line keeps it (the scan counted
    it in both, and frees it in neither). Nothing is removed here: apply_repo_deletion does it, from a plan made
    just before.
    {"refused": why} for a folder that is not a repository, or one a download is writing to now."""
    repo_dir = Path(repo_dir)
    snaps, blobs_dir = repo_dir / "snapshots", repo_dir / "blobs"
    if not repo_dir.name.startswith(("models--", "datasets--", "spaces--")) or not (snaps.is_dir() or blobs_dir.is_dir()):
        return {"refused": "not a repository of this cache"}
    entries = _plan_blob_entries(repo_dir)
    list(_repo_refs(repo_dir))  # malformed/unreadable refs are not an empty graph
    hub = repo_dir.parent
    store = os.path.normpath(os.path.realpath(hub / "blobs"))
    own = os.path.normpath(os.path.realpath(blobs_dir))
    links, kept = [], []
    for snap in _entries(snaps):
        for p in _files(snap):
            (kept if keep and allowed(str(p.relative_to(snap)), keep) else links).append(p)
    kept_hops = {_hop(p) for p in kept if p.is_symlink()}
    if None in kept_hops:
        return {"refused": "cannot read a kept snapshot link"}
    kept_real = {os.path.realpath(p) for p in kept}
    gone = []
    for b in entries:
        if os.path.normpath(str(b)) not in kept_hops and os.path.realpath(b) not in kept_real:
            gone.append(str(b))
    gone_set = {os.path.normpath(g) for g in gone}
    seen, size, kept_bytes, shared, rewrite = set(), 0, 0, [], {}
    visible_owners = None
    for g in gone:
        real = os.path.realpath(g)
        st = os.stat(real)
        key = (st.st_dev, st.st_ino)
        parent = os.path.dirname(real)
        if os.path.dirname(parent) == store:            # the shared store: by what its .refs says
            lines = _refs_lines(Path(real + ".refs"))
            if not lines:
                continue                                # no owner said: kept, counted nowhere
            if visible_owners is None:
                visible_owners = _visible_shared_owners(hub, store)
            if set(lines) != visible_owners.get(real, set()) or st.st_nlink != 1:
                continue                                # unknown/shared aliases: never remove or rewrite
            mine = [ln for ln in lines if os.path.normpath(str(hub / ln)) in gone_set]
            if len(mine) == len(lines):
                if key not in seen:
                    seen.add(key)
                    size += st.st_blocks * 512
                    shared.append(real)
            elif mine:
                rewrite[real + ".refs"] = [ln for ln in lines if ln not in mine]
            continue
        if parent != own or key in seen:
            continue                                    # not this cache's file (a link out of it): only the link goes
        seen.add(key)
        if st.st_nlink == 1:
            size += st.st_blocks * 512
    # the snapshot's files that are real files, not links to a blob (a config an installer rewrote, the original kept
    # as .pre-yarn): the deletion removes them too (the whole folder's rmtree, or their unlink), counted as the disks
    # line counts them
    for p in links:
        if p.is_symlink():
            continue
        st = os.stat(p)
        if (st.st_dev, st.st_ino) not in seen:
            seen.add((st.st_dev, st.st_ino))
            if st.st_nlink == 1:
                size += st.st_blocks * 512
    for p in kept:
        st = os.stat(p)
        if (st.st_dev, st.st_ino) not in seen:
            seen.add((st.st_dev, st.st_ino))
            kept_bytes += st.st_blocks * 512
    # the cache's own folder too, whose entry for the repository goes (a link to another disk: the link)
    folder = unwritable([os.path.realpath(repo_dir), repo_dir] + [os.path.dirname(s) for s in shared] + [os.path.dirname(s) for s in rewrite])
    if folder:
        return {"refused": f"this user may not change {folder} (another user's, root's?): nothing is deleted"}
    return {"repo_dir": str(repo_dir), "whole": not kept, "links": [str(p) for p in links] if kept else [],
            "blobs": gone, "shared": shared, "refs_rewrite": rewrite, "bytes": size, "kept_bytes": kept_bytes,
            "mount": mount_of(repo_dir)}


def hub_bytes(hub: Path, *, errors=None) -> dict:
    """Observed regular-file allocated bytes by mount, deduped by device/inode.

    An optional errors list receives incomplete observations; without it the
    legacy dict shape is unchanged. Neither form proves exclusive allocation.
    """
    seen, out, mounts = set(), {}, {}

    def entries(path, required=False):
        try:
            if required:
                return sorted(path.iterdir())
            return _entries(path)
        except OSError:
            if errors is not None:
                errors.append(f"cannot list {path}")
            return []

    roots = entries(Path(hub), required=True)
    folders = [d / "blobs" for d in roots if d.name.startswith(("models--", "datasets--", "spaces--"))]
    folders += entries(Path(hub) / "blobs")
    for d in folders:
        for b in entries(d):
            try:
                st = b.stat()
                if not stat.S_ISREG(st.st_mode):
                    raise OSError("not a regular blob")
            except OSError:
                if errors is not None:
                    errors.append(f"cannot observe {b}")
                continue
            key = (st.st_dev, st.st_ino)
            if key in seen:
                continue
            seen.add(key)
            if st.st_dev not in mounts:
                mounts[st.st_dev] = mount_of(b)
            out[mounts[st.st_dev]] = out.get(mounts[st.st_dev], 0) + st.st_blocks * 512
    return out


def apply_repo_deletion(plan: dict) -> int:
    """Carry out a repo_deletion_plan: the whole repository folder (links, never what they point at) and its lock
    folder, or only the links and blobs the plan names when part of it is kept; then the shared blobs it owned alone,
    with their .refs and .lock, and the .refs of a shared blob it shared, without its lines. The bytes the plan
    counted."""
    repo_dir = Path(plan["repo_dir"])
    if plan["whole"]:
        import shutil
        # a repository kept on another disk, its folder a link from the cache (MiniMax-H3 on the reference box): the
        # folder it links to, then the link (rmtree refuses a link)
        shutil.rmtree(os.path.realpath(repo_dir))
        if repo_dir.is_symlink():
            repo_dir.unlink()
        shutil.rmtree(repo_dir.parent / ".locks" / repo_dir.name, ignore_errors=True)
    else:
        for p in plan["links"] + plan["blobs"]:
            try:
                os.unlink(p)
            except FileNotFoundError:
                pass
        snaps = repo_dir / "snapshots"
        for d in sorted((d for d in snaps.rglob("*") if d.is_dir() and not d.is_symlink()),
                        key=lambda d: -len(d.parts)):
            if not any(d.iterdir()):
                d.rmdir()
    for b in plan["shared"]:
        for f in (b, b + ".refs", b + ".lock"):
            try:
                os.unlink(f)
            except FileNotFoundError:
                pass
    for refs, lines in plan["refs_rewrite"].items():
        tmp = refs + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write("".join(ln + "\n" for ln in lines))
        os.replace(tmp, refs)
    return plan["bytes"]


# The files the installers write in a snapshot, from the Hub's own: YaRN's config.json (patch-yarn.py, the original kept
# as config.json.pre-yarn) and the fp8 KV declaration of config.json and hf_quant_config.json (patch-kv.py). Any other
# file that differs from the Hub's is a change the Hub cannot give back (code review of v1.51.0: an edited
# tokenizer_config.json read as rewritten, and its Delete said the Hub served it all as it is here).
INSTALLER_REWRITES = ("config.json", "hf_quant_config.json")
# A file of a snapshot hashed whole to compare it with the Hub: a config the installers rewrote, or a small file a
# tool cached under another name than its git id (NVIDIA Sync's launcher names them by sha256: the disk cleanup of
# 2026-11-16 read them "different" until their content was hashed). A larger one is not read: it stays unverified.
HASH_MAX = 64 * 2**20
# A named blob in the Hub cache is presence evidence, not proof that its
# current bytes still match its name. Hash only small named files on this
# on-demand Delete preview; large weights remain explicitly name-only.
NAMED_BYTE_VERIFY_MAX = 1 << 20


def _hashes(path) -> tuple[str, str]:
    """(git blob id, sha256) of a file's content: the Hub names a small file by the first, an LFS one by the second."""
    import hashlib
    size = os.path.getsize(path)
    g, s = hashlib.sha1(b"blob %d\0" % size), hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            g.update(chunk)
            s.update(chunk)
    return g.hexdigest(), s.hexdigest()


def observe_declared_bytes(snap: Path, declarations: list[dict]) -> dict:
    """Explicit, streaming read of declared SHA256 or Git blob SHA1 pins.

    A matching Git blob id also yields the observed SHA256. Neither source
    digest kind alone is a complete Recipe manifest or a future byte receipt.

    Directory and blob entries are opened without following their last link.
    A snapshot link must first name this repository's blob entry, whose only
    permitted further link is into this hub's shared blob store. No cache scan
    calls this potentially expensive reader automatically.
    """
    snap = Path(snap)
    result = {"scope": "declared_only", "all_declared_match": False, "files": []}
    repo = snap.parent.parent
    if (snap.parent.name != "snapshots" or not REV_RE.fullmatch(snap.name)
            or not repo.name.startswith("models--") or not declarations):
        return result
    paths = [d.get("path") for d in declarations if isinstance(d, dict)]
    if len(paths) != len(declarations) or any(not isinstance(p, str) for p in paths) or len(set(paths)) != len(paths):
        return result
    # Validate the entire caller-owned declaration set before reading bytes.
    # A bad later pin must not expose earlier rows as a partial observation.
    for declaration in declarations:
        rel, expected, size = (declaration.get(k) for k in ("path", "sha256", "size_bytes"))
        git_blob = declaration.get("git_blob_sha1")
        if (not rel or rel.startswith("/") or "\\" in rel or "\x00" in rel
                or any(p in ("", ".", "..") for p in rel.split("/"))
                or (type(expected) is str) == (type(git_blob) is str)
                or (expected is not None and (type(expected) is not str or re.fullmatch(r"[0-9a-f]{64}", expected) is None))
                or (git_blob is not None and (type(git_blob) is not str or re.fullmatch(r"[0-9a-f]{40}", git_blob) is None))
                or type(size) is not int or not 0 <= size <= (1 << 63) - 1):
            return result

    directory_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    file_flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC

    def signature(st):
        return (st.st_dev, st.st_ino, st.st_mode, st.st_size, st.st_mtime_ns, st.st_ctime_ns)

    for declaration in declarations:
        rel, expected, size = (declaration.get(k) for k in ("path", "sha256", "size_bytes"))
        git_blob = declaration.get("git_blob_sha1")
        row = {"path": rel, "status": "unknown", "storage_scope": "unknown", "owner_refs": "unknown"}
        result["files"].append(row)
        try:
            with ExitStack() as stack:
                parent = os.open(snap, directory_flags)
                stack.callback(os.close, parent)
                parts = rel.split("/")
                for part in parts[:-1]:
                    parent = os.open(part, directory_flags, dir_fd=parent)
                    stack.callback(os.close, parent)
                name = parts[-1]
                entry = os.stat(name, dir_fd=parent, follow_symlinks=False)
                watched = [(parent, name, signature(entry))]
                storage_scope, shared_target, blob_name = "unknown", None, None
                if stat.S_ISREG(entry.st_mode):
                    fd = os.open(name, file_flags, dir_fd=parent)
                    storage_scope = "snapshot_file"
                elif stat.S_ISLNK(entry.st_mode):
                    hop = os.path.normpath(os.path.join(str(snap), *parts[:-1],
                                                         os.readlink(name, dir_fd=parent)))
                    own = repo / "blobs"
                    own_real = repo.resolve(strict=True) / "blobs"
                    if Path(hop).parent not in (own, own_real) or own.is_symlink():
                        raise OSError("snapshot link outside repository blobs")
                    with_own = os.open(own_real, directory_flags)
                    stack.callback(os.close, with_own)
                    blob = os.path.basename(hop)
                    blob_entry = os.stat(blob, dir_fd=with_own, follow_symlinks=False)
                    watched.append((with_own, blob, signature(blob_entry)))
                    if stat.S_ISREG(blob_entry.st_mode):
                        fd = os.open(blob, file_flags, dir_fd=with_own)
                        storage_scope = "repository_blob"
                    elif stat.S_ISLNK(blob_entry.st_mode):
                        shared_logical = repo.parent / "blobs"
                        shared = shared_logical.resolve(strict=True)
                        target = Path(os.path.normpath(os.path.join(str(own_real),
                                    os.readlink(blob, dir_fd=with_own))))
                        if target.parent.parent not in (shared_logical, shared):
                            raise OSError("repository blob link outside shared store")
                        shared_fd = os.open(shared, directory_flags)
                        stack.callback(os.close, shared_fd)
                        shard_fd = os.open(target.parent.name, directory_flags, dir_fd=shared_fd)
                        stack.callback(os.close, shard_fd)
                        shared_entry = os.stat(target.name, dir_fd=shard_fd, follow_symlinks=False)
                        watched.append((shard_fd, target.name, signature(shared_entry)))
                        fd = os.open(target.name, file_flags, dir_fd=shard_fd)
                        storage_scope, shared_target, blob_name = (
                            "shared_blob", shared / target.parent.name / target.name, blob)
                    else:
                        raise OSError("blob entry is not a regular file or scoped link")
                else:
                    raise OSError("snapshot entry is not a regular file or scoped link")
                stack.callback(os.close, fd)
                before = os.fstat(fd)
                if not stat.S_ISREG(before.st_mode) or before.st_size != size:
                    row["status"] = "mismatch"
                    continue
                digest = hashlib.sha256()
                git_digest = hashlib.sha1(f"blob {size}\0".encode()) if git_blob else None
                with os.fdopen(os.dup(fd), "rb") as stream:
                    for chunk in iter(lambda: stream.read(1 << 20), b""):
                        digest.update(chunk)
                        if git_digest is not None:
                            git_digest.update(chunk)
                stable = signature(before) == signature(os.fstat(fd)) and all(
                    signature(os.stat(n, dir_fd=d, follow_symlinks=False)) == sig for d, n, sig in watched)
                if stable:
                    matched = (digest.hexdigest() == expected if git_blob is None
                               else git_digest.hexdigest() == git_blob)
                    row["status"] = "match" if matched else "mismatch"
                    if matched:
                        row["observed_sha256"] = digest.hexdigest()
                    row["storage_scope"] = storage_scope
                    if storage_scope == "shared_blob" and row["status"] == "match":
                        row["owner_refs"] = ("consistent" if _shared_owner_refs_consistent(repo, shared_target, blob_name)
                                             else "unknown")
                        if not all(signature(os.stat(n, dir_fd=d, follow_symlinks=False)) == sig
                                   for d, n, sig in watched):
                            row.update(status="unknown", storage_scope="unknown", owner_refs="unknown")
                            row.pop("observed_sha256", None)
        except (OSError, RuntimeError, ValueError):
            row.update(status="unknown", storage_scope="unknown", owner_refs="unknown")
            row.pop("observed_sha256", None)  # including an error after hashing/owner observation
    result["all_declared_match"] = len(result["files"]) == len(declarations) and all(
        row["status"] == "match" for row in result["files"])
    return result


def _hub_content_digest(item: dict) -> tuple[str, str | None]:
    """Use an LFS content SHA256 or a regular Git blob ID, never an LFS pointer ID."""
    lfs = item.get("lfs")
    if lfs is not None:
        sha = lfs.get("sha256") if isinstance(lfs, dict) else None
        if (type(sha) is str and re.fullmatch(r"[0-9a-f]{64}", sha)
                and type(lfs.get("size")) is int and lfs["size"] == item.get("size")):
            return "sha256", sha
        return "unknown", None
    blob = item.get("blobId")
    if type(blob) is str and re.fullmatch(r"[0-9a-f]{40}", blob):
        return "git_blob_sha1", blob
    return "unknown", None


def upstream_verdict(snap: Path, siblings: list[dict]) -> dict:
    """Whether the Hub serves every file of a cached revision as it is here, from the revision's file list with its
    blob ids and LFS sha256 (GET /api/models/<repo>/revision/<rev>?blobs=true): what deleting it loses.

    A linked file is the same when its observed content hashes to the Hub's sha256 or git id, or a larger scoped blob's
    name and size match. A file written in the snapshot (no link) is "rewritten here" when the Hub has a
    file of that name and its content differs: the installers rewrite a few configs (YaRN's config.json, keeping the
    original as config.json.pre-yarn, which is compared under the original name; the fp8 KV declaration of
    hf_quant_config.json) and write them again from the Hub's. {"same", "rewritten": [...], "differs": [...],
    "absent": [...], "unverified": [...], "identical": bool}. observed_hash_matches
    records bounded content comparisons; name_only records larger linked files
    accepted by blob name and size alone. Neither is an immutable receipt or
    a complete model manifest, and the path may change after observation."""
    up = {s.get("rfilename"): s for s in siblings if isinstance(s, dict)}
    out = {"same": 0, "rewritten": [], "differs": [], "absent": [], "unverified": [],
           "observed_hash_matches": [], "name_only": []}
    for base, _dirs, files in os.walk(snap):
        for fn in sorted(files):
            p = Path(base) / fn
            rel = str(p.relative_to(snap))
            name = rel[:-len(".pre-yarn")] if rel.endswith(".pre-yarn") else rel
            s = up.get(name)
            if s is None:
                out["absent"].append(rel)
                continue
            _digest_kind, digest = _hub_content_digest(s)
            ids, usize = ({digest} if digest is not None else set()), s.get("size")
            try:
                size = os.path.getsize(p)
            except OSError:
                out["differs"].append(rel)                  # a link to nothing: what it named is gone here
                continue
            # The Hub's file list cannot authorize reading an arbitrary linked
            # path. A normal snapshot link first enters its own repository's
            # blobs, possibly continuing into the Hub's shared blob store.
            if p.is_symlink() and not _weight_link_scoped(p, snap.parent.parent):
                out["unverified"].append(rel)
                continue
            # the repository blob's name, or the shared store's blob it links to, named otherwise (snac_24khz's
            # repository blob is the Hub's sha256, its shared blob another hash)
            names = {os.path.basename(os.path.realpath(p)), os.path.basename(_hop(p) or "")}
            if p.is_symlink() and names & ids and usize in (None, size):
                if size > min(NAMED_BYTE_VERIFY_MAX, HASH_MAX):
                    out["same"] += 1
                    out["name_only"].append(rel)
                    continue
            if size > HASH_MAX:
                out["unverified"].append(rel)
                continue
            try:
                matched = bool(set(_hashes(p)) & ids)
            except OSError:
                out["differs"].append(rel)
                continue
            if matched:
                out["same"] += 1
                out["observed_hash_matches"].append(rel)
            elif not p.is_symlink() and rel in INSTALLER_REWRITES:
                out["rewritten"].append(rel)
            else:
                out["differs"].append(rel)
    out["identical"] = not (out["differs"] or out["absent"] or out["unverified"])
    return out


def hub_file_list_usable(siblings: object) -> bool:
    """Reject ambiguous Hub metadata before using names as source evidence.

    This checks only the response shape; it does not prove the API supplied
    every artifact of a native Recipe or authorize a byte/identity claim.
    """
    if type(siblings) is not list or not siblings:
        return False
    names = set()
    for item in siblings:
        if not isinstance(item, dict):
            return False
        name, size = item.get("rfilename"), item.get("size")
        if (type(name) is not str or not name or name.startswith("/") or "\\" in name or "\x00" in name
                or any(part in ("", ".", "..") for part in name.split("/"))
                or name in names or type(size) is not int or size < 0):
            return False
        names.add(name)
    return True


def hub_source_listing(repo_id: str, revision: str, siblings: list[dict]) -> dict:
    """Describe the API response's file scope, without claiming local bytes.

    Git blob ids are SHA1 and cannot be substituted for a SHA256 artifact pin.
    The Hub response itself is not proof that native selection or auxiliary
    repositories are all represented here.
    """
    files = []
    for item in sorted(siblings, key=lambda s: s["rfilename"]):
        digest_kind, digest = _hub_content_digest(item)
        files.append({"path": item["rfilename"], "size_bytes": item["size"],
                      "digest_kind": digest_kind, "digest": digest})
    return {"scope": "hub_revision_response", "repo_id": repo_id,
            "immutable_revision": revision, "files": files,
            "sha256_pins_available": all(f["digest_kind"] == "sha256" for f in files),
            "bytes_verified": False}


def snapshot_entry_coverage(snap: Path, source_listing: dict) -> dict:
    """Compare response names to snapshot entries, without following file links.

    A missing name is useful source-scope evidence. A present name proves
    neither the target's existence nor its bytes, ownership or native use.
    """
    result = {"scope": "snapshot_entry_names", "scan_complete": False,
              "not_listed_locally": [], "local_only": []}
    snap = Path(snap)
    if snap.is_symlink() or not snap.is_dir():
        return result
    names, errors = set(), []
    for base, dirs, files in os.walk(snap, onerror=errors.append):
        for name in dirs:
            if (Path(base) / name).is_symlink():
                errors.append("symlink directory")
        for name in files:
            entry = Path(base) / name
            try:
                entry.lstat()
            except OSError:
                errors.append("unreadable entry")
                continue
            names.add(entry.relative_to(snap).as_posix())
    if errors:
        return result  # A partial walk cannot establish either side of the set difference.
    remote = {f["path"] for f in source_listing["files"]}
    return {"scope": "snapshot_entry_names", "scan_complete": True,
            "not_listed_locally": sorted(remote - names), "local_only": sorted(names - remote)}


def hub_revision_preflight(snap: Path, source_listing: dict) -> tuple[list[dict], dict] | None:
    """Validate a complete exact repo revision declaration before reading bytes."""
    if type(source_listing) is not dict or type(source_listing.get("files")) is not list:
        return None
    repo_id, revision, files = (source_listing.get(k) for k in ("repo_id", "immutable_revision", "files"))
    if (type(repo_id) is not str or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9_][A-Za-z0-9_.-]*", repo_id)
            or type(revision) is not str or not REV_RE.fullmatch(revision)
            or source_listing.get("scope") != "hub_revision_response"
            or len(files) == 0 or len(files) > 10000):
        return None
    snap = Path(snap)
    if snap.name != revision or snap.parent.name != "snapshots" or snap.parent.parent.name != "models--" + repo_id.replace("/", "--"):
        return None
    names, declared = set(), []
    for file in files:
        if type(file) is not dict:
            return None
        path, size, kind, digest = (file.get(k) for k in ("path", "size_bytes", "digest_kind", "digest"))
        if (type(path) is not str or not path or path.startswith("/") or "\\" in path or "\x00" in path
                or any(part in ("", ".", "..") for part in path.split("/")) or path in names
                or type(size) is not int or not 0 <= size <= (1 << 63) - 1
                or kind not in ("sha256", "git_blob_sha1") or type(digest) is not str
                or re.fullmatch(r"[0-9a-f]{64}" if kind == "sha256" else r"[0-9a-f]{40}", digest) is None):
            return None
        names.add(path)
        declared.append({"path": path, "size_bytes": size,
                         "sha256" if kind == "sha256" else "git_blob_sha1": digest})
    coverage = snapshot_entry_coverage(snap, source_listing)
    if (not coverage["scan_complete"] or coverage["not_listed_locally"] or coverage["local_only"]):
        return None
    return declared, coverage


def verify_hub_revision_bytes(snap: Path, source_listing: dict) -> dict:
    """On-demand exact revision inventory read, never a native Recipe receipt.

    The caller checks the Hub response's top-level sha. No incomplete name
    list, unknown digest or local-only rewrite becomes an all-files verdict.
    """
    result = {"scope": "hub_revision_bytes", "all_source_files_match": False,
              "artifact_selection_complete": False, "files": []}
    prepared = hub_revision_preflight(snap, source_listing)
    if prepared is None:
        return result
    declared, coverage = prepared
    result["entry_coverage"] = coverage
    observed = observe_declared_bytes(snap, declared)
    result["files"] = observed["files"]
    after = snapshot_entry_coverage(snap, source_listing)
    result["entry_coverage_after"] = after
    result["all_source_files_match"] = (observed["all_declared_match"]
                                        and after["scan_complete"]
                                        and not after["not_listed_locally"] and not after["local_only"])
    return result


def classify(models: list[dict], pins: dict[str, str]) -> list[dict]:
    """Mark every cached revision pinned (by which var) or stray."""
    # the first variable that pins a revision names it: two may pin one (MiniMax-H3's commit, the video lane's checkpoint
    # and the MiniMax-H3-Image lane's text encoder, v1.50), and the later one overwrote the lane that owns it
    rev2var = {}
    for var, rev in pins.items():
        rev2var.setdefault(rev, var)
    enriched = []
    for m in models:
        pin_vars = [v for v, mid in PIN_MODELS.items() if mid == m["repo_id"]]
        revs = []
        for r in m["revisions"]:
            var = rev2var.get(r["rev"])
            status = ("pinned" if var and var in pin_vars
                      else "pin-elsewhere" if var
                      else "stray" if pin_vars
                      else "unmanaged")
            revs.append({**r, "status": status, "pin": var})
        enriched.append({**m, "revisions": revs,
                         "managed": bool(pin_vars)})
    return enriched
