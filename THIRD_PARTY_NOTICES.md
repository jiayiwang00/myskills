# 第三方来源与移植记录

本合集从个人本地安装目录导入 17 个非系统技能。收录时保留了本地版本；没有用远程最新版覆盖它们。以下上游链接用于来源核对，导入入口的摘要记录在 `catalog.json`。

## pstack

来源：[cursor/plugins — pstack](https://github.com/cursor/plugins/tree/main/pstack)，MIT，Copyright (c) 2026 Lauren Tan。每个对应目录均附上游 LICENSE。

- `bro`
- `correct`
- `create-verification-skill`
- `in-your-own-words`
- `no-prose`
- `reframe`
- `sharpen`

除 `no-prose` 的评估链接已在本地版本中改为技能内路径外，上述入口在导入时与已读取的上游入口一致。为该路径补入了来自 `pstack/skills/poteto-mode/playbooks/eval.md` 的评估参考，并将对 arena、固定模型与会话目录的硬依赖改为环境能力检查。

## Matt Pocock Skills

来源：[mattpocock/skills](https://github.com/mattpocock/skills)，MIT，Copyright (c) 2026 Matt Pocock。每个对应目录均附上游 LICENSE。

- `grilling`
- `handoff`
- `improve-codebase-architecture`
- `retro`
- `tdd`
- `to-spec`
- `to-tickets`

上述入口在导入时与已读取的上游入口一致。移植改动：

- 从同一上游补入架构技能原本引用但本地缺失的 `HTML-REPORT.md`。
- `improve-codebase-architecture`、`tdd` 和 `retro` 对未安装的设计、领域建模、审查与写作技能提供简短回退说明。
- `to-spec` 和 `to-tickets` 移除对未收录 setup 技能的强制依赖，沿用项目既有配置；未配置任务系统时使用本地输出。
- 未配置或未授权外部目标时保留本地草稿；不会据此自动获得向外部任务系统发布的权限。

## Guizang PPT Skill

来源：[op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill)，原 README 标注 AGPL-3.0，Copyright (c) 2026 op7418。完整许可证保留在 [`skills/guizang-ppt-skill/LICENSE`](skills/guizang-ppt-skill/LICENSE)。原说明、模板、素材、脚本与赞助信息均保留。

导出时只移除嵌套 `.git` 目录与编辑器交换文件，没有改写技能入口、模板或运行脚本。其素材与模板不受根目录 MIT 许可覆盖。

## UI/UX Pro Max

来源：[nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)，MIT，Copyright (c) 2024 Next Level Builder。已补入上游 LICENSE。

保留本地安装的脚本、数据、测试及参考资料；不声称这些本地文件全部与当前上游相同。仅将入口中写死的 Claude 插件路径改为相对实际加载技能目录解析。

数据的来源和许可记录见技能内 `data/data-provenance.json`、`data/google-font-licenses.json` 和 `data/phosphor-icons-upstream.json`。字体与图标数据继续适用其中记录的许可。

## Literature Deep Reading

`literature-deep-reading` 来自本地安装副本。没有发现随附的上游地址或 LICENSE，按原样收录，来源与许可标记为未注明。根目录 MIT 许可不覆盖此技能，也不替原作者授予新的权利。

## 通用导出处理

- 不导入 `.system`、其他插件的托管技能、嵌套 Git 历史、缓存、系统杂项或编辑器临时文件。
- 保留既有 Claude 显式调用设置；对缺少 Codex 策略文件的显式调用技能补入 `policy.allow_implicit_invocation: false`。已有策略不变。
- 新增本仓库的中文索引、插件描述、目录清单、维护脚本和 CI；这些新增内容采用根目录 MIT 许可。

这里记录的是打包与移植检查，没有声称完成了所有技能的独立行为评估。
