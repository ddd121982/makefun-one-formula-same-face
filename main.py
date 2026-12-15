"""One Formula, Same Face: A Reusable AI Image Recipe.

Variants considered:
1. A looser 'same woman, cinematic' prompt (rejected: no checkable
   face features, so likeness drifts).
2. Seed-only locking (rejected: breaks when scene or wardrobe
   changes).

Picked the submitted formula: checkable face features (mole side,
eye spacing, brows, nose, lip, hairline), pinned style and light
(35mm, teal/amber, 3200K key camera-left, cool rim), a slotted
template with defaults, the same character in three scenes, and a
runnable checklist for likeness drift, light mismatch and palette
creep. 994 chars, inside the 1000-char cap.
"""

import os

ENTRY = (
    "CHARACTER LOCK \u2014 Mara Vale: oval face, wide-set amber eyes, "
    "straight dark brows, small straight nose, full lower lip, mole "
    "left of chin, centre-part black bob, warm olive skin, fine "
    "pores, no beauty filter.\n"
    "STYLE+LIGHT LOCK: 35mm editorial photo, muted teal/amber "
    "palette, soft grain; key light camera-left 45 degrees, warm "
    "3200K, cool rim behind-right, low contrast, identical every "
    "render.\n"
    "TEMPLATE: [Mara Vale lock] + [STYLE+LIGHT LOCK], wearing "
    "{wardrobe=cream knit}, {pose=looking at camera}, in {scene}, "
    "{camera=50mm, eye-level, waist-up}; negative: different face, "
    "moved mole, changed hairline, extra people, plastic skin.\n"
    "3 SCENES: 1) Mara, cream knit, dawn market. 2) Mara, navy coat, "
    "rainy platform. 3) Mara, red dress, library. Same mole, bob, "
    "amber eyes, warm left key in all three.\n"
    "CHECK: mole side, eye spacing, brows, nose, lip, hairline "
    "unchanged? Key from left at 3200K, cool rim present? Palette "
    "teal/amber only? Reject on likeness drift, flipped light, or "
    "neon palette creep."
)
MAX_CHARS = 1000


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    for marker in ("CHARACTER LOCK", "STYLE+LIGHT LOCK", "TEMPLATE",
                   "3 SCENES", "CHECK"):
        assert marker in text, f"formula missing {marker}"
    assert "\x00" not in text, "entry must be plain UTF-8 text"
    # Revised after running: the three named scenes and the mole
    # side are the visible proof the lock holds, pin them.
    for scene in ("dawn market", "rainy platform", "library",
                  "mole left of chin"):
        assert scene in text, f"formula missing {scene}"


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    return out_path


def main():
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
