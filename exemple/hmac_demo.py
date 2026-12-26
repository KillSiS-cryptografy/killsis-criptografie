import hashlib
import hmac
import secrets


def semneaza(cheie, mesaj):
    return hmac.new(cheie, mesaj.encode(), hashlib.sha256).hexdigest()


def verifica(cheie, mesaj, semnatura):
    asteptata = semneaza(cheie, mesaj)
    return hmac.compare_digest(asteptata, semnatura)


def main():
    cheie = secrets.token_bytes(32)
    mesaj = "transfer 100 lei catre Ana"
    semnatura = semneaza(cheie, mesaj)
    print("HMAC dovedeste doua lucruri: mesajul nu a fost schimbat")
    print("si a fost trimis de cineva care are cheia secreta.")
    print()
    print("Mesaj:", mesaj)
    print("Semnatura HMAC:", semnatura)
    print("Verificare mesaj original:", verifica(cheie, mesaj, semnatura))
    print()
    mesaj_modificat = "transfer 900 lei catre Ana"
    print("Un atacator schimba suma, dar nu are cheia,")
    print("deci nu poate face o semnatura valida pentru noul mesaj.")
    print("Mesaj modificat:", mesaj_modificat)
    print("Verificare cu semnatura veche:",
          verifica(cheie, mesaj_modificat, semnatura))
    print()
    print("HMAC nu ascunde mesajul. Daca vrei si secret,")
    print("foloseste criptare autentificata, de exemplu AES-GCM.")


if __name__ == "__main__":
    main()
