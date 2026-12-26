import hashlib
import hmac
import secrets

ITERATII = 200000


def fa_hash(parola, sare=None):
    if sare is None:
        sare = secrets.token_bytes(16)
    hash_parola = hashlib.pbkdf2_hmac(
        "sha256", parola.encode(), sare, ITERATII)
    return sare, hash_parola


def verifica_parola(parola, sare, hash_salvat):
    _, hash_calculat = fa_hash(parola, sare)
    return hmac.compare_digest(hash_calculat, hash_salvat)


def main():
    parola = "parola-mea-grea-123"
    sare, hash_salvat = fa_hash(parola)
    print("Parolele nu se salveaza niciodata in clar in baza de date.")
    print("Se salveaza un hash lent, cu o sare aleatorie unica.")
    print()
    print("Sare (hex):", sare.hex())
    print("Hash PBKDF2 (hex):", hash_salvat.hex())
    print("Iteratii:", ITERATII)
    print()
    print("Parola corecta este acceptata:",
          verifica_parola(parola, sare, hash_salvat))
    print("Parola gresita este respinsa:",
          verifica_parola("alta-parola", sare, hash_salvat))
    print()
    sare_doi, hash_doi = fa_hash(parola)
    print("Aceeasi parola, alta sare, alt hash:")
    print(hash_doi.hex())
    print("Asa nu se vede cine are aceeasi parola ca altcineva.")
    print()
    try:
        import argon2
        print("Argon2 este instalat. Pentru parole noi, Argon2id")
        print("este alegerea moderna recomandata.")
        hasher = argon2.PasswordHasher()
        hash_argon = hasher.hash(parola)
        print("Hash Argon2id:", hash_argon)
        print("Verificare Argon2id:", hasher.verify(hash_argon, parola))
    except ImportError:
        print("Argon2 nu este instalat aici, dar tine minte:")
        print("pentru parole noi, Argon2id este alegerea moderna.")


if __name__ == "__main__":
    main()
