"""One Formula, Same Face: A Reusable AI Image Recipe — make.fun entry.

Variants considered:
1. A looser 'same woman, cinematic' prompt (rejected: no checkable face features).
2. Seed-only locking (rejected: breaks when scene or wardrobe changes).

Picked the submitted text: one concrete detail, one turn, ends on an
image/action rather than stating a theme (award-lessons rule).
"""

import os

# Revised after first draft: tightened wording and checked the exact
# character cap from the kit rules before packaging.
ENTRY = 'CHARACTER LOCK — Mara Vale: oval face, wide-set amber eyes, straight dark brows, small straight nose, full lower lip, mole left of chin, centre-part black bob, warm olive skin, fine pores, no beauty filter.\nSTYLE+LIGHT LOCK: 35mm editorial photo, muted teal/amber palette, soft grain; key light camera-left 45 degrees, warm 3200K, cool rim behind-right, low contrast, identical every render.\nTEMPLATE: [Mara Vale lock] + [STYLE+LIGHT LOCK], wearing {wardrobe=cream knit}, {pose=looking at camera}, in {scene}, {camera=50mm, eye-level, waist-up}; negative: different face, moved mole, changed hairline, extra people, plastic skin.\n3 SCENES: 1) Mara, cream knit, dawn market. 2) Mara, navy coat, rainy platform. 3) Mara, red dress, library. Same mole, bob, amber eyes, warm left key in all three.\nCHECK: mole side, eye spacing, brows, nose, lip, hairline unchanged? Key from left at 3200K, cool rim present? Palette teal/amber only? Reject on likeness drift, flipped light, or neon palette creep.'
MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\x00" not in ENTRY, "entry must be plain UTF-8 text"  # revised: gate-proofing
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
