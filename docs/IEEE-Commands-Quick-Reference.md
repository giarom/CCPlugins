# IEEE Commands Quick Reference

## Essential Commands

### Text Enhancement
```bash
/project:ieee:rephrase [style] [context] [@file or text]
```

**Common Styles:**
- `clearer` - Improve readability
- `ultra-concise` - Reduce length by ~50%
- `publication-ready` - Final polish
- `mathematically-rigorous` - Strengthen math content

**Examples:**
```bash
/project:ieee:rephrase clearer @methodology.tex
/project:ieee:rephrase ultra-concise "The proposed algorithm demonstrates..."
/project:ieee:rephrase publication-ready journal-manuscript @full-paper.tex
```

### Abstract Creation
```bash
/project:ieee:abstract [mode] [venue] [@file or content]
```

**Common Modes:**
- `auto-extract` - Extract from manuscript
- `impact-maximization` - Optimize for citations
- `venue-adaptation` - Customize for specific venue

**Target Venues:**
- `TCOM`, `TSP`, `TIT` (IEEE Transactions)
- `ICC`, `GLOBECOM`, `ICASSP` (IEEE Conferences)

**Examples:**
```bash
/project:ieee:abstract auto-extract TCOM @full-paper.tex
/project:ieee:abstract impact-maximization ICC "Current abstract: Our method..."
```

### Citation Management
```bash
/project:ieee:citations [operation] [scope] [@file or citations]
```

**Common Operations:**
- `comprehensive-audit` - Complete citation review
- `format-validation` - Check IEEE style compliance
- `impact-optimization` - Improve source quality

**Examples:**
```bash
/project:ieee:citations comprehensive-audit @references.bib
/project:ieee:citations format-validation @bibliography.tex
```

### Review Response
```bash
/project:ieee:reviewer-response [strategy] [reviewer-type] [@comments]
```

**Response Strategies:**
- `diplomatic-excellence` - Handle harsh criticism
- `evidence-driven` - Technical evidence-based responses
- `point-by-point` - Systematic comment addressing

**Examples:**
```bash
/project:ieee:reviewer-response diplomatic-excellence "Reviewer 2 questions novelty"
/project:ieee:reviewer-response evidence-driven technical-reviewers @comments.txt
```

### Quality Assessment
```bash
/project:ieee:quality [depth] [venue] [@manuscript]
```

**Analysis Depths:**
- `readiness-check` - Quick publication assessment
- `full-evaluation` - Complete quality analysis
- `reviewer-simulation` - Predict review outcomes

**Examples:**
```bash
/project:ieee:quality readiness-check TCOM @paper.tex
/project:ieee:quality full-evaluation @manuscript.tex
```

### Mathematical Notation
```bash
/project:ieee:math-notation [type] [level] [@file]
```

**Optimization Types:**
- `ieee-standard` - IEEE Editorial Style compliance
- `clarity-focused` - Improve readability
- `algorithm-notation` - Optimize pseudocode

**Examples:**
```bash
/project:ieee:math-notation ieee-standard graduate @equations.tex
/project:ieee:math-notation algorithm-notation @pseudocode.tex
```

### Publication Strategy
```bash
/project:ieee:publication-strategy [strategy] [career-stage] [topic]
```

**Strategy Types:**
- `optimal-targeting` - Best venue selection
- `career-building` - Balance impact/acceptance
- `impact-maximization` - High-impact venues

**Career Stages:**
- `phd-student`, `postdoc`, `early-career`, `mid-career`, `senior-researcher`

**Examples:**
```bash
/project:ieee:publication-strategy optimal-targeting phd-student "signal processing"
/project:ieee:publication-strategy career-building early-career @research-summary.txt
```

## File Reference Syntax

### Supported File Types
- `.tex` - LaTeX manuscripts
- `.bib` - Bibliography files  
- `.pdf` - PDF documents
- `.txt` - Plain text
- `.md` - Markdown

### Reference Examples
```bash
# Single file
/project:ieee:rephrase clearer @introduction.tex

# Multiple operations
/project:ieee:quality full-evaluation @manuscript.tex
/project:ieee:citations comprehensive-audit @references.bib
```

## Common Workflows

### Manuscript Preparation
```bash
# 1. Quality check
/project:ieee:quality readiness-check TCOM @draft.tex

# 2. Abstract optimization  
/project:ieee:abstract impact-maximization TCOM @abstract.txt

# 3. Citation review
/project:ieee:citations comprehensive-audit @refs.bib

# 4. Math notation check
/project:ieee:math-notation ieee-standard @equations.tex

# 5. Final polish
/project:ieee:rephrase publication-ready @full-paper.tex
```

### Review Response
```bash
# 1. Diplomatic response
/project:ieee:reviewer-response diplomatic-excellence @reviews.txt

# 2. Technical improvements
/project:ieee:rephrase mathematically-rigorous @methodology.tex

# 3. Citation updates
/project:ieee:citations impact-optimization "recent advances"

# 4. Quality verification
/project:ieee:quality reviewer-simulation TCOM @revised.tex
```

## Venue Codes

### IEEE Transactions (High Impact)
- **TCOM** - Communications (IF: ~6.2)
- **TSP** - Signal Processing (IF: ~5.4)
- **TIT** - Information Theory (IF: ~5.5)
- **TPAMI** - Pattern Analysis & Machine Intelligence (IF: ~24)
- **TCAS** - Circuits and Systems

### IEEE Conferences (Premier)
- **ICC** - International Conference on Communications
- **GLOBECOM** - Global Communications Conference
- **ICASSP** - Acoustics, Speech & Signal Processing
- **ISCAS** - International Symposium on Circuits & Systems

### IEEE Letters (Fast Track)
- **ComLet** - Communications Letters
- **SPLet** - Signal Processing Letters  
- **WCLet** - Wireless Communications Letters

## Field-Specific Keywords

### Signal Processing
- `signal-processing` - Fourier transforms, filters, algorithms
- `communications` - Channel models, modulation, coding
- `optimization` - Convex analysis, convergence proofs

### Machine Learning
- `machine-learning` - Statistical models, neural networks
- `pattern-recognition` - Classification, clustering algorithms
- `data-mining` - Big data processing, analytics

## Troubleshooting

### Command Not Working
```bash
# Check installation
ls .claude/commands/ieee/

# Verify command syntax
/project:ieee:rephrase  # Shows help
```

### File Issues
```bash
# Use absolute paths
/project:ieee:rephrase clearer @/full/path/file.tex

# Check file exists
ls path/to/file.tex
```

### Context Problems
```bash
# Be more specific
/project:ieee:rephrase clearer journal-manuscript "targeting TCOM"

# Provide venue context
/project:ieee:abstract venue-adaptation TCOM @abstract.txt
```

## Pro Tips

### Best Practices
- Start with quality assessment before specific improvements
- Use venue-specific context for better results
- Process large documents in sections
- Clear Claude context (`/clear`) between major sections

### Command Combinations
```bash
# Assessment → Enhancement → Verification
/project:ieee:quality readiness-check @paper.tex
/project:ieee:rephrase crystal-clear @problematic-section.tex
/project:ieee:quality reviewer-simulation TCOM @improved-paper.tex
```

### File Organization
```
project/
├── main.tex              # Main manuscript
├── sections/             # Individual sections
├── references.bib        # Bibliography
├── figures/              # Images/plots
└── .claude/              # Commands (auto-installed)
```

---

*Save this reference card for quick command lookup during manuscript preparation!*