# Evidence preparation

## Intake

Use this flow for a new talk. For revisions, restore the accepted brief and reopen only affected decisions.
Skip intake for repository maintenance and questions about the skill.

### Establish what is already known

Read the request, prior instructions and workspace records.
Resolve all relative paths from the request directory before changing directories.
Inventory the supplied files, including supplements. Report missing or unreadable inputs.
Use each supplied version for its own claims. Never silently substitute a newer public version.

Before acceptance, limit inspection to file availability, source identification and small template previews.
Wait for acceptance before substantive reading, claim selection, story design or production.

### Resolve essential decisions interactively

Reuse existing answers. Ask one to three short questions at a time about missing or contradictory essentials.
Offer concrete choices and delegation where appropriate. Propose minor defaults in the summary.

| Decision | Record in `brief.json` |
|---|---|
| Scope | Research question, purpose, exclusions, connection to the user’s work and ordered `sections`. An empty list allows a proposed structure. |
| Type | Propose `research_report` even for one source. Honor requests for `paper_talk`, `literature_review`, `progress_report` or `method_tutorial`. |
| Depth | Propose `detailed` unless the user prefers `standard` or `overview`. Agree on omissions or extra time if notes and backups cannot resolve a timing conflict. |
| Audience | Role, prior knowledge and intended learning or decisions. |
| Time | Resolve `qa_time_included`. If true, reserve positive `qa_minutes` below `target_minutes`. Otherwise use zero. Budget visible slides against the difference. |
| Language and design | Slide and delivery languages, density, tone and which visual or layout features to follow. |
| Delivery | Nonempty `deliverables`, file destinations, confidentiality and other explicit constraints. |

Choose a short topic or title for `--name` in the talk language. Avoid unsupported claims.
Run `scripts/workflow.py init` from the request directory with the resolved script path.
If you change directories first, pass an absolute `--project` based on the original directory.
Use a new empty workspace. The default is `./outputs/<project-name>/`.
Init cleans unsafe characters, keeps Chinese and adds `-02`, `-03` and later suffixes for collisions.
Without `--name` it uses the first source filename stem.

Use one `--source` per selected file. Keep the printed workspace path and generated [brief](../templates/brief.example.json).
Preserve source IDs, original copies, paths and hashes. Record exact versions and assign roles before acceptance.

- Use `research_source` for primary research and `background_reference` for foundations.
- Use `reading_note` for interpretations and `user_result` for the user’s own results. Keep each distinct from published findings.
- Use `style_reference` only for design. Exclude these IDs from evidence, original figures and tables.
  If a deck also supplies evidence, identify the content source and its role explicitly.

Keep `workflow_version: 1` separate from `design_contract_version: 1` in new workspaces.
Without `--template`, init proposes Academic Navigator in `design_mode` and `style_intent`.
With a supplied template, it selects `user_override`. Follow the [design rules](story-and-style.md#style-decisions) for both modes.
Selection alone establishes neither consent nor actual application.

Give requested files distinct workspace-relative paths in `output_files`.
Defaults under `exports/` are `<project-name>.pptx`, `<project-name>-preview.pdf` and `<project-name>-notes.md`.
Honor explicit paths. Keep saved filenames on resume. For revisions, choose unused paths before handoff.

### Confirm the brief and record the response

Run `python scripts/workflow.py intake --project <private-workspace>` from the resolved skill directory.
Show the workspace path, sources, decisions and consequential assumptions.
Separate user requirements, proposed defaults and explicitly delegated choices.
Ask for confirmation or corrections and wait unless a prior directive already covers the work.
After changes, refresh the summary. Reuse accepted decisions and any applicable authorization.

Keep `intake_confirmation` in `brief.json` accurate.

- Leave `status` pending until the user accepts (`confirmed`) or authorizes proceeding with delegated choices (`delegated`).
- Put the actual instruction or a retrievable conversation reference in `user_response`. Never invent a quote.
- Keep the generated `requirements` snapshot intact. It covers audience, timing, Q&A, language, purpose,
  sections, style intent, deliverables and source IDs, hashes and roles. It includes type, depth, workflow and design versions
  and design mode when present. It excludes assumptions and source version labels.
  Preserve missing fields in older accepted briefs.

A generic PPT request, silence, elapsed time or a successful script cannot establish consent.
Delegation covers only the stated choices. Permission to choose the style leaves an unknown audience or duration unresolved.
Make sure that the actual conversation supports the record. The tool can only compare the snapshot and brief.
Reconfirm changed requirements, source identities, hashes or roles outside the delegated scope.
Pass the accepted brief and directive to production. Never manufacture backend approvals or design locks.

## Evidence ledger

Use the [evidence example](../templates/evidence.example.json) for each important claim.
Record its ID, statement, kind, source IDs, exact locator, conditions, limitations and unresolved issues.
Give each number units and a denominator where applicable. Set review status only after reading.

For synthesis, qualify each locator by source, such as `S1: Table 2` or `S3: results.csv, row 4, accuracy`.
Preserve differences in datasets, protocols, units, sample size and uncertainty. Never average incompatible benchmarks.
Keep original terminology. Distinguish what authors claim from what the experiment isolates and what the presenter infers.
Keep hypotheses, nonsignificant comparisons and benchmark limits within their demonstrated scope.

## Reading strategy

Read the problem, contributions, formalization, method, metrics, results and limitations.
Read supporting appendices. Interpret axes, legends, scope and captions before selecting figures.
Use native text and rendered pages first. Reserve OCR for image-only content.
Inspect numerals, signs, subscripts and axes manually. Record discrepancies when the parser loses table columns.

Use project reports for objectives and progress. For raw data and logs, record processing steps and file, column and row locators.
Use notes for leads. When an original is absent, attribute the claim to the secondary source and flag the gap.
Follow [figure handling](story-and-style.md#figure-handling) for external background images within the permitted scope.
New substantive claims require an accepted scope or permission to resolve the gap.

## Test the central claims before planning pages

Start from the question that the audience needs to answer.
For each central claim, follow the argument back to the original evidence.

| Question | What to record in `analysis/evidence.json` |
|---|---|
| Where does the previous approach fail? | The observed limitation, comparison and conditions under which it occurs. |
| What does each design choice address? | The proposed mechanism and the evidence that isolates its effect, if any. |
| How far does the result generalize? | The measured outcome and scope, plus any competing explanation that the study leaves open. |
| Can the studies support one comparison? | Comparable settings, protocol differences, contrary results and missing information. |
| What can this audience conclude? | A qualified statement, its source and any separate presenter interpretation. |

Use the existing `statement`, `kind`, `conditions`, `limitations` and locator fields.
For example, if two studies use different test sets, describe each result under its own conditions.
Do not rank the methods from those scores alone.
For a theorem, examine the assumptions and the scope of the proof instead of demanding experimental evidence.
If an accepted claim conflicts with the source, flag the conflict before changing that claim.
Mark an unresolved issue that prevents a defensible talk with `unresolved_blocker: true`.
