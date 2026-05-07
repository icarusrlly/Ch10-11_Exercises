word_list = ["cheese", "police", "superman", "throughout", "interlock"]

def is_interlocking(word):
    if len(word) < 8:
        return False

    first = word[0::2]
    second = word[1::2]

    return len(first) >= 3 and len(second) >= 3

for word in word_list:
    if len(word) >= 8 and is_interlocking(word):
        first = word[0::2]
        second = word[1::2]
        print(f"Original: {word} | Sub-words: {first}, {second}")
