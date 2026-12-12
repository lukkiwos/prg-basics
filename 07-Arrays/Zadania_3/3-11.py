["water","book","sky"]
["water","book","sky"]

[True,False]
[True,False,True]

[5,3,1]
[5,3,1]

[3,2,1]
[3,2]

def compare(array1, array2):
    index = 0
    if len(array1) == len(array2):
        if array1[index] == array2[index]:
            return True
        else:
            return False
    else:
        return False


if __name__ == "__main__":
    print(compare(["water","book","sky"], ["water","book","sky"]))
    print(compare([True,False], [True,False,True]))
    print(compare([5,3,1], [5,3,1]))
    print(compare([3,2,1], [3,2]))