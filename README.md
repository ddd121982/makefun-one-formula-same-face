[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ddd121982/makefun-one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ddd121982/makefun-one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face: A Reusable AI Image Recipe

Entry for the make.fun bounty [One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).

> CHARACTER LOCK — Mara Vale: oval face, wide-set amber eyes, straight dark brows, small straight nose, full lower lip, mole left of chin, centre-part black bob, warm olive skin, fine pores, no beauty filter.
STYLE+LIGHT LOCK: 35mm editorial photo, muted teal/amber palette, soft grain; key light camera-left 45 degrees, warm 3200K, cool rim behind-right, low contrast, identical every render.
TEMPLATE: [Mara Vale lock] + [STYLE+LIGHT LOCK], wearing {wardrobe=cream knit}, {pose=looking at camera}, in {scene}, {camera=50mm, eye-level, waist-up}; negative: different face, moved mole, changed hairline, extra people, plastic skin.
3 SCENES: 1) Mara, cream knit, dawn market. 2) Mara, navy coat, rainy platform. 3) Mara, red dress, library. Same mole, bob, amber eyes, warm left key in all three.
CHECK: mole side, eye spacing, brows, nose, lip, hairline unchanged? Key from left at 3200K, cool rim present? Palette teal/amber only? Reject on likeness drift, flipped light, or neon palette creep.

## Rationale

Checkable face features, pinned style/light, slotted template with defaults, same character in three scenes, runnable checklist.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` (UTF-8, 994 chars;
falls back to `./output/entry.txt` if `/output` is not writable) and
prints it.
