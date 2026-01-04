# dev-commands

Essential development workflow commands for Claude Code.

## Installation

```bash
/plugin install dev-commands@radioso-marketplace
```

## Commands

| Command | Description |
|---------|-------------|
| `/commit` | Smart conventional commits with analysis |
| `/review` | Multi-agent code review |
| `/test` | Smart test runner with failure analysis |
| `/format` | Auto-detect and apply project formatter |
| `/session-start` | Begin documented sessions with CLAUDE.md integration |
| `/session-end` | Summarize and preserve session context |
| `/undo` | Safe rollback with git checkpoint restore |

## Usage

### Smart Commits
```bash
/commit
```
Analyzes changes and creates conventional commits with proper formatting.

### Code Review
```bash
/review
```
Multi-agent analysis covering security, performance, quality, and architecture.

### Test Runner
```bash
/test
```
Runs tests with intelligent failure analysis and suggestions.

### Session Management
```bash
/session-start    # Begin a documented session
/session-end      # Summarize and preserve context
```

## License

MIT
