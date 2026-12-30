matrix = [,
    [4, 5, 6]
]

transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(transposed)  
