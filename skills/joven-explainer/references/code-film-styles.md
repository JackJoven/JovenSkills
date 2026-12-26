# 纯代码动态电影视觉风格参考库（HyperFrames 确定性场景）

> 工程原理与风格分类提炼自开源项目 `lemomo-ai/lemo-opuscar`（Copyright © 2026 Lemomo / LemoLab；代码 MIT、文档 CC BY-NC 4.0），严格剔除任何第三方商标角色（如 `Clawd`）及重型外部下载脚本，仅保留适配 `joven-explainer` 的**纯代码确定性工程规范与 12 类视觉风格原型**。

当解说片中某段机制**没有真实录屏或新闻画面可拍**、又希望比普通 PPT 更有导演感时，用以下工程纪律与风格原型在 `HyperFrames` 中编写 `Canvas 2D / SVG / CSS 3D / Three.js` 场景。

---

## 一、纯代码场景五条确定性工程铁律

1. **纯时间函数 `render(t)` + 固定种子随机**：禁止 `Date.now()`、无种子 `Math.random()` 与跨帧累加状态；需要噪点或随机抖动一律使用确定性 PRNG（如 `mulberry32(seed)`），保证任意帧可独立乱序重渲。
2. **「拍二动画 + 丝滑运镜」（Animate-on-Twos）**：手绘、纸片、像素或定格风元素可按 **12 fps 步进抽帧** 营造手作质感，但**摄像机推拉摇移与光照渐变必须保持全帧率（30/60 fps）平滑插值**，否则观众会误以为视频掉帧卡顿。
3. **单一世界坐标投影函数 `worldToScreen()`**：聚光灯、放大镜、引线标注或镜头追踪目标时，所有覆盖层必须通过同一个坐标变换函数计算，严禁手写魔术像素坐标。
4. **胶片颗粒交给 FFmpeg 后处理**：**严禁在每帧 Canvas/DOM 里实时画全屏噪点**（会让画面极难压缩且渲染慢 5 倍）；需要胶片质感时在最终合成阶段用 `ffmpeg` 添加颗粒并开启 `-tune grain`（浅色与纯矢量风格不加颗粒）。
5. **中文字幕阅读预算**：任何需要观众看懂的屏幕文字，按中文 **5–7 字/秒** 留足静止停留时间；纯装饰小字可快速掠过，但核心数字与结论必须稳停。

---

## 二、12 类纯代码视觉风格原型（按选题秒选）

| # | 风格原型 | 核心视觉语汇与渲染原语 | 最适合的解说/科普选题 |
|---|---|---|---|
| 1 | **工程蓝图（Swiss Blueprint）** | 深钴蓝/冷灰坐标格 + 等宽 CAD 标注线 + 精确尺寸箭头（SVG / Canvas 2D） | 芯片/模型架构、硬件参数、系统原理拆解 |
| 2 | **极客终端与代码演进（Living Code）** | 深色等宽代码屏 + 语法高亮 Diff 滚动 + 聚光灯框住关键 3 行 + 真实输出回显 | 开源项目测评、自动化工作流、命令行教学 |
| 3 | **瑞士动态大字报（Kinetic Swiss Type）** | 高对比黑白红/黑黄色块 + 极细 1px 基准线 + 紧字距巨型汉字砸屏（HTML/CSS Grid） | 黄金前 3 秒钩子、核心判断金句、章节转场 |
| 4 | **纸片定格手作（Paper Cutout）** | 暖纸纹底 + 多层投影剪纸元素 + 12fps 步进位移与微倾角（SVG/CSS 3D） | 认知科普、轻故事叙述（有机形变镜可转 `joven-broll`） |
| 5 | **黑板/白板手写推演（Stroke Reveal）** | 暗绿/暖白底 + SVG `stroke-dashoffset` 模拟粉笔/马克笔逐笔写公式与箭头 | 数学/金融计算、算法流程、物理机制讲解 |
| 6 | **2.5D 等距系统拓扑（Isometric Flow）** | 等距视角模块方块 + 沿总线流动的发光数据包脉冲（SVG / Canvas / Three.js） | Agent 工作流、网络请求路径、多模块协作管线 |
| 7 | **调查档案灯箱（Evidence Light-Table）** | 暖光灯台 + 倾斜扫描件/截图原件 + 荧光笔划重点 + 红线串联人物关系 | 商业大案始末、辟谣核查、人物传记深度片 |
| 8 | **财经数据叙事（Data Storytelling）** | 干净基线坐标轴 + 丝滑数字滚动（Tabular Numerals）+ 异常拐点放大镜标注 | 行业研报、财报拆解、AI 成本账/效率对比 |
| 9 | **复古荧光屏 HUD（Retro CRT / Telemetry）** | 暗底绿/琥珀荧光色 + 遥测仪表盘 + 极克制的扫描线滤镜 | 太空/航空史、复古计算历史、硬核硬件评测 |
| 10 | **杂志分屏叙事（Editorial Split-Screen）** | 一半放真实录屏/新闻动态影像，另一半同步滚动批注、时间轴与来源角标 | 新闻事件评论、实测对比解说（保留真实画面优先） |
| 11 | **绘图仪矢量线稿（Pen-Plotter Vector）** | 象牙白纸底 + 单色或双色极细连续等高线/几何轨迹逐笔绘制 | 数学之美、地理/气象趋势、哲学/极简观点 |
| 12 | **结构拆解爆炸图（Exploded Teardown）** | CSS 3D / Three.js 多层组件沿 Z 轴展开 + 纤细引线标注各层作用 | 软件技术栈分层、产品内部构造拆解 |

---

## 三、与 `joven-explainer` 的组合原则

- **真实画面永远排第一**：能拿到官网录屏、真实采访原声或新闻切片时，优先全屏播放真实素材，代码风格原型只用来“串联证据、讲清拍不到的内部机制、砸响前 3 秒钩子”。
- **单期克制**：一条 2 分钟解说片最多锁定 **1 套主视觉原型 + 1 套辅助字卡风格**，切忌每 10 秒换一种画风导致全片像拼贴模板超市。

---

## Attribution

- Fast 15–25s repo/tool showcase workflow (`repo-brag-launch.md`): Adapted from [`latent-spaces/brag`](https://github.com/latent-spaces/brag) (MIT License, Copyright © 2026 Shunit Haviv Hakimi).
- Pure-code deterministic animation rules & visual archetypes (`code-film-styles.md`): Distilled from [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) (Copyright © 2026 Lemomo / LemoLab; Code: MIT, Documentation: CC BY-NC 4.0).
