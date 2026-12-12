def bubblesort(array):
    x = 0
    n = len(array)
    for i in range(n):
        for j in range(n - i - 1):
            if array[j] > array[j + 1]:
                x = array[j]
                array[j] = array[j + 1]
                array[j + 1] = x
    return array

if __name__ == "__main__":
    print(bubblesort([15, 8, 31, 47, 2, 19]))
    print(bubblesort([120, 150, 180, 90, 200, 175, 160]))
    print(bubblesort([16, 17, 15, 14, 18, 19, 17, 15, 16, 18]))
