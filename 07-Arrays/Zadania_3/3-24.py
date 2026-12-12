import random

def rand_elem(array):
    #return random.choice(array)
    index = random.randint(0, len(array) - 1)
    return array[index]


if __name__ == "__main__":
    arr = [7, 9, 2, 4, 5, 6]
    for i in range(3):
        print(rand_elem(arr))