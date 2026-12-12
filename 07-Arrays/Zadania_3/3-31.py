def create_2d_arr(x,y):
    array = [[0 for i in range(y)] for j in range(x)]

    return array

if __name__ == "__main__":
    print(create_2d_arr(3,5))