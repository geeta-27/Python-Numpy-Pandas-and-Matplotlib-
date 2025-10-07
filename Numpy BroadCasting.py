# Broadcasting:  Allows NumPy to perform operations on arrays with different shapes
#                by virtually expanding dimensions, so they match the larger array's shape.
#
#                The dimensions have the same size.
#                OR
#                One of the dimensions has a size of 1.

import numpy as np

array3=np.array([[1, 2 , 3, 4]])
array4=np.array([[1],[2], [3],[4]])
# print(array3.shape)
# print(array4.shape)
# print(array3 * array4)

array3=np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12],
                 [13, 14, 15, 16]])
array4=np.array([[1],[2], [3],[4]])
# print(array3.shape)
# print(array4.shape)
# print(array3 * array4)

array3=np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12],
                 [13, 14, 15, 16]])
array4=np.array([[1, 2],[2, 3], [3, 4],[4, 5]])
# print(array3.shape)
# print(array4.shape)
# print(array3 * array4)


# --------------Multiplication Table--------------------------
array3=np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])
array4=np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
print(array3.shape)
print(array4.shape)
print(array3 * array4)