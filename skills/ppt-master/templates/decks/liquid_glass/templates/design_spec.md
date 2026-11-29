---
deck_id: liquid_glass
kind: deck
category: general
summary: 按章节推进的产品发布、课程讲解和项目汇报，用顶部玻璃导航栏和跨页平滑切换让听众随时知道讲到哪一部分；采用 Apple Liquid Glass 风格。
keywords: [liquid-glass, iOS, 平滑切换, morph, 章节导航]
primary_color: "#0088FF"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 5
placeholders:
  02_toc: ["{{PAGE_TITLE}}", "{{PAGE_NUM}}"]
  03_chapter: ["{{CHAPTER_DESC}}"]
---

# Liquid Glass 液态玻璃 — Design Specification

## I. Template Overview

| Application context | Definition |
| --- | --- |
| Recurring presentation family | 分成几个章节、现场讲解的演示：产品或功能发布、课程与讲座、项目汇报、技术分享 |
| Intended audiences and outcomes | 面向现场听众；顶部导航始终标出当前章节，听众能跟上结构，讲者也能点导航跳到任意章节 |
| Delivery and reading assumptions | 以现场放映为主，翻页时靠平滑（Morph）切换带出连续感；会后阅读时每页仍保留完整标题和正文 |
| Representative narrative/page roles | 当前原型覆盖封面、目录、章节页、开放内容页和结束页；具体选页、重复和顺序由当前项目的 Strategist 决定 |

- 浅色主题。整页背景是一张烘焙好的壁纸：蓝青两色光晕集中在顶部、从玻璃导航栏后面透出来，往下淡成近白；正文直接写在背景上，不套卡片。
- 风格来自 Apple Liquid Glass（iOS 26/27）：玻璃只用在导航这一层，内容层保持安静；胶囊形状、同心圆角、系统蓝强调色。字体用全宋体，避开满屏黑体的"AI 模板感"。
- **平滑切换是这个模板的一部分**：选用本模板就默认开启平滑切换（见 §IV 的配对表）。Plus 开工问题里 `advanced_animation` 的推荐答案是 `yes`；用户明确不要动画时才关掉。

## II. Color Scheme

| Role | Color | Application |
| --- | --- | --- |
| System blue (primary) | #0088FF | 形状上的强调：短条、要点左侧细条 |
| Accent text | #1E6EF4 | 文字上的强调：当前章节导航、章节号、目录编号、小章节标签（白底对比度 4.57:1） |
| Background | #F5F7FA | 母版底色，壁纸图下面的兜底色 |
| Wallpaper | `images/liquid_glass_wallpaper.jpg` | 母版壁纸：#0088FF / #00C0E8 两团光晕在顶部，右下角一团很淡的 #0088FF |
| Label | #1F1F1F | 标题、正文、未选中的导航文字 |
| Secondary label | #6E6E73 | 副标题、说明、目录描述 |
| Tertiary label | #8E8E93 | 日期、页码 |
| Separator | #3C3C43 at 0.18 | 目录行之间的细分隔线 |

- 只用蓝色一个色系，不再加其他色相的光晕。玻璃本身是白色半透明，颜色来自背后的壁纸。
- 文字不用深蓝色；正文用中性近黑 #1F1F1F。

## III. Typography

| Role | Font stack | Application |
| --- | --- | --- |
| 标题、编号、要点标题、当前导航 | `"Source Han Serif CN Heavy", "Songti SC", serif` | 封面标题、页面标题、章节号、章节标题、目录编号和条目、结束语、当前章节的导航文字 |
| 正文、导航、说明 | `"Source Han Serif CN Medium", "Songti SC", serif` | 正文、副标题、未选中的导航标签、描述、日期、页码 |

- 字重写在字族名里（Heavy / Medium），文字不再加 `font-weight`，避免 PowerPoint 叠加假粗体。
- 编号也用思源宋体 Heavy：Didot 这类西文衬线体在 WPS 里会把"01"显示得像字母"OI"。
- 思源宋体是 SIL OFL 开源字体，嵌入标记允许嵌入；文件是 CFF 轮廓，交付时由 `pptx_embed_fonts.py` 转成 TrueType 后嵌入。Windows 上没有预装，交付必须嵌入。
- 字号（1280×720 画布，px）：结束语 80、封面标题 72、章节号 120、章节标题 56、目录标题 56、目录编号 44、内容页标题 40、目录条目 28、副标题 26–28、正文 22、小章节标签 22、导航 20、页码与日期 18–20。

## IV. Signature Design Elements

**背景**：母版只放兜底色矩形和壁纸图片，都是母版原子，不可在页面上编辑。壁纸是图片而不是 SVG 径向渐变：PowerPoint 和 WPS 只能近似径向渐变，会露出椭圆的硬边。

**整页背景图（可选）**：项目用 AI 生图时，可以给页面换一张整页背景图（Slide-local `<image>`，铺满画布，放在所有内容下面），按用户偏好 §8 的整页背景规则生成：贴合本页内容，整套连贯，构图留出文字区。导航栏下方的文字区要保持安静，必要时在图上叠一层白色渐变（0.85 → 0）再写字。

