# CyberSecurity Encryption Project 🔐

## Overview
This project demonstrates the implementation of **AES (symmetric)** and **RSA (asymmetric)** encryption algorithms, focusing on **data confidentiality, integrity, and authenticity** in a simulated corporate network environment.  
It also includes a comprehensive analysis of network vulnerabilities and security strategies following the **CIA triad principles** (Confidentiality, Integrity, Availability).

---

## 📁 Folder Structure
```
CyberSecurity-Encryption-Project/
│
├── README.md                     ← You are here
├── docs/
│   ├── Project_Explanation.pdf     ← Full report
│   ├── diagrams/                   ← Network and attack tree images
│   └── references.txt
│
├── implementation/
│   ├── AES/
│   │   ├── aes.py
│   │   ├── test_crypto.py
│   │   ├── pseudocode.txt
│   │   ├── documento.txt
│   │   ├── encrypted.bin
│   │   ├── encrypted_ocb.bin
│   │   ├── decrypted_file.txt
│   │   ├── aes.txt
│   │   └── requirements.txt
│   │
│   ├── RSA/
│   │   ├── rsa.py
│   │   ├── encrypted_data.bin
│   │   ├── private.pem
│   │   ├── public.pem
│   │   ├── requirements.txt
│   │   └── pseudocode.txt
│
└── .gitignore
```

---

## ⚙️ Requirements
- Python 3.10 or higher  
- [PyCryptodome](https://pycryptodome.readthedocs.io/en/latest/) library  

Install dependencies with:
```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Project

### AES Encryption
To run the AES implementation:
```bash
cd implementation/AES
python aes.py
```

- Uses AES in OCB mode for combined encryption and authentication.
- Derives the encryption key from a user password using PBKDF2 + SHA-256.
- The encrypted file stores the sequence: `salt | tag | nonce | ciphertext`.

### RSA Encryption
To run the RSA implementation:
```bash
cd implementation/RSA
python rsa.py
```

- Uses RSA key pairs (public/private) generated with PyCryptodome.
- Private key protected with password (`scryptAndAES128-CBC` parameter).
- Uses PKCS1_OAEP padding for secure encryption/decryption.

---

## 🧠 Conceptual Summary

### AES (Advanced Encryption Standard)
- Symmetric encryption using a single key for both encryption and decryption.
- Fast and efficient for large data volumes.
- Implemented in **OCB mode** for built-in authentication.

### RSA (Rivest–Shamir–Adleman)
- Asymmetric encryption using a key pair (public/private).
- Secure for communication and key exchange.
- Implemented using **PKCS1_OAEP** padding for modern security standards.

---

## 📘 Documentation
Full technical documentation and theoretical analysis are available in:
👉 [`docs/Project_Explanation.md`](docs/Project_Explanation.md)

This includes:
- Network architecture and vulnerability analysis  
- Security control measures  
- Cryptographic implementation details (AES & RSA)  
- Reflection and conclusions  

---

## 🧾 References
- Stallings, W., & Brown, L. (2024). *Computer Security: Principles and Practice* (5th Edition, Global Edition). Pearson.  
- [NIST AES Standard (FIPS 197)](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.197-upd1.pdf)  
- [RFC 8017 – PKCS #1: RSA Cryptography Standard](https://www.rfc-editor.org/rfc/pdfrfc/rfc8017.txt.pdf)  
- [PyCryptodome Documentation – AES Example](https://pycryptodome.readthedocs.io/en/latest/src/examples.html#encrypt-data-with-aes)  
- [PyCryptodome Documentation – RSA Example](https://pycryptodome.readthedocs.io/en/latest/src/examples.html#encrypt-and-decrypt-with-rsa)

---

## 🛡️ License
This project is licensed under the **MIT License** – you are free to use, modify, and distribute it with attribution.

---

## ✨ Author
**Gonçalo Larsen**  
Computer Engineer  
GitHub: [https://github.com/yourusername](https://github.com/yourusername)

---
