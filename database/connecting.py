import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("CollegeDB.db")

print("Successfully connected to SQLite!")

# Create a cursor
cursor = conn.cursor()

# Create a Students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Students (
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    cgpa REAL
)
""")

# Insert sample data
cursor.execute("""
INSERT INTO Students VALUES
(1, 'Arun', 'CSE', 9.1),
(2, 'Priya', 'CSE', 9.5),
(3, 'Rahul', 'ECE', 8.2),
(4, 'Sneha', 'Mechanical', 8.8)
""")

conn.commit()

# Retrieve data using Pandas
df = pd.read_sql_query("SELECT * FROM Students", conn)

print("\nStudent Database:")
print(df)

# Close connection
conn.close()