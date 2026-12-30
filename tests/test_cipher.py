from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from src.cipher import GaoImageCipher, KEY


def run_test():
    # Load original image
    image = Image.open("data/original.png").convert("L")
    img = np.array(image, dtype=np.uint8)

    print("Original image shape:", img.shape)

    # Initialize cipher
    cipher = GaoImageCipher(key=KEY)

    # Encrypt & Decrypt
    encrypted = cipher.encrypt(img)
    decrypted = cipher.decrypt(encrypted)

    # Save images individually
    # Image.fromarray(encrypted).save("outputs/encrypted.png")
    # Image.fromarray(decrypted).save("outputs/decrypted.png")

    # Display plots
    fig, ax = plt.subplots(1, 3, figsize=(15, 5))
    ax[0].imshow(img, cmap="gray")
    ax[0].set_title("Original")
    ax[1].imshow(encrypted, cmap="gray")
    ax[1].set_title("Encrypted")
    ax[2].imshow(decrypted, cmap="gray")
    ax[2].set_title("Decrypted")

    for a in ax:
        a.axis("off")

    plt.tight_layout()
    plt.savefig("outputs/result.png")
    plt.show()

    print("Decryption successful:", np.array_equal(img, decrypted))


if __name__ == "__main__":
    run_test()