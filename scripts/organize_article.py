#!/usr/bin/env python3
"""
Organize scattered notes into a structured article using LLM prompt engineering.

Usage:
  echo "scattered notes" | python organize_article.py
  python organize_article.py --input scattered_notes.txt
  python organize_article.py --style formal --length medium
  python organize_article.py --instructions "Write in Chinese for LLM developers"

Options:
  --input FILE      Read input from file instead of stdin
  --style STYLE     Tone style: formal, casual, academic, business (default: formal)
  --length LENGTH   Article length: short, medium, long (default: medium)
  --instructions TEXT  Additional instructions for article generation (language, readers, etc.)
  --help            Show this help
"""

import sys
import os
import argparse
from pathlib import Path
from datetime import date

try:
    import litellm
except ImportError:
    print("Error: litellm not installed. Install with: pip install litellm")
    sys.exit(1)

# Get skill directory
SKILL_DIR = Path(__file__).parent.parent
PROMPT_FILE = SKILL_DIR / "prompts" / "template_simple.txt"
EXAMPLE_INPUT = SKILL_DIR / "examples" / "scattered_input.md"
EXAMPLE_OUTPUT = SKILL_DIR / "examples" / "organized_output.md"

def load_prompt_template():
    """Load the prompt template from file."""
    if not PROMPT_FILE.exists():
        print(f"Error: Prompt template not found at {PROMPT_FILE}")
        sys.exit(1)

    with open(PROMPT_FILE, 'r', encoding='utf-8') as f:
        return f.read()

def get_user_input(input_file=None):
    """Read input from file or stdin."""
    if input_file:
        with open(input_file, 'r', encoding='utf-8') as f:
            return f.read().strip()
    else:
        # Read from stdin
        if sys.stdin.isatty():
            print("Enter scattered notes (Ctrl+D to finish):")
        return sys.stdin.read().strip()

def call_deepseek(prompt, style="formal", length="medium"):
    """Call DeepSeek API via litellm."""
    # Check for API key
    api_key = os.environ.get("DS_API_KEY")
    if not api_key:
        print("Error: DS_API_KEY environment variable not set")
        print("Set it with: export DS_API_KEY=your_deepseek_api_key")
        sys.exit(1)

    # Configure model
    model = "deepseek/deepseek-chat"

    # Adjust parameters based on style and length
    temperature = 0.7
    max_tokens = 2000

    if length == "short":
        max_tokens = 1000
    elif length == "long":
        max_tokens = 4000

    if style == "formal":
        temperature = 0.5
    elif style == "casual":
        temperature = 0.8
    elif style == "academic":
        temperature = 0.4

    try:
        response = litellm.completion(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            api_key=api_key,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=False
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling DeepSeek API: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="Transform scattered notes into a structured article",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__
    )
    parser.add_argument("--input", type=str, help="Input file containing scattered notes")
    parser.add_argument("--style", type=str, default="formal",
                       choices=["formal", "casual", "academic", "business"],
                       help="Tone style of the article")
    parser.add_argument("--length", type=str, default="medium",
                       choices=["short", "medium", "long"],
                       help="Approximate length of the article")
    parser.add_argument("--instructions", type=str, default="",
                       help="Additional instructions (language, readers, references, etc.)")

    args = parser.parse_args()

    # Load prompt template
    template = load_prompt_template()

    # Get user input
    user_input = get_user_input(args.input)

    if not user_input:
        print("Error: No input provided")
        sys.exit(1)

    # Insert user input into template
    prompt = template.replace("{user_input}", user_input)

    # Replace [today] with actual date
    today = date.today().strftime("%Y-%m-%d")
    prompt = prompt.replace("[today]", today)

    # Handle extra instructions
    if args.instructions:
        # Format as additional requirement if not empty
        extra_text = args.instructions.strip()
        # Ensure it starts with a newline if multi-line
        prompt = prompt.replace("{extra_instructions}", extra_text)
    else:
        prompt = prompt.replace("{extra_instructions}", "")

    # Debug output
    if os.environ.get('DEBUG'):
        print(f"Prompt:\n{prompt}\n", file=sys.stderr)

    # Call DeepSeek API
    print("Generating article...", file=sys.stderr)
    article = call_deepseek(prompt, args.style, args.length)

    # Output the article
    print(article)

if __name__ == "__main__":
    main()