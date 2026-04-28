# Security

The harness should execute tools in a controlled way.

## Rules

- Do not run destructive shell commands by default.
- Do not expose API keys in logs.
- Store secrets in environment variables.
- Use `.env.example` for documentation only.
- Review file modifications before committing.