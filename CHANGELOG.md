# Changelog

## Unreleased

## 2.4.0 — 2026-12-19

- Publish the runtime to crates.io as `vibeguard-runtime` (the `vibeguard` crate name belongs to an unrelated project) and document `brew install majiayu000/tap/vibeguard` and `cargo install vibeguard-runtime --locked`.
- Add an opt-in check for Claude: `VIBEGUARD_TEMP_PAGES=deny` refuses a `Write` of an HTML page under a temporary directory, where the system deletes it later.
- Preview migration of recognized Claude v1 hooks with `vibeguard-runtime install claude --migrate-v1-hooks --dry-run`. Applying the migration saves a private settings backup and keeps unrelated handlers.
- Preserve repository-specific pre-push hooks, respect inherited Git hooks paths and keep rename and worktree notices scoped to the right checkout.
- Fix Grok edits that pass through the Claude edit hook registration.

## 2.3.0 — 2026-11-04

- **Breaking:** `install git-size` now covers every repository on the machine and takes no `--repo`. A repository can opt out with `git config vibeguard.sizeLimit false`. A hook left by 2.2.0 in `.git/hooks/pre-commit` keeps working; delete it to avoid checking twice.
- A failure of the commit check warns instead of refusing the commit.

## 2.2.0 — 2026-11-04

- **Breaking:** remove the rule library: the 75-rule catalog, the `rules` command (it now exits 2), the generator and generated docs. Install still strips an old `vibeguard-core` block.
- **Breaking for Claude installs:** Claude installs gain a `Write|Edit|MultiEdit` PreToolUse group that denies an edit leaving a source file above 800 lines and longer than it is now; run `install claude` again to get it.
- After a Bash call, tell Claude and Codex through `additionalContext` when a source file grew past 800 lines. It reads the repository, follows `cd`, `-C` and absolute source paths, and tells each file once per line count; it never changes a decision.
- Add `install git-size --repo PATH`: a pre-commit hook refusing a commit that leaves a source file above 800 lines and longer than it was, however the file was written. It installs apart from `install git`, and `status git-size` reports `hooks_path_override` when `core.hooksPath` points elsewhere.

## 2.1.1 — 2026-10-21

- Allow forced `git clean` that names specific relative paths, so a cleanup the user authorized for those files is no longer falsely blocked. Forced clean without a pathspec, or with `.`, `..`, absolute, `~`, glob, pathspec-magic or variable targets, remains denied.
- Add `install.sh` to download, checksum-verify and install the prebuilt release; `setup.sh` without Cargo now points to it.
- Remove retired Claude skills-loader hook registrations on Claude install.
- Show registered event scope and the latest observation in `status`.
- Avoid repeated rule reads when guidance is already available; include the license in the DSH npm package.

## 2.1.0 — 2026-10-08

- Preview installation with `install --dry-run` before writing host or Git integration files; preserve user-owned configuration and report disabled hooks.
- Integrate #831–#834: original local Git-object inspection, Bash command/redirection/heredoc boundaries, rule/build/evaluation checks, and concurrent setup protection with bounded legacy inventory.
- Keep host observations and model-effect evidence separate from installation completeness; no task-verification or broad productivity claim.
- Accept Grok shell hooks, native and imported from Claude settings: Grok matches the `Bash` matcher but sends its own `run_terminal_command` tool name and event envelope, which earlier releases denied for every shell call.

## 2.0.2 — 2026-10-07

- Add `hook dsh` for Bash policy checks and structured result observations with explicit DSH host attribution.
- Add the optional `@vibeguard-ai/dsh` 0.1.0 adapter for published DeepSeek Harness 0.2.0-rc.2: native approval for policy blocks, hard denial for pre-call runtime failures, and preserved completed results on observation failure.
- Include bilingual source/install instructions and real DSH lifecycle and approval integration checks.

## 2.0.1 — 2026-09-25

- Fix a panic in `status`, `install`, and `uninstall` when an instruction file contains a line beginning with a multibyte Unicode character.

## 2.0.0 — 2026-09-19

- Rust CLI with native Bash hooks, explicit Git pre-push protection, six compact principles, and 75 scoped rule topics derived from all 125 earlier IDs.
- Direct rule lookup, native deny responses, real Git ancestry checks, managed installation/uninstallation, and minimal local diagnostics.
- Regression coverage for generated hook execution, preserved content, corruption, executable permission repair, and release binaries.
- Removed app-server wrapper, package rewriting, language grep scanners, Stop counters and keyword verification, profiles, policy configuration, learning/scoring telemetry, workflow routing, and duplicate distribution layers.
- No old commands, ID aliases, or data migration.
- Native install supports macOS, Linux, WSL. Windows CLI/protocol remains tested in CI; native install explicitly errors.
- Status reports local facts and observations without host-trust, full-coverage, or task-verification guarantees.

Use the old version's uninstall procedure before installing v2. The v2 installer does not interpret or delete v1 assets. Earlier history remains in Git.
