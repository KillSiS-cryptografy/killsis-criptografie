import os
import sys

try:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    are_cryptography = True
except ImportError:
    are_cryptography = False


def deriva(secret, eticheta, lungime=32):
    hkdf = HKDF(algorithm=hashes.SHA256(), length=lungime,
                salt=None, info=eticheta)
    return hkdf.derive(secret)


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    print("HKDF transforma un secret brut in chei curate,")
    print("gata de folosit. Dintr-un singur secret poti deriva")
    print("mai multe chei diferite, fiecare cu eticheta ei.")
    print()
    secret = os.urandom(32)
    print("Secret de pornire (hex):", secret.hex())
    print()
    cheie_criptare = deriva(secret, b"criptare mesaje")
    cheie_autentificare = deriva(secret, b"autentificare mesaje")
    cheie_sesiune = deriva(secret, b"sesiune", lungime=16)
    print("Cheie de criptare (hex):      ", cheie_criptare.hex())
    print("Cheie de autentificare (hex): ", cheie_autentificare.hex())
    print("Cheie de sesiune, 16 octeti:  ", cheie_sesiune.hex())
    print()
    print("Aceeasi eticheta da mereu aceeasi cheie:")
    print(deriva(secret, b"criptare mesaje").hex())
    print("Egal cu prima:", deriva(secret, b"criptare mesaje")
          == cheie_criptare)
    print()
    print("Etichete diferite dau chei complet diferite, desi")
    print("pornesc din acelasi secret. Asa separi scopurile:")
    print("o cheie pentru criptare, alta pentru autentificare.")


if __name__ == "__main__":
    main()
