# 出图 prompt · 四角色合影（服饰搭配套系）

> **归属**：`shingvisual/characters/_group/` · 基于**首张师徒合图 v1**（`_prompt-师徒合图.md`）的站位骨架与实测对策
> **规格正本**：`references/character-sheet-spec.md` **§9**（同框站位权威表）+ **§8.8**（服装套系配色）+ **§13**
> **产出命名**：`refs/合影-<套名>.png`
> **参数**：`ImageGen` **图生图 · 单参考位** —— `image1` = `refs/_拼接参考-统一比例-四人FRONT.png`（脸部 + 比例双权威；图内左→右＝悟为行 / 百小生 / 神坦 / 悟小宝）· `input_fidelity=high` · `1536×1024` · `quality=high` · ⛔ 一次一张；出图后必过 `demini/scripts/watermark.py` + 剥 eXIf
> ✅ **拼接参考实验通过（2026-09-27 晚 · 用户提案验证）**：PIL 横向拼接两张单人 01 图为一张双面参考（`_拼接参考-shing+titan.png`，3072×1024），prompt 写明 `REFERENCE 1 is a DOUBLE sheet: LEFT HALF = 男孩 / RIGHT HALF = 老者` → **一次成，四脸全部各归各位**（左半男孩→前排 ✓、右半老者→中坐 ✓，与站位自然映射）。**✂️ 参考图定标重做（2026-09-27 深夜 · 用户指出首版裁切三重问题）**：① 悟小宝仍无鞋（白底边亮度卡在阈值缝）② 神坦悬空（各图脚底 y 不同，统一裁 0.885H 导致底部空白厚度不一）③ 四人不在同一底线。**终版修法 = 逐图人工定标**：标线图目测各角色脚底 y（shing 945 / titan 903 / weshing 852 / byshing 898），FRONT x 象限 + `y ∈ [20, 脚底y]` 精裁（含鞋到底），再按缩放表缩放、底对齐拼接——四人鞋底同线 ✓ 含鞋 ✓ 无悬空 ✓。含鞋版重出便装合影：**比例梯度自然 + 四脸 ID 贴参考（写实档，符合 §9 画风前提）+ 悟小宝不再幼化** = 目前最佳。旧版（缺鞋参考图产物）归档。⚠️ 教训：**像素探测定脚底不可靠（白鞋/浅鞋漏检），多角色定标必须标线图人工目测**。

**⚠️ 参考图裁切修正（2026-09-27 晚 · 用户发现悟小宝鞋被裁）**：统一比例参考图首版用「非白像素 bbox」裁切，**白鞋角色（悟小宝锦紫鞋+白底边、神坦白鞋）的白底边亮度 ≈249 与纯白背景难分，被阈值 245 当背景滤掉** → 立绘底部停在鞋帮、缺白底边 → 站高被低估 1-2%（与 4% 相对差同量级，影响比例）。**修法**：白鞋角色（shing/titan）改**固定底部裁切**（y 到 0.885H 含鞋 + 阈值放宽 250 + 底边贴画布底），深色鞋角色（weshing/byshing）维持 bbox；⚠️ titan/byshing 的自动分割在放宽阈值下会吞并全图/四视图 → 这两张一律用固定象限 `[0.03W, 0.29W]`。含鞋版重出即 **今天最佳合影**（悟小宝不再幼化、四脸 ID 全贴合）。

**三套全部切换统一比例路线（2026-09-27 晚完成）**：便装 ✓ / 冬装 ✓（一次成，站位合规）/ 学院风 ✓（一次成，站位合规——悟为行手改搭神坦肩因神坦居中坐）。三套现均为「统一比例参考图单参考位」出品，脸部 + 比例双权威。旧路线版（文生图/多参考）已清理。

**终版参考图验证（同日深夜 · 新排序定案后首出）**：定标重做版参考图（含头含脚·底对齐·排序 悟为行 > 百小生 > 神坦 > 悟小宝）出便装合影——**比例完全达标**（悟为行最高 > 百小生第二 > 神坦坐 > 悟小宝最矮，与新排序一致）+ 三脸 ID 贴参考（悟为行/百小生/神坦）+ 识别符全在。**残留**：悟小宝脸部漂（多人场景下其大眼+碎刘海特征难锁——今天反复出现的固有问题，单人图生图可锁）。站位偏差：神坦从中央改右侧坐（构图自然，偏离 prompt 排列，可接受）。

