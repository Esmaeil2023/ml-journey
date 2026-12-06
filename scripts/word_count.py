import sys


def count_words(text):
    """Return a dict like {"the": 6, "cat": 3, ...}."""
    counts = {}  # the tally sheet
    for word in text.lower().split():
        # "mat." and "mat" should be the same word, so strip punctuation
        word = word.strip(".,!?;:\"'()[]{}-")
        if word == "":
            continue
        # .get(word, 0) means "current tally, or 0 if we haven't seen it yet"
        counts[word] = counts.get(word, 0) + 1
    return counts


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/word_count.py <file.txt>")
        sys.exit(1)

    with open(sys.argv[1], encoding="utf-8") as f:
        text = f.read()

    counts = count_words(text)

    # Sort the (word, tally) pairs by tally, biggest first, keep 10
    top10 = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:10]

    for word, n in top10:
        print(f"{word:<12}{n}")


if __name__ == "__main__":
    main()
