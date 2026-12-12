array = [8, 2, 5, 1, 9]

array_2 = []
for x in array:
    x *= x
    array_2.append(x)

print("Array: ")
for x in array:
    print(x, end=" ")

print()
print()
print("2nd power: ")
for y in array_2:
    print(y, end=" ")