

import sympy as sp

# Define the variable
x = sp.Symbol('x')

# Define functions
f1 = x**2
f2 = sp.sin(x)
f3 = sp.exp(x)
f4 = sp.log(x)

# Derivatives
df1 = sp.diff(f1, x)
df2 = sp.diff(f2, x)
df3 = sp.diff(f3, x)
df4 = sp.diff(f4, x)

# Display results
print("Derivative of x^2 =", df1)
print("Derivative of sin(x) =", df2)
print("Derivative of e^x =", df3)
print("Derivative of ln(x) =", df4)
