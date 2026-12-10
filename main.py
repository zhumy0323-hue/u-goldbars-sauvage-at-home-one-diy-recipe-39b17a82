"""Sauvage at Home: One DIY Recipe.

Writes a short, original homage recipe for recreating the Dior Sauvage
scent at home from its public notes, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). A best-effort copy is also left next to this file.
"""

import os

LINES = [
    "DIY Sauvage-style cologne (homage, not the commercial formula).",
    "Concentrate (10 ml): bergamot 24 drops, Sichuan pepper 6, lavender 10, "
    "star anise 4, ambroxan 0.3 g, vanilla absolute 8 drops.",
    "Mix in glass: vanilla and ambroxan first, then lavender, pepper, anise, "
    "bergamot last.",
    "Rest 2 weeks in a cool dark place, shaking daily.",
    "Dilute: 10 ml concentrate + 40 ml perfumer's alcohol (190-proof) = 20% "
    "eau de parfum.",
    "Safety: patch-test on your inner arm for 24 h; alcohol is flammable, no "
    "open flame, ventilate while mixing; keep out of reach of children; "
    "store cool and dark.",
]

ENTRY = " ".join(LINES)


def main() -> None:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry must be 1-1000 chars, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
