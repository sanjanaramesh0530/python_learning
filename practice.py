import pandas as pd

data = {
    'Name': ['Arun', 'Priya', 'Rahul', 'Sneha', 'Karthik'],
    'Age': [20, 21, 19, 22, 20],
    'Department': ['CSE', 'ECE', 'CSE', 'IT', 'ECE'],
    'Marks': [85, 92, 67, 95, 78],
    'Attendance': [90, 85, 75, 95, 80]
}

df = pd.DataFrame(data)

print(df)