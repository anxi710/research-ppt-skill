# Usage guide

[简体中文](usage.zh-CN.md) · [Quick start](../README.md#usage) · [Commands](runbook.md)

You supply the materials and decide the scope. The agent maintains the workspace and its JSON files.

## First-time use

### Step 1. Install the skill

Follow the [quick start](../README.md#first-time-use) with Python 3.11.
The root `requirements.txt` installs the helpers. The backend has separate dependencies.
For automatic discovery, copy or link the entire `skills/research-ppt/` directory into your host.
Include the references, assets, templates and scripts. For a separate installation, supply the local ppt-master path.

### Step 2. Test production and rendering

Ask the agent for the [environment report](../skills/research-ppt/references/environment-setup.md).
It must identify the backend path, revision, current instructions, dependencies and real PPTX rendering result.
The bundled renderer uses LibreOffice. A local `status` cannot establish whether a newer revision exists.
Keep the same revision through production and review.

### Step 3. Describe the talk

Adapt the [sample request](../README.md#first-time-use). Give the research question and any required sections or exclusions.
State what the audience knows and what they need to learn.
Specify the language, time, Q&A, style and files you need.

The agent selects relevant files from your folder. It proposes a detailed research report even for one source.
You can request a single-paper talk, journal club, literature review, progress report or tutorial.
You can also ask for standard depth or an overview.

Academic Navigator uses section tabs, page numbers, Times New Roman for English and Microsoft YaHei for Chinese.
If you prefer another design, specify the style or template and which features to follow.
General design delegation keeps the default.

### Step 4. Locate the private workspace

The agent resolves relative paths from the directory where you made the request.
For each new talk, `init` prints the workspace path, usually `./outputs/<project-name>/`.
Names can include Chinese. Duplicate names get `-02`, `-03` and so on.
You can specify a new empty workspace and custom filenames.

Open `brief.json` there. Its source records identify the copies in `inputs/`.
Keep the entire workspace private, even when Git ignores `outputs/`.
Try the [synthetic example](../examples/synthetic/README.md) to see the files without supplying a paper.

### Step 5. Confirm the brief

Review the source roles, requirements, proposed defaults and assumptions.
The [sample brief](../skills/research-ppt/templates/brief.example.json) reserves five of 25 minutes for Q&A.
That leaves 20 minutes for the main talk.

Correct the summary or accept it. You can delegate specific decisions, for example,
“Start with these requirements and choose the colors and slide count.”
The agent records your actual response. A pending brief cannot authorize research or production.
The backend still requires its own approvals.

### Step 6. Review the plan

The agent groups evidence by question and tests whether study conditions support each comparison.
Reading notes can guide interpretation. Published claims need original sources. Style references supply no research evidence.
The agent flags gaps and conflicts. New research requires authorization.

The main slides must fit the speaking time. Notes and hidden backups carry supporting detail.
For a new detailed or multi-source research report, the plan maps topics to slides, notes or explicit omissions.
After preflight, the agent saves a new, immutable local [handoff](runbook.md#4-plan-preflight-and-handoff).
This step uploads nothing.

### Step 7. Inspect the delivery

The agent inspects representative slides before full production and records the installed template.
[Independent review](runbook.md#7-review-and-repair) covers the evidence, audience understanding and every rendered slide, including backups.
Without real rendering, the deck remains an unvalidated draft.

Look in `exports/` for `<project-name>.pptx`, `<project-name>-preview.pdf` and `<project-name>-notes.md` unless you chose other paths.
Only visible slides belong in the PDF. The final gate compares new deliveries with the reviewed files.
The agent reports editable content, raster images and limitations.

## Ongoing use and maintenance

- For another talk, repeat steps 2 through 7 in a new workspace.
- For revisions, give the original path and requested changes. Skip `init`. Keep saved paths, earlier accepted files and legacy contracts.
  Reconfirm only material changes outside prior authorization. Use a fresh handoff for changed evidence, assets or plans.
  Render and review each revised deck. Inspect each requested file separately for projects without `workflow_version`.
- Between jobs, follow the [update policy](upstream.md). Save local work before updates.
  Read the current backend entry again and test representative slides after an upgrade.
- For shared changes, follow [Contributing](../CONTRIBUTING.md). Use synthetic inputs and report [validation limits](validation.md).
