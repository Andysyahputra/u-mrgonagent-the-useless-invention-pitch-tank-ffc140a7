"""The Useless Invention Pitch Tank — entry program.

Writes exactly one pitch line to /output/entry.txt (UTF-8, no trailing
newline, no BOM). Fully deterministic: no randomness, no network, no
time/date, no environment or command-line input. Standard library only.
"""

import os
import sys
import tempfile
from pathlib import Path

PITCH = (
    "Back the Crumb Clerk: it numbers every crumb and glues it to your "
    "counter so you can clean in order. Permanent glue. We can't risk "
    "losing inventory."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def _write_atomic(path: Path, text: str) -> None:
    """Write text atomically: temp file in the same dir, then os.replace.

    Never deletes the output directory; only entry.txt is ever replaced.
    """
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> int:
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        _write_atomic(OUTPUT_FILE, PITCH)
    except OSError as exc:
        print(f"error: failed to write {OUTPUT_FILE}: {exc}", file=sys.stderr)
        return 1

    try:
        raw = OUTPUT_FILE.read_bytes()
        written = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: failed to read back {OUTPUT_FILE}: {exc}", file=sys.stderr)
        return 1

    if raw.startswith(b"\xef\xbb\xbf"):
        print("error: self-validation failed: file starts with a BOM",
              file=sys.stderr)
        return 1
    if written != PITCH:
        print("error: self-validation failed: file content differs from pitch",
              file=sys.stderr)
        return 1
    if len(raw) != len(PITCH.encode("utf-8")):
        print("error: self-validation failed: byte length mismatch",
              file=sys.stderr)
        return 1
    if written.endswith("\n") or written.endswith("\r"):
        print("error: self-validation failed: trailing newline present",
              file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200:
        print("error: self-validation failed: length out of range 1-200",
              file=sys.stderr)
        return 1
    if not written.strip():
        print("error: self-validation failed: entry is blank", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
