# Phrase-Aware Tokenizer Project

## Project Goal
The goal of this project is to implement a **phrase-aware tokenizer** that can:

- Tokenize English text while preserving multi-word phrases (e.g., "ice cream", "peanut butter and jelly").
- Handle punctuation, contractions, and hyphenated words correctly.
- Provide debug output to trace how text is split into tokens.
- Use a fallback GPT-2 style regex tokenizer for remaining text that does not match any phrase.

This can be useful for NLP preprocessing, building custom tokenizers, or preparing text for models that need phrase-level awareness.


## Vision
##### Standard BPE (Byte-Pair Encoding) methods often operate at the character or subword level, iteratively merging the most frequent pairs of symbols across the entire corpus. While this approach is effective for creating a compact vocabulary, it can become computationally expensive, especially on large text datasets, because each merge requires scanning the corpus repeatedly and updating frequency counts. Additionally, BPE treats all sequences uniformly, ignoring the semantic or syntactic structure of language, which means common multi-word expressions such as "ice cream" or "peanut butter and jelly" may be split into multiple subwords, reducing tokenization efficiency and interpretability. A phrase-aware tokenizer, on the other hand, leverages a pre-built dictionary of multi-word phrases and performs word-level, greedy matching. By recognizing and keeping frequent phrases intact, it can consume multiple words in a single step, reducing the number of operations needed. Combined with fast set lookups for phrase existence and a fallback regex for unmatched text, this approach avoids unnecessary splitting and repeated scanning. In practice, this means that phrase-aware tokenization can be significantly faster and more semantically meaningful, particularly for text containing common idiomatic expressions or compound nouns.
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

### Running the files
Run the tokenization.ipynb file
```
## Credits / Acknowledgments

- Parts of the tokenizer code, including the encoder and decoder logic, are inspired by [karpathy/minBPE](https://github.com/karpathy/minbpe).  
- The GPT-2 regex pattern used for fallback tokenization is adapted from the official [GPT-2 GitHub repository](https://github.com/openai/gpt-2).  


