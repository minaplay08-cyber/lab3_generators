"""
Задача 2: Генераторы с условиями
"""

def task2_conditional_generators():
    print("\n" + "=" * 50)
    print("ЗАДАЧА 2: ГЕНЕРАТОРЫ С УСЛОВИЯМИ")
    print("=" * 50)
    numbers = list(range(1, 21))
    print(f"Исходный список: {numbers}")
    divisible_by_3 = [x for x in numbers if x % 3 == 0]
    print(f"1. Числа, делящиеся на 3: {divisible_by_3}")
    greater_than_10 = [x for x in numbers if x > 10]
    print(f"2. Числа больше 10: {greater_than_10}")
    between_5_15 = [x for x in numbers if 5 <= x <= 15]
    print(f"3. Числа от 5 до 15: {between_5_15}")
    fruits = ["яблоко", "груша", "банан", "апельсин", "киви", "арбуз"]
    long_fruits = [fruit for fruit in fruits if len(fruit) > 4]
    print(f"4. Фрукты длиннее 4 букв: {long_fruits}")
    vowels = "аеёиоуыэюя"
    words = ["анна", "борис", "елена", "иван", "ольга", "юрий"]
    vowel_words = [word for word in words if word[0].lower() in vowels]
    print(f"5. Слова на гласную: {vowel_words}")

if __name__ == "__main__":
    task2_conditional_generators()