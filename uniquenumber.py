nums = list(map(int, input("Enter numbers: ").split()))

unique = sorted(set(nums), reverse=True)

if len(unique) >= 3:
    print("Third largest:", unique[2])
else:
    print("Not enough unique numbers")