array = [15, 8, 31, 47, 2, 19]

suma = 0
for x in array:
    suma += x

arithmetic_mean = suma / len(array)

for y in array:
    print(y, end=" ")

print(f"\nArithmetic mean of array values: {arithmetic_mean:.2f}")
