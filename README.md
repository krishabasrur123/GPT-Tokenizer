# Phrase-Aware Tokenizer Project

## Project Goal
The goal of this project is to implement a **phrase-aware tokenizer** that can:

- Tokenize English text while preserving multi-word phrases (e.g., "ice cream", "peanut butter and jelly").
- Handle punctuation, contractions, and hyphenated words correctly.
- Provide debug output to trace how text is split into tokens.
- Use a fallback GPT-2 style regex tokenizer for remaining text that does not match any phrase.

This can be useful for NLP preprocessing, building custom tokenizers, or preparing text for models that need phrase-level awareness.

---

## What Has Been Done So Far
- Loaded a list of English words from [words.txt](https://raw.githubusercontent.com/dwyl/english-words/master/words.txt).
- Normalized multi-word phrases and hyphenated words for consistent matching.
- Built a **phrase set** for case-insensitive matching of multi-word phrases.
- Implemented `phrase_aware_encoder`:
  - Uses a **greedy, word-level match** to preserve multi-word phrases.
  - Splits trailing punctuation into separate tokens.
  - Falls back to GPT-2 regex tokenization for unmatched text.
- Added debug print statements to visualize:
  - Candidate phrases being checked.
  - When phrases are matched.
  - Tokens generated at each step.
- Tested with sample text containing punctuation, contractions, and multiple multi-word phrases.

---

## Installation & Requirements

### Python Version
- Python 3.10 or higher is recommended.

### Required Packages
Install required Python packages using pip:

```bash
pip install regex langchain requests
