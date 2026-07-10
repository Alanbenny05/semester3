import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[10,20,30,40,50]
plt.plot(x,y,marker='o')
plt.title("Line plot")
plt.xlabel("x_axis")
plt.ylabel("y_axis")
plt.grid(True)
plt.show()