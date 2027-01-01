import seaborn as sns
import matplotlib.pyplot as plt
#print(sns.get_dataset_names())
flight_df = sns.load_dataset('flights')
flight_df.head()
#print(flight_df.head())
passengers=flight_df['passengers']
#print(passengers)
sns.displot(passengers, bins=20)
plt.title('Distribution of Passengers')
plt.show()

