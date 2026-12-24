# Сортировка пузырьком.
# Сложность: в среднем O(n^2), в худшем случае O(n^2).


def sort_numbers(values):
    result = list(values)  # копия, чтобы не менять исходный список
    for i in range(len(result)):
        # после каждого прохода самый большой элемент оказывается в конце
        for j in range(len(result) - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result
