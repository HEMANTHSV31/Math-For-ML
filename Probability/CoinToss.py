import numpy as np
import matplotlib.pyplot as plt
np.random.seed(0)
n_tosses = 1000
tosses = np.random.choice([0, 1], size=n_tosses)
heads = np.sum(tosses == 1)
tails = np.sum(tosses == 0)

p_heads = heads / n_tosses
p_tails = tails / n_tosses

print(f"Total Tosses : {n_tosses}")
print(f"Heads Count  : {heads}")
print(f"Tails Count  : {tails}")
print(f"P(Heads)     : {p_heads:.2f}")
print(f"P(Tails)     : {p_tails:.2f}")


plt.figure(figsize=(6,4))
plt.bar(['Heads', 'Tails'], [p_heads, p_tails], color=['#2196F3', '#FFC107'])
plt.title("Coin Toss Probability Distribution")
plt.ylabel("Probability")
plt.ylim(0, 1)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()


trials = 500
head_probs = []

for n in range(1, trials+1):
    tosses = np.random.choice([0, 1], size=n)
    head_probs.append(np.mean(tosses))

plt.figure(figsize=(8,4))
plt.plot(range(1, trials+1), head_probs, color='purple')
plt.axhline(0.5, color='red', linestyle='--', label='True Probability (0.5)')
plt.title("Convergence of Head Probability with More Tosses")
plt.xlabel("Number of Tosses")
plt.ylabel("P(Heads)")
plt.legend()
plt.grid(True, alpha=0.5)
plt.show()
