#!/usr/bin/env python3
"""
Cifrario di Cesare - Tutte le 25 varianti
==========================================
Autore: Bruno Figus
Descrizione: Implementazione del cifrario di Cesare con cifratura,
             decifratura e brute-force su tutti e 25 gli shift possibili.
"""

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def caesar_encrypt(text: str, shift: int) -> str:
    """Cifra il testo con lo shift indicato."""
    shift = shift % 26
    result = []
    for char in text.upper():
        if char in ALPHABET:
            index = (ALPHABET.index(char) + shift) % 26
            result.append(ALPHABET[index])
        else:
            result.append(char)
    return ''.join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    """Decifra il testo con lo shift indicato."""
    return caesar_encrypt(text, -shift)


def brute_force(text: str) -> list[tuple[int, str]]:
    """Restituisce tutte le 25 varianti di decifratura possibili."""
    results = []
    for shift in range(1, 26):
        decrypted = caesar_decrypt(text, shift)
        results.append((shift, decrypted))
    return results


def print_separator(char: str = '─', length: int = 55) -> None:
    print(char * length)


def show_all_variants(text: str) -> None:
    """Stampa tutte le 25 varianti cifrate del testo."""
    print_separator()
    print(f"  TESTO ORIGINALE : {text.upper()}")
    print_separator()
    print(f"  {'SHIFT':<8} {'TESTO CIFRATO'}")
    print_separator()
    for shift in range(1, 26):
        encrypted = caesar_encrypt(text, shift)
        print(f"  ROT-{shift:<4} (+{shift:<2})  {encrypted}")
    print_separator()


def interactive_menu() -> None:
    """Menu interattivo a riga di comando."""
    print("\n" + "=" * 55)
    print("      CIFRARIO DI CESARE — Tutte le 25 varianti")
    print("=" * 55)

    while True:
        print("\n  [1]  Cifra un testo")
        print("  [2]  Decifra un testo (shift noto)")
        print("  [3]  Brute-force (tutti i 25 shift)")
        print("  [4]  Mostra tutte le 25 varianti cifrate")
        print("  [0]  Esci")
        print_separator()

        choice = input("  Scelta: ").strip()

        if choice == '1':
            text = input("\n  Testo da cifrare: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            try:
                shift = int(input("  Shift (1-25): ").strip())
                if not 1 <= shift <= 25:
                    raise ValueError
            except ValueError:
                print("  ⚠  Inserisci un numero intero tra 1 e 25.")
                continue
            encrypted = caesar_encrypt(text, shift)
            print(f"\n  ✔  Testo cifrato (ROT-{shift}): {encrypted}")

        elif choice == '2':
            text = input("\n  Testo cifrato: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            try:
                shift = int(input("  Shift usato per cifrare (1-25): ").strip())
                if not 1 <= shift <= 25:
                    raise ValueError
            except ValueError:
                print("  ⚠  Inserisci un numero intero tra 1 e 25.")
                continue
            decrypted = caesar_decrypt(text, shift)
            print(f"\n  ✔  Testo decifrato (ROT-{shift}): {decrypted}")

        elif choice == '3':
            text = input("\n  Testo da analizzare (brute-force): ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            print()
            print_separator()
            print(f"  BRUTE-FORCE SU: {text.upper()}")
            print_separator()
            print(f"  {'SHIFT':<8} {'RISULTATO'}")
            print_separator()
            for shift, result in brute_force(text):
                print(f"  ROT-{shift:<4} (+{shift:<2})  {result}")
            print_separator()

        elif choice == '4':
            text = input("\n  Testo da cifrare in tutte le varianti: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            print()
            show_all_variants(text)

        elif choice == '0':
            print("\n  Arrivederci!\n")
            break

        else:
            print("  ⚠  Opzione non valida.")


if __name__ == '__main__':
    interactive_menu()