**拼接图 v2 重做（同日深夜 · 用户新身高口径）**：用户定案「**悟小宝比百小生矮一头**才合适」+ 拼接图两要求（**同一标尺** / **同组两角色站同一地面线**）。重做要点：① 统一标尺 = 悟小宝头高 75px 为单位 u——站高：悟为行 7u=525 / **百小生 7u=525（新口径，原「百小生最矮」废止）** / 神坦 6.25u=469（×1.04 维持）/ 悟小宝 6u=450 基准；② 裁切用逐图定标脚底 y（shing 945/titan 903/weshing 852/byshing 898）；③ 每张拼接图内**底对齐**（同组两人鞋底同一水平线，治「悬空/不齐」）。两张拼接图已重做覆盖，跨图一致性由统一标尺 u 保证。✅ **档案回写已完成（2026-09-27 深夜 · 用户拍板「按表全量回写」+「悟为行略高」）**：排序定案 **悟为行 > 百小生 > 神坦 > 悟小宝**（悟为行与百小生按「略高」记，**不并列**）；四份 `character.md`（色值锁定 + 两两比例）、`shingip`「其他」节、`character-sheet-spec.md` §9.1 排序表全部同步，「百小生最矮」旧口径已废。

**实验三修订（同日 · 用户「神坦压低一些」）**：神坦缩放系数 ×1.083 → **×1.04**（487→468px，高约 1/4 头）——参考图重算后重出，神坦坐位头高回落 ✓，四张脸 ID 全贴合、全员表情自然，为目前最佳合影。缩放表更新：悟为行 ×1.167 / **神坦 ×1.04** / 悟小宝 1.0 / 百小生 ×0.97。v1（×1.083 偏高版）归档。

**实验三（统一比例参考 · 最终方案）**：用户指出拼接实验一/二「四人相对比例无唯一参考、严重失调」→ 升级为**统一比例参考图**：PIL 裁各角色 01 的 FRONT 立绘（去标签带/比例尺、空白列分割）→ 按 §9 相对高度关系统一缩放（悟小宝 450px 基准，悟为行 ×1.167 高一个头、神坦 ×1.083 高半头、百小生 ×0.97 稍矮）→ 底对齐拼成单张 `_拼接参考-统一比例-四人FRONT.png` → **单参考位同时携带脸部 + 比例双权威**。出图验证：**四人相对高度完全符合 §9**（失调解决）+ 脸部 ID 贴合 ✓。成图：`合影-便装-统一比例参考版.png`。⚠️ 实操坑：weshing 的 01 四视图站位近、空白列分割失败（bbox 吞并多视图）→ 对该图改固定象限裁切（x∈[0.03W,0.29W]）；神坦/百小生格内带原比例尺刻度（无伤）。

**实验二（同龄压力测试 · 也通过）**：`_拼接参考-weshing+byshing.png`（51 岁壮汉 + 34 岁文人——都是深色短发中年男，外形最接近的一组）→ 同样一次成，两中年人正确区分（左立=银鬓无须宽厚匠人 ✓ / 右立=眼镜微胖文人 ✓，无脸混、无眼镜串位）。区分靠 FACE LOCK 段的**显式对照句**：`tell them apart by: the craftsman is OLDER and WIDER with silver temples and NO glasses; the scholar is YOUNGER, SOFTER-faced and ALWAYS WEARS GLASSES`。

**结论：单图双角色识别成立**——关键条件是① prompt 里显式声明拼接图左右半各是谁；② 左右两个角色外形差异大（一少一老最稳）。**拼接路线正式可用**：2 张拼接图装下 4 角色（shing+titan / weshing+byshing），第 3 参考位留空或放构图参考——比生成 6 张两两图省全部生成成本。拼接素材用 PIL 原像素无损拼接。实验图：`合影-便装-拼接参考实验.png`。

