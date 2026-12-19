import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.columns)
tall_pokemons = df[df['Height'] > 2.0]
heavy_pokemons = df[df['Weight'] > 100.0]
fire_pokemons = df[df['Type1'] == 'Fire']
ff_pokemons = df[(df['Type1'] == 'Fire') & (df['Type2'] == 'Flying')]
my_pokemons = df[(df['Type1'] == 'Fire') | (df['Type2'] == 'Flying')]
print(tall_pokemons)
print(heavy_pokemons)
print(fire_pokemons)
print(ff_pokemons)
print(my_pokemons)
df_total = df.groupby('Type1')
height_mean = df_total['Height'].mean()
weight_mean = df_total['Weight'].mean()
print(height_mean)
print(weight_mean)  