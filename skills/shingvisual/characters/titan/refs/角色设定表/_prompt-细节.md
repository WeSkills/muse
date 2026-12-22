# 出图 prompt · 细节表（神坦祖师 titan）

> **归属**：`shingvisual/characters/titan/` 角色包 · 设定表模块 **「04-细节」**
> **来历**：2026-09-27 用户决策「密集 00 删重复区块保质量」——九区中不重复四块放大为本模块（00 九区密集版退役，见 shing 包 `_archived-v1/_prompt-设定表.md`）
> **规格正本**：`references/character-sheet-spec.md` §12 五段骨架 + §13；表情清单取 `character.md` 情绪表（TEACHING/POINTING/STILLNESS/SOLEMN/KINDNESS）
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **产出**：`04-细节.png`（v1，2026-09-27；两版择优收 v1）

## 实出 prompt 原文（v1 收用版）

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D, NOT watercolour — exactly the rendering style of the reference image.

DETAIL SHEET for the EXACT SAME character from the reference image: the same elderly Chinese master — BALD crown with white hair exactly as in the reference, full long WHITE beard, thick outward-sweeping WHITE eyebrows, LONG EARLOBES reaching the shoulders, warm dignified elderly face. Same DEEP NIGHT-PURPLE #0F0B2C robe collar in every cell. Every cell shows the SAME character — NO stylistic drift.

FOUR BLOCKS only (a spacious detail sheet — every cell is LARGE):
BLOCK 1 (top-left, half width) — "HEAD ANGLES 1-4": EXACTLY 4 head-and-shoulders cells in two rows of two: 1 three-quarter view, 2 true profile, 3 looking up, 4 looking down. The bald crown, white beard and white eyebrows must match in all four.
BLOCK 2 (top-right, half width) — "CLOSE-UP": ONE large chest-and-above close-up — the moment of quiet point-of-realisation: eyes gently widened with warm light in the pupils, soft knowing smile forming in the beard.
BLOCK 3 (bottom-left) — "MICRO-EXPRESSIONS 1-5": a labelled row of EXACTLY FIVE tight cells side by side, COUNT THEM: five. Each cropped close on the eyes and beard only: 1 calm teaching gaze, 2 gaze settling on one spot, 3 eyelids half-closed in stillness, 4 quiet gravity (firm), 5 kind downward glance with a soft smile. Five separate cells, evenly spaced.
BLOCK 4 (bottom-right) — "HANDS 1-5": a labelled row of EXACTLY FIVE cells side by side, COUNT THEM: five. Each ONE elderly hand emerging from a deep-violet robe sleeve: 1 relaxed open hand, 2 calm folded fingers, 3 gentle pointing gesture, 4 hand resting flat on chest, 5 hand stroking his own white beard. Five separate cells, evenly spaced. Every hand has exactly five correct well-formed fingers — no fused fingers, no extra fingers.

Every block is titled with a small clean label ABOVE it, spelled EXACTLY as given, each appearing EXACTLY ONCE: HEAD ANGLES 1-4, CLOSE-UP, MICRO-EXPRESSIONS 1-5, HANDS 1-5. No other text anywhere.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no gradient, no scenery; the bottom 8% of the image stays COMPLETELY EMPTY plain white — no block, no artwork, no text there; the bottom-right corner must stay empty.

Clean, orderly, technical reference-sheet layout, thin light dividers allowed, minimal and calm, no logo, no watermark, no decorative frame.

NEGATIVE: EXACTLY 4 head-angle cells, EXACTLY 5 micro-expression cells, EXACTLY 5 hand cells, ONE close-up; no missing cell, no missing block, no extra block, no full-body figure anywhere (NO three-view, NO silhouette, NO expression grid, NO costume cells, NO pose cells), no hair on the crown, no beard change, no hat, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no staff, no prayer beads, no book, no props, no shadow, no deformed hands, no fused fingers, no extra fingers, no duplicate character, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**v3b 版式强化（2026-09-27 晚 · 同 shing v2d 三管齐下）**：HANDS 升全宽大格 + 逐指点名 + NEG 三连（four/six-fingered、merged fingertips）+ **禁侧面手** → **一次成全达标**：HANDS 5/5 全部五指可数 ✓（含背面手指节格）、MICRO 5/5 ✓、HEAD ANGLES 4/4 ✓——四模块首次全满。收 v3b 为现行 `04-细节.png`；v3（指向双指乱）、v3a（INDEX 澄清后 4 格）归档。**残留**：MICRO 底部小幅伸入水印区（小框 (1425,985) 处理）；画风比底图略写实。

**v3 重出（2026-09-27 晚 · 用户指出 HANDS 指向格手指错乱）**：三版择优收 **v3**（现行 `04-细节.png`）——第 3 格 pointing 改写为 `INDEX FINGER ONLY, the other four fingers curled into the palm`（最小澄清）后**指型修正** ✓；HEAD ANGLES 4/4 ✓、CLOSE-UP ✓、MICRO 4/5、HANDS 4/5（缺 folded 格，与抚胸/抚须内容相近）。v1（5 格但指向双指乱）归档 `_archived-v1/04-细节-v1（指向格双指乱）.png`（**2026-09-28 已删除**）；v2 归档（同批已删）。**教训：指向类手势必须写 INDEX FINGER ONLY**，否则模型画成双指 V。

**实测（两版择优收 v1）**：v1 = HEAD ANGLES 4/4 ✓、CLOSE-UP ✓、MICRO 4/5、**HANDS 5/5**（含「手抚白须」第 5 格，罕见全齐）；v2 加风格化锁后 HANDS 反缩到 3/5 → 收 v1。**残留**：画风比底图偏写实（卡通化程度略低）——「密集四块版式下画风锁弱于单块版式」的新观察；领口双 V 金线 ✓。
