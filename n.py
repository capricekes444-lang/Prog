def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(["Roep", "maar", "HALLO"])
    [["Roep", "HALLO"], 1]
    >>> select_not_lower(["Doei", "hi"])
    [["Doei"], 1]
    >>> select_not_lower(["ga", "Hier", "HALLO"])
    [["Hier", "HALLO"], 1]
    >>> select_not_lower(["Ja,", "nee"])
    [["Ja,"], 1]
    """

    gekozen = []
    aantal_overgeslagen = 0

    for word in strs:
        if word.islower():
            aantal_overgeslagen += 1
        else:
            gekozen.append(word)
    return [gekozen, aantal_overgeslagen]
    

def zip_strings(strs: list[str]) -> str
    """
    >>> zip_strings(['abc', 'de', 'f'])
    'adfbec'
    >>> zip_strings(['hello', 'bye', 'hi'])
    'hbheyilelo'
    >>> zip_strings(['aa', 'bb', 'cc'])
    'abcabc'
    >>> zip_strings(['ze', 'ds', 'op'])
    'zdoesp'
    """
    
    
    
    def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(['Roep', 'maar', 'HALLO'])
    [['Roep', 'HALLO'], 1]
    >>> select_not_lower(['Doei', 'hi'])
    [['Doei'], 1]
    >>> select_not_lower(['ga', 'Hier', 'HALLO'])
    [['Hier', 'HALLO'], 1]
    >>> select_not_lower([])
    [[], 0]
    """
    gekozen = []
    aantal_overgeslagen = 0

    for word in strs:
        if word.islower():
            aantal_overgeslagen += 1
        else:
            gekozen.append(word)

    return [gekozen, aantal_overgeslagen]
    
    
    
    
    
    
    
    def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(['Roep', 'maar', 'HALLO'])
    [['Roep', 'HALLO'], 1]
    >>> select_not_lower(['Doei', 'hi'])
    [['Doei'], 1]
    >>> select_not_lower(['ga', 'Hier', 'HALLO'])
    [['Hier', 'HALLO'], 1]
    >>> select_not_lower([])
    [[], 0]
    """
    gekozen = []
    aantal_overgeslagen = 0

    for word in strs:
        if word.islower():
            aantal_overgeslagen += 1
        else:
            gekozen.append(word)

    return [gekozen, aantal_overgeslagen]