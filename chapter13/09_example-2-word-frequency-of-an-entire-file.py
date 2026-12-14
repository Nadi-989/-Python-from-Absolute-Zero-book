"""Chapter 13: Files — Programs That Remember
Example 2: Word Frequency of an Entire File

Example from "Python from Absolute Zero".
"""

def word_frequencies(filename, top=3):
    counts = {}
    with open(filename, encoding="utf-8") as f:
        for line in f:
            for word in line.lower().split():
                cleaned = word.strip(".,!?\"'()")
                if cleaned:
                    counts[cleaned] = counts.get(cleaned, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    return ranked[:top]

for word, n in word_frequencies("quotes.txt"):
    print(f"{word:<10} {n}")
