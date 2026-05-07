def word_distance(word1, word2):
    return sum(1 for char1, char2 in zip(word1, word2) if char1 != char2)
