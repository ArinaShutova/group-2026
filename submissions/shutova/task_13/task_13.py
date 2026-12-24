def group_anagrams(words: list[str]) -> list[list[str]]:
    if not isinstance(words, list):
        raise TypeError

    groups = {}
    for word in words:
        if not isinstance(word, str):
            raise TypeError
        key = "".join(sorted(word.lower()))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())
