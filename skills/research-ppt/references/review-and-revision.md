# Review, revision and delivery

## Assemble the delivery candidates

Use the final PPTX at the declared path for audit and rendering.
If the user only wants a PDF or notes, retain the reviewed PPTX in the private workspace.
Run `decktools.py audit` against the plan.
For Academic Navigator, add `--academic-navigator`.
Each blue badge must contain a native PowerPoint slide-number field, including on covers and hidden backups.
The gate repeats this test.

Verify ZIP/XML relationships, slide count/order, native text existence, note content, hidden
flags and time-budget consistency. Box-boundary warnings need human/agent interpretation:
intentional bleed is possible. Grouped/rotated shapes, theme inheritance and SVG handling
require visual review even if no machine warning appears.

If the backend lacks hidden-slide controls, audit the [separate delivery copy](production-handoff.md#requested-output).
Compare it with the raw export. Only planned visibility attributes and the existing `HiddenSlides` count can change.
Read the resulting slide order and flags through Presentation relationships. Bind all acceptance records to that copy.

Render the final PPTX in a real renderer. Use a temporary ZIP/XML-only copy to expose hidden
slides for QA; do not resave the deck through a library merely to toggle visibility, because
unsupported advanced objects could be altered. Keep the original file unchanged. Record
renderer identity, slide mapping, source PPTX hash and per-image hashes. The visible-only PDF
is a separate delivery; all-slides QA must include every backup.

Prepare each requested file before running `review-init`.

- For a preview PDF, run `decktools.py render-pptx` again without `--include-hidden` in a fresh directory.
  Compare the visible slide mapping with the final deck.
  Copy the unchanged `main_slides.pdf` to `output_files.pdf` and retain the visible render report.
- For separate speaker notes, export the final notes as nonempty UTF-8 Markdown at `output_files.speaker_notes`.
  Compare the notes with the final slide order, including backup labels and source locators.
- For additional requested files, use their declared paths and inspect their contents.

Run `review-init` with the all-slide render report and the applicable handoff.
It creates a pending form. New workspaces also record requested file paths and SHA-256 hashes in `delivery_files`.
Never copy pass values from a previous review.
Use the same form for all three passes and record concrete slide observations in `comments`.

## 1. Review the science

Compare the deck and notes with the accepted scope, depth and coverage.
Reject missing required topics or an abstract where the user requested detail.
Keep published findings, user results and interpretations distinct. Retain exclusions and source gaps.
Trace each central claim to its [evidence](preparation.md#test-the-central-claims-before-planning-pages).
Recheck numbers, denominators, thresholds, units, budgets, model conditions, comparisons and uncertainty.
Never combine incompatible protocols because two graphics line up.

For `external_visual_provenance`, compare context images with their original sources, versions and credits.
Keep them distinct from the focal experiment. Explain any omitted useful background or benchmark image.
Inspect generated concepts for invented scientific details, interfaces, data, text, style drift and misleading attribution.

## 2. Walk through the main talk as a listener

Follow the visible pages and spoken explanation in order, with only the agreed audience knowledge.
First read the titles together. Then follow the reasoning from the question to the conclusion.
Identify where the listener learns each necessary term, how to read the evidence and why the next step follows.
If a conclusion depends on opening a hidden slide, move the necessary reasoning into the main talk.
Compare the planned seconds with the explanation and transitions, reserving the agreed Q&A time.
Distinguish estimates from measured rehearsal times.

In new workspaces, complete the single `audience_walkthrough` field in the review.
Describe a concrete transition, the evidence the listener can interpret and the fit to the speaking budget.
Keep slide-specific findings in the existing page comments, including for earlier workspaces.
Record any unresolved issue that prevents delivery in `unresolved_blockers`.

## 3. Inspect the rendered slides

Inspect each full-size slide and any detail crops. Compare the title with the figure and read the notes.
Make sure that definitions precede results and that teaching examples have labels.
Use the montage for consistency only. Record actual observations for each applicable pending item.

### Template application

For Academic Navigator, compare the [installation record](production-handoff.md#apply-the-selected-template) with the snapshot and installed files.
Inspect the actual spec and prototypes for any claimed adaptations. Reject missing records or unexplained changes.

Start with a cover, an explanation and a dense evidence page at the permitted stage.
Then judge `template_application` separately on every final page against the accepted design and its exceptions.
Matching hashes, other passing fields and representative slides cannot establish visual acceptance.
If a required element disappears, report its slide and return the defect to production.

For `user_override`, inspect the instruction, reason, retained requirements and actual selection and application evidence.
An explicit no-template choice needs review against its own rules. Never invent an override to excuse a lost template.

### Projection readability

Inspect each full slide at its intended presentation size. Start with the longest title, densest body and smallest critical labels.
Read the title, body, navigation, numbers and figure labels without zoom.
For the default design, complete `projection_readability` on every page, including covers and hidden backups.
Denser Q&A material still needs a usable reading view. Record the reason for any exception.

Use the [accepted style profile](story-and-style.md#style-decisions) and final PPTX renders for each applicable item.

| Review item | What to inspect |
|---|---|
| `figure_framing` | Compare crops with full context. Preserve aspect ratio, axes, labels, panels, legends, headers, baselines, units and uncertainty such as SEM. Keep necessary conditions visible. Keep removed captions in local evidence and notes. |
| `section_navigation` | Compare label order, positions, equal widths and scaled `tab_gap_px` with the handoff. Match the single active fill to `section_id`. Keep visible gaps, no extra underline and a separate title rule. |
| `typography_consistency` | Compare family, size, weight and line breaks across roles. Inspect mixed English and Chinese for font substitution. Check original figure lettering separately. |
| `palette_consistency` | Compare emphasis colors with the allowed palette. Preserve the meaning of source colors. |
| `page_chrome` | Inspect the title-only cover, separate background, divider clearance and lower-right current-page badge. Respect recorded exceptions. |
| `content_grouping` | Follow the reading order. Keep claims with qualifiers. Compare peer dimensions, padding, edges and gutters across pages. Inspect borders, shadows and overlaps. Evidence frames can differ from commentary. |
| `audience_copy` | Compare titles and text with the display plan. Read titles as an outline. Inspect wording, terminology, equations and time indices. |
| `reference_match` | Compare composition, type roles, figure size, annotations and citations with reference pages or the accepted style basis. |

For `scope: "main_talk"`, exclude sections that appear only on backups or exempt covers.
Hidden slides can omit tabs or reuse a main section.
For `width_mode: "content"`, compare actual coordinates with the handoff.
Keep the group aligned with the title and leave space around each label.
Reject a continuous bar or short group stretched across the page.

If a table is too small, widen its panel or use labelled original excerpts with headers and full context.
Move the full table to a hidden backup when useful.
Keep the values and their interpretation readable together. Notes cannot fix an ambiguous visible result.

Compare native text frames with the intended areas. Look for extra wraps, isolated characters, clipping and overlap.
Inspect both script fonts in navigation, titles, annotations and badges.
A valid SVG or a font declaration cannot prove that the exported PPTX fits.
Repair through the current backend. Preserve scientific conditions and font roles.
After font or export changes, render again and inspect every affected page and recurring role.

## Defects and repair

Classify issues as `evidence`, `narrative`, `asset`, `layout`, `export`, `notes` or `timing`.
Blockers prevent acceptance. Give a written reason for any remaining warning.
Models can assist review. Never approve unseen pages.

Group related issues into [repair requests](production-handoff.md#revision-requests).
Send layout and export defects to ppt-master. For source or claim problems, update preparation and regenerate the handoff first.
For splits or reordering, reconcile slide IDs, physical order, navigation, numbering, visibility, coverage, notes and time.
Preserve earlier versions. Render every new deck and review every final page, including recurring elements.
Record the actual reviewer and mode. One agent can conduct a distinct review pass.

Fix routine readability defects within the accepted scope without asking again.
If local adjustments fail, simplify the composition or revise the evidence selection with full context.
When no justified repair remains, report the source, renderer or scope limitation and label the affected output.
A retry limit cannot turn failure into approval.

## Gate and audit trail

After all three passes, run `gate` with the reviewed files and the all-slide `--render-report`.
For a new job with a PDF preview, also pass the separate report through `--visible-render-report`.
The gate compares the preview hash, source PPTX hash, visible slide order and PDF page count.
It compares all requested files with the review and requires a written audience walkthrough.
The gate also tests the handoff, source and asset hashes, audit, receipt and every reviewed page image.
Reviewers judge scientific accuracy, audience fit and readability.

If any reviewed file changes, refresh its dependent exports and start a new review.
Never edit saved hashes to force agreement.
If no renderer is available, label the output an unvalidated draft and state what remains uninspected.

Earlier briefs without `workflow_version` keep their original review format and gate.
Inspect all requested delivery files separately for these jobs.
Do not add fields to an accepted brief merely to resume it.

## Delivery and iteration

Deliver only the requested files after the gate passes.
Include a source package only with authorization.
Honor the [saved delivery paths](preparation.md#intake) and keep previous versions.
Use fresh filenames for revisions. Inspect and hash the actual delivery copies.
Keep the all-slide QA PDF private. Deliver only the visible preview when requested.
Record editable/raster elements and font requirements; never redistribute font binaries.

A skill release must not include the private talk's PDFs, original images, institution logos,
unpublished data, personal identities or secrets. Generalize lessons into rules and synthetic
fixtures. Permission to create a public skill repository does not imply permission to publish
all inputs used by that skill.

When the user supplies a manually edited final version, follow
`references/reference-calibration.md` to align the pair and turn repeated edits into
project-local rules. Preserve the main-deck choices without imitating accidental lost
notes, clipping or changes in evidence strength. Public improvements use synthetic data.