> ⚠️ **文生图版已废弃**：首版三套用纯文生图，四人脸型/身材比例全部漂离单人设定（用户否决）——多参考图生图后脸部 ID 贴合 ✓ 画风统一为角色包渲染 ✓。文生图版归档 `_archived-v1/合影-*-文生图版（脸漂）.png`。站位靠 prompt 写死仍有效，但**脸部一致性必须靠参考图**
> **三套（2026-09-27 一次成）**：便装 / 冬装 / 学院风

## 站位骨架（三套共用 · 源自 §9 + v1 实测）

> ✅ **v2 重建（2026-09-28）**：v1 实出原文已确认找不回（会话历史检索 + git 悬空对象扫描均无）——
> 按用户指令走「重建 prompt + 重出三张」路线：本文件 §prompt（v2 重建版）三段即**重出所用原文**，
> 旧版成图归档 `_archived-v1/合影-*-v4（定标版参考·prompt未留档）.png`。

- 神坦：**独坐**凳上、最高头位（约 68，光头白须白眉垂耳）——全图唯一坐者
- 悟为行：观者左侧**立**、最高（约 51，鬓白厚肩），一手搭悟小宝肩（护徒手势）
- 百小生：观者右侧**立**、**次高**（约 34，眼镜金钢笔）——比神坦高大半个头、比悟小宝高一个头，与悟为行只差「略一点」（见 §9.1）
- 悟小宝：前排中央偏左**站**（约 17，碎刘海拨片）——⛔ 必须写 STANDING/NOT seated：首版冬装实测模型让男孩坐下（与神坦对称坐虽然构图自然，但坐姿遮挡比例、偏离 §9）
- HEIGHT RELATIONS 严格段照 v1 写法；⛔ **不打姓名标签**（v1 实测标签错位，对策①）

## prompt（v2 重建版 · 三套各一段 · 直接复制）

> **版本**：**v2 重建**（2026-09-28）—— v1 实出原文找不回（会话历史未索引到、git 对象无存档），按本文件
> 站位骨架 + 三套服装段 + `_prompt-师徒合图.md` v1 写法**重建**；三张成图即以本节 prompt 实出
> （成图 + prompt 本轮起成对，§8.7 达标）。旧版成图归档 `_archived-v1/合影-*-v4（定标版参考·prompt未留档）.png`。
> **版本**：**v3 无书籍无吉他版**（2026-09-28 · 用户定案）—— 悟小宝去吉他（含背身琴袋），神坦/百小生去书籍（手抄本 / 活页手谱），NEG 补 `no book / no guitar`；
> 同步权威表 `character-sheet-spec.md` §9.2 / §9.3 道具行。v2（含持物版）成图归档 `_archived-v1/合影-*-v5（v2重建·含持物）.png`（学院风为 v6）。

### 便装

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a height-calibrated FOUR-FIGURE reference sheet on pure white — the same four men standing in a row, LEFT TO RIGHT: (1) the green-robed craftsman, (2) the bespectacled scholar, (3) the bald white-bearded patriarch, (4) the teenage boy in the purple sweatshirt. Copy EACH man's FACE, HAIR, HEAD SHAPE and BODY PROPORTION exactly from the matching figure of REFERENCE 1 — high input fidelity. Do NOT redesign, beautify, de-age or age-up any face.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay those of normal adults and one youth, and EYES and EARS stay true to life.

