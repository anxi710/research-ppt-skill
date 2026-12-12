# Architecture

```text
Sources + audience + constraints
              |
              v
Research PPT Skill (preparation)
  evidence ledger / prerequisite map / narrative
  style profile / original figures / page contracts
              |
        versioned handoff
              |
              v
ppt-master (current checkout)
  documented route / production / export / local technical checks
              |
      PPTX + build receipt
              |
              v
Research PPT Skill (independent acceptance)
  all-slide render / science / audience walkthrough / visual review
  requested files and visible preview against the reviewed copies
              |
      defect-specific repair request ----> ppt-master or preparation
              |
              v
     accepted artifacts + provenance
```

One agent can perform each role in turn. A separate reviewer can use the same handoff.
The preparation stage decides what the evidence supports and what the audience needs.
Production implements the approved plan. The final review tests the actual files.

## Stable interface, evolving implementation

The [brief](../skills/research-ppt/templates/brief.example.json) separates two versioned contracts.

| Contract | What it controls |
|---|---|
| `workflow_version` | Topic coverage, audience walkthrough, requested file hashes and comparison with a visible-only PDF render |
| `design_contract_version` | Template selection, style rules, installation evidence and rendered appearance |

New workspaces use version 1 of each. Saved workspaces keep their original rules.
A user can change the design without changing the delivery requirements.

The [handoff](../skills/research-ppt/references/production-handoff.md) freezes the plan, evidence and default template.
The build receipt links the installed files, actual backend revision and resulting deck to that snapshot.
This lets [ppt-master evolve](upstream.md) independently. Keep the revision fixed through review.
Changes to evidence or the plan require a fresh handoff. Layout repairs can reuse the accepted snapshot.

## Validation scope

[Synthetic tests](validation.md) exercise helper behavior and rendering.
Each real talk needs source review, representative slides and [independent acceptance](../skills/research-ppt/references/review-and-revision.md).
