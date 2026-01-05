# CLAUDE.md

This file provides guidance to Claude Code when working with this repository.

## Repository Overview

Radioso Marketplace is a Claude Code plugin marketplace hosted at `github.com/giarom/radioso-marketplace`. It provides 7 category-based plugins with 26+ commands, 20+ agents, and specialized output styles.

## Architecture

### Marketplace Structure
```
radioso-marketplace/
├── .claude-plugin/
│   └── marketplace.json          # Marketplace registry
├── plugins/
│   ├── dev-commands/             # Development workflow
│   ├── code-quality/             # Code analysis
│   ├── code-understanding/       # Code exploration
│   ├── implementation/           # Building & scaffolding
│   ├── task-management/          # TODO management
│   ├── ieee-academic/            # IEEE writing suite
│   └── dev-agents/               # Specialist agents
├── docs/                         # Documentation
└── .github/                      # GitHub templates
```

### Plugin Structure
Each plugin follows the standard Claude Code plugin format:
```
plugin-name/
├── .claude-plugin/
│   └── plugin.json               # Plugin metadata
├── commands/                     # Slash commands
├── agents/                       # Agent definitions
├── output-styles/                # Output style definitions
└── README.md                     # Plugin documentation
```

## Development Workflow

### Testing Changes
After modifying plugin files, users can test locally by:
1. Installing from local path: `/plugin install ./plugins/plugin-name`
2. Testing commands in Claude Code CLI

### Adding New Commands
1. Create the command markdown file in the appropriate plugin's `commands/` folder
2. Follow the YAML frontmatter format:
   ```yaml
   ---
   name: Command Name
   description: Brief description
   argument-hint: [optional parameters]
   ---
   ```
3. Update the plugin's README.md
4. Update marketplace.json version if needed

### Adding New Plugins
1. Create plugin directory under `plugins/`
2. Add `.claude-plugin/plugin.json` with metadata
3. Add commands, agents, or other plugin components
4. Add plugin entry to `.claude-plugin/marketplace.json`
5. Create README.md for the plugin

## Key Patterns

### Command Design
- Use first-person conversational language ("I'll help...")
- Leverage native Claude Code tools (Grep, Glob, Read, Write, TodoWrite, Task)
- Include validation phases for complex operations
- Create git checkpoints before destructive operations

### Git Safety
Commands interacting with git include protections against:
- AI attribution in commits
- Modifying git config
- Adding co-author signatures

## Plugin Categories

| Plugin | Purpose |
|--------|---------|
| dev-commands | Git workflow, testing, formatting |
| code-quality | Refactoring, security, architecture |
| code-understanding | Documentation, code exploration |
| implementation | Scaffolding, feature building |
| task-management | TODOs, GitHub issues |
| ieee-academic | Academic writing for IEEE publications |
| dev-agents | 20 specialized development agents |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.
