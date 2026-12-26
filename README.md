<div align="center">

# JovenSkills

**专为自媒体与视频创作者打造的中文 AI Skills 全链路工作流**

*找跨平台热点 · 拆对标爆款 · 写深度长文/观点口播/科普旁白 · 出配音知识解说片 & 定格拼贴短视频 · 直出图文与真人视频封面 · 存公众号与 X 草稿箱 · 做周报数据复盘*

![License](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey)
[![Skills](https://img.shields.io/badge/Skills-13%20个%20(含%20%2Fjoven%20总控)-8b5cf6)](#六阶段-13-个-skill-全景目录)
[![Hosts](https://img.shields.io/badge/Antigravity%20·%20Claude%20Code%20·%20Codex%20·%20WorkBuddy-supported-6366f1)](#一键安装)

</div>

---

**JovenSkills** 是一套完全围绕**做自媒体、做视频**构建的端到端中文 AI Skills（共 **13** 个，剔除了一切非自媒体/非视频的杂项）。装入 Antigravity、Claude Code、Codex 或 WorkBuddy 后，Agent 可以从**前期热点雷达与对标账号拆解**出发，把一个灵感一路做成**深度长文、口播逐字稿、科普旁白、1.5–3 分钟配音知识解说视频、5–60 秒编辑拼贴 B-roll 短视频、多平台高点击率封面**，安全写入**微信公众号与 X Articles 草稿箱**，并在发布后完成**账号数据周报与爆款规律复盘**。

> **核心安全边界：所有线上平台动作最高只到「已回读核验的草稿箱」，绝不替你点发布或群发。**

---

## 一键安装

### 方式一：本地克隆 + 多宿主软链安装（推荐，支持 Antigravity / Claude Code / Codex）

```bash
git clone https://github.com/JackJoven/JovenSkills.git
cd JovenSkills
bash install.sh
```

- 如果本机之前装过旧版 `ray-*` / `Jackskills` / `Jack-skills` 软链，可加 `--clean-legacy` 一键清理旧软链并切到 `joven-*`：
  ```bash
  bash install.sh --clean-legacy
  ```
- 卸载软链：`bash install.sh --uninstall`

### 方式二：`npx skills` 安装

```bash
npx -y skills add JackJoven/JovenSkills -g --all
```

### 方式三：WorkBuddy 技能包导入

运行 `bash tools/build.sh`，将在 `dist/workbuddy/` 下生成全部 13 个 Skill 的独立 UTF-8 `.zip` 导入包，直接在 WorkBuddy「技能 → 上传技能」导入即可。

---

## 怎么用

平时不用背每个 Skill 的名字，直接把当前手上的素材或目标交给总入口 **`/joven`**：

```text
/joven 帮我查最近 7 天 AI 视频赛道的热门讨论和爆款视频，挑 3 个能拍的选题
/joven 帮我拆一下 @某对标博主 最近 30 条视频，看我一个人做解说号今天能抄哪 3 件事
/joven 我刚有个现场观察，直接写成一条 90 秒能开机录的观点口播稿
/joven 把这篇素材写成科普旁白，再做成 2 分钟竖屏配音解说视频 + 3:4 视频封面
/joven 给这句核心口播金句做一条 5 秒的纸片拼贴隐喻 B-roll 插片
/joven 把这个 idea 写成深度长文、出公众号和 5:2 X 封面，分别存进公众号和 X 草稿箱
/joven 这是我后台导出的近两周作品数据 CSV，帮我做周报复盘并定下周增/停/测动作
```

熟悉后也可以直接点名调用任意成员（如 `/joven-explainer`、`/joven-broll`、`/joven-cover`）。详见 [新手入门](docs/新手入门.md)。

---

## 六阶段 13 个 Skill 全景目录

```mermaid
flowchart LR
    subgraph S1["1. 选题与对标"]
        TREND["/joven-trend\n跨平台热点与视频选题"]
        BENCH["/joven-benchmark\n对标账号与爆款拆解"]
    end

    subgraph S2["2. 知识底座"]
        OBS["/joven-obsidian\n自媒体本地知识库"]
    end

    subgraph S3["3. 文案与脚本"]
        WRITER["/joven-writer\n深度长文 · 译介"]
        KB["/joven-kb\n观点口播逐字稿"]
        KEPU["/joven-kepu\n科普视频旁白稿"]
    end

    subgraph S4["4. 视频与封面制片"]
        EXPLAINER["/joven-explainer\n配音知识解说长/中片"]
        BROLL["/joven-broll\n拼贴 B-roll 与短视频"]
        COVER["/joven-cover\n文章封面 · 真人视频封面"]
    end

    subgraph S5["5. 多平台草稿箱"]
        WECHAT["/joven-wechat\n公众号预览与草稿"]
        XART["/joven-x-article\nX Articles 草稿"]
    end

    subgraph S6["6. 数据飞轮"]
        METRICS["/joven-metrics\n账号周报与爆款复盘"]
    end

    S1 --> S2 --> S3 --> S4 --> S5 --> S6
    S6 -.->|增/停/测反哺下周选题| S1
```

| 阶段 | Skill | 你给它 | 它交付什么 |
|---|---|---|---|
| **总控** | **`/joven`** | 任意创作处境，或明确终点 | 自动选当前最该做的一步，或按图文/视频双轨管线连续做到草稿/成片 |
| **1. 选题与对标** | `/joven-trend` | 话题 + 时间窗 | 跨抖音、视频号、B站、小红书、YouTube、X、Reddit 的热点证据与候选选题卡（内置 Grok 动态模型实时检索） |
| | `/joven-benchmark` | 对标自媒体账号或爆款视频 | 五重过滤劝退伪对标 + 五维解剖（人设/母题/前3秒钩子节奏/分发/变现）+ 🟢可抄机制 vs 🔴不可抄禀赋 + 今天能拍的 3 件事 |
| **2. 知识底座** | `/joven-obsidian` | 空目录或已有 Obsidian 库 | 自媒体灵感→选题→母稿→素材→发布复盘骨架（零覆盖旧笔记，向下兼容 `.ray-obsidian.json`） |
| **3. 文案与脚本** | `/joven-writer` | 灵感、调研、初稿或外文好文 | 有个人态度的手机端深度长文；或过「授权+署名」双门禁的译介稿 |
| | `/joven-kb` | 灵感观察，或定稿长文，或实录稿 | 单判断高留存观点口播稿；长文改视频口播；四关留存审读；实录稿对照沉淀个人语感 |
| | `/joven-kepu` | 事件、底层原理或新数据 | 讲解者视角的科普视频旁白稿（前三句具体反常 + 问题链 + 生活类比与可算数字 + 一手事实核查） |
| **4. 视频与封面** | `/joven-explainer` | 文章、口播母稿或科普母稿 | **1.5–3 分钟配音知识解说片**：真实画面与录屏优先、复刻音色配音、Whisper 逐字卡点、卡通主持人、HyperFrames 动态场景与成片音画硬检 |
| | `/joven-broll` | 一句口播金句，或短视频选题 | **5 秒编辑隐喻定格拼贴 B-roll 插片**（可嵌入真人口播或解说片），或 **45–60 秒完整拼贴讲解短视频**（内置 14 条叙事弧 + 三道成本闸门） |
| | `/joven-cover` | 定稿长文或视频成片 | 公众号 / X / 5:2 X Article 直出中文封面；3:4 / 9:16 / 16:9 真人照片+大标题视频封面（支持局部无损改字换人） |
| **5. 平台草稿** | `/joven-wechat` | 定稿长文 + 公众号封面 | 三套手机端富文本主题预览，确认授权后更新原草稿并强制 UTF-8 全文回读核验 |
| | `/joven-x-article` | 定稿长文 + 5:2 封面 | 写入 X Articles 草稿箱，恢复原生表格、富文本与插图，Preview 校验并回写草稿指纹 |
| **6. 数据复盘** | `/joven-metrics` | X 账号，或各视频/图文平台导出表/截图 | 周环比与中位数大盘、Top/遗珠/Bottom 作品诊断、过样本门槛的五维归因规律、下周「增 / 停 / 测」3 项动作 |

---

## 个性化作者档案（`author-profile.md`）

仓库中所有 `SKILL.md` 与 `references/` 均保持通用方法论，不写死任何人的私人口味。与创作者本人绑定的设定放在各 Skill 目录的 `author-profile.md` 中（已加入 `.gitignore`，永不随 git 提交）：

| 模块 | `author-profile.md` 存放内容 |
|---|---|
| `joven-writer` / `joven-kb` / `joven-kepu` | 创作者身份、目标受众、观点满度、允许 AI 补充的边界、真实历史代表作样本路径 |
| `joven-cover` | 个人品牌色板、禁用色相、真人出镜照片授权与默认画幅 |
| `joven-explainer` | IP 签名幕配色（`joven-ip` / `joven-ip-dark`）、默认复刻音色、左下角卡通主持人开关与默认画幅 |

首次使用时将同目录的 `author-profile.template.md` 复制为 `author-profile.md` 按需填写即可；如需覆盖某份 `references/` 参考文档，在对应 Skill 下建 `local/` 放入同名文件即可优先加载。

**平滑向下兼容**：如果你本机已有旧版 `.ray-obsidian.json` 知识库、`~/.config/ray-explainer` 复刻音色/形象或 `ray-*` 公众号排版主题，`JovenSkills` 会自动无缝识别读取，无需重新配置。

---

## 铁律与安全边界

1. **绝不越权发布**：一切线上动作最高停在**已验证草稿**；“推送”“同步”“走完整流程”均不会触发公开发布或群发。
2. **绝不破坏存量资产**：知识库已有笔记不覆盖、不移动；线上已有草稿 ID / URL 优先原地更新，绝不制造重复草稿。
3. **高成本动作前置闸门**：解说视频的旁白与分镜确认、数字人大机位报价、拼贴视频的隐喻→静帧→视频三级闸门，均在花钱生成前把关。
4. **真源数据零编造**：热点调研通道失败如实标 `unavailable`/`degraded`；账号周报缺数据如实留空走 CSV/截图降级；未经授权绝不把他人文章洗成原创。

---

## 文档导航

- [新手入门与常用指令](docs/新手入门.md)
- [六阶段 Skill 衔接关系图](docs/skill-link-map.md)
- [自媒体图文与视频双轨生产管线](skills/joven/references/content-pipeline.md)
- [架构设计与两库合并重构说明](docs/架构与重构说明.md)
- [本地内容知识库目录规范](skills/joven-obsidian/references/vault-schema.md)

## 构建与自检

```bash
bash tools/build.sh
```

自动检查全部 13 个 Skill 的 `SKILL.md` frontmatter 一致性、`description` 长度上限（≤200 字），并构建 `dist/skills/` 与 `dist/workbuddy/` 导入包。

## 许可与致谢

本项目遵循 [CC BY-NC 4.0](LICENSE) 协议，由 [JackJoven](https://github.com/JackJoven) 面向自媒体与视频创作场景深度整合重构；上游基础方法论致谢 [imraywang/rayskills](https://github.com/imraywang/rayskills) 与 [imraywang/ray-skills](https://github.com/imraywang/ray-skills)，内置第三方 MIT/开源组件（Punk 封面风格库、`gbro-collage-broll` 拼贴管线、思源黑体 WebFont 等）各自保留原版权与许可证，详见根目录 `LICENSE` 及各子目录 `NOTICE.md`。
