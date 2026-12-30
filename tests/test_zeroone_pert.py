"""0-1 chaos test for both variables of the 2D hyperchaotic map.
Run from the project root: python zero_one_test_xy.py
Requires numpy, scipy, matplotlib, and src/map.py.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import correlate
from src.map import hyperchaotic_map


def zero_one_for_c(phi, c, lags):
    """Return p, q, corrected MSD, and correlation-method K_c."""
    phi = np.asarray(phi, dtype=float)
    N = len(phi)
    j = np.arange(1, N + 1, dtype=float)
    p = np.cumsum(phi * np.cos(j*c))
    q = np.cumsum(phi * np.sin(j*c))
    msd = np.zeros(len(lags), dtype=float)
    # Exact MSD at requested lags, using FFT autocorrelation for efficiency.
    for v in (p, q):
        sqprefix = np.r_[0.0, np.cumsum(v*v)]
        auto = correlate(v, v, mode='full', method='fft')[N-1:]
        msd += (sqprefix[N-lags] + sqprefix[N] - sqprefix[lags]
                - 2.0 * auto[lags]) / (N-lags)
    correction = phi.mean()**2 * (1-np.cos(lags*c)) / (1-np.cos(c))
    D = msd - correction
    Kc = np.corrcoef(lags, D)[0,1]
    return p, q, D, Kc


def run():
    x, y = hyperchaotic_map(h=5, r=5, x0=0.5+1e-16, y0=0.5, N=40000)
    sequences = {'x': x[1000:], 'y': y[1000:]}
    rng = np.random.default_rng(42)
    c_values = rng.uniform(np.pi/5, 4*np.pi/5, size=30)
    lags = np.arange(1, len(sequences['x'])//10 + 1)
    fig, ax = plt.subplots(2, 2, figsize=(13, 9))
    for row, (name, phi) in enumerate(sequences.items()):
        k_values=[]
        selected = None
        for idx, c in enumerate(c_values):
            p, q, D, kc = zero_one_for_c(phi, c, lags)
            k_values.append(kc)
            if idx == 0:
                selected=(p, q, D, kc)
        K=float(np.median(k_values))
        p, q, D, kc=selected
        ax[row, 0].plot(p, q, lw=0.45)
        ax[row, 0].set_xlabel('$p_c(n)$')
        ax[row, 0].set_ylabel('$q_c(n)$')
        ax[row, 0].set_title(f'{name}-series: translation trajectory')
        ax[row, 0].set_aspect('equal', adjustable='datalim')
        ax[row, 1].plot(lags, D, lw=1.1, label=f'$K_c$={kc:.4f}')
        ax[row, 1].set_xlabel('Lag n')
        ax[row, 1].set_ylabel('$D_c(n)$')
        ax[row, 1].set_title(f'{name}-series: corrected MSD | median K={K:.4f}')
        ax[row, 1].legend(loc='best')
        print(f'{name}: median K = {K:.6f}; example Kc = {kc:.6f}')
        for a in ax[row]:
            a.grid(alpha=0.25)
    fig.suptitle('0–1 test for 2D hyperchaotic map (h=r=5, 40,000 points)', fontsize=15)
    fig.tight_layout()
    output_dir=Path('outputs')
    output_dir.mkdir(exist_ok=True)
    filename=output_dir/'0-1_test_perturbation.png'
    fig.savefig(filename, dpi=200, bbox_inches='tight')
    plt.close(fig)
    print(f'Saved: {filename.resolve()}')

if __name__=='__main__':
    run()
