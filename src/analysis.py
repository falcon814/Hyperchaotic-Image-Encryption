import matplotlib.pyplot as plt
import numpy as np
from src.map import hyperchaotic_map


def plot_phase_space():
    x, y = hyperchaotic_map(h=5, r=5, x0=0.5, y0=0.5, N=40000)
    x_plot, y_plot = x[1000:], y[1000:]

    plt.figure(figsize=(7, 6))
    plt.plot(x_plot, y_plot, ',', alpha=0.5)
    plt.xlabel(r'$x_n$')
    plt.ylabel(r'$y_n$')
    plt.title('Phase Space of 2D Hyperchaotic Map')
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('outputs/Phase space.png')
    plt.show()


def plot_bifurcation_diagrams():
    h_values = np.linspace(3, 7, 500)
    r_values = np.linspace(2, 6, 500)
    fig, ax = plt.subplots(2, 2, figsize=(13, 9))

    # x vs h (r = 5)
    for h in h_values:
        x, _ = hyperchaotic_map(h=h, r=5, x0=0.5, y0=0.5, N=3000)
        x_final = x[1000:]
        ax[0, 0].plot(np.full(len(x_final), h), x_final, ',k', alpha=0.35)
    ax[0, 0].set_xlabel('$h$')
    ax[0, 0].set_ylabel('$x_n$')
    ax[0, 0].set_title('(a) $x_n$ vs $h$ (r = 5)')
    ax[0, 0].set_xlim(3, 7)
    ax[0, 0].grid(alpha=0.2)

    # y vs h (r = 5)
    for h in h_values:
        _, y = hyperchaotic_map(h=h, r=5, x0=0.5, y0=0.5, N=3000)
        y_final = y[1000:]
        ax[0, 1].plot(np.full(len(y_final), h), y_final, ',k', alpha=0.35)
    ax[0, 1].set_xlabel('$h$')
    ax[0, 1].set_ylabel('$y_n$')
    ax[0, 1].set_title('(b) $y_n$ vs $h$ (r = 5)')
    ax[0, 1].set_xlim(3, 7)
    ax[0, 1].grid(alpha=0.2)

    # x vs r (h = 5)
    for r in r_values:
        x, _ = hyperchaotic_map(h=5, r=r, x0=0.5, y0=0.5, N=3000)
        x_final = x[1000:]
        ax[1, 0].plot(np.full(len(x_final), r), x_final, ',k', alpha=0.35)
    ax[1, 0].set_xlabel('$r$')
    ax[1, 0].set_ylabel('$x_n$')
    ax[1, 0].set_title('(c) $x_n$ vs $r$ (h = 5)')
    ax[1, 0].set_xlim(2, 6)
    ax[1, 0].grid(alpha=0.2)

    # y vs r (h = 5)
    for r in r_values:
        _, y = hyperchaotic_map(h=5, r=r, x0=0.5, y0=0.5, N=3000)
        y_final = y[1000:]
        ax[1, 1].plot(np.full(len(y_final), r), y_final, ',k', alpha=0.35)
    ax[1, 1].set_xlabel('$r$')
    ax[1, 1].set_ylabel('$y_n$')
    ax[1, 1].set_title('(d) $y_n$ vs $r$ (h = 5)')
    ax[1, 1].set_xlim(2, 6)
    ax[1, 1].grid(alpha=0.2)

    plt.tight_layout()
    plt.savefig('outputs/Bifurcation.png')
    plt.show()


def compute_lyapunov_exponents(h, r, x0=0.5, y0=0.5, transient=500, iterations=5000):
    x, y = x0, y0
    for _ in range(transient):
        sin_y = np.sin(y)
        if np.abs(sin_y) < 1e-12:
            sin_y = 1e-12
        x, y = np.sin((h * np.pi) / sin_y), r * np.sin(np.pi * x * y)

    Q = np.eye(2)
    le_sum = np.zeros(2)

    for _ in range(iterations):
        sin_y = np.sin(y)
        if np.abs(sin_y) < 1e-12:
            sin_y = 1e-12

        j12 = -(h * np.pi * np.cos(y) / (sin_y**2)) * np.cos((h * np.pi) / sin_y)
        j21 = r * np.pi * y * np.cos(np.pi * x * y)
        j22 = r * np.pi * x * np.cos(np.pi * x * y)
        J = np.array([[0.0, j12], [j21, j22]])

        Q, R = np.linalg.qr(J @ Q)
        diag_R = np.abs(np.diag(R))
        diag_R[diag_R < 1e-15] = 1e-15
        le_sum += np.log(diag_R)

        x, y = np.sin((h * np.pi) / sin_y), r * np.sin(np.pi * x * y)

    return np.sort(le_sum / iterations)[::-1]


def plot_lyapunov_spectrum():
    num_points = 400
    h_vals = np.linspace(3, 7, num_points)
    le_h = np.array([compute_lyapunov_exponents(h, 5.0, 0.5, 0.5) for h in h_vals])

    r_vals = np.linspace(2, 6, num_points)
    le_r = np.array([compute_lyapunov_exponents(5.0, r, 0.5, 0.5) for r in r_vals])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    ax1.plot(h_vals, le_h[:, 0], color="red", label="$LE_1$")
    ax1.plot(h_vals, le_h[:, 1], color="blue", label="$LE_2$")
    ax1.axhline(0, color="green", linestyle="--")
    ax1.set_xlim(3, 7)
    ax1.set_ylim(0, 3.5)
    ax1.set_title("(a) $h \\in [3, 7], r = 5$")
    ax1.legend()

    ax2.plot(r_vals, le_r[:, 0], color="red", label="$LE_1$")
    ax2.plot(r_vals, le_r[:, 1], color="blue", label="$LE_2$")
    ax2.axhline(0, color="green", linestyle="--")
    ax2.set_xlim(2, 6)
    ax2.set_ylim(0, 4.0)
    ax2.set_title("(b) $r \\in [2, 6], h = 5$")
    ax2.legend()

    plt.tight_layout()
    plt.savefig('outputs/Lyapunov.png')
    plt.show()