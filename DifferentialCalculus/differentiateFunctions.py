

import sympy as sp


x = sp.Symbol('x')


f1 = x**2
f2 = sp.sin(x)
f3 = sp.exp(x)
f4 = sp.log(x)


df1 = sp.diff(f1, x)
df2 = sp.diff(f2, x)
df3 = sp.diff(f3, x)
df4 = sp.diff(f4, x)


print("Derivative of x^2 =", df1)
print("Derivative of sin(x) =", df2)
print("Derivative of e^x =", df3)
print("Derivative of ln(x) =", df4)
