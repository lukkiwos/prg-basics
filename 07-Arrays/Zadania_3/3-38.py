def convert_to_1d(array):
    result = []

    for row in array:
        result += row

    return result


if __name__ == "__main__":
    a1 = [[2, 3], [1, 5]]
    a2 = [[5, 0, 3, 7, 5], [9, 0, 9, 1, 2]]
    a3 = [[2, 1], [3, 5], [7, 4], [2, 6]]

    print(convert_to_1d(a1))
    print(convert_to_1d(a2))
    print(convert_to_1d(a3))