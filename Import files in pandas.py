import pandas as pd

# df= pd.read_csv("import Titanic csv .csv")
df=pd.read_json("sample4.json")

# # print(df)

print(df.to_string())