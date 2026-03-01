#!/bin/bash
# Example workflow for simplified article generation
# Note: Complex workflows should be orchestrated by Claude Code before calling this skill

set -e

# Configuration
NOTES_FILE="$HOME/rag/notes.md"
OUTPUT_FILE="generated_article.md"
INSTRUCTIONS="Write in Chinese for LLM-based Agentic App developers and product managers"

echo "=== Simplified Article Generation Example ==="
echo
echo "Note: This example assumes notes have already been enriched by Claude Code"
echo "      (web searches, fact-checking, reference incorporation)."
echo

# Step 1: Check if notes exist
if [ ! -f "$NOTES_FILE" ]; then
    echo "Error: Notes file not found at $NOTES_FILE"
    exit 1
fi

echo "1. Notes file found: $NOTES_FILE"
echo "   Content preview:"
head -5 "$NOTES_FILE"
echo

# Step 2: Generate article
echo "2. Generating article with instructions:"
echo "   Instructions: $INSTRUCTIONS"
echo

# Assuming virtual environment is activated
python ../scripts/organize_article.py \
    --input "$NOTES_FILE" \
    --instructions "$INSTRUCTIONS" \
    > "$OUTPUT_FILE"

echo "3. Article generated: $OUTPUT_FILE"
echo "   Preview:"
head -10 "$OUTPUT_FILE"