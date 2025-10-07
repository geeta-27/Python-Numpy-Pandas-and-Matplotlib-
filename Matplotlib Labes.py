import matplotlib.pyplot as plt
import  numpy as np
from matplotlib.pyplot import title

x=np.array([2023, 2024, 2025, 2027, 2029])
y1=np.array([12, 20, 35, 10, 89])
y2=np.array([0, 89, 67, 12, 78])
y3=np.array([90, 78, 8, 45, 13])

plt,title("Class size", fontsize=20,
                              family="Arial",
                             fontweight="bold",
                              color="#2d4cfc")

plt.xlabel("Year", fontsize=20,
                         family="Airal",
                        fontweight="bold",
                         color="#4CE4A5")

plt.ylabel("Students", fontsize=20,
                         family="Airal",
                        fontweight="bold",
                         color="#4CE4A5")

plt.plot(x,y1)
plt.plot(x, y2)
plt.plot(x, y3)

# plt.xticks(x)
# plt.tick_params(axis="both",
#                 colors="#F74402")

plt.subplots_adjust(left=0.145, bottom=0.175)

plt.show()