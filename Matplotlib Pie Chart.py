# Bar chart = Circular chart divided into slices to show percentages of the total.
#             Good for visualising distribution among categories.

import matplotlib.pyplot as plt
import numpy as np

categories=["Freshmen", "Juniors", "Seniors", "Lectures", "Students", "Men", "Women", "Gods"]
values=np.array([10, 20, 10, 12.5, 12.5, 10, 15, 10])
colors=["red", "green", "yellow", "blue","black", "pink", "lightgray","skyblue", ]

plt.pie(values, labels=categories,
                 autopct="%1.1f%%",
                 colors=colors,
                 explode=[0.2, 0, 0.07, 0.09, 0.3, 0.1, 0, 0.1],
                shadow=True,
                 startangle=180)

plt.title("Pie Chart for College")
plt.show()