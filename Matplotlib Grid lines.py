import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import lineStyles

# Grid() = Helps make plots easier to read by adding reference line

x=[10, 20, 30 ,40, 50, 60, 70, 80, 90, 100]
y=[100, 130, 190, 200, 300, 400, 550, 690, 790, 890]

plt.grid(axis="x",
         linewidth=2,
         color="blue",
         linestyle="dashed")
plt.grid(axis="y",
         linewidth=2,
         color="red",
         linestyle="dashed")

plt.plot(x, y)
plt.show()