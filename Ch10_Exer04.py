def add_counters(counter1, counter2):
    total = counter1.copy()

    for letter, count in counter2.items():
        total[letter] = total.get(letter, 0) + count

    return total


