# Task 3: List Comprehensions Practice
import csv
rows = []

# reading the csv file
with open("../csv/employees.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        rows.append(row)

# creating list of full names
names = [
    row[1] + " " + row[2]
    for row in rows[1:]
]
print(names)

# create list of names containing letter 'e'
names_with_e = [
    name for name in names if "e" in name.lower()
]
print(names_with_e)