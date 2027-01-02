import matplotlib.pyplot as plt
import seaborn as sns   
#print(sns.get_dataset_names())
df = sns.load_dataset('planets')
#print(df.head())
scatter_plot = sns.jointplot(data=df, x='mass', y='distance', kind='scatter')
scatter_plot.fig.suptitle('Mass vs Distance of Planets', y=1.02)
sns.jointplot(data=df,x='mass',y='distance',kind='hex')
sns.jointplot(data=df,x='mass',y='distance',kind='kde')
sns.jointplot(data=df,x='mass',y='distance',kind='reg')
sns.jointplot(data=df,x='mass',y='distance',kind='resid')
plt.show()