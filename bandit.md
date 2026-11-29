## Livello 0
- Obiettivo: collegarsi via SSH al server di gioco
- Comandi usati: ssh -p 2220 -l bandit0 bandit.labs.overthewire.org
- Cosa ho imparato: -p indica la porta, -l username (equivalente a utente@host)

## Livello 0 → 1
- Obiettivo:
- Comandi usati:
- Cosa ho imparato:
- Dove mi sono bloccato:

## Livello 1 → 2
- Obiettivo: leggere la password nel file chiamato "-" nella home
- Comandi usati: ls, cat ./-
- Cosa ho imparato: "-" da solo per molti comandi significa input standard, quindi cat - resta in attesa. Soluzioni possibili:
  - cat ./- (percorso relativo)
  - cat /home/bandit1/- (percorso assoluto)
  - cat "$PWD/-" (cartella corrente + nome del file)
  - cat < - (redirezione della shell)
  - cat -- - non funziona: per cat "-" vale input standard anche dopo -- (fine opzioni)

## Livello 2 → 3
- Obiettivo: leggere la password nel file "--spaces in this filename--" nella home
- Comandi usati: ls, cat "$PWD/--spaces in this filename--", poi ssh bandit3@bandit.labs.overthewire.org -p 2220
- Cosa ho imparato: gli spazi dividono il nome in più argomenti e il -- iniziale sembra un'opzione. Soluzioni possibili:
  - cat "$PWD/--spaces in this filename--" (virgolette + percorso)
  - cat "./--spaces in this filename--" (virgolette + percorso relativo)
  - cat ./--spaces\ in\ this\ filename-- (backslash davanti a ogni spazio)
  - cat -- "--spaces in this filename--" (-- chiude le opzioni; qui funziona)
  - cat < "--spaces in this filename--" (redirezione della shell)
  - cat ./--sp[TAB] (completamento automatico con Tab)
