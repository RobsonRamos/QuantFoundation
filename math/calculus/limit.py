from sympy import *

x = symbols('x')
f = 1 / x
result = limit(f, x, oo)

print(result)  # 0

plot(f, (x, -10, 10), ylim=(-10, 10), detect_poles=True)
