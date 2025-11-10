def caching_fibonacci():
    cache = {}  # створюємо порожній словник для кешу

    def fibonacci(n: int) -> int:
        # базові випадки
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # якщо є у кеші — повертаємо без обчислень
        if n in cache:
            return cache[n]

        # обчислюємо рекурсивно й додаємо до кешу
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # повертаємо внутрішню функцію fibonacci
    return fibonacci


# --- приклад використання ---
if __name__ == "__main__":
    fib = caching_fibonacci()
    print(fib(10))  # виведе 55
    print(fib(15))  # виведе 610