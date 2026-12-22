# _prompt-斑点 · 出图 prompt 正本（patch）

> 出图执行器：WorkBuddy ImageGen（图生图 `image1` ＋ `input_fidelity=high`，⛔ 一次一张）。
> 成图与 prompt 成对留档（spec §8.7）。模型：黏土风设定表素材，2026-10-04 出图。
>
> **教训注记（三条）**：
> ① 设定表级多区块图生图，全览必文字乱码 → **按区块分拆出图**；
> ② 扩散模型对「同框两角色极端比例」有系统性偏置（9.3:1 实出 ≈ 2:1，7 版验证）→ 比例精确值以
>    `character.md` u 值为准，图上标签仅示意；③ **fidelity=high 会把参考图的日文原字带回** →
>    prompt 必须显式「ZERO Japanese characters」硬规则（见成品 D 第二版）。

## 文件名对照（用户清理后定稿命名 · 2026-10-04）

| 文件 | 区块 | 状态 |
|---|---|---|
| `refs/斑点-参考图.JPG` | 原始参考图（IMG_6679 重命名，日文原版） | ✅ 无水印 |
| `refs/设定表A-主视觉与五角度.png` | 标题海报＋概要＋四角度 | ✅ 成品（长相锚点）·水印已清 |
| `refs/设定表B-表情.png` | 表情七格 | ✅ 成品·水印已清 |
| `refs/设定表C-姿势.png` | 姿势六格 | ✅ 成品·水印已清 |
| `refs/设定表D-细节装备色板.png` | 细节＋装备小物＋色板 | ✅ 成品·水印已清 |
| `refs/设定表E-尺寸比较-双参考版.png` | 尺寸比较（斑点×悟小宝） | ✅ 定稿＝灰度铅笔版（比例示意偏大；精确值以 character.md u 值为准；水印已清） |
| ~~`wip-*.png`、海报×4、15s 视频~~ | 过程件与衍生图 | **2026-10-04 用户整理删除**（prompt 未归档；git 对象库 blob 仍可找回） |

## 成品 A · 主视觉与五角度（image1=斑点-参考图.JPG 系）

```
Edit this character reference sheet: show ONLY the top part — the title poster area, the Character
Overview box, and the Basic Design section with four clay-model views of the flatfish. Keep the same
clay-model rendering style, same brown spotted flatfish detective (deerstalker hat + magnifier), same
underwater title backdrop, same warm beige background. All text in English, playful hand-lettered style:
- Big title: "PATCH!" subtitle "THE FLATFISH DETECTIVE"
- Vertical tagline on the right: "The quiet observer of the seabed"
- Overview box header: "Character Overview" — body: "A quiet flatfish who lives half-buried in the sand,
  watching everything. Blends into the seabed so well that nobody notices him — but once you spot him,
  the world looks different. A silent observer, never in the way."
- Section header: "Basic Design — Full Body (All Angles)" — four views labeled: Front, Side, Top, Bottom
Do NOT include any other sections (no expressions, no poses, no details, no gear, no palette, no size
comparison). Clean composition, no garbled letters, all words spelled exactly as given.
```

## 成品 B · 表情七格

```
Edit this character reference sheet: show ONLY the Expressions section — one horizontal row of seven
clay-model flatfish heads (brown spotted flatfish with small deerstalker hat), same clay rendering style
and warm beige background as the reference. Header: "Expressions". Each head has a short label
underneath, spelled exactly:
1. "Surprised" (round open mouth)
2. "Startled" (shocked wide eyes)
3. "Smirk" (sly half-smile with sparkle)
4. "Serious (investigating)" (narrow eyes looking through magnifier)
5. "Wink" (one eye winking)
6. "Troubled" (sweat drop, worried)
7. "Busted!" (startled exclamation marks)
No other sections, no garbled letters, all words spelled exactly as given.
```

## 成品 C · 姿势六格

