list1 = list(map(int, input("Enter first list elements: ").split()))
list2 = list(map(int, input("Enter second list elements: ").split()))

result = list(set(list1) ^ set(list2))

print("Elements in exactly one list:", result)