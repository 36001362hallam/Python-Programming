import numpy as np
from sympy import *
from sympy.abc import x
from math import e
try:
    data = np.genfromtxt("input.csv", delimiter=",", dtype=int)
except FileNotFoundError:
    print("Could not find file")
f = (data[0,0] * cos(data[1,0]*x + data[2,0]) + (data[3,0])*(e**(-1*data[4,0]*x)))
print(f.subs(x,7))
print(diff(f,x,2))
print(integrate(f,[x,pi,2*sqrt(10)]).evalf())
A = np.array([[data[0,1],data[0,2],data[0,3],data[0,4],data[0,5]],[data[1,1],data[1,2],data[1,3],data[1,4],data[1,5]],[data[2,1],data[2,2],data[2,3],data[2,4],data[2,5]],[data[3,1],data[3,2],data[3,3],data[3,4],data[3,5]],[data[4,1],data[4,2],data[4,3],data[4,4],data[4,5]]])
print(np.linalg.matrix_power(A,4))
print(np.linalg.det(A))
print(np.linalg.inv(A))
e, v = np.linalg.eig(A)
print(e)
print(v)
