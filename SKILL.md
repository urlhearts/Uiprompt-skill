---
name: prompt-skill
description: Use when the user wants a precise, implementation-ready English build prompt for a visually distinctive website or web app that another AI coding agent can execute. The prompt must lock an exact stack and file map, art direction, palette and typography, a hero money shot, original assets, rich sample content, routes, section-by-section layout and motion, interaction states, mobile recomposition, and screenshot-based acceptance checks. Produces the prompt only, not the site.
metadata:
  short-description: Turn a rough web idea into an exact, art-directed, motion-ready build prompt
  version: "0.4.0"
---

# Prompt Skill

把模糊的网页想法写成一份实现 agent 可以直接照着做的构建契约。交付 `prompt.md`，不实现网页。

这套判断来自 303 份网页模版提示词的横切分析。好提示词不是“意象更多”，而是把实现者会临场猜的东西提前锁死：装什么依赖、文件怎么分、首屏主物件多大、每个区块几栏、手机怎么重排、每个区块怎么动、什么内容必须出现在画面里、最后用哪两张截图验收。

默认输出**英文**提示词；界面文案语言单独声明并跟随用户。

## 何时使用

- 用户要写 prompt、提示词、需求文档或建站说明，交给 Codex、Claude Code、Cursor、v0、Lovable 等工具实现。
- 用户有产品想法，但缺少视觉方向、页面结构、内容模型、版式、动效、交互状态、响应式或验收。
- 用户要把 brief 变成可复用、可替换变量的模版提示词。

不用于直接实现页面、纯文案润色或只做视觉灵感板。

## 核心标准

提示词必须让两个没有看过对话的实现者做出**同一档次的画面**。只写“高级、沉浸、电影感”会稳定退化成通用 SaaS、卡片墙或后台模板。

交付前必须同时成立：

1. **Exact stack**：框架版本、样式方案、依赖与许可证、安装步骤、构建命令、输出目录、网络边界。
2. **File map**：入口、路由、组件、数据、状态、工具、样式、素材文件都有明确位置。
3. **Art direction**：视觉命题、首屏 money shot、锚点物件、三种构图、6–8 个 hex、三类字体、材质和原创素材方案。
4. **Rich content**：4–7 个对象，字段、状态、关系、2–3 条真实样例；每个路由 5–7 个实质区块。
5. **Section exactness**：每个编号区块都写完整 `Layout:` 和 `Motion:`；静态区块写 `Motion: none`，不能省略。
6. **Mobile recomposition**：手机不是桌面缩小版；说明哪个对象先出现、哪些并排改成抽屉/横滑/堆叠、触控尺寸和断点。
7. **Proof**：`1440×900` 与 `390×844` 每个路由都截图；检查裁切、溢出、换行、粘性导航、44px 触控和 reduced-motion。

缺任意一项，不交付。

## 工作流

### 1. 归一化需求

先在内部整理 Project、Audience、Primary job、Success、Tone、Interface language、Constraints、Demo boundary。缺失信息做可逆假设，在 `Brief` 用 1–3 条 `Assumptions` 标明。只有会改变产品形态且无法自行修正的选择才提问。

### 2. 选择路由模型

- **1 个路由**：campaign、产品故事、单页工具、游戏、邀请页、单一下载或注册。
- **2–4 个路由**：目录/详情、服务/预约、文章/归档、作品/案例、活动/报名。
- **5–8 个路由**：目录型产品、工作台、社区、学习平台、复杂文档站。

每多一个路由，必须有独立职责和独立内容对象，不靠重复模版凑页数。

### 3. 先锁画面，再写页面

读取 `references/visual-direction.md`。先写 `## Art Direction`：

- **Visual thesis**：一句能被看见的命题，说明一个真实物件如何组织页面。
- **Hero money shot**：主物件尺度、位置、前景/中景/背景、标题如何压过它、哪个边缘被裁切、`1440×900` 必须看到什么。
- **Anchor object**：贯穿首屏、区块断点和动效的物件；至少在两个后续区块复现。
- **Composition system**：至少三种构图，其中一种必须 full-bleed 或结构性越界。
- **Palette**：6–8 个精确 hex，每个有用途和对比关系。
- **Typography**：Display / Body / Meta 三类，精确字体、字重、字号、行高、字距。
- **Material rules**：圆角、描边、阴影、透明度、纹理、光照、层级。
- **Image & art plan**：原创 SVG/Canvas/CSS 或合法图片，写清比例、裁切、光线、色调和素材清单。

如果这段仍像“现代、极简、沉浸”，就没有完成。

### 4. 写厚内容脊柱

在写页面之前定义 4–7 个对象：

```text
- Object: <name>
  - id: <stable id>
  - type: <type>
  - fields: <4-8 meaningful fields>
  - states: <2-3 states>
  - relations: <relationship>
  - samples:
    - `<usable sample 1>`
    - `<usable sample 2>`
```

再写带数字的 content inventory。样例必须是可直接上屏的英文文案、记录、价格、日期、状态和错误/空状态，不是字段名。

