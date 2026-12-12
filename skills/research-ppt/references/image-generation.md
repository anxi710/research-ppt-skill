# Optional image generation / 可选生图配置

## Runtime contract

Use generated concepts only when they teach better than source images or native diagrams.
Match the accepted style. Never generate empirical evidence, fabricate benchmark interfaces or cite papers for generated images.

Inspect available tools and read their current instructions. Honor the requested provider.
Otherwise prefer a native tool, then an authorized configured service within data and spending limits.
Setup advice alone cannot authorize installations, credential changes, uploads or paid calls.
If unavailable, report the limitation and use source images or native diagrams.

Keep `original_figure`, `source_table` and `context_illustration` separate from `generated_concept`.
Link generated art to an `illustration` entry. Cite factual explanations separately.
Record provider, tool, requested and returned models when known, prompt and reference hashes, date, purpose, output path and hash.
Include reference bytes in the source or asset inventory so the handoff captures them.
Label illustrations in the plan and notes, and visibly when readers can mistake them for evidence.
Record scientific errors, invented text, style issues and clutter before handoff. Inspect the final crop and legibility after export.

## 选择接入方式

检查当前会话的工具和权限。已有授权生图工具时，无需另配 API 密钥。
如要指定服务或账号，请先核对可用模型、费用和数据授权。
本技能不提供凭证或服务。下列示例的核验日期为 2026-10-16，使用前请查阅官方文档。

## Codex：优先使用已有 imagegen

> 请检查会话是否提供 imagegen 技能和生图工具。如已授权，请用 `$imagegen` 生成一张概念插图。
> 沿用 `style_profile.json` 的配色和画风，不画实验数据，不加文字、品牌或人物身份。
> 保存到私有工作区的 `assets/generated/`，登记生成信息并检查。

