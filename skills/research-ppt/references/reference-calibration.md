# Learn from a user's edited final deck

Use a reference deck or a generated deck and its user-edited version.
Preserve the originals. Keep comparisons private. This analysis starts no new talk.

## Compare what actually changed

Render the available decks. Align pairs by content. A single reference needs no comparison deck.
Inventory native text, formulas, image hashes, bounding boxes, hidden flags and notes.
Record added, deleted and reordered pages separately. Exclude deleted backups and rewritten covers from body-density comparisons.

For each pair, record the edit, likely intent, reusable rule and confidence.
Separate repeated preferences from one-off fixes, personal metadata, new materials, editor artifacts and claim changes.

| Observed change | What to carry forward |
|---|---|
| Rewritten cover | Opening format only. Keep identities private and compare any translated title with the original. |
| Added illustration | Source, purpose and availability at the original build. Keep illustrations distinct from experiment evidence. |
| Removed caption or footer | Citation placement. Preserve [decoding information](story-and-style.md#figure-handling), visible conditions and full provenance. |
| Shorter wording | Familiar terms and direct definitions. Preserve meaning and uncertainty. |
| Changed formula | Distinguish equivalent typesetting from a change in symbols or indices. Flag mathematical errors as content defects. |
| Deleted backups | Backup and closing preferences. Keep the requested depth of the main explanation. |

## Measure fairly

Compare title, body, caption and footer separately. Weight font statistics by characters
or text areas, not by run counts: manual editors frequently split one phrase into many
runs. Inspect inherited theme fonts and native math, which may be absent from `a:t`.
Check image identity before calling a figure replaced; inspect dimensions before
claiming the user enlarged it. Deleting a long footer may explain almost all text loss.

A final deck is evidence of the user's intent, not a technical gold standard. A target
editor may preserve unsupported objects while another renderer wraps text differently.
Record the renderer and actual symptoms; do not call incidental clipping or lost notes
a preference. Recheck title fit and formulas after font changes or manual saves.

## Convert the observations into production constraints

Record reference page numbers and measure typography, figure footprint, whitespace and alignment in the private style profile.
Give explicit requirements priority. Mark inferences as such.
Translate repeated edits into `communication_contract.rules`. Record terminology, citation placement and opening, closing and backup choices.

Follow the [design rules](story-and-style.md#style-decisions) for the new talk.
Map observed tab geometry, order and active treatment to its own sections.
Record header and page number exceptions. Preserve hierarchy and peer spacing without copying incidental font or color changes.
Keep necessary background on its own page when the cover contains only title information.

Prototype representative slides before expanding the deck. Review audience copy and reference match on actual PPTX renders.
Retain notes and source locators even if a manual save lost them.
Promote preferences to defaults only at the user’s explicit request. Keep overrides available.
Publish only general rules and synthetic tests. Never include private decks, images, paper content or identities.
