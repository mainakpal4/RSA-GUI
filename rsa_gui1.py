import tkinter as tk
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA keys
key = RSA.generate(2048)
private_key = key
public_key = key.publickey()

# Encrypt Function
def encrypt_message():
    message = input_text.get("1.0", "end-1c").strip()

    if not message:
        cipher_text.delete("1.0", "end")
        cipher_text.insert("1.0", "Please enter a message")
        return

    cipher = PKCS1_OAEP.new(public_key)
    encrypted = cipher.encrypt(message.encode())

    cipher_text.delete("1.0", "end")
    cipher_text.insert("1.0", encrypted.hex())

# Decrypt Function
def decrypt_message():
    encrypted_hex = cipher_text.get("1.0", "end-1c").strip()

    try:
        encrypted_bytes = bytes.fromhex(encrypted_hex)
        cipher = PKCS1_OAEP.new(private_key)
        decrypted = cipher.decrypt(encrypted_bytes)

        decrypted_text.delete("1.0", "end")
        decrypted_text.insert("1.0", decrypted.decode())

    except Exception:
        decrypted_text.delete("1.0", "end")
        decrypted_text.insert("1.0", "Error: Invalid ciphertext")

# Clear Function
def clear_all():
    input_text.delete("1.0", "end")
    cipher_text.delete("1.0", "end")
    decrypted_text.delete("1.0", "end")

# GUI Setup
root = tk.Tk()
root.title("RSA Encryption & Decryption")
root.geometry("600x550")
root.configure(bg="#f0f0f0")

# Title
tk.Label(root, text="RSA Encryption & Decryption Tool",
         font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

# Input
tk.Label(root, text="Enter Message", bg="#f0f0f0").pack()
input_text = tk.Text(root, height=5, width=60)
input_text.pack(pady=5)

# Buttons
tk.Button(root, text="Encrypt", bg="green", fg="white",
          command=encrypt_message).pack(pady=5)

# Cipher Text
tk.Label(root, text="Encrypted Text", bg="#f0f0f0").pack()
cipher_text = tk.Text(root, height=5, width=60)
cipher_text.pack(pady=5)

tk.Button(root, text="Decrypt", bg="blue", fg="white",
          command=decrypt_message).pack(pady=5)

# Decrypted Text
tk.Label(root, text="Decrypted Message", bg="#f0f0f0").pack()
decrypted_text = tk.Text(root, height=5, width=60)
decrypted_text.pack(pady=5)

# Clear Button
tk.Button(root, text="Clear", bg="red", fg="white",
          command=clear_all).pack(pady=10)

root.mainloop()