def analyze_clubs(
    first: list[str], second: list[str], roster: list[str]
) -> dict[str, set[str]]:
    first_set = set(first)
    second_set = set(second)
    return {
        "any": first_set | second_set,
        "both": first_set & second_set,
        "only_first": first_set - second_set,
        "none": set(roster) - (first_set | second_set),
    }
