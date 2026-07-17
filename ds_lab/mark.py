import pandas as pd

student = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma"],
    "Marks": [85, 72, 90, 65, 78]
}

df = pd.DataFrame(student)

print("Student Data:")
print(df)

print("\nLast student with marks greater than 80:")
print(df[df["Marks"] > 80])

print("\nStudents sorted by marks (descending):")
print(df.sort_values(by="Marks", ascending=False))