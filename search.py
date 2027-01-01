"""Rank UTF-8 text files using BM25 with one document per file."""

import argparse
import math
import re
from collections import Counter
from pathlib import Path


def tokens(text):
    return re.findall(r"\w+", text.casefold())


def rank(query, documents):
    counts = {name: Counter(tokens(doc)) for name, doc in documents.items()}
    lengths = {name: c.total() for name, c in counts.items()}
    n = len(counts)
    if not sum(lengths.values()):
        return []
    average = sum(lengths.values()) / n
    frequency = Counter(term for c in counts.values() for term in c)
    scores = Counter()
    for term in sorted(set(tokens(query))):
        df = frequency[term]
        weight = math.log1p((n - df + 0.5) / (df + 0.5))
        for name, c in counts.items():
            if c[term]:
                norm = 1.2 * (0.25 + 0.75 * lengths[name] / average)
                scores[name] += weight * 2.2 * c[term] / (c[term] + norm)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        docs = {str(p): p.read_text(encoding="utf-8") for p in args.files}
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    for filename, score in rank(args.query, docs):
        print(f"{score:.4f}\t{filename}")
