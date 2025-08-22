#!/usr/bin/env python3
# CCPlugins Installer - Cross-platform

"""
CCPlugins Installer
Copies Claude commands and agents to specified directories.
Supports single directory or batch installation from file list.
"""

import argparse
import os
import shutil
import sys
from pathlib import Path
from datetime import datetime

def install_to_directory(source_dir: Path, target_dir: Path, verbose: bool = True) -> bool:
    """Install Claude commands and agents to a target directory."""
    if verbose:
        print(f"\n[TARGET] {target_dir}")
    
    # Create target directories
    commands_dest = target_dir / ".claude" / "commands"
    agents_dest = target_dir / ".claude" / "agents"
    
    commands_dest.mkdir(parents=True, exist_ok=True)
    agents_dest.mkdir(parents=True, exist_ok=True)
    
    success = True
    total_files = 0
    
    # Install commands
    commands_source = source_dir / ".claude" / "commands"
    if commands_source.exists():
        command_files = list(commands_source.rglob("*.md"))
        if command_files:
            existing_commands = []
            for file in command_files:
                rel_path = file.relative_to(commands_source)
                dest_file = commands_dest / rel_path
                if dest_file.exists():
                    existing_commands.append(str(rel_path))
            
            if existing_commands and verbose:
                print(f"  [WARNING] Found {len(existing_commands)} existing commands")
                for cmd in existing_commands[:5]:  # Show first 5
                    print(f"    ! {cmd}")
                if len(existing_commands) > 5:
                    print(f"    ... and {len(existing_commands) - 5} more")
                
                response = input("  Overwrite existing commands? (y/N): ")
                if response.lower() != 'y':
                    print("  [CANCELLED] Skipping this directory")
                    return False
            
            # Copy commands
            for file in command_files:
                rel_path = file.relative_to(commands_source)
                dest_file = commands_dest / rel_path
                dest_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(file, dest_file)
                total_files += 1
                if verbose:
                    print(f"    + commands/{rel_path}")
    
    # Install agents
    agents_source = source_dir / ".claude" / "agents"
    if agents_source.exists():
        agent_files = list(agents_source.glob("*.md"))
        if agent_files:
            existing_agents = []
            for file in agent_files:
                dest_file = agents_dest / file.name
                if dest_file.exists():
                    existing_agents.append(file.name)
            
            if existing_agents and verbose and not existing_commands:  # Only ask if we didn't already ask for commands
                print(f"  [WARNING] Found {len(existing_agents)} existing agents")
                for agent in existing_agents[:5]:  # Show first 5
                    print(f"    ! {agent}")
                if len(existing_agents) > 5:
                    print(f"    ... and {len(existing_agents) - 5} more")
                
                response = input("  Overwrite existing agents? (y/N): ")
                if response.lower() != 'y':
                    print("  [CANCELLED] Skipping agents for this directory")
                    return total_files > 0  # Return success if we at least copied commands
            
            # Copy agents
            for file in agent_files:
                dest_file = agents_dest / file.name
                shutil.copy2(file, dest_file)
                total_files += 1
                if verbose:
                    print(f"    + agents/{file.name}")
    
    if verbose:
        print(f"  [SUCCESS] Installed {total_files} files")
    
    return total_files > 0

def main():
    parser = argparse.ArgumentParser(
        description="Install CCPlugins (Claude commands and agents) to specified directories",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                                    # Install to ~/.claude (default)
  %(prog)s /path/to/project                   # Install to specific directory
  %(prog)s --batch folders.txt                # Install to multiple directories from file
  %(prog)s --batch folders.txt --quiet        # Batch install with minimal output

Folders file format (folders.txt):
  /home/user/project1
  /home/user/project2
  C:\\Users\\Name\\Projects\\MyApp
        """
    )
    
    parser.add_argument(
        'target_dir',
        nargs='?',
        help='Target directory to install to (default: ~/.claude)'
    )
    
    parser.add_argument(
        '--batch', '-b',
        metavar='FILE',
        help='Text file containing list of target directories (one per line)'
    )
    
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Suppress verbose output (useful for batch operations)'
    )
    
    args = parser.parse_args()
    
    # Determine paths
    script_dir = Path(__file__).parent.absolute()
    source_dir = script_dir
    
    print("CCPlugins Installer")
    print("=" * 50)
    
    # Check source directory exists
    claude_source = source_dir / ".claude"
    if not claude_source.exists():
        print(f"[ERROR] .claude directory not found at {claude_source}")
        print("Make sure you're running this script from the CCPlugins repository root.")
        sys.exit(1)
    
    # Check if we have commands and/or agents
    commands_exist = (claude_source / "commands").exists()
    agents_exist = (claude_source / "agents").exists()
    
    if not commands_exist and not agents_exist:
        print(f"[ERROR] No commands or agents found in {claude_source}")
        sys.exit(1)
    
    print(f"[SOURCE] Found .claude directory at {claude_source}")
    if commands_exist:
        cmd_count = len(list((claude_source / "commands").rglob("*.md")))
        print(f"[COMMANDS] {cmd_count} command files available")
    if agents_exist:
        agent_count = len(list((claude_source / "agents").glob("*.md")))
        print(f"[AGENTS] {agent_count} agent files available")
    
    success_count = 0
    total_count = 0
    
    try:
        if args.batch:
            # Batch installation from file
            batch_file = Path(args.batch)
            if not batch_file.exists():
                print(f"[ERROR] Batch file not found: {batch_file}")
                sys.exit(1)
            
            print(f"\n[BATCH] Reading directories from {batch_file}")
            
            with open(batch_file, 'r') as f:
                directories = [line.strip() for line in f.readlines() if line.strip()]
            
            if not directories:
                print("[ERROR] No directories found in batch file")
                sys.exit(1)
            
            print(f"[BATCH] Installing to {len(directories)} directories")
            
            for dir_path in directories:
                target = Path(dir_path)
                total_count += 1
                try:
                    if install_to_directory(source_dir, target, verbose=not args.quiet):
                        success_count += 1
                    else:
                        if not args.quiet:
                            print(f"  [SKIPPED] {target}")
                except Exception as e:
                    print(f"  [ERROR] Failed to install to {target}: {e}")
            
        else:
            # Single directory installation
            if args.target_dir:
                target = Path(args.target_dir)
            else:
                target = Path.home()
            
            total_count = 1
            if install_to_directory(source_dir, target, verbose=not args.quiet):
                success_count = 1
    
    except KeyboardInterrupt:
        print("\n[CANCELLED] Installation interrupted by user")
        sys.exit(1)
    
    # Summary
    print(f"\n[SUMMARY] {success_count}/{total_count} installations completed")
    
    if success_count > 0:
        print("\n[SUCCESS] Installation complete!")
        print("\nUsage:")
        print("  1. Open Claude Code CLI in your target directory")
        print("  2. Type / to see available commands") 
        print("  3. Use /commit, /refactor, /implement, etc.")
        print("  4. Use Task tool with specialized agents")
        print("\nTip: These tools will save you hours of development time!")
    else:
        print("\n[FAILED] No installations completed")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n[ERROR] Installation failed: {e}")
        sys.exit(1)