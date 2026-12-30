import re


def extract_words(text: str) -> list[str]:
    text = text.lower().replace("’", "'")
    return re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)*", text)


def unique_words(text: str) -> set[str]:
    return set(extract_words(text))


def word_frequencies(text: str) -> dict[str, int]:
    frequencies = {}

    for word in extract_words(text):
        frequencies[word] = frequencies.get(word, 0) + 1

    return frequencies


def common_words(set_a: set[str], set_b: set[str]) -> set[str]:
    return set_a.intersection(set_b)


def exclusive_words(set_a: set[str], set_b: set[str]) -> set[str]:
    return set_a.symmetric_difference(set_b)


def merge_frequencies(
    freq_a: dict[str, int],
    freq_b: dict[str, int]
) -> dict[str, int]:

    merged = freq_a.copy()

    for word, count in freq_b.items():
        merged[word] = merged.get(word, 0) + count

    return merged