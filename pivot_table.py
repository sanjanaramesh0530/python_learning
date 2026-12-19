import pandas as pd

data = {
    "Character": ["Iron Man", "Thor", "Hulk", "Iron Man", "Thor", "Hulk"],
    "Movie": ["Avengers", "Avengers", "Avengers",
              "Endgame", "Endgame", "Endgame"],
    "Salary": [100, 80, 70, 150, 120, 90],
    "Universe": ["Earth", "Asgard", "Earth",
                 "Earth", "Asgard", "Earth"]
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