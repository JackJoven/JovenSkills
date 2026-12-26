# 自媒体图文与视频双轨生产管线

用于用户明确给出创作终点（如“把这个灵感做成文章和封面并存进公众号与 X 草稿箱”“查一下这个热点并一路做成 2 分钟竖屏解说视频 + 封面”“把这篇长文同时改成口播并做成拼贴短视频”）时。管线的终点固定为**已验证的本地成片或线上草稿箱**，绝不包含公开发布。

除以下五类关口必须由创作者确认外，其余阶段自动衔接、连续执行：
1. 无法查实的事实边界或个人经历编补；
2. 文章/视频的核心单一判断；
3. 视频分镜与高成本生成闸门（`joven-explainer` 的分镜/大机位报价、`joven-broll` 的三道成本闸门——除非用户明确说“直接跑完不用停”）；
4. 真人出镜照片或复刻音色授权；
5. 线上平台登录与 `draft_write` 草稿箱写入确认。

---

## 双轨全景图

```mermaid
flowchart LR
    TREND["joven-trend\n热点与视频选题"] --> OBS["joven-obsidian\n本地知识库底座"]
    BENCH["joven-benchmark\n对标账号拆解"] --> OBS
    OBS --> WRITER["joven-writer\n深度长文 · 译介"]
    OBS --> KB["joven-kb\n观点口播稿"]
    OBS --> KEPU["joven-kepu\n科普讲解稿"]

    WRITER --> HUMANIZE["joven-humanize\n去 AI 味 · 七轮转化精修"]
    KB --> HUMANIZE
    KEPU --> HUMANIZE

    %% 图文与图卡轨
    HUMANIZE --> COVER_ART["joven-cover\n文章多尺寸封面"]
    COVER_ART --> WECHAT["joven-wechat\n公众号预览与草稿"]
    COVER_ART --> XART["joven-x-article\nX Articles 草稿"]
    WRITER --> VISUAL["joven-visual\n小红书套卡 · 痛点漫 · 信息图 · SVG"]
    VISUAL -.->|图文配图与二次分发| WECHAT

    %% 视频轨（一鱼多吃）
    WRITER -->|重选单一判断| KB
    VISUAL -.->|开场15s痛点漫/SVG元素| EXPLAINER
    KB --> EXPLAINER["joven-explainer\n配音解说片 / 仓库发布短片"]
    KEPU --> EXPLAINER
    KB --> BROLL["joven-broll\n拼贴短视频 / 5s B-roll"]
    KEPU --> BROLL
    BROLL -.->|抽象隐喻插片| EXPLAINER
    EXPLAINER --> COVER_VID["joven-cover\n真人/大字视频封面"]
    BROLL --> COVER_VID

    %% 复盘回流
    WECHAT -.-> METRICS["joven-metrics\n账号数据周报与复盘"]
    XART -.-> METRICS
    COVER_VID -.-> METRICS
    METRICS -.->|增/停/测回流选题| OBS
```

---

## 轨道 A：深度图文与多平台草稿管线

### 0. 前置选题与知识库准备（按需）
- 需要近期跨平台热度与真实帖子/视频证据时，先跑 `joven-trend`，将带链接与日期的结论落入调研笔记。
- 用户要求长期沉淀但尚无兼容知识库时，调用 `joven-obsidian` 检查并增量初始化（同时兼容 `.joven-obsidian.json` 与 `.ray-obsidian.json`），已有文件零覆盖、零移动，状态必须为 `ready`。

### 1. `joven-writer`：从素材到可浏览深度长文
- 读 `author-profile.md` 与真实样本，先锁定目标读者、读完收获与**一句话核心判断**。
- 一人从头写到尾，不拼盘、正文不留自保话；使用具体二级标题做手机阅读锚点，关键判断整句加粗，段落间无多余空行。
- **质量与去 AI 精修**：过 `article_check.py` 与 `joven-humanize`（31 条中文去 AI 味检查；商单/推广稿加跑三问闸门与七轮扫读）。
- **多形态图卡延伸**：如需同步分发小红书或补技术原理图，直接将定稿交 `joven-visual` 产出 1–10 张套卡（AI 插画链或瑞士网格零错字卡）、高密度信息大图或双主题离线 SVG 架构图。
- 若为他人文章译介（`kind: translation` / `repost`），先过授权与署名两道门：`source_permission` 未达 `granted` 或 `open-license` 时，整条管线在本地产物处停下，不进任何线上后台。

### 2. `joven-cover`（文章封面模式）：从核心判断到多平台直出封面
- 输入完整定稿、成稿包与核心冲突句（绝不只传标题）。
- 设计一句话视觉隐喻 + 选定一种 Punk 风格 + 读取 `author-profile.md` 品牌色，写三层不重复文案（主标题 2–8 字 / 副标题 / 硬事实小字）。
- 按需并行直出公众号（`wechat`）、普通 X（`x`）、5:2 X Article（`x-article`）各自比例成品（绝不裁切拉伸同一张图），逐字验收中文与缩略图可读性。

### 3. `joven-wechat`：公众号手机预览与草稿回读（按需）
- 选定主题（`joven-judgment` / `joven-method` / `joven-deepread`，兼容 `ray-*`），生成正文 HTML 与带复制按钮的手机预览。
- 过 `prepare_article.py` 本地交付门（零空段落、零英文拆词、署名策略符合要求）。
- 仅当本轮授权达 `draft_write` 且用户确认预览后，上传正文图片至 `mmbiz.qpic.cn`，优先 `update` 原 `wechat_draft_media_id`，强制 UTF-8 全文回读比对，回写 `wechat_draft_status: draft`。

