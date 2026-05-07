def value_counts(s):
    counter = {}
    for char in s:
        counter[char] = counter.get(char, 0) + 1
    return counter

counter = value_counts('brontosaurus')
print(counter.get('b', 0))
print(counter.get('c', 0))




