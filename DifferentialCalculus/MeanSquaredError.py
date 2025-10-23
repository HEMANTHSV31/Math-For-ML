# Step 2: Deriving and plotting MSE loss

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Define symbols
w, x, y = sp.symbols('w x y')

# Define MSE loss for one data point
L = (w*x - y)**2

# Derivative of loss wrt weight
dL_dw = sp.diff(L, w)

print("MSE Loss L(w) =", L)
print("Derivative dL/dw =", dL_dw)

# Example values for plotting
x_val = 2
y_val = 4
w_values = np.linspace(-2, 4, 100)
L_values = (w_values * x_val - y_val)**2

# Plot
plt.plot(w_values, L_values, color='blue', label='MSE Loss')
plt.title('Mean Squared Error (MSE) vs Weight')
plt.xlabel('Weight (w)')
plt.ylabel('Loss')
plt.legend()
plt.grid(True)
plt.show()
