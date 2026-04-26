"""
Задача 4: Матрицы и вложенные генераторы
"""

def task4_matrix_generators():
    print("\n" + "=" * 50)
    print("ЗАДАЧА 4: МАТРИЦЫ И ВЛОЖЕННЫЕ ГЕНЕРАТОРЫ")
    print("=" * 50)
    matrix = [[i * 3 + j + 1 for j in range(3)] for i in range(3)]
    print("1. Матрица 3x3:")
    for row in matrix:
        print(f" {row}")
    multiplication_table = [[(i+1) * (j+1) for j in range(5)] for i in range(5)]
    print("\n2. Таблица умножения 5x5:")
    for i, row in enumerate(multiplication_table):
        print(f" {i+1}: {row}")
    flat_matrix = [num for row in matrix for num in row]
    print(f"\n3. Расплющенная матрица: {flat_matrix}")
    transposed = [[matrix[j][i] for j in range(3)] for i in range(3)]
    print("\n4. Транспонированная матрица:")
    for row in transposed:
        print(f" {row}")
    diagonal = [matrix[i][i] for i in range(3)]
    print(f"\n5. Главная диагональ: {diagonal}")

def task5_nested_loops():
    print("\n" + "=" * 50)
    print("ЗАДАЧА 5: ВЛОЖЕННЫЕ ЦИКЛЫ")
    print("=" * 50)
    pairs = [(x, y) for x in range(1, 4) for y in range(1, 4)]
    print(f"1. Все пары чисел от 1 до 3: {pairs}")
    colors = ["красный", "зеленый", "синий"]
    sizes = ["S", "M", "L"]
    products = [f"{color} {size}" for color in colors for size in sizes]
    print(f"\n2. Декартово произведение цветов и размеров: {products}")
    table_strings = [f"{i} x {j} = {i*j}" for i in range(1, 4) for j in range(1, 4)]
    print(f"\n3. Таблица умножения как строки:")
    for i in range(0, 9, 3):
        print(f" {table_strings[i:i+3]}")

if __name__ == "__main__":
    task4_matrix_generators()
    task5_nested_loops()