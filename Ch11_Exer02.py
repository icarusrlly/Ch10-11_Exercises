def shift_word(word, shift):
    res = []
    for char in word:
        start = ord('a')
        pos = ord(char) - start
        new_pos = (pos + shift) % 26
        res.append(chr(new_pos + start))
    return "".join(res)

print(f"cheer + 7 = {shift_word('cheer', 7)}")  # Output: jolly
print(f"melon + 16 = {shift_word('melon', 16)}")  # Output: cubed