**玻璃导航栏**（`nav-bar`，Slide-local，`data-pptx-role="chrome"`）：x 40、y 20、1200×64 的胶囊，三层：
1. 白色斜向渐变填充（不透明度 0.62 → 0.34）+ 1px 黑色 0.10 细暗边（iOS 27 的玻璃外缘）+ 柔和投影（dy 8、模糊 14、0.12）；
2. 上半部一条白色竖向渐变高光（0.5 → 0）；
3. 内缩 1px 的白色斜向渐变描边（0.95 → 0.2 → 0.7），做出迎光侧亮、背光侧暗的镜面高光边。

PowerPoint 没有背景模糊和折射，这里只能做"仿玻璃"：靠半透明填充、高光边和背后的壁纸表现材质。

**当前章节的玻璃水滴**（`nav-pill`，`data-pptx-role="decoration"`）：
- 一颗更亮、浮起来的玻璃水滴，三层：白色斜向渐变填充（0.96 → 0.72）+ 抬起投影（dy 3、模糊 6、0.14）；上部一条竖向高光；内缩 1px 的镜面高光描边。
- 高 56、圆角 28（= 导航圆角 32 − 内缩 4，同心），宽度等于一个标签格，停在当前章节下面。
- 当前章节的文字用思源宋体 Heavy、#1E6EF4；其余标签用 Medium、#1F1F1F。
- 标签 `nav-tab-1` … `nav-tab-N` 等分导航栏内宽，每页位置和字号完全相同。原型的五个标签是示例文字，生成时换成本 deck 的章节名，建议 3–6 个、每个 2–4 个字。标签可以包一层 `<a href="#slide-N">` 指向各章节首页。

**内容不套卡片**：标题和正文直接放在背景上，左边距 96。要点用左侧 4px 蓝色细条区分，不用方框。导航栏下沿到正文起点至少留 48px，静止时内容不和玻璃交叠。

**章节标记**（Slide-local，不是占位符，这样才能参与配对）：

| 页型 | 编号组 | 标题组 |
| --- | --- | --- |
| 目录 | `toc-number-N`：44，x 600 | `toc-title-N`：28，x 704；描述 `toc-desc-N` 单独成组，不配对 |
| 章节页 | `section-number`：120，居中 | `section-title`：56，居中 |
| 内容页 | `section-number`：22，x 96，基线 156 | `section-title`：22，x 136，和编号同一行 |

**平滑切换（Morph）配对表**：每页切换效果用 `morph`（按对象），时长 0.6–0.8 秒。所有占位符都是 Layout placeholder，不能配对，所以跨页连续的元素都是 Slide-local 组。

| 切换 | 配对键 | from → to | 效果 |
| --- | --- | --- | --- |
| 每一页 | `nav-pill` | `nav-pill` → `nav-pill` | 玻璃水滴滑到新的章节 |
| 目录 → 第 N 章章节页 | `chapter-N-number` | `toc-number-N` → `section-number` | 目录里的编号飞到中间放大 |
| 目录 → 第 N 章章节页 | `chapter-N-title` | `toc-title-N` → `section-title` | 目录里的章节名放大成章节标题，像把这一行"展开讲" |
| 第 N 章章节页 → 本章第一个内容页 | `chapter-N-number`、`chapter-N-title` | `section-*` → `section-*` | 大号编号和标题缩成内容页标题上方的小标签 |

- 配对键按章节命名，不要所有章节共用一个键：相邻两页带同一个配对名时导出会要求声明配对，"01"会被强行变成"02"。
- 不是从目录进入的章节页（例如上一章内容页 → 下一章章节页），章节号和标题文字不同，不配对，让它们淡入淡出。
- 导航栏和标签不配对，每页保持完全相同的坐标和文字，放映时静止不动。
- 配对规则见 [`morph-recipes.md`](../../../../references/morph-recipes.md) §3.2（Persistent Clickable Nav）和 §3.3；用这套版式做好的 7 页示例见 [`morph_liquid_glass`](../../../../examples/morph_liquid_glass/README.md)，它的 `animations.json` 可以直接照抄改页名。

**对齐**：内容页和目录页从左上开始、左对齐；封面、章节页、结束页属于短焦点内容，在各自的框里居中。

## V. Page Roster

| File | Master | Layout key | PowerPoint picker name | Visual character | Reusable slots |
| --- | --- | --- | --- | --- | --- |
| `01_cover.svg` | Liquid Glass | cover | Cover | 玻璃导航（水滴停在第一个标签）+ 居中标题，标题下一条蓝色短条，作者和日期放在下方 | 标题（72，960×100）、副标题（28）、作者（22）、日期（20） |
| `02_toc.svg` | Liquid Glass | agenda | Agenda | 左侧大标题，右侧四行编号目录（Slide-local，可配对），行间细线 | 页面标题（56，440×150，可换行）、页码 |
| `03_chapter.svg` | Liquid Glass | section | Section Header | 水滴移到本章；居中大号章节号和章节标题（Slide-local） | 章节描述（26，800×80） |
| `04_content.svg` | Liquid Glass | content | Title and Content | 左上小章节标签（Slide-local）+ 页面标题，下方开放内容区 | 页面标题（40，1088×64）、内容对象（1088×392）、页码 |
| `05_ending.svg` | Liquid Glass | closing | Closing | 水滴在最后一个标签 + 居中结束语，下方一条蓝色短条 | 结束语（80）、联系方式（24，960×80） |

## VI. Assets

| File | Intended usage |
| --- | --- |
| `liquid_glass_wallpaper.jpg` | 母版壁纸，2560×1440，蓝青光晕集中在顶部 |
