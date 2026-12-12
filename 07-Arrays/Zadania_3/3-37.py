def transpose_matrix(m):
    rows = len(m)
    columns = len(m[0])
    transposed = []

    for j in range(columns):
        new_row = []
        for i in range(rows):
            new_row.append(m[i][j])
        transposed.append(new_row)

    return transposed


if __name__ == "__main__":
    matrix1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]

    matrix2 = [
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 0]
    ]

    matrix3 = [
        [5, 6, 7, 8]
    ]
    for i in transpose_matrix(matrix1):
        for j in i:
            print(j, end=" ")
        print()
    print()
    for i in transpose_matrix(matrix2):
        for j in i:
            print(j, end=" ")
        print()
    print()
    for i in transpose_matrix(matrix3):
        for j in i:
            print(j, end=" ")
        print()