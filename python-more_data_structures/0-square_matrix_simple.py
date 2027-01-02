#!/usr/bin/python3
def square_matrix_simple(matrix=[]):
    a = []
    for i in matrix:
        b = []
        for k in i:
            b += [k**2]
        a += [b]
    return a
