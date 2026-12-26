---
name: joven-visual
description: 自媒体高审美视觉卡片与图解引擎：一键产出小红书 1–10 张系列套卡（含瑞士网格零错字卡片）、角色一致的知识条漫与开场 15 秒痛点四格漫、21×22 高密度信息大图及双主题离线 SVG 架构流程图。触发：/joven-visual。
---

# joven-visual：自媒体视觉套卡、知识漫画、信息图与 SVG 图解引擎

把抽象观点、深度长文或技术机制一键压成**信息流里一眼收藏、视频前 15 秒留住人、图文配图零廉价感**的视觉资产。本 Skill 收纳了四大互补视觉模式，与专注主封面的 `joven-cover`、专注拼贴视频的 `joven-broll` 分工清晰、无缝协同。

`$SK` 指本 skill 目录，`<vault>` 指知识库根目录。

## 四大视觉模式路由

| 模式 | 适用场景 | 产物形态 | 详细规范 |
|---|---|---|---|
| **`xhs-cards`（小红书套卡）** | 小红书 / 小绿书 / 公众号贴图 **1–10 张系列知识卡**；一鱼多吃图文二次分发 | ① AI 插画系列套卡（首图 `--ref` 锁风格）<br>② **瑞士国际主义网格 HTML→PNG 零错字卡**（高密度干货/代码表首选） | [references/xhs-cards.md](references/xhs-cards.md) |
| **`comic`（知识漫画 / 开场痛点漫）** | 科普/人物故事知识条漫、概念故事四格漫，以及 **Xilo 式视频前 15 秒 IP 痛点开场四格漫** | `characters/characters.png` 角色定妆表 + 逐页/逐格高一致性 PNG（支持 9:16 / 16:9 / 3:4 直喂剪辑轨） | [references/knowledge-comic.md](references/knowledge-comic.md) |
| **`infographic`（信息大图）** | 单张高密度信息图、原理全景拆解图、A vs B 对比海报、时间线汇总图 | 21 种信息布局 × 22 种视觉风格直出 PNG（如 `dense-modules` + `pop-laboratory`） | [references/infographic-matrix.md](references/infographic-matrix.md) |
| **`diagram`（双主题 SVG 架构图）** | 技术架构图、流程图、时序图、状态机、思维导图、ER/组织图 | 零外链离线 `*.svg`（深/浅/自定义品牌主题一键切换）+ 可选 `@2x` PNG | [references/svg-diagram.md](references/svg-diagram.md) |

> **怎么选**：要主封面（公众号/X/5:2/3:4/9:16 真人照片大字封面）→ 转 `joven-cover`；要 5 秒定格纸片拼贴 B-roll 视频 → 转 `joven-broll`；要精确零错字的技术框架/流程图 → 选 **`diagram`** 或 **`xhs-cards` 瑞士网格模式**。

## 贯穿四模式的共同铁律

1. **批量生图先确认再扣费**：凡需调用生图模型出多张图（`xhs-cards` AI 模式、`comic`、`infographic`），默认先展示大纲 / 风格×布局×配色 / 张数 / 画幅与预估后端，等用户确认再出图；仅当用户当轮明示“直接生成 / 不用确认 / `--yes`”时跳过确认并回显默认参数。
2. **提示词落盘可复现（硬门禁）**：每张位图生成前，必须把完整最终提示词写入 `prompts/NN-{type}-{slug}.md`，严禁裸发无记录请求。
3. **合规生图后端（零逆向爬虫）**：按以下顺序解析可用后端（与 `joven-cover` 保持一致）：
   - 用户当轮指定后端；
   - `OPENAI_API_KEY` / `GEMINI_API_KEY` 官方 API（优先）；
   - 本机已登录的 Codex CLI 图像生成能力；
   - 运行时原生生图工具。
   - **严禁使用任何逆向网页 Cookie / Session 爬虫式生图脚本。**
4. **位图禁粗暴补字**：AI 生成的套卡、漫画或信息图出现错别字时，**严禁用 Pillow/ImageMagick 硬贴矩形底框盖字**——应修正提示词重生成（保留旧版作 `-backup`），或切换至 **瑞士网格 HTML→PNG / SVG Diagram** 确定性排版模式。
5. **脱敏红线**：把源码、笔记或数据喂给提示词前，强制剔除任何 API Key、Token、内网地址、邮箱与真实客户隐私数据；统计数字与原话须原样保留，不得擅自编造。

## 默认落盘路径

- 检测到知识库（`.joven-obsidian.json` 或兼容 `.ray-obsidian.json`）：
  `<vault>/60-素材/10-图片/20-视觉图卡/<YYYY-MM-DD-主题>/`
- 未检测到知识库：
  `./visual-output/<YYYY-MM-DD-主题>/`

覆盖任意已有文件（原稿、大纲、提示词、图片）前，先重命名为 `<原名>-backup-YYYYMMDD-HHMMSS.<后缀>` 留档。

## 下游衔接

- `xhs-cards` / `infographic` 成品 → 直接发小红书/小绿书，或插回 `joven-wechat` / `joven-x-article` 长文正文；
- `comic`（`video-intro-painpoint` 预设）成品 → 逐格导入 ChatCut 桌面端或 `joven-explainer` 前 15 秒作为痛点开场；
- `diagram` 离线 SVG / `@2x` PNG → 插入公众号/X 技术长文，或作为高清分层元素叠加进 `joven-explainer` 场景。

## 参考资料

- [小红书套卡与瑞士国际主义网格规范](references/xhs-cards.md)
- [知识条漫与开场 15 秒 IP 痛点漫规范](references/knowledge-comic.md)
- [21×22 信息大图组合矩阵与脱敏规范](references/infographic-matrix.md)
- [双主题离线 SVG 架构/流程图设计系统](references/svg-diagram.md)
- 开源致谢与 MIT 许可声明：[NOTICE.md](NOTICE.md)
