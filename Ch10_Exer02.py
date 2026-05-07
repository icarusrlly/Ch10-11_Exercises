def has_duplicates(seq):
    sorted_seq = sorted(seq)

    for i in range(len(sorted_seq) - 1):
        if sorted_seq[i] == sorted_seq[i + 1]:
            return True
    return False

print(has_duplicates([1, 2, 3, 4, 5]))
print(has_duplicates("hello"))
