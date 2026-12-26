---
name: joven-kb
description: 把灵感、现场观察或定稿长文写成能直接开机录的观点口播逐字稿，保留个人情绪与锋利判断；也支持审读口播留存卡点、对照实录稿沉淀作者真实语感。用于“写口播稿”“长文改口播”“审一下口播”“对比实录稿”。科普旁白转 joven-kepu。
---

# joven-kb：自媒体观点口播稿

让创作者拿到一份**提词器一开就能顺畅念完、前 3 秒留得住人**的观点口播逐字稿。终点是通过结构检查的本地口播母稿；后续做成配音解说视频交 `joven-explainer`，配视觉隐喻拼贴 B-roll 或拼贴短视频交 `joven-broll`，做视频封面交 `joven-cover`。

`$SK` 指本 skill 目录，`<vault>` 指知识库根目录。

## 读作者档案与实录样本

先读 [author-profile.md](author-profile.md)，并把样本清单里的**真实录制稿**整篇读完。口语节奏、短句呼吸感、口头禅与态度满度只能从实录样本里学，不能靠规则硬凑。

- **尚无 `author-profile.md` 时**：把 [author-profile.template.md](author-profile.template.md) 复制为 `author-profile.md` 提示用户补充；本轮仅按当前材料起稿，不杜撰个人背景。
- 同目录有 `local/` 时，优先读其中的个人同名参考文件。
- **定位知识库**：优先用户指定路径 → 向上查找 `.joven-obsidian.json` 或兼容的 `.ray-obsidian.json` → 兼容目录结构；无知识库时在当前工作区直接交付，需长期沉淀转 `joven-obsidian`。

## 四种工作模式

- **快速口播**（从灵感、热点观察、评论区槽点或实战案例直接起稿，无现成长文）：按 [fast-oral.md](references/fast-oral.md) 执行，全程只建一份 `fast-oral` 母稿，不套长文重流程。带人物故事或现场原声录音时走叙事型结构。
- **长文再分发**（输入为 `joven-writer` 定稿长文）：按 [article-repurpose.md](references/article-repurpose.md) 执行——**从母稿中只挑一个最适合短视频爆破的单一判断重排口语结构**，严禁把整篇长文逐段缩写成目录式流水账，并在 frontmatter 绑定 `source_draft` 与 `source_sha256`。
- **口播审读**（“审一下这篇口播哪里会划走”）：按 [script-review.md](references/script-review.md) 过传播四关（开头停顿钩子、中段推进、记忆锚点、转发冲动），只诊断“怎么说”不篡改事实；给出诊断后先问用户是否动手改。
- **录后对照沉淀**（用户发来实际录完的逐字稿或字幕）：按 [recording-feedback.md](references/recording-feedback.md) 原样封存实录稿（绝不再润色），将生成稿留作对照，把实录稿补入 `author-profile.md` 样本清单，让下一期口播更像本人。

> 若选题重在“把一件事、一个原理或一份新数据给观众讲明白，创作者个人观点不是主角”，转交 **`joven-kepu`**。

## 短视频口播七条铁律

1. **一条视频只打透一个中心判断**：观众刷完 90 秒只能记住一句话，贪多必滑走。
2. **真人在说话，有「我」有情绪**：带创作者亲历视角与干脆利落的态度，不写没有主语的公文建议稿。
3. **逐字稿只留能开口念的字**：正文严禁混入括号镜头提示、Markdown 列表编号或分镜备注（唯一例外是叙事型独立成行的 `【原声：……】`）；严禁免责自保话。
4. **立论支点动笔前查实**：支撑核心判断的那 1–2 个关键数字或事件先核对一手来源，站不住就换切口；录完才发现硬伤就全片作废。
5. **真经历优先于编故事**：先从对话、知识库与往期发布里找真实细节；未经档案明确许可绝不编造个人经历，许可下补充的细节在交付回复里明示。
6. **高留存节奏（[structure.md](references/structure.md) + [psychology-hooks-and-magnets.md](references/psychology-hooks-and-magnets.md)）**：第 1 句就用损失厌恶/反差对比/悬念环给 70 分反常识切口，每 20–30 秒用悬念接力或进度锚点给一个新信息增量，商单实测主动带出真实局限（Pratfall 出丑增信效应）；结尾砸完金句立刻收住，需沉淀私域时用与当期强绑定的 5 秒低摩擦诱饵（清单/提示词包/迷你 Skill）替代硬喊求三连。
7. **贴地气的可执行感**：站在目标观众真实处境里说话，给的建议要让人听完就能照做。

## 交付前校验

```bash
python3 $SK/scripts/oral_script_check.py <口播稿.md>                    # 快速口播
python3 $SK/scripts/oral_script_check.py <口播稿.md> --source <母稿.md>  # 长文再分发
```

脚本校验章节结构、是否混入括号/列表、以及母稿哈希指纹；随后建议对照 `../joven-humanize/references/chinese-ai-patterns.md` 清掉残留的中文 AI 模板腔（如“不是X而是Y”假对比、起跑式铺垫、空泛排比），通篇出声默念一遍，拗口长句当场拆短。

## 下游视频交接与交付

- **做 1.5–3 分钟配音知识解说片**：把母稿路径与中心判断交给 `joven-explainer`。
- **给开头 15 秒配 IP 痛点四格漫，或出配套小红书套卡/信息图**：交给 `joven-visual`（`comic` 模式的 `video-intro-painpoint` 预设 / `xhs-cards`）。
- **给金句配 5 秒视觉隐喻 B-roll 插片，或做 45–60 秒拼贴短视频**：交给 `joven-broll`。
- **做真人/大标题视频封面**：交给 `joven-cover`。
- **接商单或私域转化润色**：交给 `joven-humanize`（模式 B：三问闸门 + 七轮扫读）。
- 回复只用两三句话交清：稿件路径、中心判断、估算口播时长（以及任何补充细节提示）。
