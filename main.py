#!/usr/bin/env python3
"""Write the honest excuse to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
The write is atomic: the line goes to a temporary file in the same
directory first and is then renamed over entry.txt, with mode 0644.
Standard library only.
"""

import os
import tempfile

# Final line, chosen from the candidates in IDEA.md.
LINE = (
    "I started late because I was sure it was a two-hour job, "
    "and I have been sure of that for three days."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1-{MAX_CHARS} characters")


def main() -> None:
    validate(LINE)
    # Treat an empty or whitespace-only MAKEFUN_OUTPUT_DIR as unset.
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(LINE + "\n")
            tmp.flush()
            # Flush to disk before the rename so a crash cannot leave
            # entry.txt pointing at a partially written file.
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
