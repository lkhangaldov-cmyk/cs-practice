
import numpy as np


# ==========================================
# ЗАДАНИЕ 1. Создание векторов и матриц
# ==========================================

# Числа от 0 до 21 с шагом 3.
hours = np.arange(0, 22, 3)

# Пять равноудалённых чисел от 0 до 1.
line = np.linspace(0, 1, 5)

# Вектор из шести целочисленных нулей.
zeros = np.zeros(6, dtype=int)

# Матрица 2x3, заполненная числами -1.
unknown_table = np.full((2, 3), -1)

# Единичная матрица 3x3.
identity = np.eye(3)

print("ЗАДАНИЕ 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


# ==========================================
# ЗАДАНИЕ 2. Индексы и срезы в векторе
# ==========================================

print("\nЗАДАНИЕ 2")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Обратный порядок:", hours[::-1])


# ==========================================
# ЗАДАНИЕ 3. Строки и столбцы таблицы
# ==========================================

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\nЗАДАНИЕ 3")
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)

print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:", temperatures[:2, 1:])
print("Центральный фрагмент:\n", temperatures[:2, 1:3])

# ==========================================
# ЗАДАНИЕ 4. Прямоугольные срезы
# ==========================================

matrix = np.arange(1, 26).reshape(5, 5)

print("\nЗАДАНИЕ 4")

# Первые три строки.
fragment = matrix[:3, :]
print("Первые три строки:\n", fragment)
print("Форма:", fragment.shape)

# Последние две строки.
fragment = matrix[-2:, :]
print("Последние две строки:\n", fragment)
print("Форма:", fragment.shape)

# Первые два столбца.
fragment = matrix[:, :2]
print("Первые два столбца:\n", fragment)
print("Форма:", fragment.shape)

# Строки с индексами 1–3 и столбцы с индексами 2–4.
fragment = matrix[1:4, 2:5]
print("Прямоугольный фрагмент:\n", fragment)
print("Форма:", fragment.shape)

# Правый нижний угловой блок 2x2.
fragment = matrix[-2:, -2:]
print("Правый нижний блок:\n", fragment)
print("Форма:", fragment.shape)


# ==========================================
# ЗАДАНИЕ 5. Изменение массива с помощью срезов
# ==========================================

print("\nЗАДАНИЕ 5")

# Пример изменения вектора.
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("Изменённый vector:", vector)

# Пример изменения матрицы.
small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("Изменённая small_matrix:\n", small_matrix)

# Создаём копию, чтобы не изменять исходный массив hours.
changed_hours = hours.copy()

# Заменяем элементы с индексами 2–4 на 99.
changed_hours[2:5] = 99

# Заменяем каждый второй элемент, начиная с первого, на -1.
changed_hours[::2] = -1

print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)

# Создаём копию исходной матрицы.
changed_matrix = matrix.copy()

# Заменяем вторую строку нулями.
changed_matrix[1, :] = 0

# Заменяем последний столбец на -1.
changed_matrix[:, -1] = -1

# Заменяем центральный блок 3x3 на 100.
changed_matrix[1:4, 1:4] = 100

print("Изменённая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)

# .copy() нужна, чтобы изменения не затрагивали исходный массив.
# Без неё переменная могла бы ссылаться на тот же массив NumPy.


# ==========================================
# ЗАДАНИЕ 6. Изменение формы массива
# ==========================================

numbers = np.arange(12)

# Преобразуем одномерный массив в матрицу 3x4.
table = numbers.reshape(3, 4)

# Транспонируем матрицу.
transposed = table.T

print("\nЗАДАНИЕ 6")
print("numbers:\n", numbers)
print("Форма numbers:", numbers.shape)

print("table:\n", table)
print("Форма table:", table.shape)

print("transposed:\n", transposed)
print("Форма transposed:", transposed.shape)

# reshape(3, 4) работает, потому что 3 * 4 = 12 элементов.
# reshape(5, 3) вызовет ошибку, потому что 5 * 3 = 15,
# а исходный массив содержит только 12 элементов.
