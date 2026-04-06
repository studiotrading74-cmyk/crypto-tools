#!/usr/bin/env python3
"""
Cifrario di Vigenère
====================
Autore: Bruno Figus
Descrizione: Cifratura e decifratura tramite chiave a rotazione.
             Ogni lettera del testo viene shiftata di un valore
             diverso, determinato dalla lettera corrispondente della chiave.
"""

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def vigenere_encrypt(text: str, key: str) -> str:
    """Cifra il testo con la chiave Vigenère."""
    key = key.upper()
    key_clean = [c for c in key if c in ALPHABET]
    if not key_clean:
        raise ValueError("La chiave non contiene lettere valide.")
    result = []
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key_clean[key_index % len(key_clean)])
            encrypted_char = ALPHABET[(ALPHABET.index(char) + shift) % 26]
            result.append(encrypted_char)
            key_index += 1
        else:
            result.append(char)
    return ''.join(result)


def vigenere_decrypt(text: str, key: str) -> str:
    """Decifra il testo con la chiave Vigenère."""
    key = key.upper()
    key_clean = [c for c in key if c in ALPHABET]
    if not key_clean:
        raise ValueError("La chiave non contiene lettere valide.")
    result = []
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key_clean[key_index % len(key_clean)])
            decrypted_char = ALPHABET[(ALPHABET.index(char) - shift) % 26]
            result.append(decrypted_char)
            key_index += 1
        else:
            result.append(char)
    return ''.join(result)


def show_encryption_table(text: str, key: str) -> None:
    """Mostra il dettaglio lettera per lettera della cifratura."""
    key = key.upper()
    key_clean = [c for c in key if c in ALPHABET]
    print()
    print(f"  {'CHIARO':<10} {'CHIAVE':<10} {'SHIFT':<10} {'CIFRATO'}")
    print("  " + "─" * 40)
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            k = key_clean[key_index % len(key_clean)]
            shift = ALPHABET.index(k)
            encrypted = ALPHABET[(ALPHABET.index(char) + shift) % 26]
            print(f"  {char:<10} {k:<10} {shift:<10} {encrypted}")
            key_index += 1
    print()


def interactive_menu() -> None:
    print("\n" + "=" * 55)
    print("      CIFRARIO DI VIGENÈRE")
    print("=" * 55)

    while True:
        print("\n  [1]  Cifra un testo")
        print("  [2]  Decifra un testo")
        print("  [3]  Mostra tabella lettera per lettera")
        print("  [0]  Esci")
        print("─" * 55)

        choice = input("  Scelta: ").strip()

        if choice in ('1', '2', '3'):
            key = input("\n  Chiave: ").strip()
            if not key:
                print("  ⚠  Chiave vuota.")
                continue
            text = input("  Testo: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            try:
                if choice == '1':
                    result = vigenere_encrypt(text, key)
                    print(f"\n  ✔  Testo cifrato:   {result}")
                elif choice == '2':
                    result = vigenere_decrypt(text, key)
                    print(f"\n  ✔  Testo decifrato: {result}")
                elif choice == '3':
                    show_encryption_table(text, key)
            except ValueError as e:
                print(f"  ⚠  Errore: {e}")

        elif choice == '0':
            print("\n  Arrivederci!\n")
            break

        else:
            print("  ⚠  Opzione non valida.")


if __name__ == '__main__':
    interactive_menu()
