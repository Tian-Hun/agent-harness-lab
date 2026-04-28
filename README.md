# agent-harness-lab

`agent-harness-lab` is an experimental AI Agent Harness project inspired by OpenAI's Harness Engineering practice.

The goal of this project is to evaluate how AI agents perform in long-running software engineering tasks when they are given a structured repository, clear instructions, executable tools, logs, tests, and feedback loops.

## Goals

This project focuses on:

- task planning
- tool calling
- shell command execution
- file reading and writing
- repository inspection
- failure recovery
- execution logging
- result evaluation
- agent-readable documentation

## Core Workflow

The harness follows this loop:

1. Read the task from `tasks/`
2. Generate an execution plan
3. Run tools such as shell, file, and repository inspection
4. Record every step into `logs/`
5. Evaluate the result using predefined quality criteria
6. Produce a final report

## Why Harness Engineering

Traditional prompt-based workflows are difficult to reproduce and evaluate. This project treats the repository as the source of truth and stores plans, logs, quality rules, and execution history as versioned artifacts.

The goal is to make the agent's working environment explicit, inspectable, and repeatable.

## Demo

Run:

```bash
python -m agent_harness_lab.main tasks/sample_task.md