# Data cleaning : The process of fixing/removing
#                 Incomplete, incorrect, or irrelevant data
#                 ~75% of work done with pandas is data cleaning
from multiprocessing.reduction import duplicate

import pandas as pd
df=pd.read_csv("abilities.csv")

# 1. Drop irrelevant data
# df=df.drop(columns=["name", "identifier"])

# 2. Handle missing data
# df=df.dropna(subset=["generation_id"])
# df=df.fillna({"generation_id": "NAN"})

#3. Fix inconsistent values
# df["name"]=df["name"].replace({"stench":"Grass",
#                               "Drizzle ": "Water"})

#4. Standardize text
# df["identifier"]=df["identifier"].str.lower()

# # 5. Fix data types
# df["identifier"]=df["identifier"].astype((bool))

# 6. Remove duplicate values
df=df.drop_duplicates()

print(df.to_string())
