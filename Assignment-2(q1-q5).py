import pandas as pd
import numpy as np


data = {
    "Tid": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Refund": ["Yes", "No", "No", "Yes", "No", "No", "Yes", "No", "No", "No"],
    "Marital_Status": [
        "Single", "Married", "Single", "Married", "Divorced",
        "Married", "Divorced", "Single", "Married", "Single"
    ],
    "Taxable_Income": [
        "125K", "100K", "70K", "120K", "85K",
        "60K", "220K", "85K", "75K", "90K"
    ],
    "Cheat": ["No", "No", "No", "No", "Yes", "No", "No", "Yes", "No", "Yes"]
}

df = pd.DataFrame(data)

print(df)


print(df.loc[[0, 4, 7, 8]])


print(df.iloc[3:8])

print(df.iloc[4:9, 2:5])

print(df.iloc[:, 1:4])


iris = pd.read_csv("iris.csv")

print(iris.head())


iris = iris.drop(index=4)
iris = iris.drop(columns=iris.columns[3])

print(iris)


employees_data = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Edward"],
    "Department": ["HR", "IT", "IT", "Marketing", "Sales"],
    "Age": [29, 34, 41, 25, 38],
    "Salary": [50000, 70000, 65000, 55000, 90000],
    "Years_of_Experience": [4, 5, 10, 3, 12],
    "Joining_Date": [
        "2020-01-15",
        "2017-07-19",
        "2015-06-01",
        "2021-02-10",
        "2010-11-25"
    ],
    "Gender": ["Female", "Male", "Male", "Female", "Male"],
    "Bonus": [5000, 7000, 6000, 4500, 5000],
    "Rating": [4.5, 4.0, 3.5, 4.7, 3.5]
}

employees = pd.DataFrame(employees_data)

print(employees)


print(employees.shape)


employees.info()


print(employees.describe())


print(employees.head())
print(employees.tail(3))


average_salary = employees["Salary"].mean()
print(average_salary)


total_bonus = employees["Bonus"].sum()
print(total_bonus)


youngest_age = employees["Age"].min()
print(youngest_age)


highest_rating = employees["Rating"].max()
print(highest_rating)


sorted_employees = employees.sort_values(
    by="Salary",
    ascending=False
)

print(sorted_employees)


def performance_category(rating):
    if rating >= 4.5:
        return "Excellent"
    elif rating >= 4.0:
        return "Good"
    else:
        return "Average"


employees["Performance_Category"] = employees["Rating"].apply(
    performance_category
)

print(employees)


print(employees.isnull().sum())


employees = employees.rename(
    columns={"Employee_ID": "ID"}
)

print(employees)


more_than_5_years = employees[
    employees["Years_of_Experience"] > 5
]

print(more_than_5_years)


it_employees = employees[
    employees["Department"] == "IT"
]

print(it_employees)


employees["Tax"] = employees["Salary"] * 0.10

print(employees)


employees.to_csv("employees_modified.csv", index=False)
