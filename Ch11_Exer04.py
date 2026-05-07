from collections import defaultdict

def find_anagrams(word_list):
    anagram_map = defaultdict(list)

    for word in word_list:
        sorted_word = "".join(sorted(word.lower()))
        anagram_map[sorted_word].append(word)

    for anagrams in anagram_map.values():
        if len(anagrams) > 1:
            print(anagrams)


words = ["eat", "tea", "tan", "ate", "nat", "bat", "listen", "silent"]
find_anagrams(words)

