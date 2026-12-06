def derivative_x(f, x, step_size):
    m = (f(x + step_size) - f(x)) / ((x + step_size) -x)
    return m

def my_fuction(x):
    return x**2

slope = derivative_x(my_fuction, 2, 0.000001)

print(slope)

from sympy import symbols, diff, plot

x = symbols('x')
plot(x**2, diff(x**2, x), (x, -5, 5), legend=True)
