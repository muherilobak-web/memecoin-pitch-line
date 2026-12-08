# WILT — a one-line memecoin pitch entry for the One-Line Memecoin Pitch bounty on make.fun.

import os
from pathlib import Path

LINE = "WILT is the conservation fund where each token waters one neglected houseplant, with not a single drop of real water."


def main():
    # Gate: bounty requires one line of 1-160 characters, not blank.
    stripped = LINE.strip()
    if not stripped or len(LINE) > 160 or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single non-empty line of 1-160 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        base = Path(output_dir)
    else:
        base = Path(__file__).resolve().parent / "output"
    base.mkdir(parents=True, exist_ok=True)
    entry_path = base / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
