---
name: joven-wechat
description: 把定稿长文排成手机端高质感微信公众号富文本并生成预览；获本轮明确授权后写入或更新公众号草稿箱并强制 UTF-8 全文回读核验。用于“公众号排版”“存微信草稿箱”“更新公众号草稿”。永不自动群发或发布。触发：/joven-wechat。
---

# joven-wechat：微信公众号排版与草稿箱交付

把通过检查的定稿长文安全送进微信公众号草稿箱，严格执行**两道独立门**：第一道门确认本地手机端排版预览；第二道门在本轮明确 `draft_write` 授权下写入/更新线上草稿，并强制执行 **UTF-8 全文回读逐块比对**（绝不把 HTTP 200 当成功）。终点是验证无误的后台草稿，永不调用任何群发或 `freepublish/*` 发布接口。

`$SK` 指本 skill 目录。

## 第一步：判定本轮授权级别

只依据用户**当前这一轮的原话**定级（与 `/joven`、`joven-x-article` 严格统一）：

| 级别 | 允许范围 | 触发条件 |
|---|---|---|
| `local_only` | 生成公众号 HTML、带一键复制按钮的手机预览页、本地交付清单 | “排个公众号版”“先给我看预览”，或未明确说出“写进微信/公众号草稿箱” |
| `draft_write` | 上传正文图片、更新或创建公众号草稿、UTF-8 回读核验 | 本轮原话同时点明平台与草稿落点：“存进公众号草稿箱”“更新原来的微信草稿” |
| 公开发布/群发 | **绝对禁止** | 即使原话说“直接发布/群发”，也只做到已验证草稿并明确告知发布需人工在后台操作 |

若用户只说“推送到微信”“同步公众号”（动词含糊），先做完 `local_only` 预览，再追问一句“本地排版预览已就绪，要现在写进公众号草稿箱吗？”，确认后才进线上步骤。

## 线上写入前置硬条件

1. **源文件必须是定稿正文**（`kind` 为 `content-pack`/`idea`/`research` 时顺 `draft` 字段找正文，未定稿退回 `joven-writer`）。
2. **封面必须是 `joven-cover` 产出的公众号专属尺寸**（禁止拿 5:2 X 封面硬塞）。
3. **译介稿（`kind: translation` / `repost`）** 的 `source_permission` 必须为 `granted` 或 `open-license`，否则封死在 `local_only`；写入草稿时**绝不勾选原创声明**。
4. **固定出口白名单保护**：默认校验 `~/.wewrite/fixed-egress.json`（环境变量 `JOVEN_WECHAT_EGRESS_CONFIG`，向下兼容 `RAY_WECHAT_EGRESS_CONFIG`）；出口异常立刻停下修复，除非用户本轮明确要求本机直连才设 `JOVEN_WECHAT_DIRECT=1`（兼容 `RAY_WECHAT_DIRECT=1`）。
5. **防重复草稿与密钥零泄露**：frontmatter 已有 `wechat_draft_media_id` 时**只允许 `update` 原草稿**；严禁在终端回显或报错日志中打印 `WECHAT_SECRET` 或 `access_token`。

## 六步标准流程

### 1. 读取文章状态
核对 Markdown 正文、`title`、`kind`、`wechat_draft_media_id`、公众号封面路径、`wechat_draft_theme` 及 `publish_exclude_sections`。

### 2. 主题排版与手机预览
先读 [layout-contract.md](references/layout-contract.md) 与 [theme-library.md](references/theme-library.md)，按文章调性三选一（同时向下兼容旧名 `ray-judgment` / `ray-method` / `ray-deepread`）：

| 内置主题 | 适用文章形态 |
|---|---|
| `joven-judgment` | 锋利观点、行业判断、争议评论、行动号召（黑白底+暗红点睛） |
| `joven-method` | 实操教程、工具盘点、拆解指南、步骤清单（暖纸底+焦橙索引） |
| `joven-deepread` | 深度科技商业分析、长篇叙事、耐读研报（石墨纸白+深蓝锚点） |

```bash
python3 $SK/scripts/render_article.py \
  --article <文章.md> \
  --theme <joven-judgment|joven-method|joven-deepread> \
  --html <公众号正文.html> \
  --preview <手机预览.html>
```

确保零空 `<p>`、长英文专名（YouTube / Instagram 等）不被下划线拆碎、不擅自加求三连尾注。**请用户确认手机预览风格后才往下走。**

### 3. 本地交付门硬检

```bash
python3 $SK/scripts/prepare_article.py \
  --article <文章.md> \
  --html <公众号正文.html> \
  --signature <absent|present|inherit> \
  --out <交付清单.json>
```

`local_only` 到此交付（正文带本地图片时未上传提示属正常预期）；`draft_write` 走完第 4 步后重跑必须 `status: ready`。

### 4. 上传正文配图（仅 `draft_write`）

```bash
python3 $SK/scripts/wechat_images.py --html <公众号正文.html> --dry-run
python3 $SK/scripts/wechat_images.py --html <公众号正文.html> --config ~/.wewrite/config.yaml
```

走 `media/uploadimg` 替换为 `mmbiz.qpic.cn` 永久地址并写入本地哈希缓存，重排不重复传图。

### 5. 更新或新建草稿并强制 UTF-8 回读（仅 `draft_write`）

先读 [wechat-api.md](references/wechat-api.md)。优先 `update` 原 `media_id`，无 ID 才 `create`：

```bash
# 更新已有草稿
python3 $SK/scripts/wechat_draft.py update \
  --article <文章.md> --html <公众号正文.html> \
  --config ~/.wewrite/config.yaml \
  --theme <主题标识> --signature <absent|present|inherit> \
  --record --confirm

# 首次创建草稿
python3 $SK/scripts/wechat_draft.py create \
  --article <文章.md> --html <公众号正文.html> \
  --cover <公众号封面.png> --digest "文章摘要" \
  --config ~/.wewrite/config.yaml \
  --theme <主题标识> --signature <absent|present|inherit> \
  --record --confirm
```

### 6. 验收与真机五项复看提醒

接口回读必须全部对齐：原草稿更新无重复、标题摘要封面一致、首尾句与全部段落无遗漏、零空段落、零 `Ã`/`å†` 乱码、frontmatter 已回写 `wechat_draft_status: draft`。异常修复按 [recovery-runbook.md](references/recovery-runbook.md) 原地恢复。

交付时告知草稿更新状态与核验结果，请用户在手机微信草稿预览里核看首屏间距、二级标题线条、引用/代码框、配图宽度与长英文换行五项，并明确声明：**已停在公众号草稿箱，未群发或公开发布。**
