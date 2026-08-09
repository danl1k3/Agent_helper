# Agent Helper

A lightweight CLI-based AI agent that autonomously navigates codebases, executes functions, and fixes code using the OpenRouter API.

## Features

- **Autonomous Workflows:** Fixes complex bugs, refactors code sections, and implements new features.
- **Tool Calling:** Inspects directory structures, reads file contents, writes code, and executes test suites.
- **Verbose Diagnostics:** Option to monitor token usage and internal function invocations.

## TODO / Roadmap

- [ ] Fix harder and more complex bugs across multi-file projects.
- [ ] Refactor sections of code for improved architecture.
- [ ] Add entirely new features to the codebase and agent tools.
- [ ] Refactor `main.py` to separate CLI parsing, agent loop logic, and response formatting.
- [ ] Pin specific `:free` OpenRouter models for predictable behavior.
