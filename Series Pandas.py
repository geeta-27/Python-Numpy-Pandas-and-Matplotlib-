# A Series is a on e -dimensional labeled array that can hold data of any type.
# Think of it like a single column in a spreadsheet.
# Each value in a Series has an associated index label (like row numbers, but can be customized).

import pandas as pd

data=[101, 102, 103, 104, 105, 106, 107, 108, 109, 110]
# owner_names=["Pat", "Hi", "Bye", "Zee", "Maa", "Dee", "Xo", "Gigs", "Koin", "Dang"]
series=pd.Series(data, index=["A", "B", "C", "D","E", "F", "G", "H", "I", "J"])
# print(series.loc["A"])
series.loc["J"]=200
# print(series)
# print(series.iloc[0])
# print(series[series>120])

record={"Day1": 2001, "Danger": 1967, "Ban bang": 8976, "Zing zang" : 9860 }
series=pd.Series(record)
print(series[series > 1978])