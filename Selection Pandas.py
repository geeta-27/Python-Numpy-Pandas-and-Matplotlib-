import pandas as pd

# df=pd.read_csv("import Titanic csv .csv")
df=pd.read_csv("import Titanic csv .csv", index_col="Name")

# SELECTION COLUMNS
# print(df.to_string())
# print(df[["Name", "Sex", "Age"]].to_string())
# print(df["Name"].to_string())

# SELECTION ROWS
# print(df)
# print(df.iloc[0])
# print(df.loc["Braund, Mr. Owen Harris"])
# print(df.loc["Behr, Mr. Karl Howell", ["Age", "PassengerId"]])
# print(df.loc["Braund, Mr. Owen Harris":"Allen, Mr. William Henry", ["Age", "PassengerId"]])
# print(df.iloc[0:11:2, 0:3])

Titanic= input("Enter the passenger name : ")
try:
    print(df.loc[Titanic])
except KeyError:
    print(f"{Titanic} is not found")

