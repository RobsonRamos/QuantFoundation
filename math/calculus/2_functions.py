# Functions 

# Functions are expressions that define relationships between two or more variables. 
# More specifically, a function takes input variables (also called domain variables or independent variables), plugs them into an expression, and then results in an output variable (also called dependent variable). 
# Take this simple linear function:

# y = 2x + 1

# Functions are useful because they model a predictable relationship between variables, such as how many fires y can we expect at x temperature. 
# We will use linear functions to perform linear regressions


def f(x):
    return 2 * x + 1


x_values = [0, 1, 2, 3]

for x in x_values:
    y = f(x)
    print(y)
    
# why not do quarter steps for x? Or 1/10 of a step? 
# We can make these steps infinitely small, effectively showing  is a continuous function, where for every possible value of x there is a value for y. 

from sympy import *

x = symbols('x')
f = 2*x + 1
plot(f)



# Charting a function involving an exponent from sympy import *

x = symbols('x')
f = x**2 + 1
plot(f) 

# Note that we do not get a straight line but rather a smooth, symmetrical curve known as a parabola. 
# It is continuous but not linear, as it does not produce values in a straight line. 
# Curvy functions like this are mathematically harder to work with.

# Note that functions utilize multiple input variables, not just one. 
# For example, we can have a function with independent variables x and y. 
# Note that y is not dependent like in previous examples. 
# Since we have two independent variables (x and y) and one dependent variable (the output of f(x,y)), we need to plot this graph on three dimensions to produce a plane of values rather than a line

from sympy import *
from sympy.plotting import plot3d

x, y = symbols('x y')
f = 2*x + 3*y
plot3d(f)