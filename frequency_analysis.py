#!/usr/bin/env python3
"""
Analisi delle Frequenze
========================
Autore: Bruno Figus
Descrizione: Analizza la distribuzione delle lettere in un testo cifrato
             per supportare la crittoanalisi di cifrari monoalfabetici
             (Caesar, Keyword) e polialfabetici (Vigenère).
"""

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

# Frequenze medie della lingua italiana (%)
ITALIAN_FREQ = {
    'A': 11.7, 'B': 0.9, 'C': 4.5, 'D': 3.7, 'E': 11.8,
    'F': 1.1, 'G': 1.6, 'H': 1.5, 'I': 10.1, 'J': 0.0,
    'K': 0.0, 'L': 6.5, 'M': 2.5, 'N': 6.9, 'O': 9.8,
    'P': 3.0, 'Q': 0.5, 'R': 6.4, 'S': 5.0, 'T': 5.6,
    'U': 3.0, 'V': 2.1, 'W': 0.0, 'X': 0.0, 'Y': 0.0,
    'Z': 0.5
}


def count_frequencies(text: str) -> dict:
    """Conta le occorrenze di ogni lettera nel testo."""
    text = text.upper()
    counts = {c: 0 for c in ALPHABET}
    total = 0
    for char in text:
        if char in ALPHABET:
            counts[char] += 1
            total += 1
    return counts, total


def analyze(text: str) -> None:
    """Stampa l'analisi completa delle frequenze."""
    counts, total = count_frequencies(text)

    if total == 0:
        print("  ⚠  Nessuna lettera trovata nel testo.")
        return

    # Ordina per frequenza decrescente
    sorted_letters = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    print()
    print("─" * 60)
    print(f"  Lettere analizzate: {total}")
    print("─" * 60)
    print(f"  {'LTR':<6} {'N°':<6} {'% TESTO':<12} {'% ITALIANO':<12} BARRA")
    print("─" * 60)

    for letter, count in sorted_letters:
        if count == 0:
            continue
        pct = (count / total) * 100
        ita = ITALIAN_FREQ[letter]
        bar = '█' * int(pct * 2)
        print(f"  {letter:<6} {count:<6} {pct:<12.1f} {ita:<12.1f} {bar}")

    print("─" * 60)

    # Suggerimento: le 5 lettere più frequenti
    top5 = [l for l, c in sorted_letters[:5] if c > 0]
    print(f"\n  Top 5 lettere nel testo cifrato: {' '.join(top5)}")
    print(f"  Top 5 lettere in italiano:       E A I O N")
    print()
    print("  💡 Se il cifrario è monoalfabetico (Caesar/Keyword):")
    print(f"     Shift più probabili (assumendo corrispondenza con E, A, I):")
    italian_common = ['E', 'A', 'I']
    seen_shifts = []
    for cipher_letter in top5[:3]:
        for ita_letter in italian_common:
            shift_guess = (ALPHABET.index(cipher_letter) - ALPHABET.index(ita_letter)) % 26
            if shift_guess not in seen_shifts and shift_guess != 0:
                seen_shifts.append(shift_guess)
                print(f"     '{cipher_letter}' = '{ita_letter}'  →  shift {shift_guess}")
    print()


def analyze_vigenere_layer(text: str, key_length: int) -> None:
    """Analizza ogni 'strato' del Vigenère separando le lettere per posizione."""
    text_clean = [c for c in text.upper() if c in ALPHABET]
    print()
    print(f"  Analisi Vigenère — lunghezza chiave ipotizzata: {key_length}")
    print("─" * 60)

    for i in range(key_length):
        layer = ''.join(text_clean[j] for j in range(i, len(text_clean), key_length))
        counts, total = count_frequencies(layer)
        if total == 0:
            continue
        top = max(counts.items(), key=lambda x: x[1])
        shift_guess = (ALPHABET.index(top[0]) - ALPHABET.index('E')) % 26
        key_letter = ALPHABET[shift_guess]
        print(f"  Posizione {i+1}: lettera più freq. = '{top[0]}' → shift {shift_guess} → chiave probabile: '{key_letter}'")

    print()


def interactive_menu() -> None:
    print("\n" + "=" * 60)
    print("      ANALISI DELLE FREQUENZE — Crittoanalisi")
    print("=" * 60)

    while True:
        print("\n  [1]  Analisi frequenze (Caesar / Keyword)")
        print("  [2]  Analisi per strati (Vigenère)")
        print("  [0]  Esci")
        print("─" * 60)

        choice = input("  Scelta: ").strip()

        if choice == '1':
            text = input("\n  Testo cifrato: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            analyze(text)

        elif choice == '2':
            text = input("\n  Testo cifrato: ").strip()
            if not text:
                print("  ⚠  Testo vuoto.")
                continue
            try:
                key_length = int(input("  Lunghezza ipotetica della chiave: ").strip())
                if key_length < 1:
                    raise ValueError
            except ValueError:
                print("  ⚠  Inserisci un numero intero positivo.")
                continue
            analyze_vigenere_layer(text, key_length)

        elif choice == '0':
            print("\n  Arrivederci!\n")
            break

        else:
            print("  ⚠  Opzione non valida.")


if __name__ == '__main__':
    interactive_menu()
