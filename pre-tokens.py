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
from langchain.document_loaders import TextLoader

loader = TextLoader("words.txt", encoding="utf-8")
documents = loader.load()

words=documents[0].page_content.splitlines()
words= [w.replace('-' , ' ') for w in words]

# %%
import regex as re

# GPT-2 regex for normal splitting
gpt2pat_full = re.compile(
    r"""'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+""",
    re.UNICODE
)

def phrase_aware_encoder(text, words_set):
    """
    text: input string
    words_set: set of words/phrases to preserve (ignore space/hyphen splitting)
    returns: list of tokens
    """
    text_for_matching = re.sub(r"(\b\w+)-(\w+\b)", r"\1 \2", text)
    
    tokens = []
    i = 0
    n = len(text_for_matching)

    while i < n:
        matched = None
        # Try to find the longest matching phrase starting at position i
        for length in range(n - i, 0, -1):
            candidate = text_for_matching[i:i+length]
            if candidate in words_set:
                matched = candidate
                break

        if matched:
            # Keep the phrase together as one token
            # Split off trailing punctuation if present
            m = re.match(r"(.+?)([^\w\s]+)?$", matched)
            if m:
                main = m.group(1)
                punct = m.group(2)
                tokens.append(main)
                if punct:
                    tokens.append(punct)
            else:
                tokens.append(matched)
            i += len(matched)
        else:
            # Apply full GPT-2 regex splitting
            m = gpt2pat_full.match(text_for_matching, i)
            if m:
                tokens.append(m.group(0))
                i = m.end()
            else:
                tokens.append(text_for_matching[i])
                i += 1

    return tokens




