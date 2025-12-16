# 🖼️ Simple Image Encryption/Decryption Tool

## 🌟 Overview

This program fulfills **Task 02** by developing a simple image encryption tool. It achieves this by manipulating the pixel data of an image using basic operations, specifically focusing on **swapping pixel values** or applying a **basic mathematical operation** to each pixel (e.g., XOR, addition, subtraction).

The goal is to obscure the image data so that it is unintelligible without the correct decryption key/algorithm.

## 🔑 Features

* **Pixel Manipulation:** Reads the image file and accesses the Red, Green, and Blue (RGB) values of individual pixels.
* **Encryption Mode 1 (Swapping):** Performs a structural change, such as swapping the RGB values of pixels, or swapping the pixel data between different regions of the image.
* **Encryption Mode 2 (Mathematical Operation):** Applies a simple, reversible mathematical operation (e.g., a bitwise XOR operation with a specified key) to the RGB values of each pixel.
* **Decryption:** Reverses the encryption process using the same key/inverse operation to restore the original image.
* **Key/Seed Input:** Uses a user-provided integer key/seed for the mathematical operation to ensure secure reversal.

## 🛠️ Requirements

* **Python 3**
* **Pillow (PIL) Library:** Required for image processing tasks (opening, manipulating, and saving images).
    ```bash
    pip install Pillow
    ```

## 🚀 How to Run

1.  **Prepare Image:** Place the image file you wish to encrypt (e.g., `original.png`) in the same directory as the program file (e.g., `image_encryptor.py`).
2.  **Execute:** Run the program from your terminal:

    ```bash
    python image_encryptor.py
    ```

3.  **Follow Prompts:**
    * **Enter Operation:** Choose 'E' for Encryption or 'D' for Decryption.
    * **Enter Image Filename:** (e.g., `original.png`)
    * **Enter Output Filename:** (e.g., `encrypted.png`)
    * **Enter Encryption/Decryption Key:** Provide an integer key/seed (e.g., `123`).

## 💻 Example Workflow

1.  **Encryption:**
    * **Input Image:** `photo.jpg`
    * **Output Image:** `cipher_photo.png`
    * **Key:** `50`
    * *Result: A visually scrambled or distorted image (`cipher_photo.png`) is created.*

2.  **Decryption:**
    * **Input Image:** `cipher_photo.png`
    * **Output Image:** `decrypted_photo.png`
    * **Key:** `50` (Must be the exact same key used for encryption)
    * *Result: The original image is restored in `decrypted_photo.png`.*

## ⚙️ Core Algorithm (Example: XOR Encryption)

For the mathematical approach, the program iterates through every pixel and performs a bitwise XOR operation:

* **Encryption:** `Encrypted_Pixel_Value = Original_Pixel_Value ^ Key`
* **Decryption:** `Original_Pixel_Value = Encrypted_Pixel_Value ^ Key`

This is a simple symmetric encryption method where the key is essential for both processes.

## 📝 Future Enhancements

* [ ] Implement a more robust encryption algorithm (e.g., AES).
* [ ] Support different color formats (e.g., CMYK, grayscale).
* [ ] Add visual confirmation of encryption/decryption success.
* [ ] Validate file existence and handling of non-image files.
