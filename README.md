# Bug Skill Lab

A small Python practice project with intentional defects. Your challenge is to
author a GitHub Copilot agent skill that investigates the failures, repairs the
code, and runs the verification command without needing step-by-step guidance.

## Your task

1. Create `.github/skills/bug-fixer/SKILL.md`.
2. Give the skill a clear name and description in YAML frontmatter.
3. Instruct it to inspect the implementation and tests, make the smallest
   correct fixes, and run `python scripts/verify.py`.
4. Tell it not to change the tests or weaken the expected behavior.
5. In VS Code, ask Copilot to use the `bug-fixer` skill to repair this project.
6. Confirm the full verification command passes.

The skill file is intentionally not included: writing it is the exercise.

## Requirements

- Python 3.10+
- No third-party packages

Run the deliberately failing tests:

```powershell
python scripts/verify.py
```

The initial failures are expected. After the skill has fixed the defects, the
same command should report all tests passing.

## Expected behavior

- Subtotals multiply each item's unit price by its quantity.
- Discount percentages are in the inclusive range 0–100; invalid values raise
  `ValueError`.
- Shipping costs `$5.99` below a `$50.00` subtotal and is free at or above it.
- Checkout subtracts the discount, adds shipping, applies tax, and rounds the
  final amount to two decimal places.

## Suggested skill quality checks

- It has valid frontmatter and a focused description that helps Copilot select
  it for this task.
- It gives a repeatable workflow: inspect, diagnose, edit, verify, summarize.
- It runs the provided verification command and responds to failures rather
  than claiming success prematurely.
- It limits changes to the task and preserves the tests as the behavior
  contract.
