import matplotlib.pyplot as plt
import numpy as np

#Bar chart = Compares categories of data by representing each category with the bar

Categories=np.array(["Veggies", "Fruits", "Dairy", "Meat", "Junk", "Protein", "Sweets", "Eggs"])
Values=np.array([10, 20, 14, 15, 12, 9, 4, 21])

plt.bar(Categories, Values, color="pink")
# plt.barh(Categories, Values, color="pink")
# plt.plot(Categories, Values)
plt.title("Daily Consumption for our body")
plt.xlabel("Food in foods")
plt.show()