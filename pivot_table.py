import pandas as pd

data = {
    "Character": ["Iron Man", "Thor", "Hulk", "Iron Man", "Thor", "Hulk"],
    "Movie": ["Avengers", "Avengers", "Avengers",
              "Endgame", "Endgame", "Endgame"],
    "Salary": [100, 80, 70, 150, 120, 90],
    "Universe": ["Earth616", "Asgard", "Earth616",
                 "Earth616", "Asgard", "Earth616"]
}

df = pd.DataFrame(data)

print(df)

table = pd.pivot_table(
    df,
    values="Salary",
    index="Character",
    aggfunc="sum"
)

print(table)


table2=pd.pivot_table(
    df,
    index="Character",
    columns="Universe",
    values="Salary",
    aggfunc="sum",
    margins=True,
    fill_value=0
)
print(table2)