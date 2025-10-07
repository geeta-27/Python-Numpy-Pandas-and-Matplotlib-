# Filtering= Refers to the process of selecting elements from an array that match a given condition

import numpy as np

ages=np.array([[21, 23, 45, 78, 89, 45, 34, 24, 78, 64, 35, 67],
               [21, 12, 23, 27, 56, 56, 85, 57, 34, 89, 74, 34]])

# teenagers=ages[ages<18]
# adults=ages[(ages>=18) & (ages<=65)]
# seniors=ages[ages>65]
# even=ages[ages%2==0]
# odd=ages[ages%2!=0]
# print(odd)

adults=np.where(ages>=18, ages, 0)
print(adults)