import hashlib
import importlib.util
import subprocess
import sys
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
FOLDER_EXEMPLE = RADACINA / "exemple"
SCRIPTURI_CU_CRYPTOGRAPHY = {
    "aes_gcm.py",
    "chacha20_poly1305.py",
    "ecb_pinguin.py",
    "nonce_reutilizat.py",
    "x25519_schimb.py",
    "ed25519_semnatura.py",
    "rsa_baza.py",
    "hkdf_demo.py",
}


def are_cryptography():
    return importlib.util.find_spec("cryptography") is not None


def incarca_modul(nume_fisier):
    cale = FOLDER_EXEMPLE / nume_fisier
    specificatie = importlib.util.spec_from_file_location(
        cale.stem, cale)
    modul = importlib.util.module_from_spec(specificatie)
    specificatie.loader.exec_module(modul)
    return modul


def teste_directe():
    trecute = 0
    modul_hash = incarca_modul("hash_si_avalanse.py")
    asteptat = ("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff"
                "61f20015ad")
    assert modul_hash.amprenta_sha256("abc") == asteptat
    assert modul_hash.amprenta_sha256("abc") == hashlib.sha256(
        b"abc").hexdigest()
    trecute += 1
    modul_base64 = incarca_modul("base64_nu_e_criptare.py")
    assert modul_base64.decodeaza(
        modul_base64.codeaza("salut lume")) == "salut lume"
    assert modul_base64.codeaza("salut") == "c2FsdXQ="
    trecute += 1
    modul_hmac = incarca_modul("hmac_demo.py")
    cheie = b"cheie-de-test"
    semnatura = modul_hmac.semneaza(cheie, "mesaj")
    assert modul_hmac.verifica(cheie, "mesaj", semnatura)
    assert not modul_hmac.verifica(cheie, "mesaj schimbat", semnatura)
    assert not modul_hmac.verifica(b"alta-cheie", "mesaj", semnatura)
    trecute += 1
    modul_parole = incarca_modul("parole_pbkdf2.py")
    sare, hash_salvat = modul_parole.fa_hash("parola-test")
    assert modul_parole.verifica_parola("parola-test", sare, hash_salvat)
    assert not modul_parole.verifica_parola("gresita", sare, hash_salvat)
    trecute += 1
    modul_dh = incarca_modul("diffie_hellman_jucarie.py")
    public_ana = modul_dh.cheie_publica(6)
    public_bogdan = modul_dh.cheie_publica(15)
    assert modul_dh.secret_comun(6, public_bogdan) == \
        modul_dh.secret_comun(15, public_ana)
    trecute += 1
    return trecute


def teste_scripturi():
    trecute = 0
    sarite = 0
    scripturi = sorted(FOLDER_EXEMPLE.glob("*.py"))
    assert len(scripturi) == 15, len(scripturi)
    for script in scripturi:
        if script.name in SCRIPTURI_CU_CRYPTOGRAPHY \
                and not are_cryptography():
            print("SARIT, lipseste cryptography:", script.name)
            sarite += 1
            continue
        rezultat = subprocess.run(
            [sys.executable, str(script)],
            capture_output=True, text=True, timeout=120)
        assert rezultat.returncode == 0, (
            script.name, rezultat.returncode, rezultat.stderr)
        assert rezultat.stdout.strip(), script.name
        print("OK:", script.name)
        trecute += 1
    return trecute, sarite


def main():
    if not are_cryptography():
        print("Nota: cryptography nu este instalata, scripturile")
        print("care o folosesc sunt sarite. Instaleaza cu:")
        print("pip install cryptography")
    trecute_directe = teste_directe()
    print("Teste directe trecute:", trecute_directe)
    trecute_scripturi, sarite = teste_scripturi()
    print("Scripturi rulate cu succes:", trecute_scripturi)
    print("Scripturi sarite:", sarite)
    print("Total teste trecute:", trecute_directe + trecute_scripturi)


if __name__ == "__main__":
    main()
