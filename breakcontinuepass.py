# break statement: terminates loop execution immediately
for i in range(1, 7):
    if i == 4:
        break
    print(i)

# continue statement: skips current iteration and moves to the next
for x in range(1, 5):
    if x == 2:
        continue
    print(x)

# pass statement: acts as a syntactic placeholder (no-op)
for y in range(1, 4):
    if y == 2:
        pass  # Placeholder for future logic
    print("Value:", y)
