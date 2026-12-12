array = [15, 8, 31, 47, 2, 19]

array_2 = []

for x in range(len(array) - 1, -1, -1):
    array_2.append(array[x])

print(f"Existed array: {array}")
print(f"Reverse array: {array_2}")
