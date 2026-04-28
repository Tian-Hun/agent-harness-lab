# Reliability

This project treats failure as part of the harness loop.

## Rules

- Every tool call should be logged.
- Failed steps should include error messages.
- The agent should retry only when the failure is recoverable.
- The final report should explain unresolved failures.
- Long-running tasks should preserve intermediate state.