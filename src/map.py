import numpy as np

def hyperchaotic_map(h=5, r=5, x0=0.5, y0=0.5, N=40000):
    """
    Generates the 2D hyperchaotic map sequences x and y.
    """
    x = np.zeros(N)
    y = np.zeros(N)

    x[0] = x0
    y[0] = y0

    for n in range(1, N):
        x[n] = np.sin(h * np.pi / np.sin(y[n-1]))
        y[n] = r * np.sin(np.pi * x[n-1] * y[n-1])

    return x, y
