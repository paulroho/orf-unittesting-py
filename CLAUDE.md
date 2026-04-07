# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This is a Python TDD workshop for participants with no prior Python experience. The goal is to teach test-driven development concepts using Python as the vehicle — not to teach Python itself in depth.

## Commands

```bash
# Run all tests
pytest

# Run a single test file
pytest test_<name>.py

# Run a single test by name
pytest test_<name>.py::test_function_name

# Run tests with verbose output
pytest -v

# Install dependencies
pip install -r requirements.txt
```

## Architecture

The workshop uses a flat layout — no packaging, no `src/` folder. Each exercise is a pair of files at the root level:

- `<name>.py` — production code participants write to make tests pass
- `test_<name>.py` — pre-written (or skeleton) test file that drives the exercise

Each exercise is self-contained. Participants start from failing tests and implement just enough code to make them pass (red → green → refactor).

## Testing Conventions

- **Framework:** pytest
- **Test naming pattern:** `test_method_under_test_scenario_expected_behavior` (e.g. `test_get_item_returns_none_when_id_does_not_exist`)
- In tests, only mark the `# Act` section — omit `# Arrange` and `# Assert` comments
- Use descriptive variable names for the subject under test, not `sut` or `cut`
- Keep test setup minimal — significant setup is a design signal worth noting

## Workflow

Work in the smallest meaningful steps. Follow strict TDD: Red → Green → Refactor.

**Before starting any task**, decompose it into baby steps and present the list. Wait for confirmation before proceeding.

**Execute one step at a time.** After each step, output:

```
Step complete: <one-line description>
Current phase: <🔴 Red | 🟢 Green | 🔵 Refactor>
Next step: <one-line description>

Proceed?
```

Do not continue until confirmed.

### TDD Rules

- **Red** — Write the smallest failing test. Run tests and confirm they fail for the right reason.
- **Green** — Write the simplest production code that makes the test pass. No gold-plating. No additional features. No "good to have" code. Ugly is fine.
- **Refactor** — Clean up without changing behavior. Tests must stay green.
- Never add production code without a failing test requiring it.
- Never refactor opportunistically during Green — log it, address it in a dedicated Refactor step.
- If new requirements or edge cases surface mid-step, note them and finish the current step first.
- Avoid Python-specific complexity (decorators, metaclasses, async) unless it is the exercise topic.

### Baby Step Rules

- Each step should touch as few functions/classes as possible — ideally one.
- A step is too large if it requires simultaneous changes in more than two files (excluding test files mirroring a single production file).
- Never introduce an abstraction before a failing test requires it.

## Commits

Never commit autonomously. After each logical unit of work, propose a commit and wait for the user to commit.

Proposed messages must follow **Conventional Commits**:
- `test: <what behavior is now specified>`
- `feat: <what behavior is now implemented>`
- `refactor: <what was cleaned up>`

Short, imperative mood: "add", "extract", "remove". One concern per commit — do not bundle test + implementation + refactor unless explicitly requested.

**Proposal format:**
```
Ready to commit. Suggested message:

  test: specify that get_item returns None for unknown id

Commit when ready.
```

## Code Hygiene

- No commented-out code in committed work.
- No `# TODO` or `# FIXME` in committed code — convert to a tracked issue or address immediately.
- Keep test setup minimal — significant setup is a design signal worth noting.
