import numpy as np
from sympy import *
from sympy.abc import x
from math import e
f = sin(x**2 + 3)
fd = diff(f,x)
x = 1
for i in range(1,10):
    x = x - (f.subs(x,4))/(fd.subs(x,4))
print(x)
