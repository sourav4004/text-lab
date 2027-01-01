# Text Lab

Two command-line projects for exploring search and summarization on local text files. Both run offline with Python 3.10+ and the standard library.

## Try it

From the repository root, create two small UTF-8 files and run both programs.

```sh
echo "Indexes speed up search. Indexes need storage. Rain fell." > notes.txt
echo "Rain fell overnight." > weather.txt
python search.py "indexes" notes.txt weather.txt
python summarize.py notes.txt -n 2
```

### 1. Search notes with BM25

[search.py](search.py) treats each file as one document. It gives rare terms more weight and normalizes scores by document length. The example returns only `notes.txt` with a score of about 0.8356. Scores are useful for ordering matches within one query. They are not probabilities.

Search uses exact words after case folding. A query for `index` won't match `indexes`. All files are read into memory, so start with a small collection.

### 2. Extract key sentences

[summarize.py](summarize.py) selects sentences that cover frequent words, discounts words already covered and restores the original order. The sentence limit is an upper bound.

The example returns “Indexes speed up search. Rain fell.” This illustrates a tradeoff. Once the first sentence covers “indexes”, a change of subject can score higher than another relevant detail. The algorithm has no understanding of the topic. It uses English stop words and simple punctuation rules.

## Run the tests

```sh
python -m unittest -v test_lab
```

Tests cover ranking, ties, empty inputs, repeated sentences, source order and invalid limits.
