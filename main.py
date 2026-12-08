# WILT — a one-line memecoin pitch entry for the One-Line Memecoin Pitch bounty on make.fun.

import os
from pathlib import Path

LINE = "WILT is the conservation fund where each token waters one neglected houseplant, with not a single drop of real water."


def main():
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
