import os
import sys

try:
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
    are_cryptography = True
except ImportError:
    are_cryptography = False


def cripteaza(cheie, mesaj):
    nonce = os.urandom(12)
    cifrat = ChaCha20Poly1305(cheie).encrypt(nonce, mesaj.encode(), None)
    return nonce, cifrat


def decripteaza(cheie, nonce, cifrat):
    return ChaCha20Poly1305(cheie).decrypt(nonce, cifrat, None).decode()


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    cheie = ChaCha20Poly1305.generate_key()
    mesaj = "salut, asta e secret"
    nonce, cifrat = cripteaza(cheie, mesaj)
    print("ChaCha20-Poly1305 face acelasi lucru ca AES-GCM:")
    print("cripteaza mesajul si detecteaza orice modificare.")
    print("Este foarte rapid mai ales pe telefoane si procesoare")
    print("fara accelerare hardware pentru AES.")
    print()
    print("Mesaj original:", mesaj)
    print("Cheie (hex):", cheie.hex())
    print("Nonce (hex):", nonce.hex())
    print("Text cifrat (hex):", cifrat.hex())
    print("Decriptat:", decripteaza(cheie, nonce, cifrat))
    print()
    print("Ca la AES-GCM, nonce-ul trebuie sa fie unic pentru")
    print("fiecare mesaj criptat cu aceeasi cheie.")
    print()
    cifrat_modificat = bytes([cifrat[0] ^ 1]) + cifrat[1:]
    try:
        decripteaza(cheie, nonce, cifrat_modificat)
        print("Textul modificat a fost acceptat, asta nu trebuia.")
    except InvalidTag:
        print("Text cifrat modificat cu un singur bit: respins.")
    cheie_gresita = ChaCha20Poly1305.generate_key()
    try:
        decripteaza(cheie_gresita, nonce, cifrat)
        print("Cheia gresita a fost acceptata, asta nu trebuia.")
    except InvalidTag:
        print("Cheie gresita: respins.")


if __name__ == "__main__":
    main()
