#!/usr/bin/python3
"""Count keyword occurrences in all hot post titles."""

from importlib.machinery import SourceFileLoader
from pathlib import Path
import re


_recurse = SourceFileLoader(
    "reddit_recurse", str(Path(__file__).with_name("2-recurse.py"))
).load_module().recurse


def count_words(subreddit, word_list):
    """Print keyword counts sorted by frequency, then alphabetically."""
    titles = _recurse(subreddit)
    if titles is None:
        return

    counts = {word.lower(): 0 for word in word_list}

    multipliers = {}
    for word in word_list:
        normalized = word.lower()
        multipliers[normalized] = multipliers.get(normalized, 0) + 1

    for title in titles:
        for token in re.findall(r"\b[\w]+\b", title.lower()):
            if token in counts:
                counts[token] += multipliers[token]

    sorted_counts = sorted(
        counts.items(), key=lambda item: (-item[1], item[0])
    )
    for word, count in sorted_counts:
        if count:
            print("{}: {}".format(word, count))

            print("{}: {}".format(word, count))
