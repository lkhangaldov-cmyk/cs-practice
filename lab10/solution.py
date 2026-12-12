import numpy as np

def make_table(rows, columns):
    arr = np.arange(rows * columns)
    matrix = arr.reshape(rows, columns)
    return matrix

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    matrix_new = matrix[row_start:row_stop, column_start:column_stop]
    return matrix_new
print(make_table(3, 4))
print()
print(rectangle(make_table(3, 4), 1, 5, 2, 3))

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix_new = matrix.copy()
    matrix_new[row_start:row_stop, column_start:column_stop] = value
    return matrix_new
print()
print(replace_rectangle(make_table(3, 4), 1, 5, 2, 3, 99))

def matrix_vector_product(matrix, vector):
    matrix_new = matrix @ vector
    return matrix_new
print()
print(matrix_vector_product(make_table(3, 7), np.arange(7)))
