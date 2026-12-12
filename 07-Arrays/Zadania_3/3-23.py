def check(arr1, arr2):
    wynik = True
    for x in arr1:
        if x not in arr2:
            wynik = False
            break
    return wynik
    
if __name__ == "__main__":
    arr11 = [2, 5]
    arr22 = [2, 99]

    arr111 = [7, 9, 2, 4, 5, 6]
    arr222 = [2, 4, 6, 7, 9, 5]

    print(check(arr11, arr22))
    print(check(arr111, arr222))
