import numpy as np
from src.map import hyperchaotic_map


class GaoKey:
    def __init__(self, h=5.0, r=5.0, x0=0.5, y0=0.5):
        self.h = h
        self.r = r
        self.x0 = x0
        self.y0 = y0


KEY = GaoKey()


def generate_orbit(key, N):
    x, y = hyperchaotic_map(
        h=key.h, r=key.r, x0=key.x0, y0=key.y0, N=N
    )
    return np.asarray(x), np.asarray(y)


def index_values(values, modulus):
    values = np.asarray(values)
    return np.floor(np.abs(values) * 1e16).astype(np.int64) % modulus


def byte_values(values):
    values = np.asarray(values)
    return np.floor(np.abs(values) * 1e16).astype(np.int64) % 256


def forward_diffusion(U):
    H, W = U.shape
    S = np.zeros((H, W), dtype=np.int64)
    prev = np.zeros(W, dtype=np.int64)
    U = U.astype(np.int64)

    for i in range(H):
        prev = np.cumsum(U[i] + prev) % 256
        S[i] = prev
    return S


def inverse_forward_diffusion(S):
    S = S.astype(np.int64)
    left = np.zeros_like(S)
    up = np.zeros_like(S)

    left[:, 1:] = S[:, :-1]
    up[1:, :] = S[:-1, :]

    return (S - left - up) % 256


def backward_diffusion(V):
    return forward_diffusion(V[::-1, ::-1])[::-1, ::-1]


def inverse_backward_diffusion(C):
    return inverse_forward_diffusion(C[::-1, ::-1])[::-1, ::-1]


def signed_shifts(vals, amounts):
    return np.where(vals > 0, -amounts, amounts)


def apply_shifts(img, shifts, axis, literal=False):
    if literal:
        for s in shifts:
            img = np.roll(img, int(s), axis=axis)
        return img
    return np.roll(img, int(shifts.sum()) % img.shape[axis], axis=axis)


class GaoImageCipher:
    def __init__(self, key=KEY, m=100, n=1000, literal_scramble=False):
        self.key = key
        self.m = m
        self.n = n
        self.literal = literal_scramble

    def scramble_material(self, H, W):
        N = max(H, W)
        xs, ys = generate_orbit(self.key, N + self.m)
        X = xs[self.m:]
        Y = ys[self.m:]
        R = index_values(X, H // 2)
        C = index_values(Y, W // 2)
        return X, R, Y, C

    def diffusion_masks(self, H, W):
        xs, ys = generate_orbit(self.key, self.n + H * W)
        xg = byte_values(xs[self.n:])
        yg = byte_values(ys[self.n:])
        D1 = xg[:H * W].reshape(H, W)
        D2 = yg[:H * W].reshape(H, W)
        return D1, D2

    def scramble(self, img):
        H, W = img.shape
        X, R, Y, C = self.scramble_material(H, W)
        out = apply_shifts(img, signed_shifts(X, R), axis=0, literal=self.literal)
        out = apply_shifts(out, signed_shifts(Y, C), axis=1, literal=self.literal)
        return out

    def unscramble(self, img):
        H, W = img.shape
        X, R, Y, C = self.scramble_material(H, W)
        out = apply_shifts(img, -signed_shifts(Y, C), axis=1, literal=self.literal)
        out = apply_shifts(out, -signed_shifts(X, R), axis=0, literal=self.literal)
        return out

    def encrypt(self, img):
        orig_shape = np.shape(img)
        img = self._as_2d(img)
        H, W = img.shape

        I1 = self.scramble(img.astype(np.int64))
        D1, D2 = self.diffusion_masks(H, W)
        S = forward_diffusion((I1 + D1) % 256)
        C = backward_diffusion((S + D2) % 256)

        return C.astype(np.uint8).reshape(orig_shape)

    def decrypt(self, cipher):
        orig_shape = np.shape(cipher)
        cipher = self._as_2d(cipher)
        H, W = cipher.shape

        D1, D2 = self.diffusion_masks(H, W)
        S = (inverse_backward_diffusion(cipher.astype(np.int64)) - D2) % 256
        I1 = (inverse_forward_diffusion(S) - D1) % 256
        img = self.unscramble(I1)

        return img.astype(np.uint8).reshape(orig_shape)

    @staticmethod
    def _as_2d(a):
        a = np.asarray(a)
        if a.ndim == 3:
            H, W, channels = a.shape
            return a.reshape(H, W * channels)
        if a.ndim != 2:
            raise ValueError("Image must be 2D or 3D.")
        if min(a.shape) < 2:
            raise ValueError("Image must be at least 2x2.")
        return a