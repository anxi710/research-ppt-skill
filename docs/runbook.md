# Runbook

[Usage guide](usage.md) · [中文指南](usage.zh-CN.md) · [Environment setup](../skills/research-ppt/references/environment-setup.md) · [Synthetic backend test](pr3-acceptance.md)

Use one Bash session with Python 3.11 active. Run each block after its prerequisites.
Stop on errors. The agent must read the sources, judge the claims and inspect the slides.

## 1. Confirm requirements and initialize a workspace

Follow [intake](../skills/research-ppt/references/preparation.md#intake) for a new talk.
Reuse supplied answers. Resolve the audience, purpose and time before initialization.
For revisions, [resume the original workspace](usage.md#ongoing-use-and-maintenance) without `init`.

This example starts in the checkout root. Replace `<path-to-material>` and the four filenames.
Resolve relative paths from the request directory before any `cd`.
If you change directories, use absolute script and input paths. Pass an absolute `--project` for a new empty workspace.

```bash
scripts="$PWD/skills/research-ppt/scripts"
flow="$scripts/workflow.py"
tools="$scripts/decktools.py"
materials="<path-to-material>"
name=synthetic-research-report
p=$(python "$flow" init --name "$name" \
  --source "$materials/paper-a.pdf" --source "$materials/paper-b.pdf" \
  --source "$materials/reading-notes.md" --source "$materials/experiment-results.csv" \
  --presentation-type research_report --detail-level detailed \
  --minutes 25 --language zh-CN --audience "AI researchers outside this subfield")
printf '%s\n' "$p"
qa="$p/qa"
```

Select one `--source` per file. Use the printed path in `p`, including any suffix.
For a requested reference deck, add `--template "/path/to/reference.pptx"` to `init`.
Without this option, the proposal uses Academic Navigator.

Complete `$p/brief.json` from the conversation. Use the [pending example](../skills/research-ppt/templates/brief.example.json) for field names.
Keep the generated IDs, paths, hashes and both version fields.

| Fields | What to record |
|---|---|
| `sources` | Exact versions and roles. Here the papers use `research_source`, notes use `reading_note` and results use `user_result`. Use `background_reference` for background and `style_reference` for design only. |
| `purpose`, `sections`, `language` | Research question, required order and languages. Record assumptions and any requested research connection separately. |
| `qa_time_included`, `qa_minutes` | Here use `true` and `5` for 20 minutes of speaking time. For Q&A outside the budget, use `false` and `0`. |
| `style_intent`, `design_mode` | Match the style profile. A `user_override` needs a reason and the actual user instruction. |
| `deliverables`, `output_files` | Give each requested file a distinct workspace-relative path. Choose unused names for revisions. |

```bash
python "$flow" intake --project "$p"
```

Show the summary. Keep `intake_confirmation.requirements` intact.
Record `confirmed` or `delegated` in `status` only for actual acceptance or explicit authorization covering these choices.
Put the quote or retrievable reference in `user_response`. Wait for unresolved decisions before step 2.
A pending or stale snapshot blocks handoff.

## 2. Read sources and inspect style

For the first paper, adjust the page range to its length. Repeat for other PDFs.

```bash
pdf="$p/inputs/source_01.pdf"
python "$tools" extract-pdf --pdf "$pdf" --out "$p/analysis/paper.md"
python "$tools" render-pdf --pdf "$pdf" --pages 1-5 --dpi 160 --out "$qa/source-pages"
```

PDFium extracts available text without OCR. Open the page images for figures and tables.
Read the supplements and other formats with suitable tools.
Follow the [evidence rules](../skills/research-ppt/references/preparation.md#evidence-ledger) for conflicts, comparisons and limits.

Only for a supplied PPTX template, inspect its objects and render it to see inherited styles.

```bash
python "$tools" inspect-template --pptx "$p/inputs/template.pptx" --out "$p/analysis/template"
python "$tools" render-pptx --pptx "$p/inputs/template.pptx" --include-hidden --out "$qa/template"
```

## 3. Prepare original figures

For each PDF, create a separate crop list from inspected regions.
In `analysis/crops-S1.json`, give each display and context crop its own `id`, `pdf_page` and `bbox_pt`.
Use one-based pages and PDF points from the top left of an unrotated page.
For unusual geometry, test a known region first. Normalize rotated copies separately and record their origin.

```bash
python "$tools" crop --pdf "$pdf" --manifest "$p/analysis/crops-S1.json" \
  --out "$p/assets/paper/S1" --dpi 360
python "$tools" montage --images "$p/assets/paper/S1" --out "$qa/figures-S1.png"
```

Compare each crop with its full context. Inspect axes, labels, legends and units.
Merge paths and hashes from `crop_report.json` into `analysis/figure_manifest.json`.
Record observations before setting `review_status` to `verified`. See the [figure example](../skills/research-ppt/templates/figure_manifest.example.json).

Register supplied images directly. Label new plots from data as analysis and record the computation and exclusions.
Follow [figure handling](../skills/research-ppt/references/story-and-style.md#figure-handling) for external context
and [image generation](../skills/research-ppt/references/image-generation.md) for concept illustrations.

## 4. Plan, preflight and handoff

Complete `analysis/evidence.json`, `design/style_profile.json` and `design/slide_plan.json`.
For new detailed or multi-source research reports, fill [coverage](../skills/research-ppt/references/story-and-style.md#synthesize-materials-and-control-depth).
Exclude style references from the source count. Budget the visible slides and prepare notes and hidden backups.

Follow the [design rules](../skills/research-ppt/references/story-and-style.md#style-decisions).
Fill actual sections, slide mappings and cover exemptions. Preserve the default template root, spec and `selected` status.
Keep `applied` false until production. Resolve pending legacy choices before preflight.

```bash
python "$flow" preflight --project "$p" --out "$qa/preflight.json"
```

After a pass and manual inspection, use a new run ID. Keep the snapshot and its local assets private.

```bash
run=$(python "$flow" handoff --project "$p" --run-id run-01)
```

## 5. Produce with ppt-master

Follow the [production contract](../skills/research-ppt/references/production-handoff.md) and [upstream procedure](upstream.md).
Resolve the real backend path. Read its current entry instructions before invoking it.
Give the production agent `$run/handoff.md`. Preserve every backend gate.
For Academic Navigator, submit the absolute `$run/template/` root at template selection.
Inspect representative pages before full production. Keep work in `$p/production/`.

Use `$run/build_receipt.template.json` to create `$p/production/build_receipt.json` from observed results.
Record the actual revision, commands, outputs and hashes.
For the default design, follow the [installation record requirements](../skills/research-ppt/references/production-handoff.md#apply-the-selected-template).

## 6. Prepare all requested files

Use `output_files` from the brief and fresh render directories.
If the user requests only PDF or notes, keep the reviewed PPTX in the private workspace.
For a different design, omit `--academic-navigator`.

```bash
deck="$p/$(python -c 'import json, sys; print(json.load(sys.stdin)["output_files"]["pptx"])' < "$p/brief.json")"
python "$tools" audit --academic-navigator --pptx "$deck" \
  --plan "$p/design/slide_plan.json" --out "$qa/machine-v1.json"
python "$tools" render-pptx --pptx "$deck" --include-hidden --out "$qa/render-v1"
python "$tools" montage --images "$qa/render-v1/pages" --out "$qa/montage-v1.png"
```

For a requested PDF, render the visible slides separately.

```bash
python "$tools" render-pptx --pptx "$deck" --out "$qa/render-visible-v1"
```

Compare the visible order with the PPTX.
Copy `$qa/render-visible-v1/main_slides.pdf` unchanged to `output_files.pdf`.
For separate notes, export UTF-8 Markdown from the final deck to `output_files.speaker_notes`.
Prepare every other requested file before review.

## 7. Review and repair

Start the review with the all-slide report.

```bash
python "$flow" review-init --project "$p" --pptx "$deck" --handoff "$run" \
  --render-report "$qa/render-v1/render_report.json" --out "$qa/review-v1.json"
```

Perform the [three review passes](../skills/research-ppt/references/review-and-revision.md).
Compare claims with sources. Record prerequisites, transitions and timing in `audience_walkthrough` for new projects.
Inspect every rendered slide and necessary detail crop, including hidden slides. Never automate approvals.

Send layout and export defects to ppt-master. For changed evidence, assets, time or plans, repeat the handoff.
After repairs, regenerate affected exports and repeat the full review with fresh records.

## 8. Run the final gate and deliver

Include `--visible-render-report` only for a new workspace with a PDF preview.

```bash
python "$flow" gate --project "$p" --pptx "$deck" --handoff "$run" \
  --render-report "$qa/render-v1/render_report.json" \
  --visible-render-report "$qa/render-visible-v1/render_report.json" \
  --audit "$qa/machine-v1.json" --review "$qa/review-v1.json" \
  --receipt "$p/production/build_receipt.json" --out "$qa/final-gate-v1.json"
```

The gate compares `delivery_files` with the actual files and validates the visible preview.
For old briefs without `workflow_version`, inspect requested files separately.
Report paths, slide and backup counts, time, backend revision, editability and limitations.
Without real rendering, label the deck an unvalidated draft. Keep private files out of public repositories.
