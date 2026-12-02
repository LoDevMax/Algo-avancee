"""Partie 2 : calcul Q5, vérification du tirage pondéré (Q4) et mesures sur qualite_6 (Q6).

Commande : python mesures_partie2.py
Écrit : resultats_qualite_6.csv (une ligne par réglage et par graine).
"""

import csv
import json
import random
from collections import Counter

from sac_a_dos import (choisir, normaliser, probabilites_softmax, qualites,
                       tentative)

GRAINES = (101, 202, 303)
TENTATIVES = 300


def charger(nom):
    with open(f"instances/{nom}.json", encoding="utf-8") as f:
        d = json.load(f)
    objets = [tuple(o) for o in d["objets"]]
    return objets, d["capacite"], d["cible"], d.get("noms")


# --- Question 5 : calcul sur cours_3, densités brutes, T = 0,10 -------------
def question_5():
    objets, K, V, noms = charger("cours_3")
    dens = qualites(objets, "densite")
    cand = [0, 1, 2]
    T = 0.10
    m = max(dens)
    a = [pow(2.718281828459045, (dens[j] - m) / T) for j in cand]
    P = probabilites_softmax(cand, dens, T)
    print("== Question 5 : cours_3, densités brutes, T = 0,10 ==")
    cumul = 0.0
    tire = None
    for j, aj, pj in zip(cand, a, P):
        cumul += pj
        if tire is None and cumul > 0.60:
            tire = noms[j]
        print(f"{noms[j]}: q={dens[j]:.4f} a={aj:.4f} P={pj:.4f} cumul={cumul:.4f}")
    print(f"Somme des probabilités = {sum(P):.6f} ; objet tiré pour u = 0,60 : {tire}\n")
    return dens, P


# --- Question 6 (1re partie) : fréquences vs probabilités ------------------
def verification_tirage(dens, P, n=200_000):
    rng = random.Random(101)
    cand = [0, 1, 2]
    c = Counter(choisir(cand, rng, dens, 0.10) for _ in range(n))
    print(f"== Vérification du tirage pondéré ({n} tirages, graine 101) ==")
    for j, nom in zip(cand, "ABC"):
        print(f"{nom}: attendue={P[j]:.4f} observée={c[j] / n:.4f}")
    print()


# --- Question 6 (2e partie) : mesures sur qualite_6 ------------------------
def mesures_qualite_6():
    objets, K, V, _ = charger("qualite_6")
    politiques = [
        ("uniforme", None, 0),
        ("glouton_valeur", normaliser(qualites(objets, "valeur")), 0),
        ("glouton_densite", normaliser(qualites(objets, "densite")), 0),
    ]
    lignes = []
    print("== qualite_6 (scores normalisés) ==")
    for nom, scores, T in politiques:
        total = 0
        for g in GRAINES:
            rng = random.Random(g)
            succes = sum(
                tentative(objets, K, V, rng, scores, T) is not None
                for _ in range(TENTATIVES)
            )
            total += succes
            lignes.append(["qualite_6", nom, T, g, TENTATIVES, succes])
        n = TENTATIVES * len(GRAINES)
        print(f"{nom}: {total}/{n} = {total / n:.4f}")
    with open("resultats_qualite_6.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["instance", "politique", "T", "graine", "tentatives", "succes"])
        w.writerows(lignes)


if __name__ == "__main__":
    dens, P = question_5()
    verification_tirage(dens, P)
    mesures_qualite_6()