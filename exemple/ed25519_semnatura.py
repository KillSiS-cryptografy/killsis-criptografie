import sys

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey)
    are_cryptography = True
except ImportError:
    are_cryptography = False


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    print("Semnatura digitala dovedeste cine a scris mesajul")
    print("si ca mesajul nu a fost schimbat pe drum.")
    print("Cheia privata semneaza, cheia publica verifica.")
    print()
    cheie_privata = Ed25519PrivateKey.generate()
    cheie_publica = cheie_privata.public_key()
    mesaj = b"Eu, Ana, aprob acest document."
    semnatura = cheie_privata.sign(mesaj)
    print("Mesaj:", mesaj.decode())
    print("Semnatura Ed25519 (hex):", semnatura.hex())
    print()
    try:
        cheie_publica.verify(semnatura, mesaj)
        print("Verificare mesaj original: valida")
    except InvalidSignature:
        print("Verificare mesaj original: invalida, ceva e gresit")
    mesaj_modificat = b"Eu, Ana, aprob alt document."
    try:
        cheie_publica.verify(semnatura, mesaj_modificat)
        print("Verificare mesaj modificat: valida, asta nu trebuia")
    except InvalidSignature:
        print("Verificare mesaj modificat: invalida, cum trebuie")
    print()
    print("Oricine are cheia publica poate verifica, dar numai")
    print("cine are cheia privata poate semna. Tine-o secreta.")


if __name__ == "__main__":
    main()
