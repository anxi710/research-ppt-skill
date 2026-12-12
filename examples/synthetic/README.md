# Synthetic example

From the repository root, use the [helper environment](../../skills/research-ppt/references/environment-setup.md) and a new output path.

```bash
python examples/synthetic/prepare.py --out outputs/synthetic-talk
```

Open `outputs/synthetic-talk/brief.json` for the two-minute talk.
The sources and consent are fictional. Never reuse them for a real request.

Read `handoff/run-synthetic/handoff.md` in that workspace.
It covers a title slide, one visible example and a hidden backup.
The handoff includes the template snapshot. Production, template installation and rendered review remain open.
This command creates no PPTX.

For a 25-minute session with five minutes of Q&A, see the [pending brief](../../skills/research-ppt/templates/brief.example.json).
Follow the [runbook](../../docs/runbook.md#1-confirm-requirements-and-initialize-a-workspace) to record actual sources and consent.
