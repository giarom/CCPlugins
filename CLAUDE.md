
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

CCPlugins is a collection of professional commands for Claude Code CLI that automate repetitive development tasks. The project provides 24+ markdown-based command definitions that extend Claude Code's capabilities through its native command system.

## Architecture

### Project Structure
- `commands/` - Markdown files defining individual CLI commands (currently deleted on templates branch)
- `agents/` - Specialized agent definitions for complex analysis tasks (currently deleted on templates branch)
- `install.py` / `install.sh` - Cross-platform installation scripts
- `uninstall.py` / `uninstall.sh` - Cross-platform uninstallation scripts

### Command System
Commands are markdown files installed to `~/.claude/commands/` that:
- Use first-person conversational language to activate collaborative reasoning
- Leverage Claude Code's native tools (Grep, Glob, Read, Write, TodoWrite, Task)
- Include validation phases for complex operations
- Maintain session state in project folders when needed

## Development Commands

### Installation & Setup
```bash
# Install commands (cross-platform)
python install.py

# Install commands (Unix/Mac)
./install.sh

# Uninstall commands  
python uninstall.py
./uninstall.sh
```

### Testing Changes
After modifying command files:
```bash
python install.py  # Test installation works
# Open Claude Code CLI and test the command
```

## Key Development Patterns

### Command Design Principles
1. **Conversational Design**: Use "I'll help..." rather than imperative language
2. **Framework Agnostic**: Auto-detect tools/frameworks rather than hardcode
3. **Safety First**: Create git checkpoints before destructive operations
4. **Native Tools Only**: Use Claude Code's actual capabilities (Grep, Glob, etc.)
5. **No AI Attribution**: Never add AI signatures to commits or generated content

### Session Persistence
Complex commands create state folders in project root:
- `refactor/` - Refactoring plans and progress
- `implement/` - Implementation tracking
- `security-scan/` - Vulnerability remediation
- `scaffold/` - Generated file tracking

### Git Safety
Commands interacting with git include protections against:
- AI attribution in commits
- Modifying git config
- Adding co-author signatures

## Contributing Workflow

### Adding New Commands
1. Create branch: `git checkout -b add/command-name`
2. Add command file to `commands/` directory
3. Test with `python install.py`
4. Update README.md command table
5. Submit PR to main branch

### Command Quality Requirements
- Saves 5+ minutes of repetitive work
- Works without configuration
- Under 100 lines
- Includes validation phase for complex operations
- No emojis in git-related output

## Current Branch Status

Currently on `templates` branch with all command and agent files deleted. Main branch contains stable command definitions. Use `git checkout main` to access production commands.