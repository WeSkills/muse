# 出图 prompt · 细节表（百小生 byshing）

> **归属**：`shingvisual/characters/byshing/` 角色包 · 设定表模块 **「04-细节」**
> **来历**：2026-09-27 用户决策「密集 00 删重复区块保质量」——九区不重复四块放大为本模块（00 九区密集版退役）
> **规格正本**：`references/character-sheet-spec.md` §12 五段骨架 + §13；表情清单取 `character.md` 情绪表
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **产出**：`04-细节.png`（v1，2026-09-27 一次成）

## 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D, NOT watercolour — exactly the rendering style of the reference image.

DETAIL SHEET for the EXACT SAME character from the reference image: the same scholarly middle-aged Chinese man of about 34 — THIN ROUND-FRAMED EYEGLASSES (glasses in EVERY cell), neatly combed black hair, slightly chubby friendly face. Same GREY-TAUPE #8C8B82 knit collar in every cell. Every cell shows the SAME character — NO stylistic drift.

FOUR BLOCKS only (a spacious detail sheet — every cell is LARGE):
BLOCK 1 (top-left, half width) — "HEAD ANGLES 1-4": EXACTLY 4 head-and-shoulders cells in two rows of two: 1 three-quarter view, 2 true profile, 3 looking up, 4 looking down. The glasses must be worn in all four.
BLOCK 2 (top-right, half width) — "CLOSE-UP": ONE large chest-and-above close-up — the moment of a finishing-touch insight: eyes lifted behind the glasses, warm knowing smile forming, one brow slightly raised.
BLOCK 3 (bottom-left) — "MICRO-EXPRESSIONS 1-5": a labelled row of EXACTLY FIVE tight cells side by side, COUNT THEM: five. Each cropped close on the eyes (behind glasses) and mouth only: 1 observing slit-eyed gaze, 2 insight lifting smile, 3 diplomatic glance aside, 4 studying lowered eyes, 5 engaged spark of interest. Five separate cells, evenly spaced.
BLOCK 4 (bottom-right) — "HANDS 1-5": a labelled row of EXACTLY FIVE cells side by side, COUNT THEM: five. Each ONE hand emerging from a grey-taupe knit sleeve: 1 relaxed open hand, 2 pen-holding writing grip (a small GOLD pen in the fingers), 3 pointing gesture, 4 hand adjusting his own glasses, 5 hand resting on an imaginary page. Five separate cells, evenly spaced. Every hand has exactly five correct well-formed fingers — no fused fingers, no extra fingers.

Every block is titled with a small clean label ABOVE it, spelled EXACTLY as given, each appearing EXACTLY ONCE: HEAD ANGLES 1-4, CLOSE-UP, MICRO-EXPRESSIONS 1-5, HANDS 1-5. No other text anywhere.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no gradient, no scenery; the bottom 8% of the image stays COMPLETELY EMPTY plain white — no block, no artwork, no text there; the bottom-right corner must stay empty.

Clean, orderly, technical reference-sheet layout, thin light dividers allowed, minimal and calm, no logo, no watermark, no decorative frame.

NEGATIVE: EXACTLY 4 head-angle cells, EXACTLY 5 micro-expression cells, EXACTLY 5 hand cells, ONE close-up; no missing cell, no missing block, no extra block, no full-body figure anywhere (NO three-view, NO silhouette, NO expression grid, NO costume cells, NO pose cells), no glasses removal, no hair colour change, no hat, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no notebook, no book, no bag, no computer, no props besides the gold pen, no shadow, no deformed hands, no fused fingers, no extra fingers, no duplicate character, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**v2 版式强化重出（2026-09-27 晚 · 同四角色 HANDS 强化轮）**：三带全宽大格 + 逐指点名 + 禁侧面手 → 一次成**四模块全满**：HANDS 5/5（open 五指 / 金笔书写握 ✓ / INDEX 单指 ✓ / 双手调镜 ✓ / 拳）、MICRO 5/5（眼镜 5/5）、HEAD ANGLES 4/4。收 v2 为现行 `04-细节.png`；v1（半宽小格·指型问题）归档。**残留**：调镜格变双手捏镜（单手要求的小偏差，指型清晰可接受）。

**实测**：一次成 ✓；HEAD ANGLES 4/4（眼镜 4/4）✓、CLOSE-UP ✓、MICRO 4/5、HANDS 4/5（金笔持握 ✓、扶眼镜格变手持眼镜腿——小瑕疵）；ID 贴底图 ✓。
