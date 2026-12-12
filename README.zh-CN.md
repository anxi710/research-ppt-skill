# Research PPT Skill：通用科研汇报制作技能

[English](README.md) · [技能入口](skills/research-ppt/SKILL.md) · [使用指南](docs/usage.zh-CN.md)

Agent 用这套技能整理文献、笔记和实验结果，核对证据、安排讲述顺序并逐页审查成品。
[ppt-master](docs/upstream.md) 负责制作和导出。详见[职责划分](docs/architecture.md)。

## 使用

### 第一次使用

选择能读取文件、运行代码和查看图片的 Agent。下载仓库及制作后端。

```bash
git clone --recurse-submodules https://github.com/anxi710/research-ppt-skill.git
cd research-ppt-skill
```

在这个目录下，请 Agent 按[环境配置指引](skills/research-ppt/references/environment-setup.md)准备环境。如需复用已有的 Python 3.11 环境，请说明名称。

> 请读取 `./skills/research-ppt/references/environment-setup.md`，配置项目环境，并报告依赖、后端和真实 PPTX 渲染的检查结果。

将 `<path-to-material>` 换成文件或目录路径，再提出汇报需求。

> 请读取 `./skills/research-ppt/SKILL.md`，用 `<path-to-material>` 中的论文、笔记和实验结果制作详细的中文研究报告 PPT。
> 听众是有机器学习基础的研究生。总计 25 分钟，含 5 分钟问答。保留原图，区分文献结论、我的结果和你的分析，标明证据缺口。
> 交付 PPTX、PDF 和详细讲稿。请先汇总需求让我确认。

成品默认放在发起请求时所在目录的 `./outputs/<project-name>/exports/`。请勿公开工作区。
查看[首次使用的七个步骤](docs/usage.zh-CN.md#第一次使用)，或先运行无需模型的[合成示例](examples/synthetic/README.md)。

### 后续使用与维护

参见[续作与更新](docs/usage.zh-CN.md#后续使用与维护)和 [Agent 命令手册](docs/runbook.md)。

## 可选生图配置

生成图仅用于解释概念，科研证据须保留原图。内置工具、MCP 和独立 API 的用法见[生图指引](skills/research-ppt/references/image-generation.md)。

## 协议与更新

原创代码和文档采用 [MIT 协议](LICENSE)。第三方材料保留[各自的许可条款](THIRD_PARTY_NOTICES.md)。
参见[验证范围](docs/validation.md)、[版本维护](CONTRIBUTING.md#versioning)和[更新记录](CHANGELOG.md)。
