import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y1 = [100, 2, 0, 90]
y2 = [10, 20, 30, 40]
#plt.plot(x, y1, color='green', marker='o', linestyle='dashed', linewidth=2, markersize=12,markerfacecolor='red', markeredgecolor='blue', markeredgewidth=2)
#plt.plot(x, y2, color='blue', marker='s', linestyle='solid', linewidth=2, markersize=12,markerfacecolor='yellow', markeredgecolor='black', markeredgewidth=2)
linestyles =dict(marker='o',
                markersize=12,
                markerfacecolor='red',
                markeredgecolor='blue',
                markeredgewidth=2,
                linestyle='dashed',
                linewidth=2)
plt.plot(x, y1, color='green', **linestyles)
plt.plot(x,y2,**linestyles)
plt.title("Line Plot")
plt.xlabel("X-axis,font size=14,color='red',fontweight='bold'")
plt.ylabel("Y-axis,font size=14,color='red',fontweight='bold'")    
plt.tick_params(axis='both', which='major', labelsize=14, labelcolor='red', width=2, length=10, direction='inout', color='blue')
plt.show()