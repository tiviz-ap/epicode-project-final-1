# Progetto – Analisi di Vendite in una Catena di Negozi

# Scenario reale

# Una catena di negozi di elettronica vuole analizzare i dati delle vendite per migliorare la gestione e capire l’andamento del mercato. I dati vengono raccolti giornalmente e comprendono informazioni su prodotti, quantità vendute, prezzo, incassi e negozi.

# Si richiede di sviluppare un programma in Python che utilizzi:

# NumPy per elaborazioni numeriche velociPandas per la gestione e analisi di datasetMatplotlib per la visualizzazione dei dati in grafici

# Parte 1 – Dataset di base

# Creare un file CSV chiamato vendite.csv con almeno 30 righe che contenga le seguenti colonne:Data (formato YYYY-MM-DD)Negozio (stringa: es. Milano, Roma, Napoli…)Prodotto (stringa: es. Smartphone, Laptop, TV…)Quantità (intero)Prezzo_unitario (float)

# Esempio riga:
# 2023-09-01, Milano, Smartphone, 5, 499.99

# Parte 2 – Importazione con Pandas

# Importare il file CSV in un DataFrame Pandas e stampare:le prime 5 righe (head())il numero di righe e colonne (shape)le informazioni generali (info())

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("vendite.csv")
print ("\nPrime 5 righe del dataframe:\n",df.head())
print ("\nForma del dataframe:\n",df.shape)
print ("\nInformazioni generali su dataframe:\n")
df.info()

# Parte 3 – Elaborazioni con Pandas

# Aggiungere una colonna Incasso calcolata come Quantità * Prezzo_unitario.
# Calcolare con Pandas:l’incasso totale di tutta la catena
# l’incasso medio per negozio
# i 3 prodotti più venduti (in termini di quantità totale)
# Raggruppare i dati per Negozio e Prodotto e mostrare l’incasso medio.

df["Incasso"] = df["Quantità"]*df["Prezzo_unitario"]
print ("\nIncasso totale: ", df["Incasso"].sum())
print ("\nIncasso medio per negozio:\n",df.groupby("Negozio")["Incasso"].mean())
print ("\nTop 3 prodotti più venduti:\n",df.groupby("Prodotto")["Quantità"].sum().sort_values(ascending=False).head(3))
print ("\nIncasso medio negozio per prodotto\n",df.groupby(["Negozio","Prodotto"])["Incasso"].mean())

# Parte 4 – Uso di NumPy

# Estrarre la colonna Quantità come array NumPy e calcolare:media, minimo, massimo e deviazione standard percentuale di vendite sopra la media

#  Esempio parziale:
# import numpy as np
# q = df["Quantità"].to_numpy()
# media = np.mean(q)
# massimo = np.max(q)

qt = df["Quantità"].to_numpy()
media = np.mean(qt)
minimo = np.min(qt)
massimo = np.max(qt)
deviazione = np.std(qt)
sopra_media = [qt>media]

print ("\nMedia:",media)
print ("Minimo:",minimo)
print ("Massimo:",massimo)
print ("Deviazione standard:",deviazione)

print ("Percentuale di vendite sopra la media:",np.sum(sopra_media) / len(qt) * 100)

# Creare un array NumPy 2D che contenga solo Quantità e Prezzo_unitario e calcolare per ogni riga l’incasso. Confrontare i risultati con la colonna Incasso del DataFrame per verificarne la correttezza.

qt_price=df[["Quantità","Prezzo_unitario"]].to_numpy()

confronto_a = qt_price[:, 0] * qt_price[:,1]
confronto_b = df["Incasso"].to_numpy()

if ((confronto_a == confronto_b).sum() == len(confronto_b)):
    print ("Va tutto a meraviglia")
else:
    print ("Oh Oh qualcosa non quadra")

# Parte 5 – Visualizzazioni con Matplotlib

# Creare i seguenti grafici:
# Grafico a barre: incasso totale per ogni negozio.
# Grafico a torta: percentuale di incassi per ciascun prodotto.
# Grafico a linee: andamento giornaliero degli incassi totali della catena.

# Esempio parziale (grafico a barre):
# import matplotlib.pyplot as plt
# df.groupby("Negozio")["Incasso"].sum().plot(kind="bar")
# plt.show()

df.groupby("Negozio")["Incasso"].sum().plot(kind="bar")
plt.title("incasso totale per ogni negozio")
plt.show()

df.groupby("Prodotto")["Incasso"].sum().plot(kind="pie",autopct="%1.1f%%")
plt.title("percentuale di incassi per ciascun prodotto")
plt.show()

df["Data"] = pd.to_datetime(df["Data"])
df.groupby("Data")["Incasso"].sum().plot(kind="line")
plt.title("andamento giornaliero degli incassi totali della catena")
plt.show()

# Parte 6 – Analisi Avanzata

# Creare una nuova colonna Categoria che raggruppi i prodotti in grandi famiglie (es. Smartphone e Laptop → Informatica, TV → Elettrodomestici).
# Calcolare per ogni categoria:incasso totale quantità media venduta
# Salvare il DataFrame aggiornato con le nuove colonne in un nuovo file vendite_analizzate.csv.

famiglie = {
    "Smartphone":"Informatica",
    "Tablet":"Informatica",
    "TV":"Elettrodomestici",
    "Cuffie":"Accessori",
    "Laptop":"Informatica"
}

df["Famiglia"] = df["Prodotto"].map(famiglie)

incasso_per_famiglia = df.groupby("Famiglia")["Incasso"].sum()
quantita_media_famiglia = df.groupby("Famiglia")["Quantità"].mean()

print("\nIncasso totale per famiglia:\n", incasso_per_famiglia)
print("\nQuantità media venduta per famiglia:\n", quantita_media_famiglia)

df.to_csv("vendite_analizzate.csv")

# Parte 7 – Estensioni (per i più bravi)

# Creare un grafico combinato: incasso medio per categoria (grafico a barre) + linea della quantità media venduta.
# Creare una funzione top_n_prodotti(n) che restituisca i n prodotti più venduti in termini di incasso totale.

fig, (ax1,ax2) = plt.subplots(1,2)

df.groupby("Famiglia")["Incasso"].sum().plot(kind="bar",ax=ax1)
df.groupby("Famiglia")["Quantità"].mean().plot(kind="line",ax=ax2)
plt.title ("incasso medio per categoria +  quantità media venduta")
plt.show()

def top_n_prodotti(df, n=3):
    return df.groupby("Prodotto")["Incasso"].sum().sort_values(ascending=False).head(n)

print("\nTop prodotti venduti:\n", top_n_prodotti(df))

