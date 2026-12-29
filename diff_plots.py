import matplotlib.pyplot as plt
import numpy as np
#bar is used to create a bar chart
x=np.array([1,2,3,4,5])
y=np.array(['sweet', 'fruit', 'vegetable', 'grain', 'protein'])    
plt.bar(y,x,color='orange',edgecolor='black',linewidth=2)
plt.xticks(np.arange(0, 6, 1))
plt.title("Bar Chart")
plt.xlabel("food type")
plt.ylabel("quantity")
plt.show()