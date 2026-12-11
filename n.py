def zip_strings(strs: list[str]) -> str:
    """
    >>> zip_strings(['abc', 'de', 'f'])
    'adfbec'
    >>> zip_strings(['aa', 'bb', 'cc'])
    'abcabc'
    >>> zip_strings(['ze', 'ds', 'op'])
    'zdoesp'
    >>> zip_strings([])
    ''
    """
    resultaat = ""
    langste = 0

    for word in strs:
        if len(word) > langste:
            langste = len(word)

    for i in range(langste):
        for word in strs:
            if i < len(word):
                resultaat += word[i]

    return resultaat


def remove_prefix(s: str, prefix: str) -> str:
    """
    >>> remove_prefix('toedeloe', 'toe')
    'deloe'
    >>> remove_prefix('griekse', 'griek')
    'se'
    >>> remove_prefix('televisie', 'tele')
    'visie'
    >>> remove_prefix('', '')
    ''
    >>> remove_prefix('hallo', 'halp')
    'hallo'
    """
    if len(prefix) > len(s):
        return s

    for i in range(len(prefix)):
        if s[i] != prefix[i]:
            return s

    nieuwestr = ""

    for i in range(len(prefix), len(s)):
        nieuwestr += s[i]

    return nieuwestr