import tkinter as tk
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP



# Generate RSA keys
key = RSA.generate(2048)
private_key = key
public_key = key.publickey()

def encrypt_message():
    message = input_text.get("1.0", "end-1c")

    cipher = PKCS1_OAEP.new(public_key)
    encrypted = cipher.encrypt(message.encode())

    cipher_text.delete("1.0","end")
    cipher_text.insert("1.0", encrypted.hex())

def decrypt_message():
    encrypted_hex = cipher_text.get("1.0","end-1c")

    encrypted_bytes = bytes.fromhex(encrypted_hex)

    cipher = PKCS1_OAEP.new(private_key)
    decrypted = cipher.decrypt(encrypted_bytes)

    decrypted_text.delete("1.0","end")
    decrypted_text.insert("1.0", decrypted.decode())

# GUI
root = tk.Tk()
root.title("RSA Encryption & Decryption")
root.geometry("600x500")

tk.Label(root, text="Enter Message").pack()

input_text = tk.Text(root, height=5, width=60)
input_text.pack()

tk.Button(root, text="Encrypt", command=encrypt_message).pack()

tk.Label(root, text="Encrypted Text").pack()

cipher_text = tk.Text(root, height=5, width=60)
cipher_text.pack()

tk.Button(root, text="Decrypt", command=decrypt_message).pack()

tk.Label(root, text="Decrypted Message").pack()

decrypted_text = tk.Text(root, height=5, width=60)
decrypted_text.pack()

root.mainloop()