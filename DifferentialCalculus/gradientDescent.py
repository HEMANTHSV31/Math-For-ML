# gradient descent on y=x^2
import numpy as np
import matplotlib.pyplot as plt

# Function and derivative
def f(x): return x**2
def df(x): return 2*x

# Initialize
x = 5              # starting point
lr = 0.1           # learning rate
iterations = 20    # number of steps
points = []

# Perform gradient descent
for i in range(iterations):
    grad = df(x)
    x = x - lr * grad
    points.append(x)
    print(f"Step {i+1}: x={x:.4f}, gradient={grad:.4f}")

# Plot the results
x_vals = np.linspace(-6, 6, 100)
plt.plot(x_vals, f(x_vals), label="f(x)=x²")
plt.scatter(points, [f(p) for p in points], color='red', label="Steps")
plt.title("Gradient Descent on f(x)=x²")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True)
plt.show()
