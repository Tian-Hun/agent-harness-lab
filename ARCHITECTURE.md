# Architecture

`agent-harness-lab` uses a simple loop-based architecture.

## Components

### Planner

The planner reads a task and converts it into a structured execution plan.

### Executor

The executor runs each step of the plan by calling available tools.

### Tools

Tools provide controlled access to the outside environment, including shell commands, file operations, and repository inspection.

### Evaluator

The evaluator checks whether the result satisfies the task requirements.

### Logger

The logger records plans, tool calls, outputs, errors, retries, and final results.

## Flow

```text
Task -> Planner -> Executor -> Tools -> Logger -> Evaluator -> Final Report