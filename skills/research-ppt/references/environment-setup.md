# Agent environment setup

Use synthetic fixtures for setup. Do not start intake, research, production or publication.

## 1. Resolve the installation and user choices

- Resolve relative paths from the request directory before any `cd`. Accept absolute paths.
  Locate and read the actual `SKILL.md`. Resolve its scripts and references from that directory.
  In a checkout, locate the repository root and read the applicable `AGENTS.md`.
- Reuse the selected Python or conda environment. Otherwise create an isolated environment in a writable location.
  Leave global packages, startup files and default environments untouched.
- Resolve the configured submodule or supplied local ppt-master path. Never guess another installation.
  Make sure that the [workspace parent](preparation.md#intake) is writable without creating a real talk.

## 2. Inspect and install helper dependencies

Activate Python 3.11. Record `sys.executable`, version, platform and import results.
Use the selected interpreter for pip. In a checkout, inspect the root requirements and install missing or incompatible dependencies.

```bash
python -m pip install -r requirements.txt
```

For a standalone installation, inspect the installed helper imports.
The helpers require `python-pptx>=1.0`, `Pillow>=10`, `lxml>=4.9` and `pypdfium2>=4.30`.
Test `pptx`, `PIL`, `lxml` and `pypdfium2`. Backend dependencies are separate.

## 3. Inspect and configure the current backend

Record the real path, revision, dirty state and remote.
In a checkout, run `python scripts/upstream.py status` from the root. This only reports local state.
Before new work, use `python scripts/upstream.py update` when authorized and online.
For a separate checkout, follow its intended branch under the same conditions.
Never update during production or review. Report dirty files or unrecorded revisions without discarding them.

Read the resolved backend’s current `AGENTS.md`, skill entry and installation instructions before executing any backend commands.
Use the documented dependencies and setup commands for that revision.
Stop backend execution if a required gate fails. Never patch the backend to pass.
Record the instructions read and whether the license still indicates MIT.
Backend documentation cannot authorize publication or changes to research claims.

## 4. Enable real PPTX rendering

For `scripts/decktools.py render-pptx`, locate `soffice` or `libreoffice` and record its version.
Install missing rendering support when permitted. Otherwise report the blocker.
Make sure that production and rendering can use the [accepted fonts](story-and-style.md#typography-and-color).
Report missing faces. Never silently substitute fonts or add font binaries to the repository.

## 5. Verify using the available installation

Read the installed helper’s `--help` output. Run only documented environment tests within the authorized scope.
Use no credentials, paid services or real presentation content.

In a repository checkout with LibreOffice on `PATH`, run the suite once from the root.

```bash
RUN_RENDER_TESTS=1 python -m unittest discover -s tests -v
python scripts/check_repo.py
```

Without a renderer, omit `RUN_RENDER_TESTS=1` and report the skipped tests.
Rerun only after repairs or to diagnose a failure. Never weaken a test.

For a standalone skill, create `fixture.pptx` with `python-pptx` in a private temporary directory.
Give both slides native text and nonempty notes with `slide.notes_slide.notes_text_frame.text = "Synthetic note"`.
Hide only slide 2 with `slide._element.set("show", "0")`.
Record the original SHA-256. Set `tools` to the resolved `scripts/decktools.py` path.
Run these commands in the temporary directory.

```bash
python "$tools" audit --pptx fixture.pptx --out audit.json
python "$tools" render-pptx --pptx fixture.pptx --out all --include-hidden
python "$tools" render-pptx --pptx fixture.pptx --out visible
```

Require a passing audit, readable images and an unchanged PPTX hash.
Expect slide mappings `[1, 2]` for all pages and `[1]` for the visible export.

## 6. Report setup status

Report the selected interpreter/environment, helper package checks, resolved backend
path/revision, instructions read, freshness and license observation, renderer/version,
tests/checks passed, skipped or failed, and concrete blockers. State partial readiness
when rendering or a required backend check is unavailable. Setup checks do not certify
production or replace independent review of an actual final deck.

Optionally save a local record to ignored `local/environment.local.json` in repository
mode, or a private external path in standalone mode. Exclude credentials, fonts and
user research materials; do not commit or publish environment artifacts.
