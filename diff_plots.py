import matplotlib.pyplot as plt
import numpy as np

# Bar chart
x = np.array([1, 2, 3, 4, 5])
y = np.array(['sweet', 'fruit', 'vegetable', 'grain', 'protein'])

plt.figure()
plt.bar(y, x, color='orange', edgecolor='black', linewidth=2)

plt.title("Bar Chart")
plt.xlabel("Food type")
plt.ylabel("Quantity")

# Pie chart
x = np.array([10, 20, 30, 40])
y = np.array(['sweet', 'fruit', 'vegetable', 'grain'])

plt.figure()
plt.pie(x, labels=y, autopct='%1.1f%%',
        shadow=True, explode=(0.1, 0, 0, 0),
        colors=['red', 'green', 'blue', 'orange'])

plt.title("Pie Chart")

#scatter plot
x = np.random.rand(50)
y = np.random.rand(50)
x1 = np.random.rand(50)
y1 = np.random.rand(50)
plt.figure()
plt.scatter(x, y, color='blue', alpha=0.5,label='Data 1')
plt.scatter(x1, y1, color='red', alpha=0.5,label='Data 2')
plt.title("Scatter Plot")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.legend()


#histograms
scores = np.random.normal(70, 1, 100)
scores = np.clip(scores, 0, 100)  # Ensure scores are between 0 and 100
plt.figure()
plt.hist(scores, bins=20, color='green', edgecolor='black')
plt.title("Histogram")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()
