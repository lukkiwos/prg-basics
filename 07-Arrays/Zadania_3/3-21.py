array = [3.14, 6.69, 13.13, 21.37, 37.21, 50.50, 66.66, 67.69, 69.67, 90.90]

value = int(input("Enter a number: "))

count = 0
for x in array:
    if x > value:
        count += 1

print(f"Number of elements that are greater than the given value {value}: {count}")
