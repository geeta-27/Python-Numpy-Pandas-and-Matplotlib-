# Scatter graphs = Show the relationship between two variables they
#                  Help's to identify a correlation (+, - or None)
#                  Example: Study hours vs. Test Scores

import matplotlib.pyplot as plt
import numpy as np

x1=[0, 1, 2, 3, 4, 5, 7, 7, 8, 8, 9, 9] #Hours
y1=[55, 67, 78, 34, 56, 78, 56, 65, 76, 89, 67, 78] #Grades

x2=[0, 1, 1, 3, 3, 5, 6, 6, 7, 8, 9, 9] #Hours
y2=[55, 90, 45, 78, 56, 12, 89, 65, 90, 89, 67, 78] #Grades

plt.scatter(x1 ,y1, color="skyblue",
                    alpha=0.5, #transparency
                     s=200,
                     label="Class A")

plt.scatter(x2 ,y2, color="pink",
                    alpha=0.5, #transparency
                     s=200,
                     label="Class B")

plt.title("Scatter Graph")
plt.xlabel("Hours")
plt.ylabel("Grades")

plt.legend()
plt.show()