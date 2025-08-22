# IEEE Academic Writing Commands - User Documentation

## Overview

The IEEE Academic Writing Commands provide a comprehensive toolkit for preparing high-quality manuscripts for IEEE journals and conferences. These commands integrate with Claude Code's slash command system to deliver professional academic writing assistance with IEEE Editorial Style Manual compliance.

## Table of Contents

- [Quick Start](#quick-start)
- [Command Reference](#command-reference)
- [Advanced Features](#advanced-features)
- [Workflow Examples](#workflow-examples)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)

## Quick Start

### Installation

1. **Install to Your Project:**
   ```bash
   python install.py /path/to/your/project
   ```

2. **Batch Installation:**
   ```bash
   python install.py --batch folders.txt
   ```

3. **Global Installation:**
   ```bash
   python install.py  # Installs to ~/.claude
   ```

### First Use

1. **Open Claude Code in your project directory**
2. **Type `/` to see available commands**
3. **Start with a basic command:**
   ```bash
   /project:ieee:rephrase clearer "Your text here"
   ```

## Command Reference

### 1. IEEE Advanced Rephrase (`/project:ieee:rephrase`)

**Purpose:** Enhance manuscript text with advanced IEEE compliance and context awareness.

#### Basic Syntax:
```bash
/project:ieee:rephrase [style] [context] [optional: @file or text]
```

#### Style Options:

**Content Transformation:**
- `ultra-concise` - Maximum compression (50% reduction target)
- `detailed-expansion` - Add comprehensive technical explanations
- `crystal-clear` - Optimize readability for complex concepts
- `publication-ready` - Final polish for journal submission

**Technical Enhancement:**
- `mathematically-rigorous` - Strengthen mathematical formulations
- `algorithmically-precise` - Enhance algorithm descriptions
- `experimentally-robust` - Improve experimental methodology
- `theoretically-sound` - Strengthen theoretical foundations

**Publication Context:**
- `journal-manuscript` - Optimize for IEEE Transactions journals
- `conference-paper` - Adapt for IEEE conference proceedings
- `letter-format` - Concise style for IEEE Letters

#### Examples:
```bash
# Basic rephrasing
/project:ieee:rephrase clearer "The proposed algorithm demonstrates significant improvements..."

# File-based rephrasing
/project:ieee:rephrase ultra-concise @methodology.tex

# Context-aware enhancement
/project:ieee:rephrase journal-manuscript "Target TCOM submission"
```

### 2. IEEE Smart Abstract Generator (`/project:ieee:abstract`)

**Purpose:** Create or enhance IEEE-compliant abstracts with venue optimization.

#### Basic Syntax:
```bash
/project:ieee:abstract [mode] [target-venue] [optional: @file or content]
```

#### Mode Options:

**Creation Modes:**
- `auto-extract` - Extract abstract from full manuscript
- `guided-creation` - Step-by-step abstract building
- `keyword-driven` - Build from key findings
- `comparative-abstract` - Emphasize advantages over existing methods

**Enhancement Modes:**
- `impact-maximization` - Optimize for citation potential
- `clarity-optimization` - Enhance readability
- `keyword-optimization` - Integrate technical keywords
- `venue-adaptation` - Customize for specific IEEE publications

**Target Venues:**
- `TCOM`, `TSP`, `TIT`, `TCAS`, `TPAMI` (IEEE Transactions)
- `ICC`, `GLOBECOM`, `ICASSP`, `ISCAS` (IEEE Conferences)
- `ComLet`, `SPLet`, `WCLet` (IEEE Letters)

#### Examples:
```bash
# Auto-extract abstract from manuscript
/project:ieee:abstract auto-extract TCOM @full-paper.tex

# Enhance existing abstract
/project:ieee:abstract impact-maximization "Current abstract: Our algorithm..."

# Venue-specific optimization
/project:ieee:abstract venue-adaptation ICC @abstract-draft.txt
```

### 3. IEEE Smart Citation Manager (`/project:ieee:citations`)

**Purpose:** Analyze, format, and optimize citations with IEEE compliance verification.

#### Basic Syntax:
```bash
/project:ieee:citations [operation] [scope] [optional: @file or citations]
```

#### Operation Options:

**Analysis & Validation:**
- `comprehensive-audit` - Complete citation quality assessment
- `format-validation` - IEEE reference style compliance
- `consistency-analysis` - Cross-reference verification
- `completeness-check` - Missing information identification

**Enhancement & Optimization:**
- `impact-optimization` - Prioritize high-impact sources
- `recency-update` - Identify outdated references
- `diversity-enhancement` - Improve source variety
- `ieee-prioritization` - Emphasize IEEE publications

#### Examples:
```bash
# Complete citation audit
/project:ieee:citations comprehensive-audit @references.bib

# Format validation
/project:ieee:citations format-validation @bibliography.tex

# Impact optimization
/project:ieee:citations impact-optimization "Focus on signal processing advances"
```

### 4. IEEE Professional Reviewer Response (`/project:ieee:reviewer-response`)

**Purpose:** Craft professional responses to peer review comments with strategic communication.

#### Basic Syntax:
```bash
/project:ieee:reviewer-response [response-strategy] [reviewer-type] [optional: @comments]
```

#### Response Strategy Options:

**Communication Approaches:**
- `diplomatic-excellence` - Handle harsh criticism gracefully
- `evidence-driven` - Build on strong technical evidence
- `collaborative-tone` - Show improvement willingness
- `strategic-concession` - Acknowledge valid points strategically

**Reviewer Types:**
- `technical-reviewers` - Algorithm and implementation focused
- `methodological-reviewers` - Experimental design focused
- `editorial-reviewers` - Writing and presentation focused

#### Examples:
```bash
# Handle difficult reviewer
/project:ieee:reviewer-response diplomatic-excellence "Reviewer 2 says methodology is flawed"

# Evidence-based response
/project:ieee:reviewer-response evidence-driven technical-reviewers @reviewer-comments.txt

# Point-by-point response
/project:ieee:reviewer-response point-by-point @all-reviews.pdf
```

### 5. IEEE Mathematical Notation Optimizer (`/project:ieee:math-notation`)

**Purpose:** Optimize LaTeX mathematical notation with IEEE standards compliance.

#### Basic Syntax:
```bash
/project:ieee:math-notation [optimization-type] [complexity-level] [optional: @file]
```

#### Optimization Types:
- `ieee-standard` - Align with IEEE Editorial Style Manual
- `clarity-focused` - Optimize readability
- `consistency-check` - Ensure uniform notation
- `algorithm-notation` - Optimize pseudocode

#### Complexity Levels:
- `undergraduate`, `graduate`, `expert` (audience levels)
- `signal-processing`, `communications`, `optimization` (field-specific)

#### Examples:
```bash
# Standard IEEE notation
/project:ieee:math-notation ieee-standard graduate @equations.tex

# Algorithm optimization
/project:ieee:math-notation algorithm-notation "Pseudocode in Section 3"

# Field-specific optimization
/project:ieee:math-notation signal-processing expert @mathematical-model.tex
```

### 6. IEEE Publication Strategy Advisor (`/project:ieee:publication-strategy`)

**Purpose:** Strategic guidance for IEEE publication success with venue selection.

#### Basic Syntax:
```bash
/project:ieee:publication-strategy [strategy-type] [career-stage] [optional: topic]
```

#### Strategy Types:
- `optimal-targeting` - Identify best-fit venues
- `career-building` - Balance impact and acceptance rates
- `impact-maximization` - Target highest-impact venues
- `rapid-publication` - Fast-track options

#### Career Stages:
- `phd-student`, `postdoc`, `early-career`, `mid-career`, `senior-researcher`

#### Examples:
```bash
# Venue selection for PhD student
/project:ieee:publication-strategy optimal-targeting phd-student "Signal processing algorithms"

# Career building strategy
/project:ieee:publication-strategy career-building early-career @research-summary.txt

# Impact maximization
/project:ieee:publication-strategy impact-maximization "Wireless communications innovation"
```

### 7. IEEE Manuscript Quality Analyzer (`/project:ieee:quality`)

**Purpose:** Comprehensive manuscript analysis with quality scoring and improvement recommendations.

#### Basic Syntax:
```bash
/project:ieee:quality [analysis-depth] [target-venue] [optional: @manuscript]
```

#### Analysis Depth:
- `readiness-check` - Fast publication readiness evaluation
- `full-evaluation` - Complete quality assessment
- `competitive-analysis` - Compare against field standards
- `reviewer-simulation` - Predict peer review outcomes

#### Examples:
```bash
# Quick readiness check
/project:ieee:quality readiness-check ICC @paper-draft.pdf

# Full manuscript evaluation
/project:ieee:quality full-evaluation TCOM @complete-manuscript.tex

# Competitive analysis
/project:ieee:quality competitive-analysis "Compare against state-of-the-art"
```

## Advanced Features

### File Integration

**Supported File Types:**
- `.tex` - LaTeX manuscripts
- `.bib` - Bibliography files
- `.pdf` - PDF manuscripts
- `.txt` - Plain text content
- `.md` - Markdown documents

**File Reference Syntax:**
```bash
# Reference specific files
/project:ieee:rephrase clearer @introduction.tex
/project:ieee:citations format-validation @references.bib

# Multiple file processing
/project:ieee:quality full-evaluation @manuscript.tex @references.bib
```

### Context Awareness

**Venue-Specific Optimization:**
All commands understand IEEE publication requirements and adapt accordingly:
- **Journals**: TCOM, TSP, TIT, TCAS, TPAMI, etc.
- **Conferences**: ICC, GLOBECOM, ICASSP, ISCAS, etc.
- **Letters**: ComLet, SPLet, WCLet (concise formats)

**Field-Specific Enhancement:**
- **Signal Processing**: Fourier transforms, filters, algorithms
- **Communications**: Channel models, protocols, coding theory
- **Machine Learning**: Statistical models, neural networks
- **Optimization**: Convex analysis, convergence proofs

### Quality Metrics

**Scoring Systems:**
- **Overall Quality**: 0-100 scale with letter grades
- **IEEE Compliance**: Format and style adherence
- **Technical Excellence**: Novelty, rigor, validation
- **Presentation Quality**: Clarity, organization, visuals

**Acceptance Probability:**
Commands provide estimated acceptance rates based on:
- Manuscript quality assessment
- Target venue standards
- Current field competition
- Historical acceptance patterns

## Workflow Examples

### Complete Manuscript Preparation

```bash
# 1. Initial quality assessment
/project:ieee:quality readiness-check TCOM @draft-manuscript.tex

# 2. Abstract optimization
/project:ieee:abstract impact-maximization TCOM @current-abstract.txt

# 3. Citation enhancement
/project:ieee:citations comprehensive-audit @references.bib

# 4. Mathematical notation check
/project:ieee:math-notation ieee-standard graduate @equations.tex

# 5. Final content polishing
/project:ieee:rephrase publication-ready journal-manuscript @full-paper.tex

# 6. Strategic submission planning
/project:ieee:publication-strategy optimal-targeting mid-career "wireless communications"
```

### Reviewer Response Workflow

```bash
# 1. Analyze reviewer feedback
/project:ieee:reviewer-response diplomatic-excellence @reviewer-comments.txt

# 2. Address specific technical concerns
/project:ieee:rephrase mathematically-rigorous "Clarify complexity analysis"

# 3. Enhance methodology description
/project:ieee:rephrase experimentally-robust @methodology-section.tex

# 4. Update citations based on reviewer suggestions
/project:ieee:citations impact-optimization "Add recent advances in field"

# 5. Final quality check
/project:ieee:quality reviewer-simulation TCOM @revised-manuscript.tex
```

### Abstract-First Development

```bash
# 1. Create structured abstract from ideas
/project:ieee:abstract guided-creation "Novel signal processing algorithm"

# 2. Get strategic venue recommendations
/project:ieee:publication-strategy optimal-targeting phd-student @abstract.txt

# 3. Optimize abstract for target venue
/project:ieee:abstract venue-adaptation TSP @initial-abstract.txt

# 4. Plan manuscript development
/project:ieee:quality full-evaluation TSP "Based on this abstract concept"
```

## Best Practices

### Effective Command Usage

**Start Broad, Then Refine:**
```bash
# Begin with general assessment
/project:ieee:quality readiness-check

# Then focus on specific areas
/project:ieee:rephrase crystal-clear @problematic-section.tex
```

**Use Context Information:**
```bash
# Provide venue context
/project:ieee:abstract impact-maximization TCOM

# Include field information
/project:ieee:math-notation signal-processing expert
```

**Combine Commands for Best Results:**
```bash
# Quality analysis first
/project:ieee:quality full-evaluation TCOM @manuscript.tex

# Then targeted improvements
/project:ieee:rephrase based-on-analysis @identified-weak-sections.tex
```

### File Organization

**Recommended Structure:**
```
manuscript-project/
├── main.tex              # Main manuscript
├── sections/
│   ├── introduction.tex
│   ├── methodology.tex
│   ├── results.tex
│   └── conclusion.tex
├── references.bib        # Bibliography
├── figures/             # Figure files
└── .claude/             # Claude commands (after installation)
```

**File Naming Conventions:**
- Use descriptive names: `methodology.tex` not `section2.tex`
- Include version info: `abstract-v2.txt` for iterations
- Separate concerns: `equations.tex` for complex math

### Iterative Improvement

**Suggested Workflow:**
1. **Draft** → Quality assessment → Identify issues
2. **Revise** → Targeted enhancement → Specific improvements
3. **Polish** → Final optimization → Publication readiness
4. **Submit** → Handle reviews → Strategic responses

**Version Control Integration:**
```bash
# Before major changes
git commit -m "Draft before IEEE command enhancements"

# After applying improvements
git commit -m "Enhanced with /project:ieee:rephrase crystal-clear"
```

## Troubleshooting

### Common Issues

**Command Not Found:**
```bash
# Check installation
ls .claude/commands/ieee/

# Reinstall if needed
python install.py
```

**File Reference Errors:**
```bash
# Use absolute paths if relative fails
/project:ieee:rephrase clearer @/full/path/to/file.tex

# Check file exists
ls path/to/file.tex
```

**Context Misunderstanding:**
```bash
# Be more specific with context
/project:ieee:rephrase clearer journal-manuscript "targeting TCOM submission"

# Provide explicit venue information
/project:ieee:abstract venue-adaptation TCOM @abstract.txt
```

### Performance Optimization

**For Large Documents:**
- Process sections individually rather than entire manuscripts
- Use specific targeting rather than general commands
- Combine related operations in single commands

**Memory Management:**
- Clear Claude context between major sections: `/clear`
- Use file references rather than pasting large content
- Process in logical chunks (introduction, methodology, etc.)

### Getting Help

**Command-Specific Help:**
```bash
# Most commands provide guidance if called without arguments
/project:ieee:rephrase
/project:ieee:abstract
```

**General Assistance:**
```bash
# List all available commands
/help

# IEEE-specific commands
/help | grep ieee
```

**Quality Debugging:**
```bash
# Use quality analyzer for comprehensive feedback
/project:ieee:quality full-evaluation @manuscript.tex

# Get specific improvement recommendations
/project:ieee:quality competitive-analysis target-venue
```

---

## Quick Reference Card

| Task | Command | Example |
|------|---------|---------|
| **Text Enhancement** | `/project:ieee:rephrase` | `clearer @section.tex` |
| **Abstract Creation** | `/project:ieee:abstract` | `impact-maximization TCOM` |
| **Citation Check** | `/project:ieee:citations` | `comprehensive-audit @refs.bib` |
| **Review Response** | `/project:ieee:reviewer-response` | `diplomatic-excellence @reviews.txt` |
| **Math Notation** | `/project:ieee:math-notation` | `ieee-standard @equations.tex` |
| **Publication Strategy** | `/project:ieee:publication-strategy` | `optimal-targeting phd-student` |
| **Quality Assessment** | `/project:ieee:quality` | `full-evaluation TCOM @paper.tex` |

---

*For additional support and updates, visit the CCPlugins repository or consult the IEEE Editorial Style Manual for detailed formatting guidelines.*