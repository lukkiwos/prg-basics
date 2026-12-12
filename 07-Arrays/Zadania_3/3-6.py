array = [-15, 8, -31, 47, -2, 19]

maximum_number = 0
minimum_number = 0
n = 0

for x in array:
    if x > maximum_number:
        maximum_number = x
    elif x < minimum_number:
        minimum_number = x
    n += 1

print(f"Maximum number: {maximum_number}")
print(f"Minimum number: {minimum_number}")
