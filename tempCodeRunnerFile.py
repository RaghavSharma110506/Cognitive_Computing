import pandas as pd
import numpy as np

data = {
    "ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
           111, 112, 113, 114, 115],

    "Name": ["Rahul", "Priya", "Aman", "Neha", "Arjun",
             "Simran", "Karan", "Riya", "Aditya", "Ananya",
             "Vikram", "Ishita", "Rohit", "Mehak", "Kabir"],

    "Age": [20, 21, 20, 22, 21, 20, 22, 21, 20, 21,
            22, 20, 21, 20, 22],

    "Course": ["CSE", "CSE", "ECE", "CSE", "ME",
               "ECE", "CSE", "IT", "IT", "CSE",
               "ME", "ECE", "IT", "CSE", "ME"],

    "Marks": [85, 78, 91, 67, 74, 88, 59, 95, 81, 72,
              63, 89, 76, 93, 69],

    "Attendance": [92, 88, 95, 76, 82, 94, 68, 97, 89, 79,
                   73, 91, 85, 96, 78],

    "City": ["Delhi", "Mumbai", "Chandigarh", "Delhi", "Pune",
             "Amritsar", "Jaipur", "Delhi", "Mumbai", "Chandigarh",
             "Delhi", "Pune", "Jaipur", "Amritsar", "Mumbai"],

    "Grade": ["A", "B", "A+", "C", "B", "A", "C", "A+",
              "A", "B", "C", "A", "B", "A+", "C"]
}

df = pd.DataFrame(data)

print(df)


# Python Data Structures

names = list(df["Name"])

print(names[0])
print(names[:5])

names.append("Varun")
names.remove("Varun")

print(names)

courses = tuple(df["Course"])

print(courses)
print(courses.count("CSE"))

cities = set(df["City"])

print(cities)

student = {
    "Name": "Rahul",
    "Age": 20,
    "Course": "CSE",
    "Marks": 85
}

print(student["Name"])
student["Marks"] = 90
print(student)


# NumPy

marks = np.array(df["Marks"])

print(marks)

print(np.mean(marks))
print(np.max(marks))
print(np.min(marks))

print(marks[marks > 80])

array = np.arange(1, 13)
print(array.reshape(3, 4))


# Pandas

print(df.head())

print(df[["Name", "Course", "Marks"]])

print(df.iloc[0:5])

print(df[df["Marks"] > 80])

print(df[df["Course"] == "CSE"])

print(df.sort_values("Marks", ascending=False))

print(df["Course"].value_counts())

print(df.groupby("Course")["Marks"].mean())

print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())

df["Result"] = df["Marks"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print(df[["Name", "Marks", "Result"]])

print(df.isnull().sum())

df.to_csv("student_performance.csv", index=False)

print(pd.read_csv("student_performance.csv").head())