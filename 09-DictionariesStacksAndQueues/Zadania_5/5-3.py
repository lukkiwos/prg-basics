translations = {
   'computer': 'komputer',
   'mouse': 'myszka',
   'keyboard': 'klawiatura',
   'printer': 'drukarka'
}

def translation(word, dictionary):
    word = word.strip()
    
    if word in dictionary:
        return dictionary[word]
    else:
        return f"There are no words such as {word} to translate"


if __name__ == "__main__":
    print(translation("computer", translations))
    print(translation("mouse", translations))
    print(translation("keyboard", translations))
    print(translation("printer", translations))