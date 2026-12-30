from collection_utils import (
    unique_words,
    word_frequencies,
    common_words,
    exclusive_words,
    merge_frequencies
)

text_a = """
Python is easy to learn.
Python is powerful.
I don't like difficult languages.
"""

text_b = """
Python is popular.
Python is easy to understand.
I don't like difficult programming.
"""

# Unique words
set_a = unique_words(text_a)
set_b = unique_words(text_b)

print("Unique words A:", set_a)
print("Unique words B:", set_b)

# Word frequencies
freq_a = word_frequencies(text_a)
freq_b = word_frequencies(text_b)

print("\nFrequency A:", freq_a)
print("Frequency B:", freq_b)

# Common words
print("\nCommon words:", common_words(set_a, set_b))

# Exclusive words
print("Exclusive words:", exclusive_words(set_a, set_b))

# Merge frequencies
print("\nMerged frequencies:", merge_frequencies(freq_a, freq_b))