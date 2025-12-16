from PIL import Image
import os
import sys

# The name of the image file the script needs to find.
IMAGE_NAME = "my_original_image.png"
KEY = 123  # Encryption key

def image_xor_encrypt_decrypt(image_path, key, output_path):
    """
    Encrypts/Decrypts an image using a symmetric XOR cipher on its raw byte data.
    """
    try:
        # 1. Open the image
        img = Image.open(image_path)
        
        # 2. Get pixel data as bytes
        img_data = img.tobytes() 
        
        # 3. Perform XOR operation
        key_byte = key & 0xFF
        processed_data = bytes([byte ^ key_byte for byte in img_data])
        
        # 4. Create new image and save
        encrypted_img = Image.frombytes(img.mode, img.size, processed_data)
        encrypted_img.save(output_path)
        
        print(f"Success! Processed image saved to: {os.path.basename(output_path)}")

    except FileNotFoundError:
        print(f"\n--- FATAL ERROR: FILE NOT FOUND ---")
        print(f"File: {image_path}")
        print("Please ensure your image file is in the same folder and the name is correct.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# --- Main Execution ---
if __name__ == "__main__":
    print("--- Task 02: Image XOR Encryption Tool ---")

    # CRUCIAL FIX: Automatically determine the current script directory
    # This ensures BASE_DIR is always correct, eliminating manual errors.
    if getattr(sys, 'frozen', False):
        BASE_DIR = os.path.dirname(sys.executable)
    else:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Construct Full Absolute Paths
    input_file = os.path.join(BASE_DIR, IMAGE_NAME) 
    encrypted_output = os.path.join(BASE_DIR, "encrypted_image.png")
    decrypted_output = os.path.join(BASE_DIR, "decrypted_image.png")

    # Check if the input file exists using the detected path
    if os.path.exists(input_file):
        print(f"Path detected: {BASE_DIR}")
        
        # 1. ENCRYPT
        print(f"\nEncrypting {IMAGE_NAME}...")
        image_xor_encrypt_decrypt(input_file, KEY, encrypted_output)

        # 2. DECRYPT
        print(f"\nDecrypting {os.path.basename(encrypted_output)}...")
        image_xor_encrypt_decrypt(encrypted_output, KEY, decrypted_output)

        print("\nVerification: Check your project folder for the new files.")
    else:
        # This error can now only mean the IMAGE_NAME variable is wrong.
        print(f"\nFATAL SETUP ERROR: Input file '{IMAGE_NAME}' not found.")
        print(f"Please ensure the image is named EXACTLY '{IMAGE_NAME}' in this folder.")
