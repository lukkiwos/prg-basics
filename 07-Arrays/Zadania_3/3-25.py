def number(text):
    liczba = text.split()
    count = 0

    for x in liczba:
        count += 1

    return count

def ordered(text):
    words = text.split()
    sort = sorted(words, key=len, reverse=True)
    result = ""
    for x in range(len(sort)):
        if x == len(sort) - 1:
            result += sort[x]
        else:
            result += sort[x] + ", "
    return result

def alphabetic(text):
    words = text.split()
    sort = sorted(words, reverse=False)
    result = ""
    for x in range(len(sort)):
        if x == len(sort) - 1:
            result += sort[x]
        else:
            result += sort[x] + ", "
    return result

if __name__ == "__main__":
    text1 = "An apple a day keeps the doctor away"
    print(f"Text: {text1}")
    print(f"Number of words: {number(text1)}")

    print(f"Words from the longest: {ordered(text1)}")

    print(f"Words ordered alphabetically: {alphabetic(text1)}")
