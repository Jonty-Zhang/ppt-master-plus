# Liquid Glass 平滑切换示例（`morph_liquid_glass`）

用 [`liquid_glass`](../../templates/decks/liquid_glass/templates/design_spec.md) 牌组模板的版式做的 7 页示例，演示三件事：

- 顶部玻璃导航栏里，当前章节的玻璃水滴跟着章节滑动；
- 目录里的一行（编号和章节名）放大成章节页的大标题，像把这一行"展开讲"；
- 章节页的大标题再缩成内容页标题上方的小章节标签。

## 页面

| 页 | 页型 | 玻璃水滴 | 章节标记 |
| --- | --- | --- | --- |
| `01_cover` | 封面 | 目录 | — |
| `02_toc` | 目录 | 目录 | 四行目录 01–04 |
| `03_background` | 章节 | 背景 | 居中大号"01 背景" |
| `04_feedback` | 内容 | 背景 | 标题上方小号"01 背景" |
| `05_solution` | 章节 | 方案 | 居中大号"02 方案" |
| `06_changes` | 内容 | 方案 | 标题上方小号"02 方案" |
| `07_ending` | 结束 | 展望（跨过"成果"一格） | — |

## 配对

`animations.json` 里每页都用按对象的 `morph` 切换，时长 0.7 秒：

- 每一页：`nav-pill` → `nav-pill`；
- `02_toc` → `03_background`：`chapter-1-number`（`toc-number-1` → `section-number`）和 `chapter-1-title`（`toc-title-1` → `section-title`）；
- `03_background` → `04_feedback`：`chapter-1-number`、`chapter-1-title`（`section-*` → `section-*`）；
- `05_solution` → `06_changes`：`chapter-2-number`、`chapter-2-title`。

配对键按章节命名，所以 `04_feedback` 和 `05_solution` 上的章节标记名字不同，不会被强制配对；01 和 02 文字不同，由切换淡入淡出。导航栏 `nav-bar` 和标签 `nav-tab-*` 不配对，每页坐标和文字完全相同，放映时静止。标签外包 `<a href="#slide-N">`，点击跳到对应章节（"成果"在示例里没有页面，不加链接）。

## 字体与背景

全宋体：标题、编号用思源宋体 Heavy，正文用思源宋体 Medium，Windows 上没有预装，交付时要嵌入字体。背景是 `images/liquid_glass_wallpaper.jpg`，和模板母版用的是同一张。

## 导出

```bash
python3 skills/ppt-master/scripts/svg_quality_checker.py skills/ppt-master/examples/morph_liquid_glass --quick-generate --canonical-authoring --stage final --json
python3 skills/ppt-master/scripts/svg_to_pptx.py skills/ppt-master/examples/morph_liquid_glass --quick-generate --no-notes
```

## 验证情况

- 质量检查和导出后检查：**通过**（字体不是 PowerPoint 自带字体的提示属于预期，靠嵌入解决）。
- PPTX 结构：7 页都带 `morph` 切换，配对名称和帧位置与上面一致。
- 在 WPS 或 PowerPoint 里实际放映：**未验证**。章节名从 28px 放大到 56px、再缩到 22px 时文字怎样过渡，要实际放映才能确认。

示例里的产品和数字只用来演示版式，不是真实数据。
