#!/usr/bin/env python3
"""Write an original, Baccarat Rouge 540-inspired home perfume recipe.

This is an inspired-by home blend, not the brand's formula and not for
sale under that name. The program writes entry.txt (1-1000 characters)
to /output in the grader, or to ./output when run locally.
"""

import os
import stat
from pathlib import Path

ENTRY = """Crystal Amber: an original home blend inspired by Baccarat Rouge 540, not its formula.

Materials (10 g concentrate): Hedione 4.00 g; Ambroxan 1.20 g; Iso E Super 1.10 g; ethyl maltol 10% 1.00 g; Virginia cedarwood 0.70 g; saffron accord 10% 0.60 g; jasmine sambac 10% 0.50 g; DPG 0.50 g; fir balsam 10% 0.40 g; perfumer's ethanol 96%; amber spray bottle.

Order: 1) Warm DPG + Ambroxan, sealed, in 35-40 C water till clear; never heat ethanol. 2) Swirl in Hedione, Iso E Super. 3) Cedarwood, then maltol. 4) Last: saffron, jasmine, fir. Rest 48 h dark.

Dilution: 1.80 g concentrate + 8.20 g ethanol = 18% eau de parfum. Maturation: seal, date-label, cool/dark 3-4 weeks, shake daily week 1. Blotter-test weeks 1/2/4; too sweet? Use 0.70 g maltol + 0.30 g extra Hedione. Chill/filter only if cloudy.

Use and storage: patch-test; 2 sprays on pulse points/clothes, don't rub, avoid broken skin/eyes. Store upright, cool, dark, away from flame/children; use within 12 months.
"""


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader_output = Path("/output")
    if grader_output.is_dir() and os.access(grader_output, os.W_OK):
        return grader_output
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry.txt must be 1-1000 chars, got {len(text)}"
    for required in ("Materials", "Order", "Dilution", "Maturation", "Use and storage"):
        assert required in text, f"missing section: {required}"

    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(destination, 0o755)
    except OSError:
        pass  # /output itself is grader-owned; only the file mode is ours.
    target = destination / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(f"wrote {target} ({len(text)} chars, mode 0644)")


if __name__ == "__main__":
    main()
