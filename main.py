"""Funniest One-Line Excuse for Being Late — make.fun text micro.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os
from pathlib import Path

ENTRY = (
    "I'd have been on time, except Grandpa bragged he fixed my squeaky "
    "brakes, Mom froze over her empty skillet, and I spent an hour "
    "scrubbing congealed bacon grease off my wheels."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_path, 0o644)

    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY, "re-read mismatch"
    assert 1 <= len(written) <= 200, len(written)
    # Exact-size tie-break favours smaller text; keep the byte count honest.
    assert len(written.encode("utf-8")) == 175, len(written.encode("utf-8"))


if __name__ == "__main__":
    main()
