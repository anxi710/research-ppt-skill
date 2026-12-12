# Research PPT Skill

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/static/v1?label=Skill&amp;message=v0.5.0&amp;color=2563eb" alt="Skill v0.5.0" height="20"></a>
  <a href="skills/research-ppt/references/environment-setup.md"><img src="https://img.shields.io/badge/Python-3.11-3776AB?logo=python&amp;logoColor=white" alt="Python 3.11" height="20"></a>
  <a href="https://github.com/anxi710/research-ppt-skill/actions/workflows/ci.yml"><img src="https://github.com/anxi710/research-ppt-skill/actions/workflows/ci.yml/badge.svg?branch=main" alt="Validate skill" height="20"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT" height="20"></a>
</p>

[简体中文](README.zh-CN.md) · [Skill entry](skills/research-ppt/SKILL.md) · [Architecture](docs/architecture.md)

An agent uses this skill to turn papers, notes and experiment results into a research talk.
It traces claims to sources, plans the talk and reviews every slide.
[ppt-master](docs/upstream.md) builds and exports the deck.

## Usage

### First-time use

Use an agent that can read files, run code and inspect images.
Clone the repository with its production backend.

```bash
git clone --recurse-submodules https://github.com/anxi710/research-ppt-skill.git
cd research-ppt-skill
```

From that directory, ask the agent to [set up the environment](skills/research-ppt/references/environment-setup.md).
Name your Python 3.11 environment if you want to reuse it.

> Read `./skills/research-ppt/references/environment-setup.md` and configure this project.
> Report the dependency, backend and real PPTX rendering results.

Replace `<path-to-material>` with a folder or file path in your request.

> Read `./skills/research-ppt/SKILL.md`. Use the papers, notes and experiment results in
> `<path-to-material>` for a detailed research report in Chinese.
> The audience is graduate students who know basic machine learning.
> Allow 25 minutes, including 5 minutes for Q&A. Use the original plots.
> Separate published findings, my results and your analysis. Flag missing evidence.
> Deliver a PPTX, a PDF and detailed speaker notes. Ask me to confirm the brief first.

Find the files in `./outputs/<project-name>/exports/` under the directory where you made the request.
Keep the workspace private. See the [seven steps](docs/usage.md#first-time-use)
or try the [synthetic example](examples/synthetic/README.md) without a model.

### Ongoing use and maintenance

See [how to resume or update](docs/usage.md#ongoing-use-and-maintenance)
and the [command runbook](docs/runbook.md).

## Optional image generation setup

Use generated images only for concepts. Keep original figures for evidence.
Follow the [image guide](skills/research-ppt/references/image-generation.md) for built-in tools, MCP or a separate API.

## Scope and licensing

The [MIT license](LICENSE) covers original code and documentation.
[Third-party terms](THIRD_PARTY_NOTICES.md) still apply.
See the [validation limits](docs/validation.md), [versioning instructions](CONTRIBUTING.md#versioning)
and [changelog](CHANGELOG.md).