```
Edit this character reference sheet: show ONLY the Poses section — two rows of three clay-model flatfish
full-body poses (brown spotted flatfish with deerstalker hat and magnifier), same clay rendering style and
warm beige background as the reference. Header: "Poses". Labels underneath, spelled exactly:
Row 1: "Hiding (half-buried)" (flatfish buried in sand, only eyes and hat visible),
"Investigating (through the magnifier)" (looking through a big magnifier), "Gliding" (swimming smoothly
above the sand)
Row 2: "Resting" (lying flat, relaxed, zzz), "Spotted! (flipping over)" (flipping its body up, alert),
"With friends (little fish)" (swimming with two small blue fish)
No other sections, no garbled letters, all words spelled exactly as given.
```

## 成品 D · 细节＋装备＋色板（三块；第二版过——第一版日文残留）

> 注意：本块出图时 Size Comparison 仍在版内（旧编号 D 尝试1），用户清理时已删除该版；现行 D＝三块版
> （第二版 prompt），Size Comparison 独立为 E。

```
Edit this character reference sheet: show ONLY three content blocks side by side — Details, Gear & Props,
and Color Palette — same clay rendering style and warm beige background as the reference. Do NOT include
any Size Comparison panel, no human silhouette.

⚠️ LANGUAGE RULE (highest priority): EVERY piece of text in the image MUST be ENGLISH. ZERO Japanese
characters (no 眼間, no 胸びれ, no 探偵帽, no ルーペ, no 海底マップ — none). Keep the hand-lettered label
style, but write these exact English labels:

Block 1 header "Details", four tiles labeled: "Eyes (both on one side)", "Pectoral fin",
"Body pattern & texture", "Fins all around".

Block 2 header "Gear & Props", five props labeled: "Detective hat (original design)",
"Magnifier (sand-dollar handle)", "Investigation bag", "Seabed map (real footprints)", "Journal & shells".

Block 3 header "Color Palette", five swatches labeled: "Sand Brown", "Camel", "Cream", "Tan", "Dark Brown".

No other sections, no Japanese text anywhere, all words spelled exactly as given.
```

## 成品 E · 尺寸比较（定稿＝灰度铅笔版）

> 定稿版少年为**灰度铅笔素描风**（悟小宝：碎刘海＋紫卫衣＋牛仔裤——紫卫衣为核心识别符），
> 与黏土斑点同框＝参照原参考图 IMG_6679 的「灰色人物剪影×黏土鱼」混排版式。
> 比例示意偏大（模型偏置），精确值以 `character.md`「0.75u vs 7u」为准。
> 水印与 AIGC 元数据已清（demini/scripts/remove_watermark.py，zone 1410,953,1536,1024）。

```
Edit this character reference sheet: show ONLY ONE block, the "Size Comparison" panel on a warm beige
background, same clay rendering style as the reference.

CRITICAL SIZE RATIO: the small brown spotted clay flatfish (with tiny deerstalker hat and magnifier) is a
SMALL FISH about 30 cm long, and the boy is a 17-year-old teenager — the boy is about 9 TIMES taller than
the flatfish's body length; the flatfish only reaches the boy's ANKLE, like a small pet fish lying on the
floor next to a standing person. Do NOT make the fish big.

The boy: standing full-body gray-scale pencil-sketch silhouette of a slim 17-year-old anime teenager with
messy black hair, purple hoodie, long pants and sneakers.

Labels: header "Size Comparison" at top; under the fish: "Patch ≈ 0.75 u"; under the boy: "Shing = 7 u".
No other sections, no garbled letters, all words spelled exactly as given.
```

> 历史版本（黏土娃双参考版、紫卫衣写实版等）已弃用——黏土娃版比例偏置最明显。

## 待办

- [x] 成图右下角「AI 生成 WORKBUDDY」水印：✅ 2026-10-04 四张设定表已清（PIL 邻近纹理覆盖，右下 180×80 区域）
- [x] AIGC 元数据剥离：随水印清理一并处理（如仍检出则补 cover-render）
- [ ] 尺寸比较精确版（E）：锚点图管线合成（斑点锚点＋悟小宝锚点分开出图后按 u 表合成）
