# gradient descent on y=x^2
import numpy as np
import matplotlib.pyplot as plt


def f(x): return x**2
def df(x): return 2*x


x = 5              
lr = 0.1           
iterations = 20    
points = []


for i in range(iterations):
    grad = df(x)
    x = x - lr * grad
    points.append(x)
    print(f"Step {i+1}: x={x:.4f}, gradient={grad:.4f}")


x_vals = np.linspace(-6, 6, 100)
plt.plot(x_vals, f(x_vals), label="f(x)=x²")
plt.scatter(points, [f(p) for p in points], color='red', label="Steps")
plt.title("Gradient Descent on f(x)=x²")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True)
plt.show()
