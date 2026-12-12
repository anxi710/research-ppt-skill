---
name: research-ppt
description: >
  Prepare, review and revise research presentations from supplied papers, notes,
  reports and results. Use for research reports, paper talks, journal clubs,
  literature reviews, progress reports and scientific tutorials.
  Delegate slide production and export to the current ppt-master backend.
license: MIT
metadata:
  version: "0.5.0"
---

# Research PPT

Build a talk that answers the research question for the intended audience.
Own the evidence, narrative, visual requirements and independent review.
Use ppt-master for slide authoring, layout implementation, export and production repairs.
Keep accepted research claims unchanged.

You need file access, code execution and image inspection.
Final acceptance requires a real PPTX renderer.
Questions about the skill and repository maintenance do not start presentation intake.

## Start at the relevant stage

Resolve the request directory, supplied paths and real skill directory before changing directories.
Run the bundled scripts by absolute path.
Read each reference when you reach its stage.

| Task | Reference |
|---|---|
| Agree on requirements and examine the evidence | [Preparation](references/preparation.md) |
| Plan the argument, style and figures | [Story and style](references/story-and-style.md) |
| Select the backend and pass the plan and template | [Production handoff](references/production-handoff.md) |
| Review, revise and deliver final files | [Review and revision](references/review-and-revision.md) |
| Learn from a reference or a user-edited deck | [Reference calibration](references/reference-calibration.md) |
| Use optional concept illustrations or configure image services | [Image generation](references/image-generation.md) |
| Set up the environment on request | [Environment setup](references/environment-setup.md) |

Keep each talk in a private workspace.
Resume from the accepted brief, original files and latest applicable handoff.
Preserve earlier versions, reviews and saved filenames.
Keep legacy workspaces on their saved contracts.

Run `scripts/workflow.py` for the steps below.
Use `--help` for arguments and `scripts/decktools.py` for extraction, cropping, audit and rendering.
Use the actual command results.
Scripts can detect changed files and missing records. They cannot establish consent, scientific validity or readability.

## 1. Agree on the brief

Inventory the supplied files before detailed reading.
Reuse prior answers and ask only about missing or conflicting requirements.
Honor the requested talk type and depth.
Otherwise propose `research_report` with `detail_level: detailed`. One source is enough.

For each new talk, run `init` with `--name`, selected `--source` files, `--minutes`, `--language` and `--audience`.
Use the workspace path it prints. The default is `./outputs/<project-name>/`.
Preserve the generated fields in `brief.json`, including `workflow_version`.
Run `intake` to capture the agreed requirements.
Record the actual user confirmation or a prior instruction that delegates these decisions and authorizes further work.
A generic PPT request does not delegate decisions.
Reopen only material changes outside the accepted scope.

## 2. Test the argument before planning slides

Read the exact source versions and inspect original figures and tables.
Record claims, source IDs, locators, conditions and limitations in `analysis/evidence.json`.
Distinguish published findings, user results, author interpretations, presenter analysis and illustrations.
Keep style references out of evidence.

For each central claim, identify what the study actually tested and what remains uncertain.
Compare methods and conditions before combining results across sources.
Keep disagreements and gaps visible. Respect offline and source restrictions.
Obtain authorization before expanding the research scope.

Record original assets and context in `analysis/figure_manifest.json`.
Preserve axes, legends, units and uncertainty. Never redraw or generate empirical plots.
Keep captions in local evidence and notes. Label teaching illustrations.

## 3. Design for the audience

Organize the argument around what the audience needs to understand or decide.
Use `design/slide_plan.json` to map topics to slides, notes, exclusions and gaps.
Include `coverage` for detailed or multi-source research reports.
Keep essential reasoning visible and fit the main talk to the time left after Q&A.

Give each page a purpose, evidence links, visual focus, reading order, notes, duration and visibility.
Keep final `display_title` and `on_slide_text` separate from planning fields.
Choose the composition, figure size and number of pages that best explain the evidence.

Apply the built-in Academic Navigator template by default.
Preserve the matching design mode and visual rules in `design/style_profile.json`.
Use `user_override` only for an actual user choice. Record the instruction and reason.
A selected template still requires installation and visual review.

Run `preflight`. Resolve errors and inspect the evidence, timing and plan before production.

## 4. Delegate production

Run `handoff` to freeze the preparation files and default template in a new handoff directory.
If the user requested preparation only, stop at the agreed stage without starting the backend.

For production, resolve the real ppt-master checkout.
For new jobs, update its configured branch when network access and user scope permit.
Record the actual revision and any update failure. Keep that revision stable throughout production and review.
Read its current entry instructions before invoking it. Follow its route and all required approvals.
Brief acceptance cannot replace backend confirmation.

Pass the copied template workspace by absolute root at the permitted selection stage.
Keep accepted copy, figures, claims and slide order intact.
Inspect representative explanation and dense evidence pages when the backend permits.
Obtain the PPTX, build receipt and applicable template installation records.

## 5. Review and deliver

Audit the final PPTX and render all slides, including hidden backups.
Prepare every requested file at its declared `output_files` path.
For a PDF preview, render the visible slides separately.
Run `review-init` only after the delivery files are ready.

1. Compare every claim, figure and note with the original evidence.
2. Follow the main talk as a listener. For new jobs, record prerequisites, transitions and timing in `audience_walkthrough`.
3. Inspect every final slide at presentation size and examine detail crops as needed.

Record concrete observations. Never approve unseen slides or reuse approvals for changed files.
Repair evidence and planning defects before creating a fresh handoff.
Return layout and export defects to ppt-master.
Continue routine repairs within scope. Render each changed deck again and review the full result.
If rendering is unavailable, label the result an unvalidated draft.

Run `gate` against the final files. For new jobs with a preview PDF, supply `--visible-render-report`.
Resolve all blockers before claiming completion.
Deliver the requested files and explain editability, image content and remaining limits.
Keep private materials, credentials and fonts out of public releases. Use synthetic fixtures for tests.
