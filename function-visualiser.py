import matplotlib.pyplot as plt
import numpy as np

#generate x values(0 to 2*pi)
x_values=np.linspace(0,2*np.pi,1000)

#calculate sin and cos values
sin_values=np.sin(x_values)
cos_values=np.cos(x_values)

#set the figure size
plt.figure(figsize=(10,5))

#visualize sin(x) and cos(x) functions
plt.plot(x_values,sin_values,label="sin(x)")
plt.plot(x_values,cos_values,label="cos(x)")

#draw y=0 line
plt.plot(np.linspace(0,2*np.pi),np.linspace(0,0))

plt.legend()
#difference sin(x) and cos(x) value
d=sin_values-cos_values

for i in range(len(d)-1):
    #find the points where sin(x) and cos(x) values are equal
    if d[i]*d[i+1]<0:
        #mark the points
        plt.scatter(x_values[i],sin_values[i],color="red")

plt.xlabel("x")
plt.ylabel("y")

#title of the graphic
plt.title("function visualiser")

#save the graphic
plt.savefig("fig.png")