# 出图 prompt · 服装设计资料卡（百小生 byshing）

> **归属**：`shingvisual/characters/byshing/` 角色包 · 新模块 **「服装设计资料卡」**
> **规格正本**：`shingvisual/references/character-sheet-spec.md` **§12**（五段骨架 + 实测坑 + 风格抽签）
> **产出命名**：`refs/角色设定表/06-服装设计-<套名>.png`
> **参数**：`ImageGen` 图生图 · `image1` = 本角色现行 `01-主身份展示.png` · `input_fidelity=high` · `1024×1536` · `quality=high` · `footnote` 不传 · ⛔ 一次一张
> **实出日期**：2026-09-27（三款各 1 版收）

## 01 学院复古 · QUIET ARCHIVE（`06-服装设计-学院复古.png`）

> 首张打样。**原文含两处笔误**（`wool-TWEEDE`、NEG 里 `no проп missing pen`），按 §8.7 存原文不改；笔误未影响成图。

```text
RANDOM COSTUME DESIGN sheet for the EXACT SAME character from the reference image. CHARACTER & STYLE LOCK: keep the same middle-aged Chinese man's face, THIN ROUND-FRAMED EYEGLASSES, hairstyle, slightly chubby build, head-to-body proportion, and the SAME rendering style as the reference image (semi-realistic 3D character render). Do NOT change his identity, do NOT beautify into a different person, do NOT switch to anime or photo style.

NEW COSTUME — genre ACADEMY × VINTAGE, outfit title "QUIET ARCHIVE": a scholarly vintage-academy outfit rebuilt for this man — GREY-TAUPE #8C8B82 wool-TWEEDE blazer with elbow patches and two-button front, over a CREAM #D6CFC0 shawl-collar knitted vest and a warm-white shirt collar; ONE thin GOLD #C9A96E pen clipped in the blazer breast pocket; DEEP CHARCOAL #4b4a46 wool trousers with a gentle taper; dark-brown leather LOAFERS with subtle gold buckle detail; a small dark-charcoal leather SATCHEL with a brass buckle worn on the shoulder. Keep the silhouette simple and dignified — a librarian-scholar look. No over-decoration, no chains, no logos.

SHEET LAYOUT (professional costume-design reference sheet, NOT a mood board): top area carries the two-line title "ACADEMY × VINTAGE" over "QUIET ARCHIVE" in clean English capitals; MAIN large FRONT full-body view of the character wearing the new outfit at centre-left, standing neutral, arms relaxed; to its right one SIDE view and one BACK view of the SAME outfit at smaller scale, full body head-to-shoes, same person, same costume, same colours in every view. In the remaining space: GARMENT PIECES shown flat and separate (blazer front, vest, trousers, loafers, satchel), two or three DETAIL CLOSE-UP boxes (collar with gold pen, tweed fabric texture, shoe and buckle), a small MATERIAL SWATCH row (wool tweed, cotton knit, wool flannel, smooth leather), and a COLOR PALETTE strip of 5-6 round swatches (grey-taupe #8C8B82, cream #D6CFC0, deep charcoal #4b4a46, warm gold #C9A96E, dark brown). English labels only, short words, correctly spelled, no Japanese text.

BACKGROUND: flat warm OFF-WHITE (#F5F2EC) paper-like field, even lighting, no shadow, no scenery, no watermark. NEGATIVE: no anime, no photo realism, no face change, no hairstyle change, no glasses removal, no проп missing pen, no duplicate character, no misspelled labels, no Japanese characters, no logo, no clutter, no watermark.
```

**实测**：版面/人物/服装/色板 hex 全对；残留 = 3 处标签乱码（TWEED LWKEE / 6EATHER / GREV-TAUPE）——此图先于「标签写死清单」纪律出，后续两款写死标签后乱码大降。
**v2 重出（2026-09-27 晚 · 用户要求移除公文包）**：prompt 服装段删 satchel 句、改「He carries NOTHING — NO bag, NO satchel, NO briefcase」+ NEG 加 no bag/satchel/briefcase → **公文包移除 ✓**，版面更规整（三视图横排）；收 v2 为现行 `06-服装设计-学院复古.png`，v1a（带包）归档 `_archived-v1/`。水印小框 `(930,1480,1024,1536)`。

## 02 工装极简 · STILL DESK（`06-服装设计-工装极简.png`）

