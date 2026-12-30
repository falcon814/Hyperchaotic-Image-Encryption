# 2D Hyperchaotic Image Encryption

A Python implementation of the 2D hyperchaotic map and image encryption/decryption algorithm proposed by Xiaohong Gao (*Optics & Laser Technology*, 2021).


## Mathematical Model

The 2D hyperchaotic system is defined as:

$$\begin{cases} x_n = \sin\left(\frac{h\pi}{\sin(y_{n-1})}\right) \\ y_n = r \sin(\pi x_{n-1} y_{n-1}) \end{cases}$$

Default paper parameters: $h = 5$, $r = 5$, initial conditions $x_0 = 0.5$, $y_0 = 0.5$.

## Project Structure

```text
ME Project/
├── data/                      # Input plaintext images (e.g., original.png)
├── outputs/                   # Generated figures, histograms, and cipher images, analysis
├── src/
│   ├── __init__.py
│   ├── map.py                 # 2D hyperchaotic map generator
│   ├── cipher.py              # Scrambling, forward/backward diffusion, & cipher class
│   └── analysis.py            # Phase space, bifurcation, & QR Lyapunov spectrum
├── tests/
│   ├── __init__.py
│   ├── test_cipher.py         # End-to-end encryption & lossless decryption test
│   ├── test_key.py            # Key sensitivity test (10^-16 perturbation)
│   ├── test_histogram.py      # Plaintext vs. ciphertext histogram analysis
│   ├── test_entropy.py        # Shannon information entropy test
│   ├── test_correlation.py    # Horizontal, vertical, & diagonal pixel correlation
│   └── test_differential.py   # NPCR & UACI differential attack resistance
│   └── test_dynamics.py       # Discrete time dynamics of x and y 
│   └── test_zeroone.py        # 0-1 test for verifying hyperchaoticity
│   └── test_zeroone_pert.py   # 0-1 test perturbed slightly to view the key sensitivity
├── main.py                    # Entry point for dynamical analysis
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation

```

## Setup & Installation
# Setup & Installation

## 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

# How to Run

To prevent `ModuleNotFoundError` and `FileNotFoundError`, always execute commands from the project root directory:

```bash
cd ~/workspace/Hyperchaotic\ Image\ Encryption
```

Use Python's module execution flag (`-m`) when running test modules.

**Before running image tests:** Make sure you have placed a grayscale image named `original.png` inside the `data/` directory.

## 1. Run Core Dynamics & Lyapunov Exponents

```bash
python3 main.py
```

## 2. Run Image Encryption Pipeline Test

```bash
python3 -m tests.test_cipher
```

## 3. Run Security & Statistical Evaluation Tests

### Key Sensitivity Test

```bash
python3 -m tests.test_key
```

### Histogram Analysis

```bash
python3 -m tests.test_histogram
```

### Information Entropy Test

```bash
python3 -m tests.test_entropy
```

### Adjacent Pixel Correlation Test

```bash
python3 -m tests.test_correlation
```

### Differential Attack Test (NPCR / UACI)

```bash
python3 -m tests.test_differential
