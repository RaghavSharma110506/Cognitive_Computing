
import pandas as pd

event_A = ["Amit", "Neha", "Raj", "Priya", "Karan"]
event_B = ["Neha", "Raj", "Meera", "Karan"]
event_C = ["Amit", "Priya", "Meera", "Karan"]

A = set(event_A)
B = set(event_B)
C = set(event_C)

common_students = A.intersection(B)

print("a. Students common in Event A and B:")
print(common_students)


unique_students = A.union(B, C)

print("\nb. All unique students:")
print(unique_students)


registration = {
    "Event A": len(event_A),
    "Event B": len(event_B),
    "Event C": len(event_C)
}

print("\nc. Registration Dictionary:")
print(registration)


# d. Create a Pandas DataFrame
df = pd.DataFrame(
    list(registration.items()),
    columns=["Event", "Registrations"]
)

print("\nd. Registration DataFrame:")
print(df)


highest_event = df.loc[df["Registrations"].idxmax()]

print("\ne. Event with highest registrations:")
print(highest_event)