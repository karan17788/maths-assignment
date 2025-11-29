import numpy as np

# (i) x^3 + 2x^2 + 3x - 4
print("------ (i) ------")
var1 = np.poly1d([1, 2, 3, -4])
print("Polynomial f(x):\n", var1)
der1 = var1.deriv()
print("Derivative f'(x) =", der1)

# (ii) x^2 - 2
print("------ (ii) ------")
var2 = np.poly1d([1, 0, -2])
print("Polynomial f(x):\n", var2)
der2 = var2.deriv()
print("Derivative f'(x) =", der2)

# (iii) sin(2x) + cos(2x) → numpy poly1d cannot do trigonometric derivatives
print("------ (iii) ------")
print("Function: sin(2x) + cos(2x)")
print("Derivative: 2*cos(2x) - 2*sin(2x)")

# (iv) x^6 + 2x
print("------ (iv) ------")
var4 = np.poly1d([1, 0, 0, 0, 0, 0, 2])
print("Polynomial f(x):\n", var4)
der4 = var4.deriv()
print("Derivative f'(x) =", der4)