COMPOSITION — a GROUP PORTRAIT of these same four men arranged as one family group in ONE single consistent scene, all facing the viewer, full body, every figure completely inside the frame:
• BACK CENTRE, on a raised position: the PATRIARCH, seated upright on a simple low stone, the calm centre of the picture. Completely bald head with one clean arc of highlight; shoulder-drooping ears with the earlobes hanging toward the collarbones; white longevity eyebrows sweeping well past the outer eye corners; a long white beard; eyes half-closed looking down, compassionate. His deep classic-purple mandarin-collar practice robe is washed matt natural fabric; TWO CLEARLY PARALLEL WIDE gold V-stripes run along the collar; charcoal trousers; simple white cloth shoes with a thin gold trim. His hands rest open and EMPTY on his knees — he holds nothing.
• VIEWER'S LEFT, standing, the TALLEST of the four: the CRAFTSMAN, a solid man of about 51. Dark ink short neat hair with SILVER-GREY temples forming a sharp boundary; very broad thick back and shoulders so he reads like a tree stump; very large weathered hands with prominent knuckles; a PRONOUNCED old keyring with several old keys at his waist; a slim booklet sticking out of a side pocket; mouth closed, a calm grounded smile. He wears an ink-pine-green zip-up track jacket over a warm-white inner collar, charcoal tapered jogger trousers and brown training shoes; the old keyring hangs visible at his waist. One hand rests on the shoulder of the boy in front — a protective, grounding gesture.
• VIEWER'S RIGHT, standing half a step back, SECOND tallest — only slightly shorter than the craftsman: the SCHOLAR, reading as early thirties. Clean neat short dark hair, tidy and smooth; THIN-FRAMED ROUND glasses with a fine scratch on the upper-right lens; a CLEAN-SHAVEN face with smooth full cheeks, no beard, no stubble. He wears a grey-brown mandarin-collar casual jacket over a rice-white inner layer, charcoal tapered trousers and charcoal low sneakers; gold appears ONLY as a single fountain-pen cap clipped at his chest. His hands are relaxed at his sides and completely EMPTY, and he looks up with an attentive half-smile; the gold fountain-pen cap stays clipped at his chest.
• FRONT CENTRE-LEFT, standing, clearly the SHORTEST — about one head shorter than the scholar: the BOY, about 17. Youthful East-Asian face, rounded cheeks, soft jawline; VERY LARGE ROUND eyes with warm brown pupils; short black hair in an ASYMMETRIC CHOPPY FRINGE — right bangs sweeping past the eyebrow, left stopping just above it, top voluminous with several sharp separated strands. He wears a classic purple crew-neck sweatshirt with a small white guitar-pick-shaped patch on the LEFT chest, charcoal cargo trousers and brocade-purple canvas sneakers. Nothing is slung on his back and his hands are completely EMPTY: no guitar, no guitar case, no bag, no phone.

PROPS BRIEF: NOBODY in this picture holds, reads or carries anything — no book, no notebook, no manuscript, no scroll, no papers, no guitar, no instrument case. The only allowed accessories are the scholar's fountain-pen cap clipped at his chest and the craftsman's keyring at his waist.
HEIGHT RELATIONS — strict: the craftsman (viewer's left) is the TALLEST standing figure; the scholar (viewer's right) is only a LITTLE shorter than the craftsman — the closest pair in height of the four; the seated patriarch sits on a raised low stone so that his head sits highest in the picture even though he is seated; the boy in front is the SHORTEST — about one head shorter than the scholar. Keep these relations exactly.

SEATING RULE: EXACTLY ONE person is seated — the patriarch on his low stone. The boy MUST BE STANDING. No second stool, no boy seated.

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field covering the whole frame. No gradient, no vignette, no studio falloff, no floor, no ground plane, no horizon, no backdrop edge, no texture, and NO shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge. All four pairs of feet and shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must stay completely empty plain background, and the bottom-right corner must remain empty.

NO NAME LABELS: no text anywhere in the image — no Chinese characters, no letters, no numbers, no captions, no signatures.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second stool, no boy seated, no beard on the scholar, no stubble on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag in hand, no guitar, no guitar case, no instrument case, no book, no notebook, no manuscript, no scroll, no papers, no reading material, no prop in anyone's hands, no scenery, no furniture besides the patriarch's low stone, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.

