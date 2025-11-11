import sys
from getpass import getpass
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256

# Parâmetros KDF
SALT_SIZE = 16
KEY_LEN = 16             # para 128 bits 
PBKDF2_ITERATIONS = 200_000

# Deriva uma chave AES a partir da password e salt usando PBKDF2-SHA256.
def derive_key_from_password(password: str, salt: bytes) -> bytes:
    
    return PBKDF2(password, salt, dkLen=KEY_LEN, count=PBKDF2_ITERATIONS, hmac_hash_module=SHA256)

def encrypt_file(password: str, input_filename: str, out_filename: str = "encrypted.bin"):
    # lê o ficheiro original
    with open(input_filename, "rb") as f:
        plaintext_bytes = f.read()

    # gera salt e deriva a chave
    salt = get_random_bytes(SALT_SIZE)
    aes_key = derive_key_from_password(password, salt)

    # cria cifra AES-OCB
    cipher = AES.new(aes_key, AES.MODE_OCB)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext_bytes)

    # guarda: salt | tag | nonce | ciphertext
    with open(out_filename, "wb") as f:
        f.write(salt)
        f.write(tag)
        f.write(cipher.nonce)
        f.write(ciphertext)

    print(f"Ficheiro encriptado guardado em '{out_filename}'.")

def decrypt_file(password: str, in_filename: str, out_filename: str = "decrypted_file"):
    # lê ficheiro encriptado
    with open(in_filename, "rb") as f:
        salt = f.read(SALT_SIZE)
        if len(salt) != SALT_SIZE:
            raise ValueError("Ficheiro inválido ou corrompido (salt).")
        tag = f.read(16)
        nonce = f.read(15)
        ciphertext = f.read()

    # deriva a chave
    aes_key = derive_key_from_password(password, salt)

    # cria cifra com nonce
    cipher = AES.new(aes_key, AES.MODE_OCB, nonce=nonce)
    try:
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    except ValueError:
        print("Falha: password errada ou ficheiro corrompido.")
        sys.exit(1)

    # escreve ficheiro desencriptado
    with open(out_filename, "wb") as f:
        f.write(plaintext)

    print(f"Ficheiro desencriptado guardado em '{out_filename}'.")

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("encrypt", "decrypt"):
        print("Uso: python aes.py [encrypt|decrypt] <ficheiro>")
        sys.exit(1)

    action = sys.argv[1]
    filename = sys.argv[2]

    if action == "encrypt":
        password = getpass("Introduza a password para derivar a chave: ")
        password_confirm = getpass("Confirme a password: ")
        if password != password_confirm:
            print("Passwords não coincidem.")
            sys.exit(1)

        encrypt_file(password, input_filename=filename, out_filename="encrypted.bin")

    else:  # decrypt
        password = getpass("Introduza a password para desencriptar: ")
        decrypt_file(password, in_filename=filename, out_filename="decrypted_file")

if __name__ == "__main__":
    main()