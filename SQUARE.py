from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7]

result = reduce(
    lambda acc, y: acc + y,
    map(lambda x: x**2, filter(lambda x: x % 2 != 0, numbers))
)

print(result)  
