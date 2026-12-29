import matplotlib.pyplot as plt
import numpy as np
#grid is used to add reference lines to the plot
x=np.array([1,2,3,4,5,6,7,8,9,10])
y=np.array([10,20,30,40,50,60,70,80,90,100])
plt.grid(which='both', color='black', linestyle='dashed', linewidth=2)
plt.plot(x,y,color='green',marker='o',linestyle='dashed',linewidth=2,markersize=12,markerfacecolor='red',markeredgecolor='blue',markeredgewidth=2)
plt.xticks(np.arange(0, 11, 1))
plt.yticks(np.arange(0, 101, 10))
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()      
