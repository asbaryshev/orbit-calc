def power(a, b):
    """Возведение в степень: a ** b."""
    if a < 0 and not float(b).is_integer():
        raise ValueError("Нет вещественного результата")
    return a ** b

