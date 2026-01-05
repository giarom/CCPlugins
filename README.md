# Radioso Marketplace

A curated collection of Claude Code plugins for development workflows, code quality, and IEEE academic writing.

![Version](https://img.shields.io/badge/version-3.0.0-blue.svg)
[![Claude Code](https://img.shields.io/badge/for-Claude%20Code-purple.svg)](https://docs.anthropic.com/en/docs/claude-code)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## Quick Install

```bash
# Add the marketplace
/plugin marketplace add giarom/radioso-marketplace

# Install all plugins
/plugin install dev-commands code-quality code-understanding implementation task-management ieee-academic dev-agents@radioso-marketplace
```

## Available Plugins

| Plugin | Description | Commands/Agents |
|--------|-------------|-----------------|
| **dev-commands** | Development workflow essentials | commit, review, test, format, session-start, session-end, undo |
| **code-quality** | Code analysis & improvement | refactor, architecture-review, security-scan, predict-issues, remove-comments, cleanproject |
| **code-understanding** | Code exploration & docs | understand, explain-code, explain-like-senior, docs, contributing |
| **implementation** | Building & scaffolding | implement, scaffold, fix-imports, make-it-pretty |
| **task-management** | TODO & issue management | create-todos, find-todos, fix-todos, todos-to-issues |
| **ieee-academic** | IEEE academic writing suite | 11 commands + ieee-writer agent + output style |
| **dev-agents** | 20 specialized development agents | Python, TypeScript, security, databases, UI, and more |

## Install Individual Plugins

```bash
# Development workflow
/plugin install dev-commands@radioso-marketplace

# Code quality tools
/plugin install code-quality@radioso-marketplace

# Code exploration & documentation
/plugin install code-understanding@radioso-marketplace

# Implementation & scaffolding
/plugin install implementation@radioso-marketplace

# Task management
/plugin install task-management@radioso-marketplace

# IEEE academic writing
/plugin install ieee-academic@radioso-marketplace

# Development specialist agents
/plugin install dev-agents@radioso-marketplace
```

## Plugin Details

### dev-commands

Essential development workflow commands:

| Command | Description |
|---------|-------------|
| `/commit` | Smart conventional commits with analysis |
| `/review` | Multi-agent code review |
| `/test` | Smart test runner with failure analysis |
| `/format` | Auto-detect and apply project formatter |
| `/session-start` | Begin documented sessions |
| `/session-end` | Summarize and preserve session context |
| `/undo` | Safe rollback with git checkpoint restore |

### code-quality

Code analysis and improvement tools:

| Command | Description |
|---------|-------------|
| `/refactor` | Intelligent code restructuring with validation |
| `/architecture-review` | Comprehensive architectural analysis |
| `/security-scan` | Vulnerability analysis with remediation tracking |
| `/predict-issues` | Proactive problem detection |
| `/remove-comments` | Clean obvious comments, preserve valuable docs |
| `/cleanproject` | Remove debug artifacts with git safety |

### code-understanding

Code exploration and documentation:

| Command | Description |
|---------|-------------|
| `/understand` | Analyze entire project architecture |
| `/explain-code` | Detailed code explanations |
| `/explain-like-senior` | Senior-level explanations with context |
| `/docs` | Smart documentation management |
| `/contributing` | Complete contribution readiness analysis |

### implementation

Building and scaffolding tools:

| Command | Description |
|---------|-------------|
| `/implement` | Import and adapt code from any source |
| `/scaffold` | Generate complete features from patterns |
| `/fix-imports` | Repair broken imports after refactoring |
| `/make-it-pretty` | Improve readability without functional changes |

### task-management

TODO and issue management:

| Command | Description |
|---------|-------------|
| `/create-todos` | Add contextual TODO comments |
| `/find-todos` | Locate and organize development tasks |
| `/fix-todos` | Intelligently implement TODO fixes |
| `/todos-to-issues` | Convert code TODOs to GitHub issues |

### ieee-academic

Complete IEEE academic writing suite for research papers:

| Command | Description |
|---------|-------------|
| `/abstract` | IEEE Smart Abstract Generator |
| `/citations` | Citation analysis and formatting |
| `/clear` | Optimize readability for complex concepts |
| `/concise` | Compress text while preserving content |
| `/formal` | Publication-ready polish |
| `/math-notation` | LaTeX mathematical notation optimization |
| `/publication-strategy` | Publication success guidance |
| `/quality-analyzer` | Manuscript quality analysis |
| `/response` | Professional reviewer responses |
| `/reviewer-response` | Advanced peer review responses |
| `/technical` | Strengthen mathematical formulations |

Includes **ieee-writer** agent and **academic-writing-assistant** output style.

See [docs/](docs/) for comprehensive IEEE commands documentation.

### dev-agents

20 specialized development agents:

- **academic-researcher** - Scholarly research and sources
- **api-developer** - API development
- **backend-developer** - Backend systems
- **code-debugger** - Debugging specialist
- **code-documenter** - Documentation generation
- **code-refactor** - Code refactoring
- **code-reviewer** - Code review
- **code-review-specialist** - Advanced code review
- **code-security-auditor** - Security auditing
- **code-standards-enforcer** - Standards enforcement
- **database-designer** - Database design
- **frontend-developer** - Frontend development
- **javascript-developer** - JavaScript specialist
- **matlab-expert** - MATLAB and simulation
- **mobile-developer** - Mobile development
- **python-developer** - Python development
- **python-pro** - Advanced Python
- **task-decomposition-expert** - Task breakdown and planning
- **typescript-developer** - TypeScript specialist
- **ui-designer** - UI/UX design

## Requirements

- Claude Code CLI
- Git (for version control commands)

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) file for details.

---

**Marketplace Version:** 3.0.0
