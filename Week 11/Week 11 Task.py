from matplotlib import pyplot as plt
from math import *
def f(x,y):
    return 2*x**2*y

def g(x):
    return e**(2/3*(x**3))

h = 0.05
xn = 0
yn = 1
actualy = 1
k = 1
listx = [xn]
listy = [yn]
listactualy = [yn]
while (k > 0):
    x = xn + h
    y = yn + h*(f(xn,yn))
    actualy = g(xn)
    print(x,end=" ")
    print(y)
    yn = y
    xn = x
    k = k - h
    listx.append(xn)
    listy.append(yn)
    listactualy.append(actualy)
    
plt.plot(listx,listy,listactualy,label="Plot of x against y")
plt.legend()
plt.show()
percentageError = 100*((yn - actualy)/actualy)
print("Percentage error is " + str(percentageError) +"%")
