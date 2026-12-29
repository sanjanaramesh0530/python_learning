import matplotlib.pyplot as plt
import numpy as np
#subplots
x=np.array([1,2,3,4])
figure, ax=plt.subplots(2,2)
ax[0,0].bar(x, x*2)    
ax[0,0].set_title("Bar Chart")
ax[0,0].set_xlabel("X-axis")
ax[0,0].set_ylabel("Y-axis")
ax[0,1].pie(x, labels=x, autopct='%1.1f%%', shadow=True, explode=(0.1, 0, 0, 0), colors=['red', 'green', 'blue', 'orange'])
ax[0,1].set_title("Pie Chart")      
ax[1,0].scatter(x, x*2, color='blue', alpha=0.5,label='Data 1')
ax[1,0].scatter(x, x*3, color='red', alpha=0.5,label='Data 2')
ax[1,0].set_title("Scatter Plot")   
ax[1,1].hist(np.random.normal(70, 1, 100), bins=20, color='green', edgecolor='black')
ax[1,1].set_title("Histogram")  
plt.show()