import pandas as pd

# Q1
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Edward",
             "Frank", "Grace", "Henry", "Ivy", "Jack"],
    "Age": [25, 30, 35, 28, 40, 32, 27, 45, 29, 38],
    "City": ["Delhi", "Mumbai", "Chandigarh", "Patiala", "Delhi",
             "Mumbai", "Patiala", "Chandigarh", "Delhi", "Mumbai"],
    "Salary": [50000, 60000, 70000, 55000, 80000,
               65000, 52000, 90000, 58000, 75000],
    "Department": ["IT", "HR", "IT", "Marketing", "Sales",
                   "IT", "HR", "Sales", "Marketing", "IT"]
}

df = pd.DataFrame(data)
print(df)


# Q2
print(df.loc[[0, 4, 7, 8]])


# Q3(1)
print(df.loc[3:7])


# Q3(2)
print(df.iloc[4:9, 2:5])


# Q3(3)
print(df.iloc[:, 1:4])


# Q4
iris = pd.read_csv("Iris.csv")
print(iris.head())


# Q5
iris = iris.drop(index=4)
iris = iris.drop(iris.columns[3], axis=1)
print(iris)


# Q6
employees = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Edward"],
    "Department": ["HR", "IT", "IT", "Marketing", "Sales"],
    "Age": [29, 34, 41, 28, 38],
    "Salary": [50000, 70000, 65000, 55000, 60000],
    "Years_of_Experience": [4, 8, 10, 3, 12],
    "Joining_Date": ["2020-03-15", "2017-07-19", "2013-06-01",
                     "2021-02-10", "2010-11-25"],
    "Gender": ["Female", "Male", "Male", "Female", "Male"],
    "Bonus": [5000, 7000, 6000, 4500, 5000],
    "Rating": [4.5, 4.0, 3.8, 4.7, 3.5]
}

employees_df = pd.DataFrame(employees)

employees_df["Joining_Date"] = pd.to_datetime(
    employees_df["Joining_Date"]
)

employees_df.to_csv("employees.csv", index=False)

employees_df = pd.read_csv("employees.csv")
employees_df["Joining_Date"] = pd.to_datetime(
    employees_df["Joining_Date"]
)


# Q6(a)
print(employees_df.shape)


# Q6(b)
print(employees_df.info())


# Q6(c)
print(employees_df.describe())


# Q6(d)
print(employees_df.head(5))
print(employees_df.tail(3))


# Q6(e)(i)
print(employees_df["Salary"].mean())


# Q6(e)(ii)
print(employees_df["Bonus"].sum())


# Q6(e)(iii)
print(employees_df["Age"].min())


# Q6(e)(iv)
print(employees_df["Rating"].max())


# Q6(f)
sorted_df = employees_df.sort_values(
    by="Salary",
    ascending=False
)

print(sorted_df)


# Q6(g)
def performance(rating):
    if rating >= 4.5:
        return "Excellent"
    elif rating >= 4.0:
        return "Good"
    else:
        return "Average"

employees_df["Performance"] = employees_df["Rating"].apply(
    performance
)

print(employees_df)


# Q6(h)
print(employees_df.isnull().sum())


# Q6(i)
employees_df = employees_df.rename(
    columns={"Employee_ID": "ID"}
)

print(employees_df)


# Q6(j)(i)
print(employees_df[
    employees_df["Years_of_Experience"] > 5
])


# Q6(j)(ii)
print(employees_df[
    employees_df["Department"] == "IT"
])


# Q6(k)
employees_df["Tax"] = employees_df["Salary"] * 0.10
print(employees_df)


# Q6(l)
employees_df.to_csv(
    "modified_employees.csv",
    index=False
)

print(employees_df)