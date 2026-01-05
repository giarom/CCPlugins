# IEEE Commands FAQ

## Frequently Asked Questions

### Installation & Setup

**Q: How do I install the IEEE commands?**

A: You have several options:

```bash
# Install to current project
python install.py

# Install to specific directory
python install.py /path/to/your/project

# Batch install to multiple projects
python install.py --batch folders.txt
```

**Q: Where are the commands installed?**

A: Commands are installed to `.claude/commands/ieee/` in your target directory. For global installation, they go to `~/.claude/commands/ieee/`.

**Q: How do I know if installation was successful?**

A: Open Claude Code in your project and type `/` - you should see commands starting with `ieee:` in the list.

---

### Command Usage

**Q: What's the difference between `/project:ieee:rephrase` and other rephrase styles?**

A: The IEEE rephrase command is specifically designed for academic writing with:
- IEEE Editorial Style Manual compliance
- Technical terminology consistency
- Mathematical notation optimization
- Venue-specific context awareness

**Q: Can I use these commands with non-IEEE publications?**

A: While designed for IEEE, the commands work well for any technical academic writing. The quality standards and structure are beneficial for all engineering publications.

**Q: How do I reference files in commands?**

A: Use the `@filename` syntax:
```bash
/project:ieee:rephrase clearer @methodology.tex
/project:ieee:citations comprehensive-audit @references.bib
```

**Q: What file types are supported?**

A: The commands work with:
- `.tex` - LaTeX manuscripts
- `.bib` - Bibliography files
- `.pdf` - PDF documents
- `.txt` - Plain text files
- `.md` - Markdown documents

---

### Venue Selection & Strategy

**Q: Which IEEE venues should I target as a PhD student?**

A: Use the publication strategy command:
```bash
/project:ieee:publication-strategy optimal-targeting phd-student "your research area"
```

Generally, start with:
- **Conferences**: ICC, GLOBECOM, ICASSP (good for visibility)
- **Letters**: ComLet, SPLet (faster publication)
- **Transactions**: TSP, TCOM (higher impact, longer process)

**Q: How do I know if my paper is ready for submission?**

A: Use the quality analyzer:
```bash
/project:ieee:quality readiness-check target-venue @manuscript.tex
```

Look for scores above 80/100 for competitive venues.

**Q: What's the difference between targeting journals vs. conferences?**

A: 
- **Journals**: Higher impact, longer review (6-18 months), more comprehensive work
- **Conferences**: Faster feedback (3-6 months), good for early-stage results, networking
- **Letters**: Very fast (2-4 months), concise format, preliminary results

---

### Abstract Writing

**Q: How long should my IEEE abstract be?**

A: Most IEEE venues require 150-250 words. The abstract command automatically checks this:
```bash
/project:ieee:abstract impact-maximization venue-name @abstract.txt
```

**Q: What should I include in an IEEE abstract?**

A: Follow the 4-part structure:
1. **Problem Statement** (15-25%): What you're solving
2. **Methodology** (25-35%): How you solved it
3. **Results** (25-35%): What you achieved (with numbers)
4. **Significance** (15-25%): Why it matters

**Q: Should I include citations in my abstract?**

A: Generally no. IEEE abstracts should be standalone without references. The abstract command will flag this if you include citations.

---

### Citation Management

**Q: How do I format IEEE references correctly?**

A: Use the citation manager:
```bash
/project:ieee:citations format-validation @references.bib
```

Standard IEEE format:
- **Journal**: [1] A. Author, "Title," *Journal*, vol. X, no. Y, pp. XX-YY, Month Year.
- **Conference**: [2] A. Author, "Title," in *Proc. Conf.*, City, Country, Year, pp. XX-YY.

**Q: How many references should I have?**

A: Depends on venue and paper type:
- **Conference papers**: 15-30 references
- **Journal papers**: 30-60 references  
- **Letters**: 10-20 references
- **Survey papers**: 100+ references

**Q: Should I prioritize IEEE publications in my references?**

A: Yes, IEEE venues prefer citing IEEE work when relevant. Use:
```bash
/project:ieee:citations ieee-prioritization @references.bib
```

---

### Mathematical Notation

**Q: How do I ensure my math notation follows IEEE standards?**

A: Use the math notation optimizer:
```bash
/project:ieee:math-notation ieee-standard graduate @equations.tex
```

**Q: What are IEEE standards for mathematical notation?**

A: Key conventions:
- **Variables**: Italicized (*x*, *y*, *n*)
- **Vectors**: Bold lowercase (**x**, **h**)
- **Matrices**: Bold uppercase (**A**, **H**)
- **Sets**: Calligraphic (𝒮, 𝒩)
- **Constants**: Roman (e, π, j for √(-1))

