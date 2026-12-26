import hashlib


def amprenta_sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


def biti_diferiti(primul, al_doilea):
    numar_primul = int(primul, 16)
    numar_al_doilea = int(al_doilea, 16)
    return bin(numar_primul ^ numar_al_doilea).count("1")


def main():
    primul = amprenta_sha256("salut")
    al_doilea = amprenta_sha256("salut!")
    print("Hash-ul este o amprenta cu lungime fixa a datelor.")
    print("Din hash nu poti obtine inapoi textul original.")
    print()
    print("sha256 pentru salut :", primul)
    print("sha256 pentru salut!:", al_doilea)
    print()
    print("Am schimbat un singur caracter, dar amprenta")
    print("s-a schimbat complet. Asta se numeste efect de avalansa.")
    print("Biti diferiti din 256:", biti_diferiti(primul, al_doilea))
    print()
    print("Acelasi text da mereu acelasi hash:")
    print(amprenta_sha256("abc"))
    print()
    print("MD5 si SHA1 sunt vechi si sparte, nu le folosi")
    print("pentru securitate. Doar ca exemplu, uite cum arata:")
    print("md5 pentru salut :", hashlib.md5(b"salut").hexdigest())
    print("sha1 pentru salut:", hashlib.sha1(b"salut").hexdigest())
    print("Foloseste SHA-256 sau mai puternic.")


if __name__ == "__main__":
    main()
