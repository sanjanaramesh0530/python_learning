import pandas as pd

df = pd.read_csv("data.csv")

# 1. Handle missing values
df1 = df.dropna(subset=["Type2"])

df2 = df.fillna({"Type2": "None"})

# 2. Drop irrelevant columns
df3 = df.drop(columns=['Legendary'])

# 3. Standardize column names
df4 = df.copy()
df4.columns = df4.columns.str.strip().str.lower()

# 4. Fix data types
df5 = df.copy()
df5['Height'] = df5['Height'].astype(float)

# 5. Remove duplicates
df6 = df.drop_duplicates()

print(df1.to_string())
print(df2.head())
print(df3.head())
print(df4.head())
print(df5.dtypes)
print(df6.head())
    