### 4. `joven-x-article`：X Articles 富文本草稿与核验（按需）
- 跑 `prepare_article.py` 生成富文本/纯文本交付包、精确块数期望值与原生表格/图片插入清单，校验 5:2 封面比例。
- 仅当本轮授权达 `draft_write` 时，通过已登录浏览器优先打开已有 `x_article_draft_url` 或在 Drafts 查重，上传 5:2 封面、富文本粘贴正文、逐张插入原生表格与图片、核对 `Preview` 与 `Last saved` 状态，回写 `x_article_status: draft` 与内容指纹。绝不点击 `Publish`。

---

## 轨道 B：自媒体视频生产管线（解说长片 & 拼贴短片）

### 1. 脚本母稿关：`joven-kb`（观点口播）或 `joven-kepu`（科普讲解）
- **观点出镜/个人 IP 口播**走 `joven-kb`：一条视频只承载**一个中心判断**，立论事实先核实，正文只放能直接开口念的句子（除 `【原声：……】` 外零括号提示、零列表、零自保话）；若是长文再分发，必须绑定 `source_draft` 与 `source_sha256` 并重选适合视频切口的判断。
- **事件/原理/数据科普**走 `joven-kepu`：站在讲解者视角，开头三句抛具体反常，用观众问题层层推进，核心原理配“一个生活类比 + 一个算得出来的数”，所有事实核对一手出处并记入「素材与来源」。
- 交付前必须通过 `joven-kb/scripts/oral_script_check.py` 结构检查，并通篇默念顺口。

### 2A. 配音知识解说片：`joven-explainer`（1.5–3 分钟主力视频）
- **环境与取材先行**：跑 `check_setup.sh`；新闻/人物/工具类选题**先下载真实视频、录屏与官网原件截图并看过截帧，再写 `STORYBOARD.md` 分镜**（真实动态画面优先，默认全屏 `.fullshot` 或手持设备 `.bandshot`）。
- **两道免费确认关**：旁白稿关 → 分镜表关（同时询问是否需要付费大机位手势视频）。
- **配音与逐字卡点**：`tts.py`（MiniMax / ElevenLabs / Gemini / VoxCPM 复刻音色）→ `qa_tts.py` 双重 Whisper 转写校对（`bad: 0` 放行，生成词级绝对时间戳）→ `check_numbers.py` 拦截年份编号误读 → 原声切片插入 `splice_clips.py`。
- **主持人与 HyperFrames 渲染**：`host.py` 免费生成左下角卡通口型图层；搭建 `hf/` 骨架（内置 `assets/fonts/NotoSansSC` 字体），按 `window.BEATS` 锚点驱动场景与音效，混入配乐包络。
- **成片硬检**：`npx hyperframes check`（0 错误）→ `cap_sheet.py` 逐字幕落定帧目视检查 → 渲染 MP4 → `fit_loudness.py`（-21 LUFS）→ `qa_video.py` & `audio_check.py` 音画双检 → 超 30MB 导出手机版 → `publish.py` 归档回母稿。

### 2B. 编辑隐喻拼贴 B-roll / 短视频：`joven-broll`（5 秒插片或 45–60 秒短片）
- **单句 B-roll 插片模式**：为真人口播或 `joven-explainer` 中的抽象金句定制 5 秒半调纸片定格组装画面。严格按成本递增过三道闸门：Gate 1 视觉隐喻（≤4 组物件）→ Gate 2 Gemini 静帧（禁字防假字 + `--style-ref` 锁风格）→ Gate 3 实测采样底色防跳色 + 首尾帧视频生成（Gemini Omni / fal 可灵 O3 / Seedance 2.0）+ `qa_video.sh` 纯净度与还原度评分。
- **45–60 秒完整拼贴短片模式**：从 14 条视频叙事弧（`narrative-arcs.md`）选结构拆 8–10 个 beat 写入 `beats.json` → 主题预设 bake-off → 刚体滑入镜头分流至 `hyperframes` 压减 70% 成本、有机形变镜头走视频模型 → 角色分级 `atempo` 变速旁白 + 安全区圆角字幕 → `assemble.py` 一键合成成片。

### 3. `joven-cover`（视频封面模式）：高点击率视频封面
- 依据 `references/video-cover.md`，默认生成 3:4（小红书/视频号友好），按需生成 9:16（抖音竖屏）或 16:9（B站/YouTube 横屏）。
- 支持作者授权真人出镜照片 + 强冲击大字标题直出；构图满意但需微调时优先走 `--edit` 局部编辑、`--ref` 无损换人或 `erase_text.py` 擦字，不轻易推翻重抽。

---

## 闭环回流：发后归档与 `joven-metrics` 周报复盘

1. **创作者自行在平台点击发布后**：
   - 将公开链接与发布时间记回正式稿 frontmatter 与 `40-发布/` 反馈卡，回答回流三问（沉淀可复用知识卡至 `20-知识/`、更新已用角度与候选选题状态）。
2. **每周数据复盘（`joven-metrics`）**：
   - 拉取 X 实时推文指标，或读取抖音/视频号/B站/小红书/YouTube 导出的视频/图文表现数据（曝光、完播率/3秒留存、互动率、赞播比、收藏率、净增粉）。
   - 严守真源铁律（缺数据走 CSV/截图降级并明示，绝不编数）与最小样本门槛（同桶 ≥3 条才归因规律，孤例爆款进“待验证假设”）。
   - 输出下周可执行、可验收的「增 / 停 / 测」3 项动作，直接反哺下一轮 `joven-trend` 选题与 `joven-kb` / `joven-writer` 创作。
