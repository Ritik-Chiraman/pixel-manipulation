 from PIL import Image
import random

def encrypt_image(image_path, output_path, key):
    image = Image.open(image_path)
    pixels = image.load()

    for i in range(image.width):
        for j in range(image.height):
            r, g, b = pixels[i, j]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[i, j] = (r, g, b)

    image.save(output_path)
    print(f"Image encrypted and saved as {output_path}")

def decrypt_image(image_path, output_path, key):
    image = Image.open(image_path)
    pixels = image.load()

    for i in range(image.width):
        for j in range(image.height):
            r, g, b = pixels[i, j]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[i, j] = (r, g, b)

    image.save(output_path)
    print(f"Image decrypted and saved as {output_path}")

def generate_key():
    return random.randint(1, 255)

if __name__ == "__main__":
    image_path = "input_image.jpg" 
    encrypted_image_path = "encrypted_image.jpg"
    decrypted_image_path = "decrypted_image.jpg"

    key = generate_key()
    print(f"Encryption key: {key}")

    encrypt_image(image_path, encrypted_image_path, key)

    decrypt_image(encrypted_image_path, decrypted_image_path, key)