(CLOTHING SUITE: 便装 — 便装/冬装/学院风 per character.md 色板)
```

### 冬装

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a height-calibrated FOUR-FIGURE reference sheet on pure white — the same four men standing in a row, LEFT TO RIGHT: (1) the green-robed craftsman, (2) the bespectacled scholar, (3) the bald white-bearded patriarch, (4) the teenage boy in the purple sweatshirt. Copy EACH man's FACE, HAIR, HEAD SHAPE and BODY PROPORTION exactly from the matching figure of REFERENCE 1 — high input fidelity. Do NOT redesign, beautify, de-age or age-up any face.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay those of normal adults and one youth, and EYES and EARS stay true to life.

COMPOSITION — a GROUP PORTRAIT of these same four men arranged as one family group in ONE single consistent scene, all facing the viewer, full body, every figure completely inside the frame:
• BACK CENTRE, on a raised position: the PATRIARCH, seated upright on a simple low stone, the calm centre of the picture. Completely bald head with one clean arc of highlight; shoulder-drooping ears with the earlobes hanging toward the collarbones; white longevity eyebrows sweeping well past the outer eye corners; a long white beard; eyes half-closed looking down, compassionate. He wears a LONG deep night-purple quilted cotton robe with a mandarin collar and TWO CLEARLY PARALLEL WIDE gold V-stripes at the collar, over a deep-purple turtleneck; white padded cloth shoes with a thin gold trim. No scarf, no hat, no gloves. His hands rest open and EMPTY on his knees — he holds nothing.
• VIEWER'S LEFT, standing, the TALLEST of the four: the CRAFTSMAN, a solid man of about 51. Dark ink short neat hair with SILVER-GREY temples forming a sharp boundary; very broad thick back and shoulders so he reads like a tree stump; very large weathered hands with prominent knuckles; a PRONOUNCED old keyring with several old keys at his waist; a slim booklet sticking out of a side pocket; mouth closed, a calm grounded smile. He wears a pine-green short puffer jacket over a warm-white turtleneck, charcoal winter trousers and brown leather boots; the old keyring hangs visible at his waist. One hand rests on the shoulder of the boy in front — a protective, grounding gesture.
• VIEWER'S RIGHT, standing half a step back, SECOND tallest — only slightly shorter than the craftsman: the SCHOLAR, reading as early thirties. Clean neat short dark hair, tidy and smooth; THIN-FRAMED ROUND glasses with a fine scratch on the upper-right lens; a CLEAN-SHAVEN face with smooth full cheeks, no beard, no stubble. He wears a grey-brown wool overcoat over a rice-white turtleneck, charcoal winter trousers and charcoal leather boots; gold appears ONLY as the single fountain-pen cap clipped at his chest. His hands are relaxed at his sides and completely EMPTY, and he looks up with an attentive half-smile; the gold fountain-pen cap stays clipped at his chest.
• FRONT CENTRE-LEFT, standing, clearly the SHORTEST — about one head shorter than the scholar: the BOY, about 17. Youthful East-Asian face, rounded cheeks, soft jawline; VERY LARGE ROUND eyes with warm brown pupils; short black hair in an ASYMMETRIC CHOPPY FRINGE — right bangs sweeping past the eyebrow, left stopping just above it, top voluminous with several sharp separated strands. He wears a classic purple quilted puffer jacket over a warm-white turtleneck, charcoal winter trousers and white-and-purple high-top sneakers; the small pick-shaped patch on the LEFT chest stays visible. Nothing is slung on his back and his hands are completely EMPTY: no guitar, no guitar case, no bag, no phone.

PROPS BRIEF: NOBODY in this picture holds, reads or carries anything — no book, no notebook, no manuscript, no scroll, no papers, no guitar, no instrument case. The only allowed accessories are the scholar's fountain-pen cap clipped at his chest and the craftsman's keyring at his waist.
HEIGHT RELATIONS — strict: the craftsman (viewer's left) is the TALLEST standing figure; the scholar (viewer's right) is only a LITTLE shorter than the craftsman — the closest pair in height of the four; the seated patriarch sits on a raised low stone so that his head sits highest in the picture even though he is seated; the boy in front is the SHORTEST — about one head shorter than the scholar. Keep these relations exactly.

SEATING RULE: EXACTLY ONE person is seated — the patriarch on his low stone. The boy MUST BE STANDING. No second stool, no boy seated.

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field covering the whole frame. No gradient, no vignette, no studio falloff, no floor, no ground plane, no horizon, no backdrop edge, no texture, and NO shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge. All four pairs of feet and shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must stay completely empty plain background, and the bottom-right corner must remain empty.

NO NAME LABELS: no text anywhere in the image — no Chinese characters, no letters, no numbers, no captions, no signatures.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second stool, no boy seated, no beard on the scholar, no stubble on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag in hand, no guitar, no guitar case, no instrument case, no book, no notebook, no manuscript, no scroll, no papers, no reading material, no prop in anyone's hands, no scenery, no furniture besides the patriarch's low stone, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.

(CLOTHING SUITE: 冬装 — 便装/冬装/学院风 per character.md 色板)
```

