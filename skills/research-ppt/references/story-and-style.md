# Audience, story, style and visual assets

## Adapt the narrative to the research type

Start with the requested structure. If the user leaves it open, choose a sequence that fits the research.

| Talk | Possible sequence |
|---|---|
| Integrated report | Question → necessary background → methods → evidence across materials → comparisons → limits and implications |
| Empirical paper | Phenomenon → hypotheses → controlled setup → evidence → scope |
| Method paper | Limitation → design idea → mechanism → comparisons and ablations → analysis |
| Theory paper | Definitions → example → assumptions → result → intuition → limits |
| Review | Question → taxonomy → evidence → agreement and conflict → agenda |
| Progress report | Objective → work → evidence → failure diagnosis → decisions |

Teach only the prerequisites this audience needs, such as the task, model or evaluation unit.
Include the user’s progress and next steps when the request and evidence support them.

## Synthesize materials and control depth

Organize sources around questions, mechanisms or decisions. Preserve attribution, disagreements and evidence gaps.
Use common comparison criteria only where the [evidence](preparation.md#test-the-central-claims-before-planning-pages) supports them.
A single-paper talk needs no extra sources.

Use `detail_level` to plan the explanation.

- `overview` covers the question and strongest evidence.
- `standard` adds the method and evaluation details needed to follow the argument.
- `detailed` explains definitions, assumptions, mechanisms, setup, comparisons, uncertainty and limits where supported.

Map the accepted questions to `coverage` beside `slides` in `design/slide_plan.json`.
For new `research_report` jobs, preflight requires a nonempty list at `detailed` depth or with multiple content sources.
Style references do not count toward that total. Earlier workspaces can omit the list.
Give each entry a `topic` and a `disposition`.
Allowed values are `main`, `backup`, `main_and_backup`, `notes`, `excluded` and `source_gap`.
List existing IDs in `source_ids` and `slide_ids` without duplicates.
For `main`, reference one or more visible slides only.
For `backup`, reference one or more hidden slides only.
For `main_and_backup`, reference both visible and hidden slides.
For `excluded` or `source_gap`, add a `rationale`. These entries can have empty reference lists.
Preflight rejects invalid links and slide visibility conflicts when coverage is present.
Review scientific completeness separately. Exclude irrelevant inputs with a reason.
Do not add slides merely to cite every file.

Budget main slides against agreed speaking time after reserved Q&A. Keep the reasoning
needed to understand a conclusion in the main deck; place detailed derivations, additional
ablations/data tables and optional examples in notes or genuinely hidden backups.
If must-cover content still exceeds the budget, negotiate scope or duration. Do not
silently omit it, shrink fonts or promise a detailed talk in an implausible time.

## One core visual, one page job

Give each content slide one question and one coherent visual.
A visual can combine panels, an equation, a table, a labelled teaching example or a diagram.
Guide the reader from axes or variables through the comparison to a qualified conclusion.
Use a setup page when an intervention needs separate explanation.

Write the [slide plan](../templates/slide_plan.example.json) before handoff. Preserve the approved roster during production.

| Field | Use |
|---|---|
| `display_title` | Final title. Choose a topic for foundations, a question for inquiry or a supported finding for results. |
| `on_slide_text` | Exact body copy as a list of nonempty strings. Use `[]` when there is no copy. |
| `question`, `topic`, `takeaway`, `reading_order` | Planning fields. Print only what the display copy specifies. |
| `speaker_notes`, `seconds` | Evidence locators, reading order, interpretation, limitations, transition and planned time. |

Read titles together as an outline. Read each slide aloud.
Define terms once. Keep established English terms where the audience uses them.
Replace awkward translations, metaphors and repeated disclaimers with direct definitions.
Describe what a metric measures. Preserve consequential conditions and the strength of each finding.

The default cover needs no core visual. Use only the title and supplied metadata, such as presenter, occasion, date and source.
Never copy identities, logos or confidential content from a style reference without permission.
Keep findings off the cover. Plan and time background separately unless the user accepts another opening.

Reserve space for navigation, title, gutters and sources before placing evidence.
Use a flow diagram for a sequence or align comparable observations along one axis.
Size figures for the smallest critical label at presentation size. Shorten copy or split a page before shrinking type.
Keep the main argument understandable without zoom or backup slides.

Group each claim with its qualification. Use the accepted `content_grouping.treatments`.
Default choices are `headings` for related text, `numbered_blocks` for sequences and `cards` for distinct groups.
A single diagram, equation or figure can stand alone.
Keep peer dimensions, padding and edges consistent across pages within a layout.
Preserve evidence aspect ratios independently of commentary boxes.
Record gutters and padding. Start with 24–32 px between peer cards at 1280 × 720 and scale with the canvas.
Allow for borders, shadows and text. Split crowded groups before reducing gaps.

## Style decisions

Use the built-in [Academic Navigator](../assets/academic-navigator/) unless the user chooses another design.
Preserve `design_contract_version: 1` and matching `academic_navigator` values in `brief.design_mode` and `style.design_contract.mode`.
Keep the generated absolute root, spec and `template_reference.status: selected`.
Resolve older pending choices before preflight.

For an explicit replacement or free design, set both modes to `user_override`.
Record the actual instruction in `override.user_instruction` and explain the change in `override.reason`.
Identify the rules it replaces. Font or color changes alone leave navigation, cover and grouping rules in force.
General design delegation and backend recommendations do not authorize a replacement.

Compare planned page roles, style and exceptions with the accepted brief before setting `review_status` to `verified`.
Keep `template_reference.applied` false in the preparation snapshot.
Record [installation](production-handoff.md#apply-the-selected-template) and [visual acceptance](review-and-revision.md#template-application) separately.

Use the [style profile](../templates/style_profile.example.json) as a field guide. Keep the root from `init`.
At the permitted stage, inspect rendered reference pages and formatting. Theme inheritance can hide fonts and colors from statistics.
For user-edited decks, follow [reference calibration](reference-calibration.md). Repeated user edits take priority over generic defaults.
Separate measured observations, user requirements and inferences. Keep private content and identities out of reusable examples.

### Typography and color

Keep the accepted canvas and typography. Default to Times New Roman for English and Microsoft YaHei for Chinese.
Preserve `latin_font_family` and `cjk_font_family`. Use `Times New Roman, Microsoft YaHei` for `typography.font_family` and default roles.
The Latin face comes first because Microsoft YaHei also covers Latin characters.
Make sure that production and rendering can use both fonts. Report missing faces.
Record equivalent backend script mappings and preview differences. Inspect mixed-script line fit in the final PPTX.
Respect saved styles and explicit font choices.

Give each `typography.roles` entry a family, `font_size_px` and agreed weight. Record cover and backup exceptions.
Keep native body text neutral. Record `palette_policy.accent_colors` and `max_accent_colors` with one emphasis color by default.
Keep original figure lettering and data colors intact.

### Navigation and page numbers

Keep `section_navigation` enabled for the default design. Fill its empty list from the actual talk.
Record ordered IDs, short labels, applicable pages, geometry, font role and active and inactive treatments.

- For `scope: "main_talk"`, give each section a visible, non-exempt slide. Map applicable slides by `section_id`.
  List cover, closing and other exceptions in `exempt_slide_ids`.
  Hidden slides can omit the strip and ID or reuse a main section. Never create a backup-only tab.
- For `width_mode: "content"`, use the coordinates in the handoff. On a 1280 px canvas, start at x48, y20.
  Align with the title. Keep height at 44 px and total width within 1184 px, ending by x1232.
  Size all tabs for the longest numbered label with 24 px padding per side.
  Round up to 8 px with a 128 px minimum. Scale geometry with the canvas.
  Keep a positive `tab_gap_px`, initially 16 px. Leave visible gaps without a continuous rail.
  Keep positions fixed. Shorten labels or replan overflowing sections. Never stretch a short group to fill the width.
- Highlight one section with the active fill. Omit an extra active underline. Keep the separate divider below the body title.
  Measure final labels and inspect the PPTX for spacing, alignment and clearance.
  Older profiles without `width_mode` retain their geometry. An accepted alternative can change or omit the strip.

Record navigation, the title separator and numbering together in `page_chrome` with geometry and exceptions.
Map cover IDs to visible slides. Title-only covers can omit body navigation and the divider.
Keep the lower-right badge clear of sources and data. Show only the current physical page number on its background.
Count covers and hidden slides in the sequence unless the user explicitly changes the convention.

### Copy and citations

Keep `communication_contract` v1 in new profiles with final copy rules and `citation_placement`.
Choose `compact_footer`, `notes` or `per_slide`. For `per_slide`, specify one of the first two on every page.
Keep necessary labels, conditions and disclosures visible even with citations in notes.
The explicit policy takes precedence over `source_footer`. Preserve earlier contracts.

Within the permitted backend workflow, prototype the opening, a mechanism or foundation page and a dense result.
Judge legibility and wording at presentation size. Reuse accepted patterns without imposing layout or slide quotas.
Review audience copy and reference match separately after export.

## Figure handling

When `external_visuals` permits background or benchmark images, seek primary sources even if the supplied paper has none.
Respect source-only, offline and no-web restrictions. Stay within the agreed topic and preserve the supplied paper version.
Prefer original papers, official project documentation or dataset pages. Read the original page and inspect each image.
If no suitable image exists, use a labelled native schematic or record the gap.

In the [figure manifest](../templates/figure_manifest.example.json), keep original source IDs, versions and locators.
For external context, record the URL, author, title, version, retrieval date, local file, hash and available usage terms.
Use `context_illustration` with `usage: context_only` and a permitted `purpose` of `background` or `benchmark_context`.
Record unique content `source_ids` and a `source_locator`. Distinguish benchmark versions and credit the source.
Keep full locators in notes. Never use context to claim new results or imply that it depicts the focal experiment.

Use original pixels. Never redraw or generate measured results.
Measure PDF crops in points from the top left of the visible unrotated page.
For rotation or unusual page boxes, normalize a separate copy and update provenance.
Never infer coordinates from previews of unknown resolution. Preserve original colors and scales.

For original figures and tables, compare both files before marking the asset verified.

| Record | What to preserve |
|---|---|
| `path` and `sha256` | Display crop with original colors and proportions. Remove surrounding prose, caption, figure number and excess margins unless the user requests otherwise. |
| `context` | Separate image of the full source context with its provenance. |
| `caption_provenance` | Caption text and locator. Keep the explanation and full locator in notes. |

Use `figure_policy.display_region: body_only` and `caption_policy: notes_only` by default.
Keep axes, units, legends, symbols, panels, headers, footnote markers and uncertainty visible.
Bind shared legends to their panels. Add concise native labels for conditions that affect interpretation.
Keep decorative icons off data. Include accessibility descriptions in the inventory or notes.

For dense tables, use labelled original excerpts with headers, baselines, methods and uncertainty such as SEM.
Disclose the selection. Keep full context locally and the complete table in a hidden backup when useful.
Widen the panel or split the comparison if critical values are unreadable.
Use editable labels and diagrams. Describe raster plots accurately when reporting editability.
For optional [generated concepts](image-generation.md), register the illustration separately from evidence.

## Exit review

Every visible content page has a question, core visual, source links, notes and duration;
the title-only cover retains its explicit role and metadata constraints. Main
conclusions receive more time than routine setup; detailed proof/ablation/Q&A material
can become real hidden backup slides. Summed durations are planning estimates only.
Compare the deck and notes with the accepted scope and coverage list. Are the important
questions explained, not merely named? Do the sources form a connected argument? Are
omissions and evidence gaps visible? Detailed coverage is a judgment, not a slide count.
