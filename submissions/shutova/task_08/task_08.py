def withdraw(balance: int | float, amount: int | float) -> int | float:
    if type(balance) not in (int, float) or type(amount) not in (int, float):
        raise TypeError
    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if amount > balance:
        raise ValueError("Недостаточно средств")
    return balance - amount
