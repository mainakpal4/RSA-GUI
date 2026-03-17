import tkinter as tk
from tkinter import filedialog
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA keys
key = RSA.generate(2048)
private_key = key
public_key = key.publickey()

# ---------------- TEXT ENCRYPTION ----------------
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

# ---------------- TEXT DECRYPTION ----------------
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

# ---------------- FILE ENCRYPTION ----------------
def encrypt_file():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])

    if not file_path:
        return

    with open(file_path, "r", encoding="utf-8") as file:
        data = file.read()

    cipher = PKCS1_OAEP.new(public_key)
    encrypted = cipher.encrypt(data.encode())

    save_path = filedialog.asksaveasfilename(defaultextension=".enc")

    if save_path:
        with open(save_path, "wb") as file:
            file.write(encrypted)

# ---------------- FILE DECRYPTION ----------------
def decrypt_file():
    file_path = filedialog.askopenfilename(filetypes=[("Encrypted Files", "*.enc")])

    if not file_path:
        return

    try:
        with open(file_path, "rb") as file:
            encrypted_data = file.read()

        cipher = PKCS1_OAEP.new(private_key)
        decrypted = cipher.decrypt(encrypted_data)

        save_path = filedialog.asksaveasfilename(defaultextension=".txt")

        if save_path:
            with open(save_path, "w", encoding="utf-8") as file:
                file.write(decrypted.decode())

    except Exception:
        decrypted_text.delete("1.0", "end")
        decrypted_text.insert("1.0", "Error: File decryption failed")

# ---------------- CLEAR ----------------
def clear_all():
    input_text.delete("1.0", "end")
    cipher_text.delete("1.0", "end")
    decrypted_text.delete("1.0", "end")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("RSA Encryption & Decryption")
root.geometry("650x650")
root.configure(bg="#f0f0f0")

# Title
tk.Label(root, text="RSA Encryption & Decryption Tool",
         font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

# Input
tk.Label(root, text="Enter Message", bg="#f0f0f0").pack()
input_text = tk.Text(root, height=5, width=70)
input_text.pack(pady=5)

# Encrypt Button
tk.Button(root, text="Encrypt Text", bg="green", fg="white",
          command=encrypt_message).pack(pady=5)

# Cipher Text
tk.Label(root, text="Encrypted Text", bg="#f0f0f0").pack()
cipher_text = tk.Text(root, height=5, width=70)
cipher_text.pack(pady=5)

# Decrypt Button
tk.Button(root, text="Decrypt Text", bg="blue", fg="white",
          command=decrypt_message).pack(pady=5)

# Decrypted Output
tk.Label(root, text="Decrypted Message", bg="#f0f0f0").pack()
decrypted_text = tk.Text(root, height=5, width=70)
decrypted_text.pack(pady=5)

# File Buttons
tk.Button(root, text="Encrypt File (.txt)", bg="purple", fg="white",
          command=encrypt_file).pack(pady=5)

tk.Button(root, text="Decrypt File (.enc)", bg="orange", fg="white",
          command=decrypt_file).pack(pady=5)

# Clear Button
tk.Button(root, text="Clear", bg="red", fg="white",
          command=clear_all).pack(pady=10)

root.mainloop()