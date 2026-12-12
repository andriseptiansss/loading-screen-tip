"""One loading screen tip for adult life. Gate: 1-160 chars, max 25 words."""

import os
from pathlib import Path

TEXT = "Tip: rent's due on the 1st, payday's on the 3rd, and somehow that's your problem every single month."
GATE = 160


def main() -> None:
    if not 1 <= len(TEXT) <= GATE:
        raise SystemExit(f"{len(TEXT)} chars breaks the {GATE} gate")
    if len(TEXT.split()) > 25:
        raise SystemExit(f"{len(TEXT.split())} words breaks the 25 word limit")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"length {len(TEXT)}")


if __name__ == "__main__":
    main()
