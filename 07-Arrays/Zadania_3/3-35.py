array = [
    [38, 19, 29, 14, 50],
    [57, 40, 80, 15, 30],
    [74, 11, 18, 28, 90]
]

for row in array:
    for column in row:
        print(column, end=" ")
    print()

print()
for row in array:
    row[0], row[-1] = row[-1], row[0]
print()

for row in array:
    for column in row:
        print(column, end=" ")
    print()
