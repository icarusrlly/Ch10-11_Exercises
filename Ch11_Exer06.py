def find_metathesis_pairs(word_list):
    anagram_dict = {}
    for word in word_list:
        sorted_word = "".join(sorted(word))
        if sorted_word not in anagram_dict:
            anagram_dict[sorted_word] = []
        anagram_dict[sorted_word].append(word)

    metathesis_pairs = []

    for anagrams in anagram_dict.values():
        if len(anagrams) < 2:
            continue

        for i in range(len(anagrams)):
            for j in range(i + 1, len(anagrams)):
                if is_metathesis(anagrams[i], anagrams[j]):
                    metathesis_pairs.append((anagrams[i], anagrams[j]))

    return metathesis_pairs


def is_metathesis(word1, word2):
    if len(word1) != len(word2):
        return False

    count = 0
    for c1, c2 in zip(word1, word2):
        if c1 != c2:
            count += 1

    return count == 2


words = ["converse", "conserve", "listen", "silent", "tinsel", "apple"]
pairs = find_metathesis_pairs(words)
print(pairs)