### 5. 写路由与页面契约

每个路由写职责、核心对象、主行动。`## Page Contract` 中每个路由用 H3，包含 5–7 个编号区块。每个区块固定四行：

```text
1. **Section name** — <content object and visible copy intent>.
   - Action: <what the user can do>
   - Proof: <what changes or becomes visible>
   - Layout: <columns, widths, gaps, padding, min-height, sticky position, z-index, ratio, crop, type scale, mobile reorder>
   - Motion: <trigger, target, property, duration, delay, stagger, easing, reduced-motion fallback; or `none`>
```

`Layout:` 不是一句摘要。名模版的中位数约 36 个词，关键首屏常在 60 个词以上。要写到实现者不用再决定栏宽、留白、裁切和手机顺序。

`Motion:` 不是“fade up”。写清触发、对象、属性、时长、延迟、错峰、缓动、性能预算、降级。签名动效只保留一个，其余动效服务它。

### 6. 写视觉系统与动效

`## Visual System` 把美术指导翻成 CSS token、网格、版心、断点、字号、圆角、描边、阴影、纹理、素材比例和结构断点。

必须有 `### Motion & Animation`，覆盖：

- 一个签名动效；
- 入场编排；
- 滚动行为或明确 `none`；
- hover/press/focus 微交互；
- 状态和路由过渡；
- 至少 4 个数字时长；
- 缓动曲线；
- 性能预算；
- `prefers-reduced-motion`；
- 录屏证明。

### 7. 实现契约

`## Technical Contract` 必须有一张文件级 map：

```text
src/main.jsx                 app bootstrap
src/App.jsx                  routes and shell
src/pages/<route>.jsx        one file per route
src/components/<name>.jsx    named visual/interaction units
src/data/<domain>.js         all visible records and sample copy
src/lib/<name>.js            persistence, readiness, date, motion helpers
src/styles/<name>.css        tokens, layout, motion, responsive rules
public/<asset>               local images/fonts/icons only
```

同时写清 React/Vite/Tailwind 等精确版本、依赖许可证、安装命令、构建输出、资源体积、控制台错误和 no-horizontal-overflow 要求。

### 8. 素材与禁止项

`## Assets` 一条素材一行：路径、生成/来源方式、比例或尺寸、裁切、光线、alt、许可证、放置位置。字体与图标也写授权。

`## Don'ts` 必须具体可检查：禁止通用 hero + 三卡、等宽卡片墙、假 loading、假支付、无后端却显示发送成功、复制来源文案/品牌/素材/代码、所有元素同一种淡入、没有 reduced-motion。

### 9. 验收

`## Acceptance` 至少覆盖：

- Build 命令、输出、控制台错误；
- 主任务端到端和每个路由独立职责；
- 内容数量与 inventory；
- 每个路由 5–7 个区块且每区块有 Layout 和 Motion；
- `1440×900` 与 `390×844` 每个路由截图；
- 裁切、溢出、换行、粘性/固定导航、44px 触控；
- money shot、full-bleed 区块、锚点物件连续性；
- 键盘、焦点、对比度、reduced-motion；
- 签名动效录屏。

每条都写“如何证明”。

## 输出结构

默认输出自包含英文 Markdown：

```text
# Build Prompt: <Project>
## Mission
## Brief
## Variables            # only for reusable templates
## Stack
## Art Direction
## Content Model
## Routes
## Page Contract
## Visual System
### Motion & Animation
## Interaction & States
## Responsive & Accessibility
## Technical Contract
## Assets
## Don'ts
## Acceptance
```

详细字段读 `references/prompt-contract.md`，精确写法读 `references/implementation-exactness.md`，美术方法读 `references/visual-direction.md`，草稿用 `assets/prompt-skeleton.md`，交付前按 `references/quality-rubric.md` 打分。

## 长度与密度

- 单路由：**2,200–3,500 词**。
- 多路由：**3,000–5,500 词**。
- 复杂 3D、游戏或强交互可到 6,000 词。

长度不是目标；每个词都应减少一个实现决策。

## 交付前自检

1. 遮住品牌名，首屏还能看出这是什么体验吗？
2. 首屏有一个占视口 50% 以上、值得截图的物件吗？
3. 每个区块都有具体的 `Layout:` 和 `Motion:` 吗？
4. 手机布局是重新编排，而不是把桌面缩窄吗？
5. 有没有一个清晰签名动作，而不是全部淡入？
6. 文件 map、数据文件、样式文件和状态文件都指名了吗？
7. 素材的比例、裁切、来源、授权和 alt 都写了吗？
8. 验收能否用两张固定尺寸截图和一段录屏证明？

## 验证

```bash
python3 "$SKILL_DIR/scripts/validate_prompt.py" prompt.md
```

退出码为 0 且没有 `ERROR` 才能交付。警告逐条判断；能修就修，不能修要说明原因。

默认在对话中给出完整英文提示词；用户要求文件时保存为 `prompt.md`。不要顺手生成网页。
