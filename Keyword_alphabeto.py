#!/usr/bin/env python3
"""
Cifrario a Parola Chiave (Keyword Cipher)
==========================================
Autore: Bruno Figus
Descrizione: Cifratura e decifratura tramite alfabeto personalizzato
             costruito a partire da una parola chiave.
"""

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def build_cipher_alphabet(keyword: str) -> str:
    """Costruisce l'alfabeto cifrato dalla parola chiave."""
    keyword = keyword.upper()
    seen = []
    for char in keyword:
        if char in ALPHABET and char not in seen:
            seen.append(char)
    for char in ALPHABET:
        if char not in seen:
            seen.append(char)
    return ''.join(seen)


def keyword_encrypt(text: str, keyword: str) -> str:
    """Cifra il testo usando l'alfabeto della parola chiave."""
    cipher_alpha = build_cipher_alphabet(keyword)
    result = []
    for char in text.upper():
        if char in ALPHABET:
            index = ALPHABET.index(char)
            result.append(cipher_alpha[index])
        else:
            result.append(char)
    return ''.join(result)


def keyword_decrypt(text: str, keyword: str) -> str:
    """Decifra il testo usando l'alfabeto della parola chiave."""
    cipher_alpha = build_cipher_alphabet(keyword)
    result = []
    for char in text.upper():
        if char in cipher_alpha:
            index = cipher_alpha.index(char)
            result.append(ALPHABET[index])
        else:
            result.append(char)
    return ''.join(result)


def show_alphabet_table(keyword: str) -> None:
    """Mostra la tabella di sostituzione."""
    cipher_alpha = build_cipher_alphabet(keyword)
    print()
    print("  Chiaro:  " + ' '.join(ALPHABET))
    print("  Cifrato: " + ' '.join(cipher_alpha))
    print()


def interactive_menu() -> None:
    print("\n" + "=" * 55)
    print("      CIFRARIO A PAROLA CHIAVE")
    print("=" * 55)

    while True:
        print("\n  [1]  Cifra un testo")
        print("  [2]  Decifra un testo")
        print("  [3]  Mostra tabella di sostituzione")
        print("  [0]  Esci")
        print("─" * 55)

        choice = input("  Scelta: ").strip()

        if choice == '1':
            keyword = input("\n  Parola chiave: ").strip()
            if not keyword:
                print("  ⚠  Parola chiave vuota.")
                continue
            text = input("  Testo da cifrare: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            encrypted = keyword_encrypt(text, keyword)
            print(f"\n  ✔  Testo cifrato: {encrypted}")

        elif choice == '2':
            keyword = input("\n  Parola chiave: ").strip()
            if not keyword:
                print("  ⚠  Parola chiave vuota.")
                continue
            text = input("  Testo da decifrare: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            decrypted = keyword_decrypt(text, keyword)
            print(f"\n  ✔  Testo decifrato: {decrypted}")

        elif choice == '3':
            keyword = input("\n  Parola chiave: ").strip()
            if not keyword:
                print("  ⚠  Parola chiave vuota.")
                continue
            show_alphabet_table(keyword)

        elif choice == '0':
            print("\n  Arrivederci!\n")
            break

        else:
            print("  ⚠  Opzione non valida.")


if __name__ == '__main__':
    interactive_menu()
