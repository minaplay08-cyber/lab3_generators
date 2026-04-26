"""
Задача 3: Генераторы с if-else
"""

def task3_if_else_generators():
    print("\n" + "=" * 50)
    print("ЗАДАЧА 3: IF-ELSE В ГЕНЕРАТОРАХ")
    print("=" * 50)
    numbers = list(range(1, 11))
    print(f"Исходный список: {numbers}")
    parity = ["четное" if x % 2 == 0 else "нечетное" for x in numbers]
    print(f"1. Четность чисел: {parity}")
    grades = [3, 5, 4, 2, 5, 3, 4, 5]
    results = ["сдал" if grade >= 4 else "не сдал" for grade in grades]
    print(f"2. Результаты по оценкам {grades}: {results}")
    mixed_numbers = [-5, 10, 0, -3, 7, 0, -1]
    signs = ["+" if x > 0 else "-" if x < 0 else "0" for x in mixed_numbers]
    print(f"3. Знаки чисел {mixed_numbers}: {signs}")
    temperatures = [-10, 0, 10, 20, 30, 40]
    zones = ["мороз" if t < 0 else "прохладно" if t < 15 else "тепло" if t < 25 else "жарко" for t in temperatures]
    print(f"4. Температурные зоны для {temperatures}: {zones}")

if __name__ == "__main__":
    task3_if_else_generators()