### 学院风

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a height-calibrated FOUR-FIGURE reference sheet on pure white — the same four men standing in a row, LEFT TO RIGHT: (1) the green-robed craftsman, (2) the bespectacled scholar, (3) the bald white-bearded patriarch, (4) the teenage boy in the purple sweatshirt. Copy EACH man's FACE, HAIR, HEAD SHAPE and BODY PROPORTION exactly from the matching figure of REFERENCE 1 — high input fidelity. Do NOT redesign, beautify, de-age or age-up any face.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay those of normal adults and one youth, and EYES and EARS stay true to life.

COMPOSITION — a GROUP PORTRAIT of these same four men arranged as one family group in ONE single consistent scene, all facing the viewer, full body, every figure completely inside the frame:
• BACK CENTRE, on a raised position: the PATRIARCH, seated upright on a simple low stone, the calm centre of the picture. Completely bald head with one clean arc of highlight; shoulder-drooping ears with the earlobes hanging toward the collarbones; white longevity eyebrows sweeping well past the outer eye corners; a long white beard; eyes half-closed looking down, compassionate. He wears a deep-purple three-piece wool suit — jacket and waistcoat with a single gold chain pen across the waistcoat — over a white shirt. MANDATORY: his shoes are WHITE leather with a thin gold trim — bright white shoes, NOT brown, NOT dark. His hands rest open and EMPTY on his knees — he holds nothing.
• VIEWER'S LEFT, standing, the TALLEST of the four: the CRAFTSMAN, a solid man of about 51. Dark ink short neat hair with SILVER-GREY temples forming a sharp boundary; very broad thick back and shoulders so he reads like a tree stump; very large weathered hands with prominent knuckles; a PRONOUNCED old keyring with several old keys at his waist; a slim booklet sticking out of a side pocket; mouth closed, a calm grounded smile. He wears a pine-green wool suit jacket with elbow patches over a white shirt, and brown derby shoes; the old keyring hangs visible at his waist. MANDATORY GESTURE: his left hand rests on the shoulder of the boy standing in front of him — a protective, grounding gesture; the hand must clearly touch the boy's shoulder.
• VIEWER'S RIGHT, standing half a step back, SECOND tallest — only slightly shorter than the craftsman: the SCHOLAR, reading as early thirties. Clean neat short dark hair, tidy and smooth; THIN-FRAMED ROUND glasses with a fine scratch on the upper-right lens; a CLEAN-SHAVEN face with smooth full cheeks, no beard, no stubble. He wears a grey-brown tweed suit with elbow patches over a rice-white knit vest and white shirt, charcoal trousers and brown loafers; gold appears ONLY as the single fountain-pen cap clipped at his chest. His hands are relaxed at his sides and completely EMPTY, and he looks up with an attentive half-smile; the gold fountain-pen cap stays clipped at his chest.
• FRONT CENTRE-LEFT, standing, clearly the SHORTEST — about one head shorter than the scholar: the BOY, about 17. Youthful East-Asian face, rounded cheeks, soft jawline; VERY LARGE ROUND eyes with warm brown pupils; short black hair in an ASYMMETRIC CHOPPY FRINGE — right bangs sweeping past the eyebrow, left stopping just above it, top voluminous with several sharp separated strands. He wears a purple V-neck knit vest over a white shirt, charcoal trousers and white canvas sneakers. Nothing is slung on his back and his hands are completely EMPTY: no guitar, no guitar case, no bag, no phone.

PROPS BRIEF: NOBODY in this picture holds, reads or carries anything — no book, no notebook, no manuscript, no scroll, no papers, no guitar, no instrument case. The only allowed accessories are the scholar's fountain-pen cap clipped at his chest and the craftsman's keyring at his waist.
HEIGHT RELATIONS — strict: the craftsman (viewer's left) is the TALLEST standing figure; the scholar (viewer's right) is only a LITTLE shorter than the craftsman — the closest pair in height of the four; the seated patriarch sits on a raised low stone so that his head sits highest in the picture even though he is seated; the boy in front is the SHORTEST — about one head shorter than the scholar. Keep these relations exactly.

