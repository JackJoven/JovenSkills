# JovenSkills 六阶段衔接关系图

`/joven` 是总控入口：单步处境精准路由到一个成员 Skill；给出明确终点时，按 [自媒体图文与视频双轨生产管线](../skills/joven/references/content-pipeline.md) 连续推进并严格停在已核验的本地成片或线上草稿箱。

```mermaid
flowchart TD
    JOVEN(["/joven 总控路由"])

    subgraph DISCOVER["🔍 阶段一：选题雷达与对标拆解"]
        TREND["/joven-trend\n跨平台热点与爆款视频调研"]
        BENCH["/joven-benchmark\n对标账号与爆款视频拆解"]
    end

    subgraph VAULT["🗂️ 阶段二：本地知识库底座"]
        OBSIDIAN["/joven-obsidian\n自媒体知识库骨架"]
    end

    subgraph SCRIPT["✍️ 阶段三：文案、脚本与去 AI 精修"]
        WRITER["/joven-writer\n深度长文 · 授权译介"]
        KB["/joven-kb\n观点口播 · 心理钩子 · 审读"]
        KEPU["/joven-kepu\n科普讲解视频旁白"]
        HUMANIZE["/joven-humanize\n31条去AI味 · 七轮转化精修"]
    end

    subgraph VIDEO_VISUAL["🎬 阶段四：视频制片、封面与图卡"]
        EXPLAINER["/joven-explainer\n解说片 · 仓库发布短片"]
        BROLL["/joven-broll\n5s 隐喻 B-roll · 45-60s 拼贴短片"]
        VISUAL["/joven-visual\n小红书套卡 · 痛点漫 · 信息图 · SVG"]
        COVER["/joven-cover\n多平台文章封面 · 真人视频封面"]
    end

    subgraph DRAFT["📦 阶段五：多平台草稿箱交付"]
        WECHAT["/joven-wechat\n公众号手机预览与草稿回读"]
        XARTICLE["/joven-x-article\nX Articles 富文本草稿"]
    end

    subgraph LOOP["📈 阶段六：数据飞轮回流"]
        METRICS["/joven-metrics\n账号数据周报与增/停/测归因"]
    end

    JOVEN --> DISCOVER
    JOVEN --> VAULT
    JOVEN --> SCRIPT
    JOVEN --> VIDEO_VISUAL
    JOVEN --> DRAFT
    JOVEN --> LOOP

    TREND -->|带直链与日期的选题卡| WRITER
    TREND -->|热点切口与反常钩子| KB
    TREND -->|近期事件与一手事实线索| KEPU
    BENCH -->|可抄钩子公式与母题动作| KB
    BENCH -->|差异化选题与结构| KEPU

    OBSIDIAN -->|成稿包与长期知识预检| WRITER
    OBSIDIAN -->|快速口播母稿模板| KB
    OBSIDIAN -->|知识预检与母稿模板| KEPU

    WRITER -->|定稿正文与核心冲突句| COVER
    WRITER -->|唯一母稿真源重选单判断| KB
    WRITER -.->|去AI味/商单精修| HUMANIZE
    WRITER -.->|小红书套卡/信息图/SVG| VISUAL
    KB -.->|去AI味/商单精修| HUMANIZE
    KEPU -.->|去AI味检查| HUMANIZE

    KB -->|口播母稿与中心判断| EXPLAINER
    KEPU -->|科普母稿与中心机制| EXPLAINER
    KB -->|口播金句或选题| BROLL
    KEPU -->|科普选题拆 8-10 beat| BROLL
    BROLL -.->|5s 无声隐喻插片嵌入| EXPLAINER
    VISUAL -.->|15s 痛点四格漫 / SVG 图解| EXPLAINER

    EXPLAINER -->|成片与封面文案切口| COVER
    BROLL -->|短片成片| COVER

    COVER -->|公众号专属封面| WECHAT
    COVER -->|5:2 Article 封面| XARTICLE

    WECHAT -.->|发布后数据表现| METRICS
    XARTICLE -.->|发布后推文与长文表现| METRICS
    COVER -.->|视频 CTR / 完播 / 收藏表现| METRICS
    METRICS -.->|归因反馈卡与下周增/停/测| OBSIDIAN
```

## 核心衔接契约

1. **找题与拆号前置**：动笔或开拍前不确定切口时，先用 `joven-trend` 拿近 N 天真实讨论与热门视频直链，或用 `joven-benchmark` 拆对标账号起号期爆款的前 3 秒钩子与结构，拒绝闭门造车。
2. **一鱼多吃不缩水**：`joven-writer` 定稿长文既是图文分发的母稿，也是短视频再分发的唯一事实源——转视频时交给 `joven-kb` 只挑**一个**最适合视频爆破的判断重排口语节奏（绑定 `source_sha256`），绝不写成整篇长文的压缩摘要。
3. **双视频引擎互补**：
   - 靠真实录屏、新闻影像、采访原声和严密时间轴撑场的中长内容 → `joven-explainer`；
   - 抽象概念缺画面需 5 秒视觉隐喻插片，或做 45–60 秒高审美纸片定格拼贴短片 → `joven-broll`。
4. **封面按平台比例独立直出**：`joven-cover` 绝不把同一张图裁切拉伸应付多平台；公众号、X、5:2 X Article 与 3:4 / 9:16 / 16:9 视频封面各走独立构图与缩略图验收。
5. **草稿箱封顶 + 数据回流闭环**：`joven-wechat` 与 `joven-x-article` 最高执行到回读核验无误的后台草稿；创作者人工发布后，每周通过 `joven-metrics` 复盘真实留存与互动中位数，沉淀至 `40-发布/00-内容反馈/` 驱动下一周创作。
