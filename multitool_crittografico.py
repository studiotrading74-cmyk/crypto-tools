#!/usr/bin/env python3
"""
Multitool Crittografico
========================
Autore: Bruno Figus
Descrizione: Conversioni ASCII, HEX, Base64 e cifratura XOR.
             Sviluppato durante le esercitazioni su cryptohack.org
"""

import base64


def ascii_to_text(raw: str) -> str:
    numeri = [n.strip() for n in raw.split(",")]
    return "".join(chr(int(n)) for n in numeri)


def text_to_ascii(raw: str) -> str:
    return ",".join(str(ord(c)) for c in raw)


def hex_to_text(raw: str) -> str:
    return "".join(chr(n) for n in bytes.fromhex(raw.strip()))


def text_to_hex(raw: str) -> str:
    return raw.encode().hex()


def base64_to_text(raw: str) -> str:
    return base64.b64decode(raw.strip()).decode()


def text_to_base64(raw: str) -> str:
    return base64.b64encode(raw.encode()).decode()


def xor_cipher(raw: str, key: int) -> str:
    return "".join(chr(ord(c) ^ key) for c in raw)


# --- Menu ---

OPERAZIONI = {
    "1": ("ASCII → Testo",    lambda: ascii_to_text(input("  Numeri separati da virgola: "))),
    "2": ("Testo → ASCII",    lambda: text_to_ascii(input("  Testo: "))),
    "3": ("HEX → Testo",      lambda: hex_to_text(input("  Stringa HEX: "))),
    "4": ("Testo → HEX",      lambda: text_to_hex(input("  Testo: "))),
    "5": ("Base64 → Testo",   lambda: base64_to_text(input("  Stringa Base64: "))),
    "6": ("Testo → Base64",   lambda: text_to_base64(input("  Testo: "))),
    "7": ("XOR",              lambda: xor_cipher(
                                  input("  Testo: "),
                                  int(input("  Chiave XOR (numero decimale): "))
                              )),
}


def print_menu() -> None:
    print("\n" + "=" * 50)
    print("      MULTITOOL CRITTOGRAFICO")
    print("=" * 50)
    for key, (label, _) in OPERAZIONI.items():
        print(f"  [{key}]  {label}")
    print("  [0]  Esci")
    print("─" * 50)


def main() -> None:
    while True:
        print_menu()
        scelta = input("  Scelta: ").strip()

        if scelta == "0":
            print("\n  Arrivederci!\n")
            break

        if scelta not in OPERAZIONI:
            print("  ⚠  Opzione non valida.")
            continue

        label, operazione = OPERAZIONI[scelta]
        print(f"\n  [{label}]")
        try:
            risultato = operazione()
            print(f"  ✔  Risultato: {risultato}")
        except ValueError:
            print("  ⚠  Formato non valido. Controlla i dati inseriti.")
        except Exception as e:
            print(f"  ⚠  Errore: {e}")


if __name__ == "__main__":
    main()
