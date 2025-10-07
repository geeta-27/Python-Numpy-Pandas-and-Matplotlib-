import numpy as np

# 1-D
# array=np.array(['A'])

# 2-D
# array=np.array([['A', 'B', 'C'],
#                 ['D', 'E', 'F'],
#                 ['G', 'H', 'I']])

# 3-D
array = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                              [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
                              [['S', 'T', 'U'], ['V', 'W', 'X'], ['Y', 'Z', ' ']]])

# print(array.ndim) ------returns number of dimensions
# print(array.shape)  ----returns a tuple of integers that represent the shape

# word=array[0][0][0] ----Chain Indexing

word = array[0, 0, 0] + array[2, 0, 0] + array[2, 0, 0]#------Multi-dimensions indexing

print(word)