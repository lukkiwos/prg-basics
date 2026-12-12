def sort(array):
    arr = array[:]
    n = len(arr)
    x = 0

    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                x = arr[j]
                arr[j] = arr[j + 1]
                arr[j + 1] = x
    return arr

def second_largest(array):
    s = sort(array)
    return s[-2]

def difference_max_min(array):
    s = sort(array)
    return s[-1] - s[0]

def median(array):
    s = sort(array)
    return s[len(s) // 2]

def min_max(array):
    s = sort(array)
    two_element = []
    two_element.append(s[0])
    two_element.append(s[-1])
    return two_element

def string(array):
    result = ""
    for x in range(len(array)):
        if x == len(array) - 1:
            result += str(array[x])
            break
        result += str(array[x]) + "-"

    return result


if __name__ == "__main__":
    values = [7,3,8,5,2]
    print("Numbers: ", end="")
    for x in values:
        print(x, end=" ")
    print(f"\nSecond largest number: {second_largest(values)}")
    print(f"Difference between the largest and smallest values: {difference_max_min(values)}")
    print(f"Median: {median(values)}")
    print(f"Smallest and largest number: {min_max(values)}")
    print(f"Numbers as a string: {string(values)}")
    