words = input("Enter words separated by spaces: ").split()

groups = {}

for word in words:
    first = word[0].lower()

    if first not in groups:
        groups[first] = []

    groups[first].append(word)

print("Grouped words:")

for key, value in groups.items():
    print(key, ":", value)