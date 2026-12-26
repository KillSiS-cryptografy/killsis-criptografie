import hmac
import time


def masoara(functie, repetari=200000):
    inceput = time.perf_counter()
    for _ in range(repetari):
        functie()
    return time.perf_counter() - inceput


def main():
    token_salvat = "a" * 64
    token_primit = "a" * 63 + "b"
    print("Cand compari secrete, de exemplu token-uri sau hash-uri,")
    print("comparatia obisnuita se opreste la primul caracter")
    print("diferit. Un atacator poate masura timpul de raspuns")
    print("si ghici secretul caracter cu caracter. Se numeste")
    print("atac prin timp, timing attack.")
    print()
    print("Comparatie obisnuita, rezultat:",
          token_salvat == token_primit)
    print("Comparatie in timp constant, rezultat:",
          hmac.compare_digest(token_salvat, token_primit))
    print()
    timp_egal = masoara(lambda: token_salvat == token_primit)
    timp_constant = masoara(
        lambda: hmac.compare_digest(token_salvat, token_primit))
    print("Timp total comparatie obisnuita (secunde):",
          round(timp_egal, 4))
    print("Timp total compare_digest (secunde):    ",
          round(timp_constant, 4))
    print()
    print("Diferenta de timp aici e mica si zgomotoasa, nu te baza")
    print("pe masuratoare. Ideea conteaza: compare_digest parcurge")
    print("tot sirul si timpul nu dezvaluie unde e diferenta.")
    print()
    print("Regula: pentru secrete foloseste mereu")
    print("hmac.compare_digest, niciodata comparatia obisnuita.")


if __name__ == "__main__":
    main()
