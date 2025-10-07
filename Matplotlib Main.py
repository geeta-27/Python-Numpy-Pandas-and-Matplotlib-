import matplotlib.pyplot as plt

# print(matplotlib.__version__)

import  numpy as np
x=np.array([23, 24, 25, 20, 29])
y=np.array([12, 45, 11, 14, 89])

# x=[2023, 2024, 2025, 2026, 2027]
# y=[12, 45, 11, 14, 89]

a=[12, 13, 15, 16, 17, 89]
b=[12, 89, 67, 56 ,56, 45]

plt.plot(x,y)
plt.plot(a, b)
# plt.plot(y)
plt.show()