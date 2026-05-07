def most_frequent_letters(string):
    counts = {}

    for char in string.lower():
        if char.isalpha():
            counts[char] = counts.get(char, 0) + 1

    sorted_letters = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    for letter, count in sorted_letters:
        print(f"{letter}: {count}")


most_frequent_letters("Hello World! This is a test.")
