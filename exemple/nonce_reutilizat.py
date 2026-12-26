import os
import sys

try:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    are_cryptography = True
except ImportError:
    are_cryptography = False


def xor_date(primul, al_doilea):
    return bytes(a ^ b for a, b in zip(primul, al_doilea))


def cripteaza_ctr(cheie, nonce, text):
    cifru = Cipher(algorithms.AES(cheie), modes.CTR(nonce))
    criptor = cifru.encryptor()
    return criptor.update(text) + criptor.finalize()


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    print("ATENTIE: exemplu GRESIT, doar pentru invatare.")
    print("Nu reutiliza niciodata acelasi nonce cu aceeasi cheie.")
    print()
    cheie = os.urandom(32)
    nonce = os.urandom(16)
    primul_mesaj = b"atacam la rasarit!!"
    al_doilea_mesaj = b"secretul este aici!"
    print("Doua mesaje diferite, aceeasi cheie, acelasi nonce:")
    print("Mesaj 1:", primul_mesaj)
    print("Mesaj 2:", al_doilea_mesaj)
    print()
    cifrat_unu = cripteaza_ctr(cheie, nonce, primul_mesaj)
    cifrat_doi = cripteaza_ctr(cheie, nonce, al_doilea_mesaj)
    print("Cifrat 1 (hex):", cifrat_unu.hex())
    print("Cifrat 2 (hex):", cifrat_doi.hex())
    print()
    print("Pentru ca fluxul de cheie este identic, se anuleaza")
    print("la XOR. Ramane doar XOR-ul dintre cele doua mesaje:")
    xor_mesaje = xor_date(cifrat_unu, cifrat_doi)
    print("Cifrat1 XOR Cifrat2 (hex):", xor_mesaje.hex())
    print("Mesaj1 XOR Mesaj2   (hex):",
          xor_date(primul_mesaj, al_doilea_mesaj).hex())
    print()
    print("Daca atacatorul ghiceste sau cunoaste primul mesaj,")
    print("il afla imediat pe al doilea, fara cheie:")
    recuperat = xor_date(xor_mesaje, primul_mesaj)
    print("Mesaj 2 recuperat:", recuperat)
    print()
    print("De aceea nonce-ul trebuie sa fie unic la fiecare mesaj.")


if __name__ == "__main__":
    main()
