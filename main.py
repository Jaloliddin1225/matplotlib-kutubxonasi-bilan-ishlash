import matplotlib.pyplot as plt
import numpy as np


x = np.array([1,1,12,12,1])
y = np.array([1,7,7,1,1])
plt.fill(x, y, color='red')
x_h = np.array([3,3,10,10,3])
y_h = np.array([3.5,4.5,4.5,3.5,3.5])
plt.fill(x_h, y_h, color='white')
x_v = np.array([5.5,5.5,7.5,7.5,5.5])
y_v = np.array([2,6,6,2,2])
plt.fill(x_v, y_v, color='white')

plt.axis('equal')
plt.axis('off')

plt.show()


x1 = np.array([0, 0, 12, 12, 0])
y1 = np.array([6, 9, 9, 6, 6])
plt.fill(x1, y1, color='white', edgecolor='black')


x2 = np.array([0, 0, 12, 12, 0])
y2 = np.array([3, 6, 6, 3, 3])
plt.fill(x2, y2, color='blue', edgecolor='black')


x3 = np.array([0, 0, 12, 12, 0])
y3 = np.array([0, 3, 3, 0, 0])
plt.fill(x3, y3, color='red', edgecolor='black')

x_border = np.array([0, 0, 12, 12, 0])
y_border = np.array([0, 9, 9, 0, 0])
plt.plot(x_border, y_border, color='black', linewidth=1)

plt.axis('equal')
plt.axis('off')

plt.show()



x1 = np.array([0, 0, 12, 12, 0])
y1 = np.array([6, 9, 9, 6, 6])
plt.fill(x1, y1, color='black', edgecolor='black')


x2 = np.array([0, 0, 12, 12, 0])
y2 = np.array([3, 6, 6, 3, 3])
plt.fill(x2, y2, color='red', edgecolor='black')


x3 = np.array([0, 0, 12, 12, 0])
y3 = np.array([0, 3, 3, 0, 0])
plt.fill(x3, y3, color='yellow', edgecolor='black')

x_border = np.array([0, 0, 12, 12, 0])
y_border = np.array([0, 9, 9, 0, 0])
plt.plot(x_border, y_border, color='black', linewidth=1)

plt.axis('equal')
plt.axis('off')

plt.show()







x1 = np.array([0, 0, 4, 4, 0])
y1 = np.array([0, 9, 9, 0, 0])
plt.fill(x1, y1, color='green', edgecolor='black')


x2 = np.array([4, 4, 8, 8, 4])
y2 = np.array([0, 9, 9, 0, 0])
plt.fill(x2, y2, color='white', edgecolor='black')


x3 = np.array([8, 8, 12, 12, 8])
y3 = np.array([0, 9, 9, 0, 0])
plt.fill(x3, y3, color='red', edgecolor='black')


x_border = np.array([0, 0, 12, 12, 0])
y_border = np.array([0, 9, 9, 0, 0])
plt.plot(x_border, y_border, color='black', linewidth=2)

plt.axis('equal')
plt.axis('off')

plt.show()



x1 = np.array([0, 0, 12, 12, 0])
y1 = np.array([6, 9, 9, 6, 6])
plt.fill(x1, y1, color='red', edgecolor='black')


x2 = np.array([0, 0, 12, 12, 0])
y2 = np.array([3, 6, 6, 3, 3])
plt.fill(x2, y2, color='white', edgecolor='black')


x3 = np.array([0, 0, 12, 12, 0])
y3 = np.array([0, 3, 3, 0, 0])
plt.fill(x3, y3, color='red', edgecolor='black')

x_border = np.array([0, 0, 12, 12, 0])
y_border = np.array([0, 9, 9, 0, 0])
plt.plot(x_border, y_border, color='black', linewidth=1)

plt.axis('equal')
plt.axis('off')

plt.show()