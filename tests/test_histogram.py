from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from src.cipher import GaoImageCipher, KEY


def run_histogram_test():
    # 1. Load original image
    image = Image.open("data/original.png").convert("L")
    img = np.array(image, dtype=np.uint8)

    # 2. Encrypt the image
    cipher = GaoImageCipher(key=KEY)
    encrypted = cipher.encrypt(img)

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Original Image
    axes[0, 0].imshow(img, cmap="gray")
    axes[0, 0].set_title("(a) Original Plaintext Image")
    axes[0, 0].axis("off")

    axes[0, 1].hist(img.ravel(), bins=256, range=[0, 256], color='blue', alpha=0.7)
    axes[0, 1].set_title("Plaintext Histogram")
    axes[0, 1].set_xlabel("Gray Value")
    axes[0, 1].set_ylabel("Distribution")
    axes[0, 1].grid(alpha=0.3)

    # Cipher Image
    axes[1, 0].imshow(encrypted, cmap="gray")
    axes[1, 0].set_title("(b) Encrypted Ciphertext Image")
    axes[1, 0].axis("off")

    axes[1, 1].hist(encrypted.ravel(), bins=256, range=[0, 256], color='red', alpha=0.7)
    axes[1, 1].set_title("Ciphertext Histogram (Uniform Distribution)")
    axes[1, 1].set_xlabel("Gray Value")
    axes[1, 1].set_ylabel("Distribution")
    axes[1, 1].grid(alpha=0.3)

    plt.tight_layout()
    
    # Save output plot
    plt.savefig("outputs/histogram_analysis.png")
    print("Histogram analysis plot successfully saved to outputs/histogram_analysis.png")
    
    plt.show()


if __name__ == "__main__":
    run_histogram_test()