内置生图由宿主管理，计入 Codex 用量。切换主模型不会切换图片模型。
以当前会话和 [Codex 官方说明](https://learn.chatgpt.com/docs/image-generation)为准。
若缺少工具，可用下方 API 方案，勿假定存在 `codex image` 命令。

## Claude Code：通过工具或 API 生图

[Claude 的语言模型登录](https://support.claude.com/en/articles/9002504-can-claude-produce-images)不能代替图片服务授权。
可复用已认证的 MCP 工具，或在已授权的 Bash 中运行下节 Python 示例。
若选用可信的本地 stdio 服务，请将两个路径换成真实解释器和入口。图片 API 地址不能当作 MCP 地址。

```bash
claude mcp add --transport stdio --scope local research-images -- \
  /absolute/path/to/python /absolute/path/to/installed_image_server.py
claude mcp get research-images
```

配置后用 `/mcp` 查看实际连接和工具列表。项目作用域可能需要用户批准。
通过启动环境传入密钥，或在 `.mcp.json` 中引用 `${OPENAI_API_KEY}`，勿写入真实值。
本技能支持直接按路径读取，无需改动仓库共享配置。
参见 [MCP 文档](https://code.claude.com/docs/en/mcp)和[技能安装说明](https://code.claude.com/docs/en/skills)。

## API：显式指定 GPT Image 模型

For the optional SDK, use Bash in your Python 3.11 environment before starting the agent.
Choose an image model available to your API account. That account pays for generation.
Pass `RESEARCH_PPT_IMAGE_MODEL` explicitly in image requests. It does not change the main agent model.
For GUI sessions, make sure that the agent inherits the variables without printing the key.
Keep keys out of chat, files and Git. Setup alone sends no image request.

在启动 Agent 的 Bash 终端中激活 Python 3.11 环境，再按[官方 SDK 说明](https://developers.openai.com/api/docs/libraries)配置可选依赖。
密钥只保存在个人环境或系统密钥管理中，勿写入对话、文档、Git 或命令参数。

```bash
python -m pip install --upgrade openai
read -rsp 'OpenAI API key: ' RESEARCH_PPT_API_KEY
export OPENAI_API_KEY="$RESEARCH_PPT_API_KEY"
unset RESEARCH_PPT_API_KEY
export RESEARCH_PPT_IMAGE_MODEL="gpt-image-2.5-flare"
```

按[官方图片指南](https://developers.openai.com/api/docs/guides/image-generation)核对账号可用的图片模型和费用。
单张插图可用 Image API，多轮操作可用 Responses 生图工具。
从同一终端启动 Agent，已运行的会话需检查变量是否存在，勿打印密钥。
`RESEARCH_PPT_IMAGE_MODEL` 需显式传给 `--model`，不会切换主模型或自动生图。
第三方服务需另行核对图片端点、认证、模型与返回格式。

把下面示例保存为本次私有工作区中的 `generate_concept.py`，准备一个 UTF-8
`prompt.txt`。脚本每运行一次都会请求生成一张图片；仅在授权调用后运行：

```python
import argparse
import base64
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from openai import OpenAI

parser = argparse.ArgumentParser()
parser.add_argument("--model", required=True)
parser.add_argument("--prompt", type=Path, required=True)
parser.add_argument("--out", type=Path, required=True)
args = parser.parse_args()
prompt = args.prompt.read_text(encoding="utf-8")
if args.out.exists():
    raise SystemExit("Output exists; choose a new revision path.")
result = OpenAI().images.generate(
    model=args.model, prompt=prompt, n=1,
    size="1536x1024", quality="medium", output_format="png",
)
payload = result.data[0].b64_json
if not payload:
    raise SystemExit("No image returned; inspect the provider response.")
image = base64.b64decode(payload)
args.out.parent.mkdir(parents=True, exist_ok=True)
args.out.write_bytes(image)
record = {
    "kind": "generated_concept", "provider": "OpenAI Image API",
    "requested_model": args.model, "prompt": prompt,
    "created_at": datetime.now(timezone.utc).isoformat(),
    "path": str(args.out), "sha256": hashlib.sha256(image).hexdigest(),
    "review_status": "pending",
}
args.out.with_suffix(".provenance.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8",
)
```

例如在该私有工作区目录中运行：

```bash
python generate_concept.py --model "$RESEARCH_PPT_IMAGE_MODEL" \
  --prompt prompt.txt --out assets/generated/background-01.png
```

请求形状与 base64 输出处理依据
[官方 Images Python 接口](https://developers.openai.com/api/reference/python/resources/images/methods/generate)。
示例只保存图片和待审记录，不会自动加入 PPT，也不代表科学检查已通过。

## 提示词与风格复用

沿用本次 style_profile.json：主体、场景与图的用途写清楚，固定配色、画法、视角与留白；
用一张已审过的概念插图作为后续风格参考时，记录其路径和 hash。不要模仿参考演讲者身份，
也不要为了统一风格改画原论文的结果图。中文标签、术语和数字优先由 ppt-master 用原生
文本叠加，保证整套字体、字号和可编辑性。

可作为起点的提示词（将概念替换为实际需要讲解的内容）：

> 为科研组会画一张“多步骤任务执行”的概念插图：一个任务经过三个连续工作阶段，
> 每阶段都留下可检查的成果。白色背景、深灰轮廓、单一蓝色 #2F5597 点缀，简洁扁平画法，
> 保留外围留白。不要文字、数字、坐标轴、实验结果、品牌标志或真实软件界面。

先生成必要的一张并检查，再决定是否扩展。同一套 PPT 可以同时使用原始证据图、外部
背景图、原生机制图和少量生成插图；无需把所有页面或图像统一成生成图片。

## 核验范围

2026-10-16 已重新阅读官方 Codex 生图说明、Claude 图片能力与 MCP 文档、OpenAI
Image API 指南及接口示例；本会话也实际提供生图工具。此前只读核验过 Codex CLI
0.162.1、Claude Code 2.1.300 的 MCP 帮助和示例 Python 的离线语法。以上不等于对
其他安装环境的连接测试；没有为本次文档更新安装 SDK/MCP、设置真实密钥或调用付费
模型。服务连接、账户权限和生成效果仍在实际使用时验证。
