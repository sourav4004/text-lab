"""Extract sentences by greedily covering frequent content words."""

import argparse
import re
from collections import Counter
from pathlib import Path

STOP = set("a an and are as at be by for from has have in is it of on or that the this to was with".split())


def summarize(text, limit=3):
    if limit < 1:
        raise ValueError("sentence count must be positive")
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    terms = [set(re.findall(r"[^\W\d_]+", s.casefold())) - STOP for s in sentences]
    weights = Counter(word for words in terms for word in words)
    covered = set()
    selected = []

    def gain(i):
        fresh = terms[i] - covered
        return sum(weights[w] for w in fresh) / max(1, len(terms[i])) ** 0.5

    for _ in range(min(limit, len(sentences))):
        best = max(range(len(sentences)), key=gain)
        if not gain(best):
            break
        selected.append(best)
        covered.update(terms[best])
    return " ".join(sentences[i] for i in sorted(selected))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("-n", type=int, default=3)
    args = parser.parse_args()
    try:
        print(summarize(args.file.read_text(encoding="utf-8"), args.n))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
