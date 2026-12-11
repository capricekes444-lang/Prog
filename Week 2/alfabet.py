def compare(word1: str, word2: str) -> int:
    """
    >>> compare("Taylor", "Lana")
    1
    >>> compare("shark", "sWoRd")
    -1
    >>> compare("Daantje", "Daan")
    1
    >>> compare("amanda", "Amanda")
    0
    >>> compare("apple", "banana")
    -1
    """
    lengte = len(word1)

    if len(word2) < lengte:
        lengte = len(word2)

    for i in range(lengte):
        letter1 = word1[i].lower()
        letter2 = word2[i].lower()

        if letter1 < letter2:
            return -1
        elif letter1 > letter2:
            return 1

    if len(word1) < len(word2):
        return -1
    elif len(word1) > len(word2):
        return 1
    else:
        return 0


if __name__ == "__main__":
    word1 = input("Woord 1: ")
    word2 = input("Woord 2: ")

    result = compare(word1, word2)

    if result == -1:
        print(word1 + " first")
    elif result == 1:
        print(word2 + " first")
    else:
        print("No need to decide!")
        
        
    def select_not_lower(strs: list[str]) -> list[object] 
