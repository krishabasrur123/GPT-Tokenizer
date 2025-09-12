# %%

import os
import requests










# %%
from langchain.document_loaders import JSONLoader

url = "https://raw.githubusercontent.com/dwyl/english-words/master/words.txt"
response = requests.get(url)
response.raise_for_status()  # Ensure the request was successful

with open("words.txt", "w", encoding="utf-8") as file:
    file.write(response.text)







# Now documents will have each word as a separate entry



# %%
import regex as re

# GPT-2 regex for fallback tokenization
gpt2pat_full = re.compile(
    r"""'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+""",
    re.UNICODE
)

def build_phrase_set(words):
    """Lowercase all phrases for case-insensitive matching."""
    return set(w.lower() for w in words)

def phrase_aware_encoder(text, words_set):
    """
    Word-level, greedy phrase-aware tokenizer.
    Debug prints added.
    """
    # Preprocess hyphens to spaces
    text = re.sub(r"(\b\w+)-(\w+\b)", r"\1 \2", text)

    # Split text into words/punctuation for scanning
    word_split = re.findall(r'\S+|\s+', text)
    tokens = []
    i = 0
    n = len(word_split)

    while i < n:
        print(f"\n--- i={i}, word_split[i]={repr(word_split[i])} ---")
        matched = None

        # Try to match longest phrase starting at word_split[i]
        for j in range(n, i, -1):
            candidate = ''.join(word_split[i:j])
            candidate_clean = candidate.strip().rstrip(".,!?;:").lower()
            print(f"Checking candidate from i={i} to j={j}: {repr(candidate)} -> {repr(candidate_clean)}")
            if candidate_clean in words_set:
                matched = candidate
                print(f"  MATCH FOUND: {repr(candidate_clean)}")
                break

        if matched:
            # Split trailing punctuation
            m = re.match(r"(.+?)([^\w\s]+)?$", matched)
            main = m.group(1)
            punct = m.group(2)
            print(f"Adding token: {repr(main)}")
            tokens.append(main)
            if punct:
                print(f"Adding punctuation token: {repr(punct)}")
                tokens.append(punct)
            i = j  # skip words used in matched phrase
        else:
            # fallback: GPT-2 regex
            m = gpt2pat_full.match(''.join(word_split[i:n]))
            if m:
                token = m.group(0)
                print(f"Fallback token: {repr(token)}")
                tokens.append(token)
            else:
                print(f"Fallback single char: {repr(word_split[i])}")
                tokens.append(word_split[i])
            i += 1

    print("\n--- Final Tokens ---")
    print(tokens)
    return tokens
