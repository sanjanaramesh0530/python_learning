import pandas as pd

data = {
    'Name': ['Arun', 'Priya', 'Rahul', 'Sneha', 'Karthik'],
    'Age': [20, 21, 19, 22, 20],
    'Department': ['CSE', 'ECE', 'CSE', 'IT', 'ECE'],
    'Marks': [85, 92, 67, 95, 78],
    'Attendance': [90, 85, 75, 95, 80]
}

df = pd.DataFrame(data)
df1=pd.DataFrame(data,index=[student for student in ['Student1','Student2','Student3','Student4','Student5']])
print(df1)
#add a new column to the DataFrame
df['Grade'] = ['A', 'A+', 'B', 'A+', 'B+']
print(df)
#add a new column to the DataFrame using a dictionary
new_column = {
    'Student1': 'Excellent',
    'Student2': 'Outstanding',
    'Student3': 'Good',
    'Student4': 'Excellent',
    'Student5': 'Very Good'
}
df1['Performance'] = pd.Series(new_column)
print(df1)
new_column2 = {
    'Student1': 'Excellent',
    'Student2': 'Outstanding',
    'Student3': 'Good',
    'Student4': 'Excellent',
    'Student5': 'Very Good'
}
df=pd.concat([df, pd.DataFrame(new_column2, index=[0])], axis=1)