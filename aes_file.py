from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from hashlib import sha256
import os



# Membuat Key dari Password
def generate_key(password):
    return sha256(password.encode()).digest()

# Encrypt File
def encrypt_file(input_file, output_file, password):

    if not os.path.exists(input_file):
        print("\n[!] File tidak ditemukan")
        return

    key = generate_key(password)

    with open(input_file, "rb") as file:
        data = file.read()

    iv = get_random_bytes(16)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    encrypted_data = cipher.encrypt(
        pad(data, AES.block_size)
    )

    with open(output_file, "wb") as file:
        file.write(iv + encrypted_data)

    print("\n[+] File berhasil dienkripsi")
    print(f"[+] Disimpan sebagai: {output_file}")


# Decrypt File
def decrypt_file(input_file, output_file, password):

    if not os.path.exists(input_file):
        print("\n[!] File tidak ditemukan")
        return

    key = generate_key(password)

    with open(input_file, "rb") as file:
        file_data = file.read()

    iv = file_data[:16]
    encrypted_data = file_data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)

    try:
        decrypted_data = unpad(
            cipher.decrypt(encrypted_data),
            AES.block_size
        )

        with open(output_file, "wb") as file:
            file.write(decrypted_data)

        print("\n[+] File berhasil didekripsi")
        print(f"[+] Disimpan sebagai: {output_file}")

    except ValueError:
        print("\n[!] Password salah atau file rusak")

def main():

    while True:

        print("\n==============================")
        print("   AES FILE ENCRYPTION ")
        print("==============================")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("\nPilih menu : ")

        if choice == "1":

            input_file = input("Nama file yang akan dienkripsi : ")
            output_file = input("Nama file hasil enkripsi : ")
            password = input("Masukkan password : ")

            encrypt_file(
                input_file,
                output_file,
                password
            )

        elif choice == "2":

            input_file = input("Nama file terenkripsi : ")
            output_file = input("Nama file hasil dekripsi : ")
            password = input("Masukkan password : ")

            decrypt_file(
                input_file,
                output_file,
                password
            )

        elif choice == "3":

            print("\nProgram selesai.")
            break

        else:
            print("\n[!] Pilihan tidak valid")

if __name__ == "__main__":
    main()