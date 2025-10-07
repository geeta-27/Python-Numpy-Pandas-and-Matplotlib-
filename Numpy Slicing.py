# Slicing = NumPy allows you to extract portions of an array using a [start:stop:step] syntax.
#           It works similarly to Python lists but is more powerful, especially for multi-dimensional arrays.

import numpy as np

array=np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9, 10, 11, 12],
                [13, 14, 15, 16]])

# array[start:stop:step]

print(array[0:2,2:])