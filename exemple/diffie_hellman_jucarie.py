NUMAR_PRIM = 23
GENERATOR = 5


def cheie_publica(secret_privat):
    return pow(GENERATOR, secret_privat, NUMAR_PRIM)


def secret_comun(secret_privat, cheie_publica_celalalt):
    return pow(cheie_publica_celalalt, secret_privat, NUMAR_PRIM)


def main():
    print("Analogia cu vopsea: Ana si Bogdan au o culoare comuna")
    print("publica. Fiecare amesteca in secret propria culoare")
    print("privata si trimite amestecul. Apoi fiecare adauga")
    print("culoarea sa privata la amestecul primit. Amandoi ajung")
    print("la aceeasi culoare finala, dar cine priveste nu poate")
    print("desface amestecurile inapoi in culorile private.")
    print()
    secret_ana = 6
    secret_bogdan = 15
    public_ana = cheie_publica(secret_ana)
    public_bogdan = cheie_publica(secret_bogdan)
    print("Numere publice, stiute de toata lumea:")
    print("numar prim p =", NUMAR_PRIM, " generator g =", GENERATOR)
    print("Ana trimite public:", public_ana)
    print("Bogdan trimite public:", public_bogdan)
    print()
    comun_ana = secret_comun(secret_ana, public_bogdan)
    comun_bogdan = secret_comun(secret_bogdan, public_ana)
    print("Secretul calculat de Ana:", comun_ana)
    print("Secretul calculat de Bogdan:", comun_bogdan)
    print("Sunt egale:", comun_ana == comun_bogdan)
    print()
    print("ATENTIE: numerele sunt de jucarie, ca sa se vada ideea.")
    print("Cu p asa mic, oricine sparge secretul prin incercari.")
    print("In realitate se foloseste X25519, vezi x25519_schimb.py,")
    print("iar secretul comun se trece prin HKDF inainte de folosire.")


if __name__ == "__main__":
    main()
