"""Placard from 3026 — museum wall card for a 2026 household object.

The card is assembled from three curatorial fragments: the object label
with its year, the compartment's contents named one by one, and the
closing particular that dates the whole drawer. Flat official voice
throughout; the wit sits in the specifics, never in a wink.
"""

import os
from pathlib import Path

# Fragment 1 — the label: object and year, as a gallery would print them.
LABEL = "Junk drawer, 2026: a kitchen compartment holding "

# Fragment 2 — the contents, in the order an archaeologist would log
# them: power of unknown state first, then the key that fits nothing.
CONTENTS = (
    "batteries of unknown charge, a key to no known lock, "
    "and instruction booklets "
)

# Fragment 3 — the dating clause: the booklets outlived their appliances,
# which is what makes the drawer an artifact rather than storage.
CLOSING = "for appliances discarded years earlier."

PLACARD = LABEL + CONTENTS + CLOSING


def check_gate(text: str) -> None:
    """Fail loudly if the card would miss the sealed gate.

    The gate accepts one sentence of 1 to 280 UTF-8 characters. A single
    terminal period keeps the card to one sentence; plain ASCII keeps
    the byte count equal to the character count for the size tie-break.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"placard length {len(text)} outside 1..280")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("placard must be exactly one sentence")
    if not text.isascii() or "\n" in text:
        raise ValueError("placard must be one ASCII line")


def main() -> None:
    check_gate(PLACARD)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PLACARD, encoding="utf-8")
    print(PLACARD, end="")


if __name__ == "__main__":
    main()
