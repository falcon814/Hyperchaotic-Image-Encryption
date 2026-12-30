from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from src.cipher import GaoImageCipher, GaoKey, KEY


def run_key_sensitivity_test():
    # 1. Load original image
    image = Image.open("data/original.png").convert("L")
    img = np.array(image, dtype=np.uint8)

    # 2. Encrypt with correct key
    cipher_correct = GaoImageCipher(key=KEY)
    encrypted = cipher_correct.encrypt(img)

    # 3. Create a slightly modified key (adding 1e-16 as tested in the paper)
    # Ref: Section 4.3 - "When decrypt key is h+10^-16, r+10^-16, x0+10^-16 and y0+10^-16"
    altered_key = GaoKey(
        h=KEY.h ,
        r=KEY.r ,
        x0=KEY.x0 + 1e-16,
        y0=KEY.y0
    )

    # 4. Attempt to decrypt with the altered key
    cipher_altered = GaoImageCipher(key=altered_key)
    decrypted_wrong = cipher_altered.decrypt(encrypted)

    # 5. Calculate NPCR and UACI to show difference (as referenced in the paper)
    diff = (decrypted_wrong != img).astype(np.float64)
    npcr = np.mean(diff) * 100
    
    # Simple absolute difference normalized for UACI approximation
    uaci = np.mean(np.abs(decrypted_wrong.astype(float) - img.astype(float))) / 255.0 * 100

    print(f"--- Key Sensitivity Test Results ---")
    print(f"Key perturbation done only for X0: 1e-16")
    print(f"NPCR (Pixel Change Rate): {npcr:.2f}% (Paper expects ~99.6%)")
    print(f"UACI (Average Intensity Change): {uaci:.2f}% (Paper expects ~33.2%)")

    # 6. Plot the comparison
    fig, ax = plt.subplots(1, 3, figsize=(15, 5))
    
    ax[0].imshow(img, cmap="gray")
    ax[0].set_title("Original Image")

    ax[1].imshow(encrypted, cmap="gray")
    ax[1].set_title("Ciphertext")

    ax[2].imshow(decrypted_wrong, cmap="gray")
    ax[2].set_title("Decryption with Altered Key\n(X0 = X0 + del)")

    for a in ax:
        a.axis("off")

    plt.tight_layout()
    plt.savefig("outputs/key_sensitivity_failure.png")
    plt.show()


if __name__ == "__main__":
    run_key_sensitivity_test()