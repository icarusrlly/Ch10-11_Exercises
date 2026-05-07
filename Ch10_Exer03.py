def find_repeats(counts_dict):
    repeats = []
    for key, count in counts_dict.items():
        if count > 1:
            repeats.append(key)
    return repeats

my_counts = {'apple': 3, 'banana': 1, 'cherry': 5, 'date': 1}
print(find_repeats(my_counts))
