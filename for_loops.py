def find_char(word: str, char: str) -> list:
    #Implemented the find_char function
    indexes = []
    for i in range(len(word)):
        if word[i] == char:
            indexes.append(i)
    return indexes