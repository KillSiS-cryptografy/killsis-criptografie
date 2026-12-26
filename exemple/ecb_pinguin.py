import os
import sys

try:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    are_cryptography = True
except ImportError:
    are_cryptography = False


def blocuri(date):
    return [date[i:i + 16] for i in range(0, len(date), 16)]


def arata(nume, cifrat):
    print(nume)
    for bloc in blocuri(cifrat):
        print("  ", bloc.hex())
    print("   blocuri distincte:", len(set(blocuri(cifrat))),
          "din", len(blocuri(cifrat)))
    print()


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    cheie = os.urandom(32)
    bloc_repetat = b"pinguin negru!!!"
    text = bloc_repetat * 6
    print("Imagineaza-ti un pinguin: mult alb, mult negru,")
    print("aceleasi zone repetate. Daca blocurile identice din")
    print("text dau blocuri identice in cifrat, forma se vede.")
    print("Aici textul este acelasi bloc de 16 octeti, repetat:")
    print(text)
    print()
    cifru_ecb = Cipher(algorithms.AES(cheie), modes.ECB())
    criptor = cifru_ecb.encryptor()
    cifrat_ecb = criptor.update(text) + criptor.finalize()
    arata("ECB: acelasi bloc da mereu acelasi cifrat, tiparul se vede:",
          cifrat_ecb)
    iv = os.urandom(16)
    cifru_cbc = Cipher(algorithms.AES(cheie), modes.CBC(iv))
    criptor = cifru_cbc.encryptor()
    cifrat_cbc = criptor.update(text) + criptor.finalize()
    arata("CBC: fiecare bloc depinde de cel dinainte, fara tipar:",
          cifrat_cbc)
    cifru_ctr = Cipher(algorithms.AES(cheie), modes.CTR(iv))
    criptor = cifru_ctr.encryptor()
    cifrat_ctr = criptor.update(text) + criptor.finalize()
    arata("CTR: flux de cheie diferit la fiecare pozitie, fara tipar:",
          cifrat_ctr)
    nonce = os.urandom(12)
    cifrat_gcm = AESGCM(cheie).encrypt(nonce, text, None)
    arata("AES-GCM: fara tipar si cu autentificare in plus:",
          cifrat_gcm[:len(text)])
    print("Concluzie: nu folosi ECB niciodata pentru date reale.")
    print("Foloseste AES-GCM sau ChaCha20-Poly1305.")


if __name__ == "__main__":
    main()
