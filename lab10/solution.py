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

def matrix_multiply(left, right):
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    return np.linalg.solve(np.array(matrix), np.array(vector)).round(6).tolist()


def tensor_channel_mean(tensor):
    return np.array(tensor, dtype=float).mean(axis=-1).tolist()


def point_distance(first, second):
    return round(float(np.linalg.norm(np.array(first) - np.array(second))), 6)



