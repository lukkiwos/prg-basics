def identity_matrix(n):
    matrix = [[0 for i in range(n)] for j in range(n)]

    for i in range(n):
        matrix[i][i] = 1
        
    return matrix



if __name__ == "__main__":
    for size in [3, 5, 8]:
        for row in identity_matrix(size):
            for column in row:
                print(column, end=" ")
            print()
        print()