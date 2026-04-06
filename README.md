🔐 crypto-tools
Suite di strumenti crittografici didattici sviluppati in Python.

Progetto nato durante il percorso di studio in "cybersecurity, penetration testing e crittografia",
con esercitazioni pratiche su cryptohack.org.

🛠️ Strumenti inclusi
1. caesar_cipher.py — Cifrario di Cesare
Cifratura e decifratura con tutti i 25 shift possibili (ROT-1 → ROT-25).
Include modalità brute-force per analizzare testi cifrati con shift sconosciuto.

2. keyword_cipher.py — Cifrario a Parola Chiave
Sostituisce l'alfabeto standard con uno costruito a partire da una parola chiave.
Mostra la tabella di sostituzione lettera per lettera.

3. vigenere_cipher.py — Cifrario di Vigenère
Cifratura polialfabetica: ogni lettera viene shiftata di un valore diverso
determinato dalla lettera corrispondente della chiave, che si ripete ciclicamente.

4. frequency_analysis.py — Analisi delle Frequenze
Tool di crittoanalisi che analizza la distribuzione delle lettere in un testo cifrato
e suggerisce i possibili shift, confrontando le frequenze con quelle della lingua italiana.
Supporta anche l'analisi per strati del Vigenère (metodo Kasiski).

5. multitool_crittografico.py — Multitool ASCII / HEX / Base64 / XOR
Conversioni rapide tra formati usati comunemente in CTF e penetration testing:
    • ASCII ↔ Testo
    • HEX ↔ Testo
    • Base64 ↔ Testo
    • Cifratura/decifratura XOR con chiave decimale

🚀 Utilizzo
Tutti gli script sono autonomi e si avviano da terminale:
python3 caesar_cipher.py
python3 keyword_cipher.py
python3 vigenere_cipher.py
python3 frequency_analysis.py
python3 multitool_crittografico.py

Nessuna dipendenza esterna — solo librerie standard Python.

🎯 Obiettivo del progetto
Comprendere i fondamenti della crittografia classica attraverso l'implementazione pratica, 
con un occhio alla crittoanalisi: non solo cifrare, ma anche imparare a rompere i cifrari.

Alcuni script sono stati sviluppati in collaborazione con AI (Claude di Anthropic),
con focus sulla comprensione del codice e dei concetti sottostanti,
più che sulla scrittura autonoma da zero.

👤 Autore
Bruno Figus
LinkedIn · Siliqua (CA), Sardegna
