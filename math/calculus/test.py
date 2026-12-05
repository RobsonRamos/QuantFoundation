from sympy import *
import numpy as np
import matplotlib.pyplot as plt

x = symbols('x')
f = 1 / x
result = limit(f, x, oo)

print(result)  # 0

# Converte a expressão do SymPy numa função que aceita arrays do NumPy
f_num = lambdify(x, f, 'numpy')

# 1/x não existe em x = 0, então plotamos cada lado separadamente
x_neg = np.linspace(-10, -0.1, 500)
x_pos = np.linspace(0.1, 10, 500)

plt.plot(x_neg, f_num(x_neg), color='C0')
plt.plot(x_pos, f_num(x_pos), color='C0', label='f(x) = 1/x')
plt.axhline(result, color='gray', linestyle='--', label=f'limite x→∞ = {result}')
plt.axvline(0, color='black', linewidth=0.5)

plt.ylim(-10, 10)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('f(x) = 1/x')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
