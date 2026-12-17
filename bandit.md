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

## Livello 4 → 5
- Obiettivo: trovare l'unico file leggibile nella cartella inhere
- Comandi usati: ls, file ./*, cat ./-fileXX
- Cosa ho imparato: file riconosce il tipo di contenuto (ASCII text vs data). cat -A rende visibili i caratteri non stampabili ma non dice da quale file provengono; reset ripulisce il terminale. Soluzioni possibili:
  - file ./* (poi | grep ASCII)
  - grep -l -I . ./* (solo file con testo)
  - grep -hI . ./* (solo contenuto dei file di testo)

### grep
- Cerca un testo (o pattern) dentro i file e stampa le righe che lo contengono
- Forma base: grep "testo" file
- Opzioni usate finora:
  - -I ignora i file binari
  - -h non mostra il nome del file davanti alle righe
  - -l stampa solo il nome dei file che contengono il testo
- Il pattern "." corrisponde a qualsiasi carattere, quindi grep . stampa tutte le righe non vuote
- Con più file (./*) grep mette davanti a ogni riga il nome del file, a meno di usare -h
- In pipe filtra l'output di un altro comando: file ./* | grep ASCII

## Livello 5 → 6
- Obiettivo: trovare un file sotto inhere che sia leggibile, di 1033 byte e non eseguibile
- Comandi usati: ls, cd inhere, find . -type f -size 1033c ! -executable, cat ./percorso/file
- Cosa ho imparato: find è già ricorsivo e filtra da solo per proprietà (-type f file, -size 1033c byte, ! -executable nega il test). Senza la c finale -size conta in blocchi da 512 byte. Soluzioni possibili:
  - find . -type f -size 1033c ! -executable | xargs cat
  - cat $(find . -type f -size 1033c ! -executable)

## Livello 6 → 7
- Obiettivo: trovare nel server un file di proprietà di bandit7, gruppo bandit6, di 33 byte
- Comandi usati: find / -user bandit7 -group bandit6 -size 33c 2>/dev/null, cat percorso/file
- Cosa ho imparato: find / cerca in tutto il sistema, ma produce molti "Permission denied" su stderr. 2>/dev/null scarta lo stderr (canale 2) e lascia i risultati (stdout, canale 1).

## Livello 7 → 8
- Obiettivo: trovare in data.txt la password accanto alla parola "millionth"
- Comandi usati: ls, grep millionth data.txt
- Cosa ho imparato: grep legge direttamente i file, quindi cat | grep è superfluo. Il file ha due colonne separate da tab: parola e password. Soluzioni possibili:
  - grep millionth data.txt
  - grep millionth data.txt | cut -f2 (solo la password)

## Livello 8 → 9
- Obiettivo: trovare in data.txt l'unica riga che compare una sola volta
- Comandi usati: ls, head data.txt, sort data.txt | uniq -u
- Cosa ho imparato: uniq confronta solo righe adiacenti, quindi va usato dopo sort, che le mette vicine. uniq -u stampa solo le righe uniche; sort -u invece elimina i doppioni ma lascia una copia di ognuno. head permette di dare un'occhiata al file senza stamparlo tutto.

## Livello 9 → 10
- Obiettivo: trovare la password in `data.txt`, un file binario, tra le poche stringhe leggibili, quella preceduta da diversi `=`.
- Comandi usati:
  - `strings data.txt | grep ==`
- Cosa ho imparato: `strings` estrae le parti leggibili da un file binario, dove `grep` da solo non basta. Collegarlo a `grep` con una pipe permette di filtrare solo le righe che mi interessano. In alternativa `grep -a` tratta il binario come testo, ma l'output è più sporco.

## Livello 10 → 11
- Obiettivo: la password è in `data.txt`, che contiene dati codificati in base64.
- Comandi usati:
  - `head data.txt`
  - `base64 -d data.txt`
- Cosa ho imparato: base64 è una codifica, non una cifratura, e si riconosce spesso dai `=` finali. Senza `-d` il comando codifica di nuovo invece di decodificare.

### Scheda: base64
- Cos'è: codifica che rappresenta dati qualsiasi usando solo 64 caratteri (`A-Z`, `a-z`, `0-9`, `+`, `/`).
- Non è cifratura: nessuna chiave, chiunque può decodificarla.
- A cosa serve: trasportare dati binari in contesti solo testo (email, JSON, URL).
- Come si riconosce: stringa di soli caratteri alfanumerici, `+` e `/`, spesso con `=` o `==` finali (riempimento).
- Costo: 3 byte diventano 4 caratteri, circa +33% di dimensione.
- Comandi:
  - `base64 file` codifica
  - `base64 -d file` decodifica

## Livello 11 → 12
- Obiettivo: la password è in `data.txt`, cifrata con ROT13 (ogni lettera spostata di 13 posizioni).
- Comandi usati:
  - `head data.txt`
  - `tr 'N-ZA-Mn-za-m' 'A-Za-z' < data.txt`
- Cosa ho imparato: `tr` sostituisce i caratteri uno a uno tra due insiemi e legge solo da stdin, quindi il file va passato con `<`. Nel ROT13 maiuscole e minuscole si ruotano a parte, e cifrare e decifrare sono la stessa operazione.

### Scheda: tr
- Cosa fa: sostituisce o cancella caratteri, uno alla volta (non lavora su parole o stringhe intere).
- Sintassi: `tr INSIEME1 INSIEME2 < file` oppure `comando | tr INSIEME1 INSIEME2`
- Legge solo da stdin: non accetta nomi di file come argomenti, quindi serve `<` o una pipe.
- Come funziona: il carattere in posizione n di INSIEME1 diventa quello in posizione n di INSIEME2.
- Intervalli: `a-z`, `A-Z`, `0-9`. Devono essere in ordine crescente nella tabella dei caratteri.
- Opzioni utili:
  - `-d` cancella i caratteri dell'insieme
  - `-s` comprime le ripetizioni in un solo carattere
  - `-c` usa il complementare (tutto ciò che non è nell'insieme)
- Esempi:
  - `echo "ciao" | tr a-z A-Z` → `CIAO`
  - `tr -d '0-9' < file` cancella tutte le cifre
  - `tr -s ' ' < file` riduce gli spazi multipli a uno

## Livello 12 → 13
- Obiettivo: la password è in `data.txt`, un hexdump di un file compresso più volte. Va decompresso strato dopo strato fino a trovare il testo.
- Comandi usati:
  - `mktemp -d`
  - `cp data.txt /tmp/<cartella>`
  - `xxd -r data.txt > data2`
  - `file <file>`
  - `mv <file> <file>.gz`
  - `gzip -d <file>.gz`
  - `bzip2 -d <file>`
  - `tar -x -f <file>`
- Cosa ho imparato: lavorare in una cartella temporanea con `mktemp -d` perché la home non è scrivibile. `xxd -r` si usa una sola volta, per passare da hexdump a binario. Il ciclo è sempre lo stesso: `file` per capire il formato, strumento giusto, `file` di nuovo sul risultato. `gzip -d` vuole l'estensione `.gz`, mentre `bzip2 -d` e `tar -x` no. Senza `-d`, `gzip` comprime invece di decomprimere. I file binari non vanno stampati con `cat`/`head`.
- Alternativa: `zcat file` (gzip) e `bzcat file` (bzip2) decomprimono senza bisogno di rinominare, perché leggono i dati e ignorano l'estensione. L'output va rediretto con `>`.
