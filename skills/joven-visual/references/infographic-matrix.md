# 21×22 高密度信息大图规范与组合矩阵

> 改编自 MIT 协议开源项目 `JimLiu/baoyu-skills`（`baoyu-infographic`）。

生成信息大图时，**信息结构（Layout，21 种）× 视觉风格（Style，22 种）** 两个维度完全解耦，可任意自由组合。

## 一、核心原则（严格执行）

1. **原文数据原样保真（Verbatim Fidelity）**：所有统计数字、年份、百分比、专有名词、引语逐字照搬来源，绝不自行四舍五入、编造估算或篡改口径。
2. **强制脱敏红线**：在写入 `structured-content.md` 与 `prompts/infographic.md` 前，彻底剔除任何 API Key、Token、Cookie、密码、内网 URL 或真实用户隐私信息。
3. **先定结构化清单再写提示词**：先产出 `analysis.md` → `structured-content.md`（明确学习目标、模块标题、视觉元素、精确数字）→ 给用户 3–5 组 `layout × style` 推荐并确认画幅/语言 → 落盘 `prompts/infographic.md` → 出图。
4. **位图禁粗暴补字**：若生成图内出现错字或糊字，修改提示词并重出到新文件名对比（旧图保留 `-backup`），绝不用代码在位图上贴块改字。

---

## 二、21 种信息布局（Layout）

| 布局 ID | 最适合信息结构 |
|---|---|
| `bento-grid`（默认） | 多主题总览、模块拼盘 |
| `dense-modules` | **高密度干货大图、一页速查手册**（小红书高收藏神器） |
| `linear-progression` | 时间线、演进史、分步教程 |
| `binary-comparison` | A vs B、改前/改后、优缺点对决 |
| `comparison-matrix` | 多对象 × 多维度横评矩阵 |
| `hierarchical-layers` | 金字塔、分层架构、优先级 |
| `tree-branching` | 分类树、知识谱系 |
| `hub-spoke` | 一个核心概念辐射多个关联要素 |
| `structural-breakdown` | 拆解爆炸图、内部结构剖面 |
| `iceberg` | 冰山模型（表象 vs 底层原因） |
| `bridge` | 问题 → 方案桥梁 |
| `funnel` | 转化漏斗、筛选过滤 |
| `isometric-map` | 空间关系、生态地图 |
| `dashboard` | KPI、指标看板 |
| `periodic-table` | 大量同级条目分类收藏表 |
| `comic-strip` | 叙事序列、剧情科普 |
| `story-mountain` | 故事张力曲线、冲突弧线 |
| `jigsaw` | 拼图互锁关系 |
| `venn-diagram` | 概念交集与重叠区 |
| `winding-roadmap` | 成长路线、里程碑弯路 |
| `circular-flow` | 闭环飞轮、周期循环 |

---

## 三、22 种视觉风格（Style）

| 风格 ID | 视觉语言 |
|---|---|
| `craft-handmade`（默认） | 手绘纸艺质感、温暖清晰 |
| `claymation` | 3D 黏土定格风 |
| `kawaii` | 日系可爱柔粉 |
| `storybook-watercolor` | 柔和绘本水彩 |
| `chalkboard` | 黑板粉笔课堂 |
| `cyberpunk-neon` | 赛博霓虹科技感 |
| `bold-graphic` | 美漫粗线 + 半调网点 |
| `aged-academia` | 复古科学档案、羊皮棕 |
| `corporate-memphis` | 扁平商务矢量、明快配色 |
| `technical-schematic` | 工程蓝图、精密CAD线稿 |
| `origami` | 几何折纸风 |
| `pixel-art` | 复古 8-bit 像素 |
| `ui-wireframe` | 灰阶 UI 线框原型 |
| `subway-map` | 地铁线路拓扑图 |
| `ikea-manual` | 宜家极简说明书线稿 |
| `knolling` | 强迫症平铺陈列摄影感 |
| `lego-brick` | 积木拼搭风 |
| `pop-laboratory` | 蓝图坐标网格 + 实验室精密感 |
| `morandi-journal` | 莫兰迪温润手账涂鸦风 |
| `retro-pop-grid` | 70 年代复古波普 + 瑞士网格粗描边 |
| `hand-drawn-edu` | 马卡龙粉彩 + 手绘抖动线火柴人科普 |
| `retro-popup-pop` | 复古弹窗拼贴 + 高饱和平涂色 |

---

## 四、高频场景一键推荐表

| 创作内容 | 推荐 `layout × style` | 默认画幅 |
|---|---|---|
| **小红书高密度一页速查卡** | `dense-modules` + `morandi-journal` / `pop-laboratory` / `retro-pop-grid` | `3:4` 或 `9:16` 竖版 |
| **AI 工具 / 产品对比横评** | `binary-comparison` / `comparison-matrix` + `corporate-memphis` | `16:9` 或 `3:4` |
| **底层技术原理拆解** | `structural-breakdown` + `technical-schematic` | `16:9` |
| **历史时间线 / 行业演进** | `linear-progression` + `aged-academia` / `craft-handmade` | `16:9` |
| **分步操作教程** | `linear-progression` + `ikea-manual` / `hand-drawn-edu` | `9:16` 或 `3:4` |
| **内容/商业增长飞轮** | `circular-flow` + `hand-drawn-edu` / `craft-handmade` | `1:1` 或 `16:9` |
| **干货知识大盘点** | `bento-grid` + `chalkboard` / `craft-handmade` | `16:9` 或 `3:4` |
| **核心概念与分支** | `hub-spoke` + `hand-drawn-edu` | `16:9` |
