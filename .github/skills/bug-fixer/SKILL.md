---
name: bug-fixer
description: Investigate and fix bugs in this project by inspecting the code and tests, using GitHub MCP for repository context when available, and running the project verification command.
---

# Bug fixer

When asked to investigate or repair project bugs, work end to end without
requiring step-by-step guidance:

1. Identify the repository and its verification command from the project files.
2. If GitHub MCP is available and the repository can be identified, use it to
   check relevant repository metadata, issues, or pull requests for context.
   Treat the checked-out source and tests as authoritative; do not infer a bug
   solely from an issue or make remote changes.
3. Inspect the implementation and the related tests. Run the existing
   verification command to establish the current failures.
4. Trace each relevant failure to its cause and make the smallest correct
   changes to the implementation.
5. Do not change tests, weaken expected behavior, or modify unrelated files.
6. Run the verification command again. If it fails, inspect the new output,
   continue fixing the implementation, and rerun it. Do not claim success until
   it passes.
7. Summarize the causes, changes, and verification result. If GitHub MCP or
   repository context is unavailable, state that briefly and continue using
   the local project.

For this project, run `python scripts/verify.py` from the repository root.