**Q: How do I handle complex equations in IEEE papers?**

A: 
- Use display equations for important formulas
- Number equations that are referenced in text
- Align multi-line equations appropriately
- Keep inline math simple

---

### Reviewer Response

**Q: How do I respond to harsh reviewer criticism?**

A: Use diplomatic excellence strategy:
```bash
/project:ieee:reviewer-response diplomatic-excellence "reviewer criticism here"
```

Key principles:
- Thank reviewers for their time
- Address each comment systematically
- Provide evidence for disagreements
- Show willingness to improve

**Q: What if reviewers disagree with each other?**

A: Address each reviewer separately and acknowledge conflicts:
```bash
/project:ieee:reviewer-response thematic-grouping @all-reviewer-comments.txt
```

**Q: How detailed should my responses be?**

A: Provide enough detail to demonstrate you understood and addressed the concern. Include:
- Specific manuscript changes
- Page/section references
- Additional evidence if needed

---

### Quality & Performance

**Q: How can I improve my paper's acceptance chances?**

A: Use the full quality assessment:
```bash
/project:ieee:quality full-evaluation target-venue @manuscript.tex
```

Focus on improving:
- Technical novelty and rigor
- Experimental validation
- Writing clarity
- IEEE format compliance

**Q: What quality score should I aim for?**

A: Target scores by venue tier:
- **Top-tier venues** (TPAMI, JSAC): 90+ points
- **High-impact venues** (TCOM, TSP): 85+ points
- **Specialized venues**: 80+ points
- **Emerging venues**: 75+ points

**Q: How do I handle large manuscripts efficiently?**

A: Process in sections:
```bash
# Process individual sections
/project:ieee:rephrase clearer @introduction.tex
/project:ieee:rephrase clearer @methodology.tex
/project:ieee:rephrase clearer @results.tex

# Use /clear between major sections
/clear
```

---

### Career Integration

**Q: How do these commands fit into my research workflow?**

A: Integrate at key stages:
1. **Draft stage**: Quality assessment, structure optimization
2. **Revision stage**: Content enhancement, citation management
3. **Submission stage**: Final polish, format compliance
4. **Review stage**: Professional response crafting

**Q: Should I use different strategies at different career stages?**

A: Yes, use career-aware guidance:
```bash
# For PhD students
/project:ieee:publication-strategy career-building phd-student @research.txt

# For early career researchers
/project:ieee:publication-strategy impact-maximization early-career @research.txt
```

**Q: How do I balance theory and practical applications?**

A: Use venue-specific optimization:
- **Theory-focused**: TIT, theoretical sections of TSP
- **Application-focused**: TVT, TMI, practical conferences
- **Balanced**: TCOM, mainstream IEEE conferences

---

### Troubleshooting

**Q: Commands aren't working - what should I check?**

A: Common issues and solutions:

1. **Command not found**:
   ```bash
   ls .claude/commands/ieee/  # Check installation
   python install.py          # Reinstall if needed
   ```

2. **File reference errors**:
   ```bash
   # Use absolute paths
   /project:ieee:rephrase clearer @/full/path/to/file.tex
   ```

3. **Context misunderstanding**:
   ```bash
   # Be more specific
   /project:ieee:rephrase clearer journal-manuscript "targeting TCOM submission"
   ```

**Q: The output doesn't match my expectations - what can I do?**

A: Try these approaches:
- Be more specific with context and venue information
- Use different command modes for different needs
- Process smaller sections rather than entire documents
- Combine multiple commands for comprehensive improvement

**Q: How do I get help with specific commands?**

A: Most commands provide help when called without arguments:
```bash
/project:ieee:rephrase        # Shows available options
/project:ieee:abstract        # Shows modes and examples
/project:ieee:quality         # Shows analysis types
```

---

### Best Practices

**Q: What's the most effective way to use these commands?**

A: Follow this workflow:
1. **Assess**: Start with quality analysis
2. **Plan**: Use publication strategy for venue selection  
3. **Enhance**: Apply targeted improvements
4. **Verify**: Re-assess quality after changes
5. **Iterate**: Repeat for continuous improvement

**Q: How often should I use these commands?**

A: Use them throughout your writing process:
- **Daily**: Quick text enhancement and clarification
- **Weekly**: Comprehensive quality checks
- **Pre-submission**: Complete manuscript optimization
- **Post-review**: Strategic response crafting

**Q: Any tips for maximizing impact?**

A: 
- Use venue-specific optimization consistently
- Focus on quantitative results in abstracts
- Maintain IEEE citation preferences
- Leverage strategic publication timing
- Build coherent research narratives across papers

---

*For additional questions not covered here, consult the full User Guide or the IEEE Editorial Style Manual.*