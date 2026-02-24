import csv
import traceback
import os
import custom_module
from datetime import datetime

employees = None
employee_id_column = None

# Task 2: Read a CSV File
def read_employees():
    global employees
    data = {}
    rows = []

    try:
        with open("../csv/employees.csv", "r") as f:
            reader = csv.reader(f)
            for i, row in enumerate(reader):
                if i == 0:
                    data["fields"] = row
                else:
                    rows.append(row)
        data["rows"] = rows
        employees = data
        print(employees)
        return data

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")

# Task 3: Find the Column Index
def column_index(column_name):
    return employees["fields"].index(column_name)

# Task 4: Find the Employee First Name
def first_name(row_number):
    first_col = column_index("first_name")
    row = employees["rows"][row_number]
    return row[first_col]

# Task 5: Find the Employee: a Function in a Function
def employee_find(employee_id):
    def employee_match(row):
        return int(row[employee_id_column]) == employee_id
    matches = list(filter(employee_match, employees["rows"]))
    return matches

# Task 6: Find the Employee with a Lambda
def employee_find_2(employee_id):
    matches = list(
        filter(
            lambda row: int(row[employee_id_column]) == employee_id,
            employees["rows"]
        )
    )
    return matches

# Task 7: Sort the Rows by last_name Using a Lambda
def sort_by_last_name():
    last_name_col = column_index("last_name")
    sorted_rows = sorted(
        employees["rows"],
        key=lambda row: row[last_name_col]
    )
    return sorted_rows

employees = read_employees()
employees["rows"] = sort_by_last_name()
employee_id_column = column_index("employee_id")

# Task 8: Create a dict for an Employee
def employee_dict(row):
    result = {}
    for i, field in enumerate(employees["fields"]):
        if field == "employee_id":
            continue
        result[field] = row[i]
    return result

# Task 9: A dict of dicts, for All Employees
def all_employees_dict():
    result = {}
    for row in employees["rows"]:
        emp_id = row[employee_id_column]
        result[emp_id] = employee_dict(row)
    return result
employees_dict = all_employees_dict()

# Task 10: Use the os Module
def get_this_value():
    return os.getenv("THISVALUE")

# Task 11: Creating Your Own Module
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)

# Task 12: Read minutes1.csv and minutes2.csv
def read_minutes_files():
    all_minutes = []
    for filename in ["../csv/minutes1.csv", "../csv/minutes2.csv"]:
        try:
            with open(filename, "r") as f:
                reader = csv.reader(f)
                for i, row in enumerate(reader):
                    if i == 0:
                        continue
                    all_minutes.append(row)
        except Exception as e:
            trace_back = traceback.extract_tb(e.__traceback__)
            stack_trace = list()
            for trace in trace_back:
                stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
            print(f"Exception type: {type(e).__name__}")
            message = str(e)
            if message:
                print(f"Exception message: {message}")
            print(f"Stack trace: {stack_trace}")

def load_minutes_file(path):
    data = {}
    rows = []
    try:
        with open(path, "r") as f:
            reader = csv.reader(f)
            for i, row in enumerate(reader):
                if i == 0:
                    data["fields"] = row
                else:
                    rows.append(tuple(row))
        data["rows"] = rows
        return data

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")

def read_minutes():
    minutes1 = load_minutes_file("../csv/minutes1.csv")
    minutes2 = load_minutes_file("../csv/minutes2.csv")
    return minutes1, minutes2

minutes1, minutes2 = read_minutes()

# Task 13: Create minutes_set
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    combined = set1.union(set2)
    return combined

minutes_set = create_minutes_set()

# Task 14: Convert to datetime
def create_minutes_list():
    minutes_as_list = list(minutes_set)
    converted = list(
        map(
            lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")),
            minutes_as_list
        )
    )
    return converted

minutes_list = create_minutes_list()

# Task 15: Write Out Sorted List
def write_sorted_list():
    sorted_list = sorted(minutes_list, key=lambda x: x[1])

    converted = list(
        map(
            lambda x: (x[0], x[1].strftime("%B %d, %Y")),
            sorted_list
        )
    )

    try:
        with open("./minutes.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(minutes1["fields"])
            for row in converted:
                writer.writerow(row)

    except Exception as e:
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")

    return converted

sorted_minutes = write_sorted_list()
