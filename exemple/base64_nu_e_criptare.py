import base64


def codeaza(text):
    return base64.b64encode(text.encode()).decode()


def decodeaza(text_codat):
    return base64.b64decode(text_codat.encode()).decode()


def main():
    mesaj = "parola mea secreta"
    codat = codeaza(mesaj)
    print("Mesajul original:", mesaj)
    print("Dupa Base64:", codat)
    print("Pare ascuns, dar nu este criptat deloc.")
    print("Oricine poate decoda, fara nicio cheie:")
    print("Decodat inapoi:", decodeaza(codat))
    print()
    print("Base64 este doar o codare, ca sa poti trimite date binare")
    print("prin locuri care accepta doar text. Nu ofera secret.")
    print("Daca vrei secret, ai nevoie de criptare cu cheie,")
    print("de exemplu AES-GCM, vezi aes_gcm.py.")


if __name__ == "__main__":
    main()
