with open("auth.log") as f:
	conteggio = {}
	for riga in f:
		if "Failed password" in riga :
			parole = riga.split()
			i = parole.index("from")
			indirizzo_ip = parole[i+1]
			conteggio[indirizzo_ip] = conteggio.get(indirizzo_ip, 0) + 1
	ordinati = sorted(conteggio.items(), key=lambda coppia: coppia[1], reverse=True)
	for indirizzo, n in ordinati:
		print(indirizzo, n)
