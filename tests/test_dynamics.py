import numpy as np
import matplotlib.pyplot as plt
from src.map import hyperchaotic_map

# Parameters
h = 5
r = 5
N = 400
x0 = y0 = 0.5

# Generate chaotic sequences
x, y = hyperchaotic_map(h=h, r=r, x0=x0, y0=y0, N=N)

iterations = np.arange(N)

# Plot dynamics
fig, ax = plt.subplots(2, 1, figsize=(12, 7))

ax[0].plot(iterations, x, color="blue", linewidth=0.5)
ax[0].set_ylabel(r"$x_n$")
ax[0].set_title("Dynamics of x")
ax[0].grid(alpha=0.3)

ax[1].plot(iterations, y, color="red", linewidth=0.5)
ax[1].set_xlabel("Iteration (n)")
ax[1].set_ylabel(r"$y_n$")
ax[1].set_title("Dynamics of y")
ax[1].grid(alpha=0.3)

plt.suptitle("2D Hyperchaotic Map (h = r = 5)")
plt.savefig("outputs/Dynamics.png")
plt.tight_layout()
plt.show()