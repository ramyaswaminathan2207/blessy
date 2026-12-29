# import pandas as pd
# # data = [10,20,30,40,50]
# # x = pd.Series(data)
# # print(x)

# import pandas as pd
# marks = [85, 90, 75, 95]
# s = pd.Series(
#     marks,
#     index=["Python", "Java", "SQL", "Tableau"]
# )
# print(s)

# import pandas as pd
# marks = pd.Series(
#     [85, 90, 75, 95],
#     index=["Python", "Java", "SQL", "Tableau"]
# )
# print(marks["Python"])
# print(marks["SQL"])

# import pandas as pd
# s = pd.Series([10, 20, 30, 40, 50])
# print("Addition:", s + 10)
# print("Multiplication:", s * 2)
# print("Maximum:", s.max())
# print("Minimum:", s.min())
# print("Average:", s.mean())
# print("Sum:", s.sum())

# import pandas as pd
# data = {
#     "Name": ["Arun", "Bala", "Kumar", "Ravi"],
#     "Age": [22, 25, 23, 24],
#     "Salary": [25000, 30000, 28000, 35000]
# }
# df = pd.DataFrame(data)
# print(df)

# import pandas as pd
# data = {
#     "Name": ["Arun", "Bala", "Kumar"],
#     "Age": [22, 25, 23],
#     "Salary": [25000, 30000, 28000]
# }
# df = pd.DataFrame(data)
# print("Shape:", df.shape)
# print("Size:", df.size)
# print("Dimensions:", df.ndim)
# print("Columns:", df.columns)
# print("Data Types:")
# print(df.dtypes)

# import pandas as pd
# data = {
#     "Name": ["Arun", "Bala", "Kumar"],
#     "Age": [22, 25, 23],
#     "Salary": [25000, 30000, 28000]
# }
# df = pd.DataFrame(data)
# print(df["Name"])
# print(df["Salary"])
# print(df.iloc[0])
# print(df.iloc[1])

# high_salary = df[df["Salary"] > 28000]
# print(high_salary)

# df["Department"] = ["IT", "HR", "Data Science"]
# print(df)

# df_sorted = df.sort_values(by="Salary", ascending=False)
# print(df_sorted)

import pandas as pd

data = {
    "Student": ["Arun", "Bala", "Kumar", "Ravi", "Ajay"],
    "Python": [85, 90, 75, 60, 95],
    "SQL": [80, 85, 70, 65, 90],
    "Age": [21, 22, 23, 21, 24]
}

df = pd.DataFrame(data)

# Display complete data
print(df)

# Calculate average marks
df["Average"] = df[["Python", "SQL"]].mean(axis=1)

# Find students scoring above 80 average
print(df[df["Average"] > 80])

# Find highest Python mark
print(df["Python"].max())

# Find average Python mark
print(df["Python"].mean())

# Sort by Python marks
print(df.sort_values(by="Python", ascending=False))