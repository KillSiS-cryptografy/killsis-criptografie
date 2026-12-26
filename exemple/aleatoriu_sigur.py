import random
import secrets
import string
import uuid


def parola_aleatorie(lungime=16):
    alfabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alfabet) for _ in range(lungime))


def main():
    print("Pentru securitate, aleatoriul trebuie sa fie imprevizibil.")
    print()
    print("random este pentru jocuri si simulari. Este previzibil:")
    random.seed(42)
    print("cu samanta 42, random da mereu:", random.randint(1, 1000000))
    random.seed(42)
    print("cu aceeasi samanta, din nou:  ", random.randint(1, 1000000))
    print("Cine afla samanta poate prezice tot sirul.")
    print()
    print("secrets foloseste aleatoriul sistemului de operare,")
    print("facut special pentru chei, token-uri si parole:")
    print("token hex:", secrets.token_hex(16))
    print("token urlsafe:", secrets.token_urlsafe(16))
    print("numar intre 0 si 99:", secrets.randbelow(100))
    print()
    print("uuid4 este un identificator unic, bun pentru id-uri,")
    print("dar nu il folosi ca secret sau ca parola:")
    print("uuid4:", uuid.uuid4())
    print()
    print("Parola generata cu secrets:")
    print(parola_aleatorie())
    print()
    print("Regula simpla: chei, token-uri, parole si nonce-uri")
    print("se genereaza cu secrets sau os.urandom, niciodata")
    print("cu random.")


if __name__ == "__main__":
    main()
