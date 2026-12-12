# Upstream integration and update policy

## Actual submodule

The [submodule](https://git-scm.com/docs/git-submodule) at `third_party/ppt-master` tracks upstream `main`.
`.gitmodules` records the URL and branch. The parent gitlink (mode 160000) pins a specific commit.
A detached HEAD is normal.

Between jobs, run `git status --short` at the repository root.
Save local changes and resolve any unrecorded backend revision before updating a clean checkout.

```bash
git pull --ff-only
git submodule update --init --recursive
```

This restores the commit recorded by the parent. For a new production job with network access,
follow the configured branch and save the observation at a fresh private path.

```bash
python scripts/upstream.py update --out outputs/backend-observation.local.json
```

The helper refuses dirty or unrecorded backend work. It never commits or pushes.
Maintainers review and commit the accepted submodule revision.

## Current does not mean uncontrolled

Record the actual revision for each job. A network failure leaves remote freshness unknown.
Keep the revision fixed through review. Reproduce with that commit or start a new build and review after upgrading.

## License and capabilities

The helper looks for MIT license text and entry files. It runs no backend code.
Stop for compatibility review if the license changes. Read the current README and entry instructions before production.
Follow the [production contract](../skills/research-ppt/references/production-handoff.md) and test representative pages.
Other backends need an adapted handoff and receipt. Never silently replace the requested backend.

## Dependency PRs

[Dependabot](https://docs.github.com/en/code-security/reference/supply-chain-security/dependabot-options-reference) is configured for submodule PRs on workdays and Actions updates weekly.
Actual PRs depend on repository permissions and service availability. Automatic merge is disabled.
CI uses synthetic and static tests on untrusted PRs. Test backend changes in a sandbox before accepting real work.
Document what ran and what remains untested.
