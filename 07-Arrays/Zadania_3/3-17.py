numbers = (10, 20, 30, 40, 50,)

#new_numbers = numbers[::-1]


print("Tuple: ", end="")
for x in numbers:
    print(x, end=" ")

print("\nReverse order: ", end="")
for x in range(len(numbers) - 1, -1, -1):
    print(numbers[x], end=" ")
#for x in new_numbers:
    #print(x, end=" ")