SEATING RULE: EXACTLY ONE person is seated — the patriarch on his low stone. The boy MUST BE STANDING. No second stool, no boy seated.

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field covering the whole frame. No gradient, no vignette, no studio falloff, no floor, no ground plane, no horizon, no backdrop edge, no texture, and NO shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge. All four pairs of feet and shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must stay completely empty plain background, and the bottom-right corner must remain empty.

NO NAME LABELS: no text anywhere in the image — no Chinese characters, no letters, no numbers, no captions, no signatures.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second stool, no boy seated, no beard on the scholar, no stubble on the scholar, no hair on the bald patriarch, no brown shoes on the patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag in hand, no guitar, no guitar case, no instrument case, no book, no notebook, no manuscript, no scroll, no papers, no reading material, no prop in anyone's hands, no scenery, no furniture besides the patriarch's low stone, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.

(CLOTHING SUITE: 学院风 — 便装/冬装/学院风 per character.md 色板)
```

## 三套服装段（各自 character.md 色板内）

| 套 | 神坦 | 悟为行 | 百小生 | 悟小宝 |
|---|---|---|---|---|
| 便装 | 经典紫立领练功服（领口双金线）+炭灰裤+白鞋金边 | 墨绿拉链运动夹克+暖白内领+炭灰束脚裤+棕训练鞋+钥匙串外露 | 灰褐立领运动外套+米白内领+金钢笔+炭灰束脚裤+炭灰运动鞋 | 经典紫卫衣+拨片+炭灰工装裤+锦紫帆布鞋 |
| 冬装 | 深夜紫长棉袍（立领双金线）+紫高领+白棉鞋金边 | 墨绿短款羽绒服+暖白高领+炭灰冬裤+棕皮靴+钥匙串外露 | 灰褐呢大衣+米白高领+金钢笔+炭灰冬裤+炭灰皮靴 | 经典紫绗缝羽绒+暖白高领+拨片+炭灰冬裤+白紫高帮鞋 |
| 学院风 | 深紫三件套（呢西装+马甲+金链笔）+白衬衫+白皮鞋金边 | 墨绿呢西装+补丁袋+白衬衫+棕德比鞋+钥匙串 | 灰褐粗花呢西装+肘补丁+米白毛背心+金钢笔+炭灰裤+棕乐福 | 紫 V 领针织背心+白衬衫+炭灰裤+白帆布鞋 |

## 实测记录

### v2 重建版（2026-09-28 · prompt 见上节，三张即本轮实出）

- **便装**：一次成 ✓。四脸 ID 全贴、站位 §9 ✓（悟为行最高站立 / 百小生略矮 / 神坦坐石上头位最高 / 悟小宝最矮且 STANDING）、识别符全立（钥匙串/金钢笔/拨片/白须白眉光头+领口金线）、无标签 ✓。水印框内左缘有百小生鞋 → 走 `bright` ✓（同 v1 师徒合图的坑：**框内有主体必须 bright，flat 会切鞋**）。
- **冬装**：一次成 ✓。坐立规则生效（悟小宝 STANDING ✓）；钥匙串/拨片/金线/琴袋全在；同走 `bright` ✓。
- **学院风**：重出 1 次取优。首版两处偏差（神坦鞋棕 ≠ 色值锁定「白鞋金边」、悟为行未搭肩）→ 第二版把两项升为 **MANDATORY** + NEG 加 `no brown shoes on the patriarch` 后全修复 ✓。落选版归档 `_archived-v1/合影-学院风-v5（重出落选·神坦鞋棕）.png`（**2026-09-28 已删除**）。
- 三张均：无标签 ✓ 白底零影 ✓ eXIf 剥净 ✓。
- ⚠️ **v1→v2 教训**：prompt 原文必须**先落正本、再出图**（v1 没落盘，原文找不回，只能整体重建重出）；每张出图后先 `--preview-box` 看框内再选 flat/bright —— **合影框内有鞋/主体是常态，`bright` 是默认安全项**。

- **同 prompt 重出验证（2026-09-28 · 用户指令，验证组存 `_build/gen/verify` 未入库）**：
  **便装**核心规格零漂移（ID/站位/比例/识别符全对，仅道具样式与人物重叠度小随机差）；
  **冬装**两处弱约束漂移（神坦白棉鞋→棕靴、百小生抱谱→双手插兜）；
  **学院风**当场暴露**正本配对错误**——现行成图用的是「重出修订版」（两处 MANDATORY + NEG `no brown shoes on the patriarch`），
  正本当时存的却是首版，首版重出即复现「神坦鞋棕 + 站位错位（百小生左二/神坦右坐）+ 悟为行钥匙串缺失」。
  正本已替换为修订版（md5 `61bc8f85a52e`），首版 prompt 随 v5 归档图作废。
  ⚠️ 教训：**重出时改了 prompt 就必须同步回写正本**——「成图与 prompt 成对」指的是**现行**成图与**现行**正本成对。

### v3 无书籍无吉他版实测（2026-09-28 · 用户定案「悟小宝不要吉他；神坦/百小生不出现书籍」）

- **道具口径同步面**：本文件三段正本（PROPS BRIEF + NEG `no book / no guitar`）+ 权威表 §9.2 / §9.3 道具行 +
  四份 `character.md`（悟小宝琴袋废止含识别符 ④、神坦手抄本废止含干叶书签细节、百小生手谱废止；
  悟为行未点名不动，手边册维持「入袋不外露」）。
- **便装**：一次成 ✓。四人全空手 ✓、站位 §9 ✓、四脸 ID 贴 ✓、无标签 ✓。
- **冬装**：同 prompt 两抽取优。首版站位排列漂（百小生左二/悟小宝最右，模型把参考图左→右顺序带进了输出）
  且搭肩搭错人（搭到百小生）→ 第二版站位贴 prompt + 搭肩正确 ✓；神坦白棉鞋 ✓。
- **学院风**：同 prompt 两抽取优。首版悟小宝服装漂（V 领背心+白衬衫 → 圆领毛衣）→ 第二版修回 ✓ 取第二版；
  **已知残留：神坦鞋色三版三漂棕**（MANDATORY white + NEG `no brown shoes on the patriarch` 都压不住——
  「三件套 × leather shoes」语境对棕色先验太强；便装/冬装同句即白 ✓），后续如需可局部修图或再抽。
- 三张均：无吉他无琴袋 ✓ 无书籍 ✓ eXIf 剥净 ✓。v2 持物版成图归档
  `_archived-v1/合影-冬装-v5（v2重建·含持物）.png`（现存）；`合影-学院风-v6（v2重建·含持物）.png`（**2026-09-28 已删除**）。
- ⚠️ 疑似规律（待更多样本验证）：**NEG 加长会稀释单项 MANDATORY 的权重**——本轮 NEG 加长后学院风鞋色失守；
  强约束更可靠的做法是放段落最前、多次抽样取优，或出图后单独修图，别指望 NEG 兜底。

### v1 时期（成图已归档，保留作历史）

- **便装**：一次成 ✓。四人识别符全立（钥匙串/金钢笔/拨片/白须白眉光头+领口金线）、站位 §9 ✓、无标签 ✓。画风=RENDER_S 写实档（§9 画风前提）。
- **冬装**：首版悟小宝被模型安排坐下（对称坐构图自然但偏离 §9、坐姿遮挡比例）→ 重出加 `EXACTLY ONE person is seated / the boy MUST BE STANDING / no second stool / no boy seated` 后**站位合规** ✓。⚠️ 教训：**多人合影里每个角色的坐/立必须显式写死并加 NEG**（`no second stool, no boy seated`），否则模型自行对称构图。
- **学院风**：一次成 ✓。三件套/粗花呢/V 领背心齐、金链笔/金钢笔/钥匙串全在；ID 与单人底图差异稍大（同框四人渲染下脸部个体精度下降）——同框场景固有。
- 三张均：无标签 ✓ 白底无影 ✓ eXIf 剥净 ✓ 水印 flat 默认框一次过（合影无人物伸入右下框——站位散开后右下是背景）。
