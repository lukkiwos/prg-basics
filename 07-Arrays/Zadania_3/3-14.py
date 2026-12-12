array = [2, 3, 2, 5, 8, 1, 9, 8]

unique_array = []

for x in array:
    count = 0
    for y in array:
        if x == y:
            count += 1
    if count == 1:
        unique_array.append(x)

print("Array: ",end=" ")
for x in array:
    print(x, end=" ")

print("\nUnique elements: ", end=" ")
for x in unique_array:
    print(x, end=" ")