# DataFrame : A Pandas DataFrame is a two-dimensional, tabular data structure
#             that works like a spreadsheet with rows and columns.

import pandas as pd

data={
    "Name" : ["Spongebob", "Patrick", "Squidward", "Bob", "Sam", "James", "Zig", "Shark"],
    "Age" : [30, 20, 33, 35, 67, 89, 55, 45]
}

df=pd.DataFrame(data, index=["Employee 1", "Employee 2", "Employee 3", "Employee 4",
                             "Employee 5", "Employee 6", "Employee 7", "Employee 8"])

# Adding new Column
df["Job"]=["Cook", "Fabricator", "Fans", "Business", "Van", "TV", "Kitchen", "Rooms"]

# Add new Rows
new_rows=pd.DataFrame([{"Name": "Sandy", "Age": 98, "Job": "Gardner"},
                       {"Name": "Eugene", "Age": 23, "Job": "Carpenter"}],
                     index=["Employee 9", "Employee 10"])
df=pd.concat([df, new_rows])
print(df)