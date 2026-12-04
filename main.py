#!/usr/bin/env python3
"""Deliver this entry's front-page image to the output directory.

The image (entry.png, kept beside this file) is the whole entry: a
newspaper front page summing up the world news of Thursday
3 December 2026. Running this program copies it, byte for byte, into
the directory named by the MAKEFUN_OUTPUT_DIR environment variable
(or /output when that is unset), and proves the copy is intact before
reporting success.

Delivery is staged: the bytes land in a temporary file inside the
destination directory first and are then moved over the final name
with os.replace, so a reader never sees a half-written file. After
the move, the delivered file is read back and its size and SHA-256
digest are compared with the source.

Exit codes: 0 means the delivered entry.png is byte-identical to the
source (same size and SHA-256 digest), and the one-line summary
"delivered <path> (<size> bytes, sha256=<digest>)" is printed to
stdout. 1 means nothing was delivered: the source is missing, does
not start with the 8-byte PNG signature, the output directory could
not be created or written, or the re-read copy mismatched; in every
such case an "error: ..." line is printed to stderr instead.

An empty MAKEFUN_OUTPUT_DIR counts as unset and falls back to
/output, rather than silently meaning the current directory.

Standard library only. No network access. Same input, same output,
every run.
"""

import hashlib
import os
import sys
import tempfile
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHUNK = 256 * 1024


def digest_of(path):
    """Return (size_in_bytes, sha256_hexdigest) for a file, streamed."""
    h = hashlib.sha256()
    size = 0
    with open(path, "rb") as fh:
        while True:
            block = fh.read(CHUNK)
            if not block:
                break
            size += len(block)
            h.update(block)
    return size, h.hexdigest()


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        return fail(f"source image not found: {source}")

    with open(source, "rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        return fail("source does not start with the PNG signature")

    src_size, src_digest = digest_of(source)

    # An empty value would make Path("") the current directory; treat
    # it as unset so delivery never lands somewhere unintended.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        return fail(f"cannot create output directory {out_dir}: {exc}")
    target = out_dir / "entry.png"

    try:
        fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-",
                                        suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as dst, open(source, "rb") as src:
                while True:
                    block = src.read(CHUNK)
                    if not block:
                        break
                    dst.write(block)
                dst.flush()
                os.fsync(dst.fileno())
            os.replace(tmp_name, target)
            # mkstemp made the staging file mode 0600, and os.replace
            # keeps that mode; the delivered file must be readable by
            # any user (the grader reads outputs as another user).
            os.chmod(target, 0o644)
        except BaseException:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
            raise
    except OSError as exc:
        return fail(f"cannot write {target}: {exc}")

    dst_size, dst_digest = digest_of(target)
    if dst_size != src_size or dst_digest != src_digest:
        return fail(
            "delivered file does not match source "
            f"(source {src_size} bytes sha256={src_digest}; "
            f"delivered {dst_size} bytes sha256={dst_digest})")

    print(f"delivered {target} ({dst_size} bytes, sha256={dst_digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
