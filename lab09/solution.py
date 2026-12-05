import numpy as np
from pprint import pprint


def make_hours():
    return np.arange(0.0, 22.0, 3)

def vector_report(values):
    return{
        "third": values[2].tolist(),
        "last": values[-1].tolist(),
        "middle": values[2:6].tolist(),
        "every_second": values[::2].tolist(),
        "reversed": values[::-1].tolist()
    }

def change_vector(values):
    val_copy = values.copy()
    val_copy[::2] = -1
    val_copy[1:4] = 99
    return val_copy

def cap_above(values, limit):
    val_copy = values.copy()
    val_copy[val_copy > limit] = limit
    return val_copy

def celsius_to_fahrenheit(values):
    val_copy = values.copy()
    return val_copy * 9 / 5 + 32


# vector = make_hours()
# vector_new = change_vector(vector)
# vector_3 = cap_above(vector, 10)
# vector_4 = celsius_to_fahrenheit(vector)
# print(vector)
# print(vector_new)
# print(vector_3)
# print(vector_4)