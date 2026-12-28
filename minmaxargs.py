def calculate(*args):
    minimum = min(args)
    maximum = max(args)
    average = sum(args) / len(args)

    return minimum, maximum, average


numbers = list(map(int, input("Enter numbers separated by space: ").split()))

min_val, max_val, avg = calculate(*numbers)

print("Minimum:", min_val)
print("Maximum:", max_val)
print("Average:", avg)