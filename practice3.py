import seaborn as sns
import matplotlib.pyplot as plt
print(sns.get_dataset_names())
df = sns.load_dataset('car_crashes')
#print(df.head())
sns.set_style('darkgrid')
sns.set_context('talk')
sns.despine()
sns.jointplot(x='speeding', y='alcohol', data=df, kind='scatter',hue='abbrev', palette='coolwarm', size=8)
plt.show()