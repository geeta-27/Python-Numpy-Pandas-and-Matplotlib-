import numpy as np

#-------------------Scalar arithmetic ---------------------------
array=np.array([1,2,3])

print(array)
print(array+1)
print(array-2)
print(array*3)
print(array/4)
print(array%5)
print(array**6)

# -----------------Vectorized math functions---------------------

array=np.array([1.01,2.99,3.90])

print(np.sqrt(array))
print(np.round(array))
print(np.floor(array))
print(np.ceil(array))
print(np.pi)

radii=np.array([1,2,3])
print(np.pi * radii**2)


# ---------------Element-Wise arithmetic--------------

array1=np.array([1,2,3])
array2=np.array([4,5,6])

print(array1+array2)
print(array1-array2)
print(array1*array2)
print(array1/array2)
print(array1%array2)
print(array1**array2)


# ----------------------------Comparison operators------------------

scores=np.array([91,89,55,100,73,67,88])
print(scores==100)
print(scores <= 100)
print(scores >= 60)
scores[scores<60]=0
print(scores)

