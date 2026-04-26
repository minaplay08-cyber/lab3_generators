"""
Задача 7: Практические примеры
"""
import random
import string

def task7_real_world_examples():
    print("\n" + "=" * 50)
    print("ЗАДАЧА 7: ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
    print("=" * 50)
    raw_data = [" Иван ", "ПЕТР ", " Мария ", "АННА"]
    cleaned = [name.strip().title() for name in raw_data]
    print(f"1. Очищенные имена: {raw_data} → {cleaned}")
    emails = ["user@example.com", "invalid-email", "test@gmail.com", "no-at-sign", "hello@domain.ru"]
    valid_emails = [email for email in emails if "@" in email and "." in email]
    print(f"\n2. Валидные email: {valid_emails}")
    exchange_rate = 90
    prices_usd = [10, 20, 50, 100]
    prices_rub = [price * exchange_rate for price in prices_usd]
    print(f"\n3. Цены в рублях: {prices_usd} USD → {prices_rub} RUB")
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    passwords = [''.join(random.choice(chars) for _ in range(12)) for _ in range(5)]
    print(f"\n4. Сгенерированные пароли:")
    for i, pwd in enumerate(passwords, 1):
        print(f" Пароль {i}: {pwd}")
    text = "Python — это мощный и простой язык программирования. Python популярен."
    words = text.lower().replace(".", "").replace("—", "").split()
    long_words = [word for word in words if len(word) > 3]
    unique_words = list({word for word in words})
    print(f"\n5. Анализ текста:")
    print(f" Всего слов: {len(words)}")
    print(f" Слова длиннее 3 букв: {len(long_words)}")
    print(f" Уникальные слова: {len(unique_words)}")

if __name__ == "__main__":
    task7_real_world_examples()