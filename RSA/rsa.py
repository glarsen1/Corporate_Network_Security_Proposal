from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP


def generate_keys(secret_code):
    # Generate a 2048-bit RSA key pair
    key = RSA.generate(2048)
    
    # Export private key protected by password
    encrypted_key = key.export_key(
        passphrase=secret_code, 
        pkcs=8,
        protection="scryptAndAES128-CBC",
        prot_params={'iteration_count': 131072}
    )
    
    with open("private.pem", "wb") as f:
        f.write(encrypted_key)
    
    # Export public key
    public_key = key.publickey().export_key()
    with open("public.pem", "wb") as f:
        f.write(public_key)
    
    print("RSA keys generated successfully!")
    print("Public key:")
    print(public_key.decode())


def encrypt_message(message):
    # Read public key
    recipient_key = RSA.import_key(open("public.pem").read())
    cipher_rsa = PKCS1_OAEP.new(recipient_key)
    
    # Encrypt message (in bytes)
    encrypted_msg = cipher_rsa.encrypt(message.encode('utf-8'))
    
    with open("encrypted_data.bin", "wb") as f:
        f.write(encrypted_msg)
    
    print("Message encrypted successfully!")


def decrypt_message(secret_code):
    # Read private key protected by password
    private_key = RSA.import_key(open("private.pem").read(), passphrase=secret_code)
    cipher_rsa = PKCS1_OAEP.new(private_key)
    
    # Read encrypted message
    with open("encrypted_data.bin", "rb") as f:
        encrypted_msg = f.read()
    
    # Decrypt
    decrypted_msg = cipher_rsa.decrypt(encrypted_msg)
    print("Decrypted message:")
    print(decrypted_msg.decode('utf-8'))


if __name__ == "__main__":
    secret_code = input("Enter a secret code to protect your private key: ")
    generate_keys(secret_code)
    
    msg = input("Enter the message to be encrypted: ")
    encrypt_message(msg)
    
    secret_code_check = input("Enter the secret code to decrypt the message: ")
    decrypt_message(secret_code_check)
