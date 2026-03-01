# Article Generation with Claude Code Orchestration

## Design Philosophy

The `sentences-to-article` skill is intentionally minimal. Complex requirements (web search, fact-checking, language specification, reader profiling) should be handled by Claude Code's native tools, with the skill serving as the final transformation step.

### Why This Approach?
1. **Skills cannot call Claude Code tools** (WebSearch, file operations, etc.)
2. **Claude Code excels at complex workflows** with its full toolset
3. **Separation of concerns**: enrichment vs. article structuring
4. **Flexibility**: Different enrichment strategies for different needs

## Simple Skill Capabilities

The skill provides basic note-to-article transformation with minimal parameters:
- `--input`: Input file or stdin
- `--style`: Tone style (formal/casual/academic/business)
- `--length`: Article length (short/medium/long)
- `--instructions`: Any additional requirements in natural language

All dynamic requirements (language, readers, references, fact-checking) go into `--instructions`.

## Recommended Workflow Pattern

### Step 1: Claude Code Performs Enrichment
When a user requests article generation with complex requirements, Claude Code should:

1. **Read and analyze** the source notes
2. **Perform web searches** for references and fact-checking
3. **Enrich notes** with verified information
4. **Rewrite notes** incorporating search results
5. **Prepare instructions** for the skill

### Step 2: Call the Skill
Pass the enriched notes and instructions to the skill:

```bash
python scripts/organize_article.py \
  --input enriched_notes.md \
  --instructions "Write in Chinese for LLM-based Agentic App developers, incorporate references from web search, ensure factual accuracy"
```

## Example: Complete Claude Code Interaction

**User Request**:
```
/sentences-to-article organize the notes in ./notes.md, potential readers are LLM-based Agentic App developers and/or product managers, output in Chinese, search for references, fact checks and enrich contents.
```

**Claude Code Workflow**:
1. Read `./notes.md`
2. Use WebSearch tool to find relevant references about RAG, Agent memory, OpenClaw, Sirchmunk
3. Fact-check claims against search results
4. Create `enriched_notes.md` combining original notes with verified information
5. Call the skill with:
   ```bash
   python scripts/organize_article.py \
     --input enriched_notes.md \
     --instructions "Write in Chinese for LLM-based Agentic App developers and product managers, incorporate references from web search, ensure factual accuracy"
   ```

## Skill Implementation Details

### Prompt Template (`prompts/template_simple.txt`)
The skill uses a simple template with two placeholders:
- `{user_input}`: The notes to transform
- `{extra_instructions}`: Additional requirements (optional)
- `[today]`: Automatically replaced with current date

### Output Format
Articles follow the guideline in `example_output.md`:
- Statement-style titles (not topics)
- Author: Wenqin, Date: current
- Abstract (<250 words)
- Structured sections with statement headings
- Conclusion/Insights with actionable items
- Style adapted to reader profile

## Common Use Cases

### Case 1: Basic Note Organization
```bash
echo "scattered notes" | python scripts/organize_article.py
```

### Case 2: Language and Audience Specification
```bash
python scripts/organize_article.py \
  --input notes.md \
  --instructions "Write in Chinese for technical managers"
```

### Case 3: Reference Incorporation (After Manual Search)
```bash
# After performing web searches and saving results to references.md
python scripts/organize_article.py \
  --input notes.md \
  --instructions "Incorporate information from references.md, cite sources where appropriate"
```

## Limitations

- The skill **cannot perform web searches** itself
- **Fact-checking** requires Claude Code to provide verified information
- **Reference files** must be manually prepared before skill execution
- **Complex instructions** rely on LLM understanding natural language in `--instructions`

## Best Practices

1. **Keep instructions concise but specific**
2. **Perform enrichment before calling the skill**
3. **Test with small inputs** to verify output format
4. **Modify prompt template** for different article styles
5. **Use `--style` and `--length`** for predictable tone and size