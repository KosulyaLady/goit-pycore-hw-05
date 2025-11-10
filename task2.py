from typing import Callable, Iterable
import re

# Патерн: необов’язковий знак + ціла частина + необов’язкова дробова частина,
# строго між пробілами (з обох боків).
_NUM_BETWEEN_SPACES = re.compile(r'(?<=\s)[+-]?\d+(?:\.\d+)?(?=\s)')

def generator_numbers(text: str):
    """
    Генератор, що повертає усі числа як float, які в тексті
    чітко відокремлені пробілами з обох боків.
    """
    # Додаємо по пробілу на краї, щоб коректно знаходити числа на початку/кінці рядка
    padded = f" {text} "
    for m in _NUM_BETWEEN_SPACES.finditer(padded):
        yield float(m.group())


def sum_profit(text: str, func: Callable[[str], Iterable[float]]) -> float:
    """
    Повертає суму всіх чисел, які генерує func(text).
    """
    return sum(func(text))


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
    )
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # 1351.46