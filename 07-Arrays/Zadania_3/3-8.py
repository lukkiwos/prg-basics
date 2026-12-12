array = [15, 8, 31, 47, 2, 19]

count = 0
suma = 0
while count < len(array):
    suma += array[count]
    count += 1

arithmetic_mean = suma / len(array)

for x in array:
    print(x, end=" ")

print(f"\nArithmetic mean of array values: {arithmetic_mean:.2f}")
