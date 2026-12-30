from src.analysis import (
    plot_phase_space,
    plot_bifurcation_diagrams,
    plot_lyapunov_spectrum,
    compute_lyapunov_exponents
)
from tests.test_cipher import run_test


if __name__ == "__main__":
    
    run_test()

    # print("Running Lyapunov calculation for h = r = 5...")
    # LE = compute_lyapunov_exponents(5.0, 5.0)
    # print("Lyapunov exponent LE1:", LE[0])
    # print("Lyapunov exponent LE2:", LE[1])

    # Below are phase space, bifurcation and lyapunov tests. Run them to obtain outputs.
    plot_phase_space()
    plot_bifurcation_diagrams()
    plot_lyapunov_spectrum()