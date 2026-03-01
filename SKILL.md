---
name: sentences-to-article
version: 0.1.0
description: Transform scattered notes and sentences into a coherent, well-structured article.
triggerPhrases:
  - organize my notes into an article
  - transform scattered sentences into an article
  - create article from fragmented ideas
  - write article from bullet points
  - organize thoughts into prose
author: Wenqin
license: MIT
---

# Sentences to Article Skill

This skill helps you transform scattered notes, bullet points, and fragmented sentences into a coherent, engaging article following specific formatting guidelines.

## How it works

1. You provide scattered text (notes, ideas, bullet points, etc.)
2. The skill uses prompt engineering with LLM (DeepSeek) to organize the content
3. Output is a structured article with:
   - Statement-style title (not just a topic)
   - Author (Wenqin) and current date
   - Abstract (<250 words) motivating readers
   - Logical sections with statement headings
   - Conclusion/Insights with actionable items
   - Style adapted to inferred reader profile

## Usage

When Claude detects you want to organize notes into an article, it will:
1. Ask for your scattered input text
2. Process it using the skill
3. Return a formatted Markdown article

## Examples

### Input (scattered notes)
```
- AI agents can help with coding
- Not replacing human developers
- Augmentation not automation
- Need for human oversight
- Future collaboration models
```

### Output (organized article)
```markdown
### AI Agents Augment Human Developers, Not Replace Them

> author: Wenqin
> date: [today]

Artificial intelligence coding assistants are transforming software development workflows, but they serve as augmentation tools rather than replacement threats. This article examines how AI agents collaborate with human developers, the continuing need for human oversight, and emerging partnership models that enhance productivity while preserving creative problem-solving...

#### AI Agents Enhance Developer Capabilities Through Strategic Augmentation

##### The Augmentation Paradigm Shift

Modern AI coding tools function as collaborative partners that handle repetitive tasks, suggest optimizations, and accelerate prototyping...

#### Human Oversight Remains Critical for Quality and Ethics

##### Balancing Automation with Human Judgment

While AI can generate code efficiently, human developers provide essential context understanding, ethical considerations...

#### Future Collaboration Models Blend Human Creativity with AI Efficiency

##### Emerging Partnership Frameworks

Forward-looking organizations are developing structured workflows where AI handles implementation details while humans focus on architectural decisions...

#### Conclusion: Building Symbiotic Developer-AI Partnerships

The future of software development lies in symbiotic partnerships where AI agents handle routine implementation tasks, freeing human developers for creative problem-solving and strategic decision-making. Actionable steps include: establishing clear collaboration protocols, developing AI literacy among development teams, and creating feedback loops that continuously improve both human and AI performance.
```

## Configuration

The skill uses simple prompt engineering:
- `prompts/article_transform.md` - Detailed prompt documentation with examples
- `prompts/template_simple.txt` - Actual prompt template used by the script (automatically loaded)

You can modify either file to adjust output style, structure, or tone.

The skill is intentionally minimal—complex workflows (web search, fact-checking, reference enhancement) should be orchestrated by Claude Code before calling this skill.

## Setup

1. Ensure you have a DeepSeek API key and set it as environment variable:
   ```bash
   export DS_API_KEY=your_api_key_here
   ```
2. Activate the Python virtual environment with litellm installed (e.g., `dspytest`):
   ```bash
   source ~/.virtualenvs/dspytest/bin/activate
   ```
3. Test the skill manually:
   ```bash
   echo "your notes" | python scripts/organize_article.py
   ```

## Simple Design Philosophy

This skill is intentionally minimal. Complex workflows (web search, fact-checking, reference enhancement, Chinese output) should be orchestrated by Claude Code:

1. **Claude Code performs complex operations** using its native tools (WebSearch, file reading, etc.)
2. **Enrich and rewrite notes** based on search results and fact-checking
3. **Call this skill** with the enriched notes and any specific instructions

### Example Claude Code Workflow

```
User: "/sentences-to-article organize the notes in ./notes.md, potential readers are LLM-based Agentic App developers and/or product managers, output in Chinese, search for references, fact checks and enrich contents."

Claude Code would:
1. Read ./notes.md
2. Perform web searches for relevant references
3. Fact-check claims using search results
4. Enrich the original notes with verified information
5. Call the skill with: `--instructions "Write in Chinese for LLM-based Agentic App developers and product managers, incorporate references and fact-checked information"`
```

### Skill Parameters

The skill supports only essential parameters:
- `--input`: Input file (or stdin)
- `--style`: Tone style (formal/casual/academic/business)
- `--length`: Article length (short/medium/long)
- `--instructions`: Any additional requirements (language, readers, references, etc.)

All dynamic requirements go into `--instructions` as natural language.

## Dependencies

- Python 3.8+
- `litellm` package (see `requirements.txt`)
- Environment variable `DS_API_KEY` set for DeepSeek API
- Virtual environment `dspytest` recommended (already has dependencies)

Install dependencies:
```bash
pip install -r requirements.txt
```

## Files

- `scripts/organize_article.py` - Main processing script (simplified)
- `prompts/article_transform.md` - Detailed prompt documentation with examples
- `prompts/template_simple.txt` - Simple prompt template with placeholders
- `prompts/template_v2.txt` - Previous enhanced template (backup)
- `prompts/template.txt` - Original prompt template (backup)
- `examples/` - Example inputs and outputs
- `example_output.md` - Output format guideline
- `WORKFLOW.md` - Workflow documentation (may need updating)
- `requirements.txt` - Python dependencies
- `touch` - Additional formatting notes