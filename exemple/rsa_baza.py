import sys

try:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import padding, rsa
    are_cryptography = True
except ImportError:
    are_cryptography = False


def main():
    if not are_cryptography:
        print("Lipseste biblioteca cryptography.")
        print("Instaleaza cu: pip install cryptography")
        sys.exit(1)
    print("RSA este vechi, mare si lent fata de X25519 si Ed25519,")
    print("dar inca il intalnesti peste tot. Chei de 2048 de biti")
    print("sunt minimul acceptat azi.")
    print()
    print("Generez o pereche de chei RSA, dureaza putin...")
    cheie_privata = rsa.generate_private_key(
        public_exponent=65537, key_size=2048)
    cheie_publica = cheie_privata.public_key()
    print("Cheie generata. Marime:", cheie_privata.key_size, "biti")
    print()
    mesaj = b"secret mic"
    cifrat = cheie_publica.encrypt(
        mesaj,
        padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None))
    print("Criptare cu cheia publica, decriptare cu cea privata.")
    print("RSA poate cripta doar mesaje mici, de aceea in practica")
    print("criptezi cu AES si protejezi cheia AES cu RSA.")
    print("Text cifrat (hex, inceput):", cifrat.hex()[:64], "...")
    decriptat = cheie_privata.decrypt(
        cifrat,
        padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None))
    print("Decriptat:", decriptat.decode())
    print()
    document = b"contract important"
    semnatura = cheie_privata.sign(
        document,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256())
    print("Semnare cu cheia privata, verificare cu cea publica.")
    print("Semnatura PSS (hex, inceput):", semnatura.hex()[:64], "...")
    try:
        cheie_publica.verify(
            semnatura, document,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                        salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256())
        print("Verificare semnatura: valida")
    except Exception:
        print("Verificare semnatura: invalida, ceva e gresit")
    print()
    print("Pentru proiecte noi, prefera X25519 si Ed25519:")
    print("chei mult mai mici si mult mai rapide.")


if __name__ == "__main__":
    main()
