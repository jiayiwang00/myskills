# myskills

我在日常工作中使用的 17 个 Agent Skills：把问题说清楚，把实现做扎实，把结果交付完整。

这是一份可独立安装、继续修改的个人技能合集。以本机已安装的非系统技能为起点，保留每个技能的脚本、参考资料和资源文件，并处理了迁移后的路径与缺失依赖。不包含 Codex 系统技能或由其他插件管理的技能。

组织方式参考 [Matt Pocock Skills](https://github.com/mattpocock/skills) 和 [pstack](https://github.com/cursor/plugins/tree/main/pstack)。收录并不表示全部原创；来源和许可证见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 安装

### Codex / Cursor / Claude Code

在本仓库根目录运行，先查看可安装清单：

```bash
npx skills add . --list
```

选择需要的技能，安装到当前项目：

```bash
npx skills add . -a codex
npx skills add . -a cursor
npx skills add . -a claude-code
```

只安装某几个，或安装到用户级目录：

```bash
npx skills add . --skill grilling tdd -a codex
npx skills add . --skill '*' -a codex -g
```

默认安装到当前项目；`-g` 才是用户级安装。目标目录已有同名技能时，先查看本地修改，再决定如何更新。[skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)说明了安装选项。发布到 GitHub 后，将上面的 `.` 换成实际的 `owner/repo` 即可。

### Claude Code 插件

在本仓库根目录启动本地插件：

```bash
claude --plugin-dir .
```

仓库包含 `.claude-plugin/plugin.json` 和本地 marketplace 描述；发布后可通过 Claude Code 的插件市场安装。Cursor 的插件描述位于 `.cursor-plugin/plugin.json`；本地使用优先采用上面的 skills CLI 安装方式。

## 技能目录

### 先把问题说清楚

| 技能 | 什么时候用 | 示例请求 |
| --- | --- | --- |
| [in-your-own-words](skills/in-your-own-words/SKILL.md) | 确认 Agent 是否理解了目标 | 先用你自己的话复述我的目标。 |
| [grilling](skills/grilling/SKILL.md) | 通过分轮追问澄清计划与决策 | 帮我逐轮检验这个方案，给出建议并等我回答。 |
| [sharpen](skills/sharpen/SKILL.md) | 深化任务并改写提示词 | 把这个任务描述打磨得更深入、更准确。 |
| [reframe](skills/reframe/SKILL.md) | 寻找准确的专业概念与问题表述 | 这类系统在工程上叫什么？帮我重新表述。 |
| [bro](skills/bro/SKILL.md) | 上一条回复太晦涩 | 把刚才那段讲得简单、直接一些。 |

### 从方案推进到可靠实现

| 技能 | 什么时候用 | 示例请求 |
| --- | --- | --- |
| [to-spec](skills/to-spec/SKILL.md) | 把已经讨论的内容整理成规格 | 把当前讨论整理成可实施的规格说明。 |
| [to-tickets](skills/to-tickets/SKILL.md) | 把规格拆成可验证、带依赖的任务 | 按能逐步演示的完整功能切片拆成任务。 |
| [tdd](skills/tdd/SKILL.md) | 先用行为测试约定接口，再逐步实现 | 对这个功能做 TDD，先确定测试边界。 |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | 找到值得改进的架构并比较方案 | 检查最近常改的模块，给我可视化架构报告。 |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | 为项目建立实际操作验证流程 | 为这个应用创建能实际操作并留证据的验证技能。 |

### 让后续工作更顺畅

| 技能 | 什么时候用 | 示例请求 |
| --- | --- | --- |
| [correct](skills/correct/SKILL.md) | 同一种错误反复发生 | 找出我反复纠正的错误，让项目能自动阻止它。 |
| [no-prose](skills/no-prose/SKILL.md) | Agent 规则越积越多 | 审计这些说明，将能执行的规则变成检查。 |
| [retro](skills/retro/SKILL.md) | 复盘一次编程会话 | 复盘这次工作，提出能改善后续会话的环境改进。 |
| [handoff](skills/handoff/SKILL.md) | 换会话或交给另一个 Agent | 为下一次继续排障整理交接文档。 |

### 阅读与表达

| 技能 | 什么时候用 | 示例请求 |
| --- | --- | --- |
| [literature-deep-reading](skills/literature-deep-reading/SKILL.md) | 分阶段理解学术论文 | 从问题、方法和证据入手，带我精读这篇论文。 |
| [guizang-ppt-skill](skills/guizang-ppt-skill/SKILL.md) | 制作横向翻页网页 PPT | 把这份内容做成瑞士风的网页演示。 |
| [ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md) | 设计、实现或审查界面 | 先确定视觉方向，再检查交互与可访问性。 |

## 使用

Codex 中可以显式指定技能：

```text
$grilling 帮我理清个人知识库的需求。
$to-spec 将刚才确定的方案整理为规格，保存到本地。
$to-tickets 把规格拆成能逐步验收的任务。
$tdd 实现第一项，先确定公开接口与验证方式。
$handoff 整理交接，下一次继续处理剩余任务。
```

Cursor 中可选择对应技能或使用 `/技能名`；Claude Code 插件安装后使用带命名空间的 `/myskills:技能名`。也可以直接说明目标，由环境选择适用技能。原本要求显式调用的技能仍保留这一设置，见各技能的 frontmatter 和 `agents/openai.yaml`。

这些技能按需要组合，无须每次依次执行。UI 和内容制作可以直接使用对应技能；规格与任务默认有本地输出方式，无须先安装其他 setup 技能。

## 运行依赖与移植说明

- 普通文本技能只需要支持读取 `SKILL.md` 的 Agent 环境。
- `ui-ux-pro-max` 的查询脚本使用 Python 3 标准库；数据已随仓库收录。调用时以实际加载的技能目录为起点。
- 网页 PPT 的检查脚本需要 Node.js；查看其 [原始说明](skills/guizang-ppt-skill/README.md)获取演示与运行方式。
- `codebase-design`、`domain-modeling`、`writing-for-agents`、`code-review` 属于可选外部技能；本合集已为相应调用补充本地回退说明。
- `no-prose` 的评估参考与架构报告模板已补齐。评估、委派和外部发布仍遵循所在环境的能力与用户授权。

本仓库是独立副本。修改这里不会自动修改原安装目录，也不会自动跟随上游更新。

## 维护与检查

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate.py
```

检查覆盖技能名称与描述、技能清单、插件发现路径、Markdown 本地链接、调用策略和导出杂项。GitHub Actions 会运行同一条命令，并实际执行 UI 查询和 PPT 模板检查；这不等同于对每个技能进行完整的行为评估。

本次整理还使用 skills CLI 1.11.0 在临时 Codex 项目中实际安装了全部 17 个技能，确认 159 个技能文件与仓库逐一一致；Claude Code 的插件描述和 marketplace 描述均通过原生校验。临时安装已清理。

新增技能时放到 `skills/<name>/SKILL.md`，将其加入 `catalog.json`、本 README 和 Claude 插件的技能列表，保留来源与许可证后运行检查。

```text
myskills/
├── skills/                  # 17 个技能及各自的资源
├── catalog.json             # 分类、简介、来源和导入记录
├── .cursor-plugin/          # Cursor 插件描述
├── .claude-plugin/          # Claude 插件及 marketplace 描述
├── scripts/validate.py      # 仓库检查
├── THIRD_PARTY_NOTICES.md   # 第三方来源与移植改动
└── LICENSE                  # 本仓库新增编排内容的 MIT 许可
```

## 来源与许可

技能来自个人本地安装快照，包含 pstack、Matt Pocock Skills、Guizang PPT 和 UI/UX Pro Max 的内容。每个已确认上游的技能保留相应许可证；网页 PPT 使用 AGPL-3.0。`literature-deep-reading` 的本地副本未附许可证，本仓库没有替其声明新的许可。

本仓库新增的说明、清单和维护脚本采用 MIT；各技能和数据继续适用其原许可证。详情见 [第三方说明](THIRD_PARTY_NOTICES.md)。
