import sys

try:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric.x25519 import (
        X25519PrivateKey)
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    are_cryptography = True
except ImportError:
    are_cryptography = False


def deriva_cheie(secret_comun):
    hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=None,
                info=b"cheie de sesiune exemplu")
    return hkdf.derive(secret_comun)


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    print("X25519 este Diffie-Hellman modern, pe curbe eliptice.")
    print("Ana si Bogdan isi trimit doar cheile publice si ajung")
    print("la acelasi secret, fara sa il trimita vreodata pe retea.")
    print()
    privat_ana = X25519PrivateKey.generate()
    privat_bogdan = X25519PrivateKey.generate()
    public_ana = privat_ana.public_key()
    public_bogdan = privat_bogdan.public_key()
    secret_ana = privat_ana.exchange(public_bogdan)
    secret_bogdan = privat_bogdan.exchange(public_ana)
    print("Secretul calculat de Ana (hex):   ", secret_ana.hex())
    print("Secretul calculat de Bogdan (hex):", secret_bogdan.hex())
    print("Sunt egale:", secret_ana == secret_bogdan)
    print()
    cheie_ana = deriva_cheie(secret_ana)
    cheie_bogdan = deriva_cheie(secret_bogdan)
    print("Secretul brut nu se foloseste direct ca cheie.")
    print("Se trece prin HKDF si se obtine o cheie curata:")
    print("Cheia Anei (hex):   ", cheie_ana.hex())
    print("Cheia lui Bogdan (hex):", cheie_bogdan.hex())
    print("Sunt egale:", cheie_ana == cheie_bogdan)
    print()
    print("Cu cheia asta pot cripta mesaje cu AES-GCM.")
    print("Atentie: schimbul singur nu dovedeste cine e celalalt,")
    print("de aceea protocoalele reale il combina cu semnaturi.")


if __name__ == "__main__":
    main()
