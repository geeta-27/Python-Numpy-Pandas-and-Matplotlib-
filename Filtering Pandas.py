# Filtering: Keeping the rows that match a condition

import pandas as pd

df=pd.read_csv("abilities.csv")

# generation_id=df[df["generation_id"]>=8].to_string()
# print(generation_id)

# name=df[df["id"]>200]
# print(name)
# name=df[df["is_main_series"]==False].to_string()
# print(name)
# name=df[(df["id"]>200) & (df["id"]<210)]
name=df[(df["id"]>200) | (df["id"]<210)]
print(name)
# print(df.to_string())