```text
RANDOM COSTUME DESIGN sheet for the EXACT SAME character from the reference image. CHARACTER & STYLE LOCK: keep the same middle-aged Chinese man's face, THIN ROUND-FRAMED EYEGLASSES, hairstyle, slightly chubby build, head-to-body proportion, and the SAME rendering style as the reference image. Do NOT change his identity or art style.

NEW COSTUME — genre WORKWEAR × MINIMAL, outfit title "STILL DESK": a quiet workwear outfit — GREY-TAUPE #8C8B82 cotton-canvas WORK JACKET with a corduroy collar, two chest pockets and four-button front; a LIGHT-BEIGE #D6CFC0 crew-neck tee underneath; ONE thin GOLD #C9A96E pen clipped inside the left chest pocket; DEEP CHARCOAL #4b4a46 straight work trousers; DARK BROWN leather boots with stitched soles. Simple, sturdy, dignified. No chains, no logos, no patches with text.

SHEET LAYOUT (professional costume-design reference sheet): top carries two-line title "WORKWEAR × MINIMAL" over "STILL DESK" in clean English capitals; MAIN large FRONT full-body view at centre-left, neutral standing pose; to its right one SIDE view and one BACK view of the SAME outfit, full body head-to-shoes, same costume and colours in every view. Remaining space: GARMENT PIECES flat and separate (work jacket, tee, trousers, boots), two DETAIL CLOSE-UP boxes (corduroy collar with gold pen, boot stitching), a MATERIAL SWATCH row, and a COLOR PALETTE strip of 5 round swatches.
Every label is a short, correctly spelled English word. Use EXACTLY these labels: "WORK JACKET", "COTTON TEE", "WORK TROUSERS", "LEATHER BOOTS", details labelled "CORDUROY COLLAR" and "BOOT STITCH", materials labelled "COTTON CANVAS", "COTTON JERSEY", "WOOL FLANNEL", "SMOOTH LEATHER", palette swatches labelled "GREY-TAUPE #8C8B82", "LIGHT BEIGE #D6CFC0", "DEEP CHARCOAL #4B4A46", "WARM GOLD #C9A96E", "DARK BROWN".

BACKGROUND: flat warm OFF-WHITE (#F5F2EC) field, even lighting, no shadow, no scenery, no watermark. NEGATIVE: no anime, no photo realism, no face change, no glasses removal, no duplicate character, no misspelled labels, no Japanese characters, no logo, no watermark.
```

**实测**：标签写死后仅 1 处小错（DEEP CHARCAL）；眼镜/金钢笔/微胖体型全锁 ✓。

## 03 现代极简 · INK LINE（`06-服装设计-现代极简.png`）

```text
RANDOM COSTUME DESIGN sheet for the EXACT SAME character from the reference image. CHARACTER & STYLE LOCK: keep the same middle-aged Chinese man's face, THIN ROUND-FRAMED EYEGLASSES, hairstyle, slightly chubby build, head-to-body proportion, and the SAME rendering style. Do NOT change his identity or art style.

NEW COSTUME — genre MODE × MINIMAL, outfit title "INK LINE": a modern minimal outfit — DEEP CHARCOAL #4b4a46 minimal STAND-COLLAR JACKET with a clean hidden placket and no visible buttons; a GREY-TAUPE #8C8B82 fine-knit crew sweater underneath; DEEP CHARCOAL #4b4a46 tapered trousers with a sharp crease; BLACK-CHARCOAL minimal leather SNEAKERS with clean soles; ONE thin GOLD #C9A96E pen tucked inside the jacket inner pocket, its gold cap visible at the collar edge. Quiet, sharp, modern. No chains, no logos.

SHEET LAYOUT (professional costume-design reference sheet): top carries two-line title "MODE × MINIMAL" over "INK LINE" in clean English capitals; MAIN large FRONT full-body view at centre-left, neutral standing pose; to its right one SIDE view and one BACK view of the SAME outfit, full body head-to-shoes, same costume and colours in every view. Remaining space: GARMENT PIECES flat and separate (stand-collar jacket, knit sweater, trousers, sneakers), two DETAIL CLOSE-UP boxes (hidden placket edge with gold pen cap, sweater knit texture), a MATERIAL SWATCH row, and a COLOR PALETTE strip of 5 round swatches.
Every label is a short, correctly spelled English word. Use EXACTLY these labels: "STAND JACKET", "KNIT SWEATER", "TAPERED TROUSERS", "MINIMAL SNEAKERS", details labelled "HIDDEN PLACKET" and "GOLD PEN CAP", materials labelled "WOOL BLEND", "FINE KNIT", "WOOL FLANNEL", "SMOOTH LEATHER", palette swatches labelled "DEEP CHARCOAL #4B4A46", "GREY-TAUPE #8C8B82", "LIGHT BEIGE #D6CFC0", "WARM GOLD #C9A96E", "OFF-WHITE".

BACKGROUND: flat warm OFF-WHITE (#F5F2EC) field, even lighting, no shadow, no scenery, no watermark. NEGATIVE: no anime, no photo realism, no face change, no glasses removal, no duplicate character, no misspelled labels, no Japanese characters, no logo, no watermark.
```

**实测**：SIDE 视图被版面挤成两面（§12 已知随机性）；标签 2 处小乱码（WOGT BEGFC0 / CHARCAAL）；GOLD PEN CAP 细节框效果好。
