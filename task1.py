"""
Задача 1: Базовые генераторы списков
"""

def print_header(title):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

def task1_basic_generators():
    print_header("ЗАДАЧА 1: БАЗОВЫЕ ГЕНЕРАТОРЫ")
    cubes = [x ** 3 for x in range(1, 6)]
    print(f"1. Кубы чисел 1-5: {cubes}")
    evens = [x for x in range(21) if x % 2 == 0]
    print(f"2. Четные числа 0-20: {evens}")
    text = "python"
    uppercase_chars = [char.upper() for char in text]
    print(f"3. Символы '{text}' в верхнем регистре: {uppercase_chars}")
    words = ["яблоко", "банан", "апельсин", "киви"]
    lengths = [len(word) for word in words]
    print(f"4. Длины слов {words}: {lengths}")
    numbers_str = ["1", "2", "3", "4", "5"]
    numbers_int = [int(x) for x in numbers_str]
    print(f"5. Преобразование {numbers_str} в int: {numbers_int}")

if __name__ == "__main__":
    task1_basic_generators()