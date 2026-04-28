# AGENTS.md

This repository is designed to be read and modified by AI agents.

## Operating Principles

The agent should:

1. Read this file first.
2. Use `README.md` for project overview.
3. Use `ARCHITECTURE.md` for system structure.
4. Use `docs/PLANS.md` for current development direction.
5. Use `docs/QUALITY_SCORE.md` for evaluation criteria.
6. Use `docs/RELIABILITY.md` for failure handling rules.
7. Use `docs/SECURITY.md` before running shell commands or modifying files.

## Execution Rules

The agent must:

- create a plan before editing files
- prefer small changes
- record important decisions in `docs/exec-plans/`
- save execution logs in `logs/`
- run tests after code changes
- explain failures instead of hiding them

## Tooling

Available tool categories:

- shell commands
- file read/write
- repository inspection
- test execution
- result evaluation

## Definition of Done

A task is done when:

- the requested change is implemented
- relevant logs are saved
- tests pass or failures are documented
- the final result is evaluated
- the next step is clear