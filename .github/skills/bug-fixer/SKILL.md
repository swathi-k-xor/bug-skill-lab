---
name: bug-fixer
description: Diagnose and fix bugs directly in a GitHub repository through GitHub MCP, then verify remote changes and CI when available.
---

# Bug fixer

When asked to investigate or repair bugs, work end to end against the GitHub repository through GitHub MCP. Do not rely on a local checkout or run local commands.

1. Identify the owner, repository, and target branch from the request. If the repository is known but no branch is specified, use its default branch. If the target repository cannot be identified, ask for it.
2. Confirm GitHub MCP is available. If it is unavailable, explain the blocker and stop; do not silently fall back to local files or commands.
3. Read the implementation, related tests, project instructions, and CI configuration from the target branch using GitHub MCP. Review relevant GitHub issues or pull requests for context, but treat the repository source and tests as authoritative.
4. Determine the expected behavior and verification command from the remote project files. Diagnose the reported defects and make the smallest correct changes. Do not change tests, weaken expected behavior, or modify unrelated files.
5. Update only the requested branch using GitHub MCP. If the user asks for a fix without naming a branch, target the repository default branch. Do not sweep other branches unless the user explicitly asks.
6. Read back the changed files from GitHub to confirm they were saved. If the repository has a GitHub Actions workflow that runs the relevant tests, inspect its latest run after the change and report its result. Do not claim tests passed unless a remote test run confirms it. If no suitable workflow is available, state that GitHub MCP cannot execute the project's tests and report that code was verified by remote read-back only; do not run the tests locally.
7. On failed `Verify` runs, `.github/workflows/copilot-fix-on-failure.yml` can start a GitHub Copilot cloud-agent task that creates a proposed fix PR. The automation requires a `COPILOT_AGENT_TOKEN` repository Actions secret containing a user-to-server token. It skips fork-originated runs, never merges PRs, and does not run unless the secret is configured.
8. Summarize the diagnosed causes, files and branch changed, commit link, and verification/CI result. Clearly report any limits or failures.

For this project, the documented verification command is `python scripts/verify.py`; use it only to identify the expected project check. Run it remotely only through an existing GitHub Actions workflow, never in a local checkout.