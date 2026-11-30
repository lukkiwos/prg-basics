###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print(f"Number of elements: {len(arr)}")
print(f"First value: {arr[0]}")
print(f"Second value: {arr[1]}")
print(f"Last value: {arr[-1]}")
print(f"Last but one value: {arr[len(arr) - 2]}")
print(f"Sum of the first and last value: {arr[0] + arr[-1]}")
print(f"Middle value: {arr[len(arr) // 2]}")
print(f"All array values separated by a single space: ")
for x in range(0, len(arr)):
    print(arr[x], end=" ")