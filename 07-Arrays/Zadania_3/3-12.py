array1 = [4, 36, 12, 28, 9, 44, 5]
array2 = [5, 1, 36]

array3 = []
for x in array1:
    if not x in array2:
        array3.append(x)

for y in array3:
    print(y, end=" ")