import numpy as np

rng=np.random.default_rng()

# print(rng.integers(low=1, high=9, size=9))
print(rng.integers(low=1, high=9, size=(3, 4)))

# np.random.seed(seed=3)
print(np.random.uniform(low=1 , high=8, size=(2,2)))


rng=np.random.default_rng()
array=np.array([1, 2 , 3, 4, 5])
rng.shuffle(array)
print(array)

fruits = np.array(["Apple🍏", "WaterMelon🍉", "Mango🥭", "Grapes🍇", "Orange🍊", "Papaya🍋"])
fruits=rng.choice(fruits, size=(2,4))
print(fruits)