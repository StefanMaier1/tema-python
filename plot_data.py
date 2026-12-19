"""Problema 2 - citirea din data.csv cu pandas și ploturi cu matplotlib.  Rulare: python plot_data.py"""
from pathlib import Path  # pentru a găsi data.csv relativ la acest fișier
import pandas as pd  # citirea și selecția datelor
import matplotlib.pyplot as plt  # desenarea graficelor
from matplotlib.ticker import MaxNLocator  # pentru a forța valori întregi pe axa x

PRENUME = "Stefan-Alexandru"  # toate prenumele, cu cratimă
NUME = "Maier"  # toate numele de familie
X = len(PRENUME)  # X = 16 litere (cratima inclusă) -> câte valori de la început se plotează
Y = len(NUME)  # Y = 5 litere -> câte valori de la sfârșit se plotează

# Tabelul din temă: X % 6 -> (culoare pentru Durata, culoare pentru Puls, marker)
STILURI = {
    0: ("black", "red", "o"),  # negru, roșu, cerc
    1: ("blue", "yellow", "^"),  # albastru, galben, triunghi în sus
    2: ("red", "blue", "*"),  # roșu, albastru, stea
    3: ("orange", "green", "+"),  # oranj, verde, plus
    4: ("orange", "blue", "."),  # oranj, albastru, punct  <- varianta mea (16 % 6 = 4)
    5: ("green", "blue", "D"),  # verde, albastru, diamant
}
CULOARE_DURATA, CULOARE_PULS, MARKER = STILURI[X % 6]  # despachetăm rândul care ne corespunde

df = pd.read_csv(Path(__file__).parent / "data.csv")  # DataFrame cu coloanele Durata, Puls, MaxPuls, Calorii


def traseaza(date, coloane, titlu, stiluri=None):
    """Deschide o figură și desenează câte o linie pentru fiecare coloană din `coloane`."""
    plt.figure()  # figură nouă, ca fiecare grafic să aibă fereastra lui
    for col in coloane:  # parcurgem coloanele cerute
        serie = date[col].dropna()  # sărim peste valorile lipsă (în Calorii lipsesc 5 valori)
        culoare, marker = stiluri[col] if stiluri else (None, None)  # culori/markeri doar dacă au fost dați
        plt.plot(serie.index, serie.values, color=culoare, marker=marker, markersize=10, label=col)  # x = indexul rândului, y = valoarea
    plt.title(titlu)  # titlul graficului
    plt.xlabel("Index rând")  # axa x
    plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))  # indexul rândului e întreg, fără ticks de tip 164.5
    plt.ylabel("Valoare")  # axa y
    plt.legend()  # legenda cu numele coloanelor
    plt.grid(True)  # grilă pentru citire mai ușoară


traseaza(df, ["Durata", "Puls", "MaxPuls", "Calorii"], "Toate valorile (toate coloanele)")  # 1) toate valorile, toate coloanele
traseaza(df.head(X), ["Durata", "Puls", "Calorii"], f"Primele {X} valori",{"Durata":("black","o"),"Puls":("red","d"),"Calorii":("yellow","^")})  # 2) primele X valori, fără MaxPuls
traseaza(
    df.tail(Y),  # 3) ultimele Y valori
    ["Durata", "Puls"],  # doar Durata și Puls
    f"Ultimele {Y} valori",  # titlu
    {"Durata": (CULOARE_DURATA, MARKER), "Puls": (CULOARE_PULS, MARKER)},  # culorile și markerul din tabel
)
plt.show()  # afișează toate cele 3 figuri
