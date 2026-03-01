# Complex Article Generation Workflow

## Problem Statement

Users want to generate articles from scattered notes with additional requirements:
1. **Target language** (e.g., Chinese output)
2. **Reader profile** (e.g., LLM-based Agentic App developers)
3. **Web search integration** for references and fact-checking
4. **Content enrichment** with external sources
5. **Using existing outputs** as reference

The `sentences-to-article` skill alone cannot perform web searches or access external tools. This document outlines solutions.

## Current Skill Capabilities (Enhanced)

The skill now supports additional parameters:
- `--language`: Output language (e.g., `chinese`, `english`)
- `--readers`: Reader profile description
- `--extra-instructions`: Additional generation requirements
- `--references`: File containing reference materials to incorporate

## Solution 1: Manual Workflow with Claude Code Tools

For complete control, perform these steps manually:

### Step 1: Prepare Input
```bash
# Read the notes file
cat ~/rag/notes.md
```

### Step 2: Perform Web Searches
Use Claude Code's WebSearch tool for relevant topics:
- "RAG vs Agent memory systems 2025"
- "OpenClaw context management"
- "Sirchmunk Alibaba RAG alternative"
- "LLM-based Agent application development trends"

### Step 3: Collect Search Results
Save search results to a file:
```bash
# Create references.md with search summaries
echo "# Search Results" > references.md
echo "[Source 1](url): Summary..." >> references.md
```

### Step 4: Enrich Notes (Optional)
Combine notes with search results:
```bash
cat ~/rag/notes.md references.md > enriched_notes.md
```

### Step 5: Generate Article
```bash
# Using the skill with all parameters
python scripts/organize_article.py \
  --input enriched_notes.md \
  --language chinese \
  --readers "LLM-based Agentic App developers and/or product managers" \
  --extra-instructions "Incorporate references from search results, fact-check claims, and enrich content with relevant examples" \
  --references references.md
```

## Solution 2: Semi-Automated Script

Create a wrapper script that orchestrates the workflow:

```python
#!/usr/bin/env python3
import subprocess
import os

# 1. Read notes
with open("notes.md", "r") as f:
    notes = f.read()

# 2. Extract key topics for search (simplistic)
topics = ["RAG", "Agent memory", "OpenClaw", "Sirchmunk"]

# 3. For each topic, user manually searches and saves results
# 4. Generate article
cmd = [
    "python", "scripts/organize_article.py",
    "--input", "notes.md",
    "--language", "chinese",
    "--readers", "LLM-based Agentic App developers",
    "--extra-instructions", "Include references and fact-check claims",
    "--references", "search_results.md"
]
subprocess.run(cmd)
```

## Solution 3: Enhanced Skill with Search Query Generation

**Future enhancement**: The skill could generate search queries for the user to execute:

1. Skill analyzes input and outputs recommended search queries
2. User performs searches using Claude Code
3. User provides results via `--references` parameter
4. Skill generates final article

## Example: Complete Workflow for ~/rag/notes.md

### Initial Notes Analysis
The notes discuss:
- RAG vs Agent memory debate
- OpenClaw's grep-based approach
- Sirchmunk project claiming to replace RAG
- Domain-specific context construction needs

### Recommended Search Queries
1. "OpenClaw Agent context management 2025"
2. "Sirchmunk Alibaba semantic search vs RAG"
3. "LLM Agent development context patterns"
4. "Vector retrieval limitations in Agent systems"

### Final Command
```bash
python scripts/organize_article.py \
  --input ~/rag/notes.md \
  --language chinese \
  --readers "LLM-based Agentic App developers and product managers" \
  --extra-instructions "Incorporate latest developments from 2025, compare OpenClaw and Sirchmunk approaches, discuss practical implications for developers" \
  --references ~/rag/search_results.md
```

## Limitations and Workarounds

### Web Search Limitation
**Problem**: Skills cannot call Claude Code's WebSearch tool.
**Workaround**: Perform searches manually before skill invocation.

### Fact-Checking Limitation
**Problem**: LLM cannot verify facts without external information.
**Workaround**: Provide verified references via `--references` parameter.

### Language Support
**Solution**: Use `--language chinese` parameter.

### Reader Profile Customization
**Solution**: Use `--readers` parameter with detailed description.

## Best Practices

1. **Always provide references** when fact-checking is required
2. **Be specific with reader profiles** for better tone adaptation
3. **Use extra instructions** for special requirements
4. **Test with small inputs** before processing large documents
5. **Combine with existing outputs** by including them in references

## Future Improvements

1. **Integration with Claude Code workflows** for automated search
2. **Batch processing** for multiple files
3. **Template system** for different article types (technical, business, blog)
4. **Citation formatting** support
5. **Multi-language validation**