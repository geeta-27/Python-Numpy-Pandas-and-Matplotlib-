import matplotlib.pyplot as plt
import  numpy as np

x=np.array([2023, 2024, 2025, 2027, 2029])
y1=np.array([12, 20, 35, 10, 89])
y2=np.array([0, 89, 67, 12, 78])
y3=np.array([90, 78, 8, 45, 13])

line_style=dict(marker=".",
                markersize=20,
                markerfacecolor="Red",
                markeredgecolor="Black",
                linestyle="dashdot",
                linewidth=4,)
                # color="#1cbefc")

plt.plot(x,y1,color="#1cbefc" , **line_style)

plt.plot(x, y2,color="#4CE4A5" , **line_style)

plt.plot(x, y3, color="#F74402" ,**line_style)

plt.show()