# Aggregation functions = Reduces a set of values into a single summary value UserWarning
#                         Used to summarise and analyse data
#                         Often used with groupby() function
from tokenize import group

import pandas as pd

df=pd.read_csv("abilities.csv")

#Entire dataFrame
# print(df.to_string())
# print((df.mean(numeric_only=True)))
# print((df.sum(numeric_only=True)))
# print((df.min(numeric_only=True)))
# print((df.max(numeric_only=True)))
# print((df.count()))

#Single Column
# print(df["id"].mean())
# print((df["id"].sum())
# print((df["id"].min()))
# print((df["id"].max()))
# print((df["id"].count()))

group=df.groupby("is_main_series")
# print(group["id"].mean())
# print(group["id"].sum())
# print(group["id"].min())
print(group["id"].max())
print(group["id"].count())