import numpy as np
import matplotlib.pyplot as plt
np.random.seed(42)  
marks = np.random.randint(0, 101, 100)  
PASS_MARK = 40
passed = marks >= PASS_MARK
p_pass = np.mean(passed)
p_fail = 1 - p_pass

print("STUDENT PASS ANALYSIS")
print(f"Total Students   : {len(marks)}")
print(f"Passed Students  : {np.sum(passed)}")
print(f"Failed Students  : {np.sum(~passed)}")
print(f"Probability(Pass): {p_pass:.2f}")
print(f"Probability(Fail): {p_fail:.2f}")


categories = ['Pass', 'Fail']
probabilities = [p_pass, p_fail]
colors = ['#4CAF50', '#F44336']

plt.figure(figsize=(6,4))
plt.bar(categories, probabilities, color=colors)
plt.title("Student Pass Probability")
plt.ylabel("Probability")
plt.ylim(0, 1)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()
