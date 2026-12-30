from PIL import Image
import numpy as np
from src.cipher import GaoImageCipher, KEY


def calculate_shannon_entropy(img):
    """
    Calculate Shannon entropy of an 8-bit grayscale image.

    H(I) = -sum(P(i) * log2(P(i)))

    Maximum possible entropy = 8 bits per pixel.
    """

    counts = np.bincount(img.ravel(), minlength=256)
    probabilities = counts / img.size
    probabilities = probabilities[probabilities > 0]

    entropy = -np.sum(probabilities * np.log2(probabilities))

    return entropy


def run_entropy_test():
    img = np.array(
        Image.open("data/original.png").convert("L"),
        dtype=np.uint8
    )

    cipher = GaoImageCipher(key=KEY)
    encrypted = cipher.encrypt(img)

    original_entropy = calculate_shannon_entropy(img)
    encrypted_entropy = calculate_shannon_entropy(encrypted)

    print("\n--- Information Entropy Test ---")
    print(f"Plaintext Entropy : {original_entropy:.4f} bits/pixel")
    print(f"Ciphertext Entropy: {encrypted_entropy:.4f} bits/pixel")
    print("Ideal Entropy     : 8.0000 bits/pixel")


if __name__ == "__main__":
    run_entropy_test()