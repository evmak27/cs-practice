import numpy as np

# Задание 1
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

# Задание 2
print("--- Задание 2 ---")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("Массив в обратном порядке:", hours[::-1])

# Задание 3
print("--- Задание 3 ---")
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)
print("Значение из 2-й строки и 3-го столбца:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
print("Центральный фрагмент 2x2:\n", temperatures[0:2, 1:3])

# Задание 4
print("--- Задание 4 ---")
matrix = np.arange(1, 26).reshape(5, 5)

fragment_1 = matrix[:3]
print("Первые три строки:\n", fragment_1, "\nshape:", fragment_1.shape)

fragment_2 = matrix[-2:]
print("Последние две строки:\n", fragment_2, "\nshape:", fragment_2.shape)

fragment_3 = matrix[:, :2]
print("Первые два столбца:\n", fragment_3, "\nshape:", fragment_3.shape)

fragment_4 = matrix[1:4, 2:5]
print("Фрагмент (строки 1-3, столбцы 2-4):\n", fragment_4, "\nshape:", fragment_4.shape)

fragment_5 = matrix[-2:, -2:]
print("Угловой блок 2x2:\n", fragment_5, "\nshape:", fragment_5.shape)

# Задание 5
print("--- Задание 5 ---")
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("changed_hours:", changed_hours)
print("Исходный hours:", hours)

# .copy() нужен, потому что срезы в NumPy возвращают представление (view), а не копию. Без .copy() изменения в changed_hours изменили бы и исходный массив hours.

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("Итоговая матрица:\n", changed_matrix)
print("Исходная матрица:\n", matrix)

# Задание 6
print("--- Задание 6 ---")
numbers = np.arange(0, 12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)

# reshape(3, 4) работает, так как 3*4=12 элементов. reshape(5, 3) вызовет ошибку, так как 5*3=15, а в массиве numbers только 12 элементов.

