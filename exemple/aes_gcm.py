import os
import sys

try:
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    are_cryptography = True
except ImportError:
    are_cryptography = False


def cripteaza(cheie, mesaj):
    nonce = os.urandom(12)
    cifrat = AESGCM(cheie).encrypt(nonce, mesaj.encode(), None)
    return nonce, cifrat


def decripteaza(cheie, nonce, cifrat):
    return AESGCM(cheie).decrypt(nonce, cifrat, None).decode()


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    cheie = AESGCM.generate_key(bit_length=256)
    mesaj = "mesaj secret pentru tine"
    nonce, cifrat = cripteaza(cheie, mesaj)
    print("AES-GCM cripteaza si in acelasi timp autentifica.")
    print("Adica ascunde mesajul si detecteaza orice modificare.")
    print()
    print("Mesaj original:", mesaj)
    print("Cheie (hex):", cheie.hex())
    print("Nonce (hex):", nonce.hex())
    print("Text cifrat (hex):", cifrat.hex())
    print("Decriptat:", decripteaza(cheie, nonce, cifrat))
    print()
    print("Nonce-ul trebuie sa fie unic pentru fiecare mesaj")
    print("criptat cu aceeasi cheie. Nu il reutiliza niciodata.")
    print()
    cifrat_modificat = bytes([cifrat[0] ^ 1]) + cifrat[1:]
    try:
        decripteaza(cheie, nonce, cifrat_modificat)
        print("Textul modificat a fost acceptat, asta nu trebuia.")
    except InvalidTag:
        print("Text cifrat modificat cu un singur bit: respins.")
    cheie_gresita = AESGCM.generate_key(bit_length=256)
    try:
        decripteaza(cheie_gresita, nonce, cifrat)
        print("Cheia gresita a fost acceptata, asta nu trebuia.")
    except InvalidTag:
        print("Cheie gresita: respins.")


if __name__ == "__main__":
    main()
