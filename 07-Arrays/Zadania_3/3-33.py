array = [
    [-38, 19],
    [5,40],
    [-7,11],
    [29,16]
]

min_number = array[0][0]
max_number = array[0][0]
row1 = 0
row2 = 0
column1 = 0
column2 = 0

for i in range(len(array)):
    for j in range(len(array[i])):
        if array[i][j] < min_number:
            min_number = array[i][j]
            row1 = i
            column1 = j

        if array[i][j] > max_number:
            max_number = array[i][j]
            row2 = i
            column2 = j

print(f"Minumun number is: {min_number}, located at row {row1 + 1}, column {column1 + 1}")
print(f"Maximum number is: {max_number}, located at row {row2 + 1}, column {column2 + 1}")
