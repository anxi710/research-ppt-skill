# Production delegation contract

## Ownership

The skill owns claims, communication, assets and independent review.
ppt-master owns routing, specifications, layout, native objects and export.
Map the approved brief to its current requirements. Keep all confirmation, integrity and attribution gates.
Report conflicts to the user. Never fabricate a confirmation or a design lock.

## Discover current backend

For a handoff-only request, leave the receipt pending and report outstanding work. Do not start or update the backend.

Before production, follow [backend discovery](environment-setup.md#3-inspect-and-configure-the-current-backend).
Resolve the actual local checkout from the configured submodule or supplied path, relative to the request directory.
Never infer an installation from a URL or earlier session.
Read its current entry instructions. Use only the commands documented for the selected route and revision.

Record the real path, revision, dirty state, remote, license observation and document hashes in `analysis/backend.json` or the receipt.
An offline probe cannot establish freshness or successful production.
Keep the revision fixed through review. Reproduce earlier jobs at their recorded revision.
Start a new build and review after an upgrade.

## Handoff

After preflight, create a fresh `handoff/run-*/`.
Give the backend the production brief, frozen preparation records and local source and asset references.
Keep the pending `build_receipt.template.json` for actual build results.
The helper makes no model calls or uploads. Work under `production/` and leave the backend checkout untouched.

Preserve the accepted narrative, depth, coverage, evidence roles, comparisons, notes and hidden backups.
Pass each page’s requirements, section mappings and exceptions. Keep body-only crops, visible legends and consequential conditions.
Keep full captions in local evidence and notes. Preserve the distinction between illustrations and evidence.
If the content cannot fit, propose scope or timing changes before removing material.

## Apply the selected template

Use the [accepted design mode](story-and-style.md#style-decisions). Resolve legacy pending choices before preflight.

For `user_override`, retain the actual instruction and reason.
Apply a replacement through the backend workflow and retain its selection and application evidence.
The default snapshot and receipt schema apply only to `academic_navigator`.
An explicit no-template choice needs a supporting instruction. It needs no installation record.
A rejected template requires resolution. Never silently switch to free design.

For Academic Navigator, use the immutable snapshot from the handoff, including `templates/` and portable sibling assets.
In `manifest.json`, `template` records `source_root`, `snapshot_root`, `manifest` and `sha256`.
Resolve `snapshot_root` relative to the handoff. Pass that absolute workspace root at template selection.
A style name or the inner `templates/` directory alone can lead to free design.
The digest of `template/manifest.json` identifies the snapshot. Its `files` map records hashes by relative path.
Never substitute a later version of the installed skill.

Follow the current backend sequence. Where required, read only candidate frontmatter before selection.
Use its documented delegation path for authorized choices.
After selection, validate and install through the supported route. Read the full project-local specifications and SVG prototypes when allowed.

Save the backend's explanation of template application.
Record the installed package and the mapping from page roles to prototypes.
Explain the adaptations and how they preserve the accepted style rules.
A style-only or flat reuse label does not waive those rules.
Do not force the talk's chapters, scientific content or page count to match the prototypes.
Adapt the composition and figure size to the comparison or mechanism on each page.
Preserve the required typography, navigation, title rules and native slide-number fields.

For the default contract, complete the receipt's `template_application` after actual
installation: `status: "applied"`, `handoff_template_sha256`, an absolute
`installed_template_root`, and `application_record: {path, sha256}`. The record path is
relative to the private workspace. Start from the handoff's
`template_application.example.json`; do not mark its pending example as a real receipt.

Repeat `handoff_template_sha256` and `installed_template_root` in the record. Explain the adaptations in `application_notes`.
Map every snapshot-relative key in `files` to a distinct installed file with `{path, sha256}`.
Use paths relative to the installed root and actual installed hashes.
SVG bytes must match exactly. The backend can qualify the spec filename and insert only its documented provenance line.
Compare the complete mapping with the snapshot and installed files. This record belongs to the parent skill.
Independent review still needs the actual slide renders.

## Preserve communication and output requirements

Pass the communication contract and reference observations from the style profile to the backend.
`display_title` and `on_slide_text` contain the intended visible copy.
The planning fields are `question`, `topic`, `takeaway`, reading order and notes.
Unless the plan selects them for display copy, use them only for planning and speaking.
Apply the recorded terminology, citation placement, opening/closing and backup choices.
Keep full source locators in notes. Keep necessary experimental conditions on the slide.
Use the backend's supported math route. Inspect subscripts, superscripts and time indices after export.

Pass `project_name` and `output_files` from the [accepted brief](preparation.md#intake).
Keep build filenames separate from delivery paths. Preserve earlier versions.
Record actual paths and the backend font mapping in the receipt.
Follow [delivery preparation](review-and-revision.md#assemble-the-delivery-candidates) before review.

## Requested output

A real PPTX with native editable text/annotations when requested, original source figures,
notes on each page, and genuine hidden flags for backups. Return build inputs/source paths,
commands actually run, backend identity, exported paths, source hashes and known limits.
Do not convert entire slides into background screenshots and call the result editable.

If the current backend has no documented control for hiding slides, preserve its raw
export and report, then make a separate delivery copy with a limited ZIP/XML visibility
repair. Resolve the planned slide order through `ppt/presentation.xml` and its
relationships; do not assume a part filename equals its physical page number. Set
the unqualified `show="0"` attribute on each planned backup's `<p:sld>` root, retaining
visible pages' intended state. If `docProps/app.xml` already has `HiddenSlides`, update
its count. Preserve every other package part and slide-content node; do not regenerate
the deck, alter its content, or resave it through a presentation library just to set
visibility. Read back the final order and flags against the plan. Record the repair
and both artifact paths; hash, render and independently audit the exact delivery copy.
The backend's raw-export report does not validate this changed copy. An unresolved
plan/part mapping or hidden-state mismatch blocks acceptance.

Inspect representative pages before expanding the deck, within the backend's allowed
workflow. Line breaks, grouping, font fit and mathematically equivalent typesetting can
change presentation without rewriting the approved copy. A wording/page-count/claim/figure
change is a contract change, not a silent design tweak.
Send it back to the orchestrator, update the plan, then take a fresh handoff snapshot.

## Revision requests

Follow [defect routing](review-and-revision.md#defects-and-repair).
Give each issue an `id`, `slide_id`, category, severity, evidence or screenshot, requested change and acceptance criteria.
Preserve numeric labels, figure identity and unaffected slides during cosmetic repairs.
Record changed slides, unresolved issues and the new artifact path in the repair receipt.

When adding a background to an existing native content unit, keep it beneath that
unit's text and evidence in the same semantic group through the backend's supported
edit route. Inspect the final PPTX for occlusion and stacking order; SVG order alone
does not establish the exported native order.
Give each editable paragraph its planned line width through the backend's current
text-frame contract. Widening a surrounding panel does not widen its child text boxes;
check the actual PPTX for unintended wrapping before accepting consistent-looking cards.
