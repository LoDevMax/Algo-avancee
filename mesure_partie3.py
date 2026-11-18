import random
import csv
from pathlib import Path
import matplotlib.pyplot as plt

from sac_a_dos import (
    charger_instance,
    calculer_scores_densite,
    tentative_partie3
)


def executer_experience(
    objets, K, V, scores,
    strategie, graine,
    nb_tentatives=300,
    temperature=None
):
    """Exécute une série de tentatives avec une stratégie donnée."""

    rng = random.Random(graine)
    succes = 0

    for _ in range(nb_tentatives):
        resultat = tentative_partie3(
            objets,
            K,
            V,
            scores,
            strategie,
            rng,
            temperature
        )

        if resultat is not None:
            succes += 1

    taux_succes = (succes / nb_tentatives) * 100

    return succes, taux_succes

# executer le protocole experimentale de la partie 3
def lancer_protocole(objets, K, V, scores):
    graines = [101, 202, 303]
    temperatures = [0.05, 0.15, 0.30, 0.70, 2]

    resultats = []

    strategies = [
        ("uniforme", None),
        ("glouton", None)
    ]

    for temperature in temperatures:
        strategies.append(("softmax", temperature))

    for strategie, temperature in strategies:
        for graine in graines:
            succes, taux = executer_experience(
                objets,
                K,
                V,
                scores,
                strategie,
                graine,
                nb_tentatives=300,
                temperature=temperature
            )

            resultats.append({
                "strategie": strategie,
                "temperature": temperature,
                "graine": graine,
                "tentatives": 300,
                "succes": succes,
                "taux_succes": taux
            })

            print(
                strategie,
                "| T =", temperature,
                "| Graine =", graine,
                "| Succès =", succes,
                "| Taux =", round(taux, 2), "%"
            )

    return resultats

def enregistrer_resultats(resultats, chemin):
    """Enregistre les résultats expérimentaux dans un fichier CSV."""

    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)

    colonnes = [
        "strategie",
        "temperature",
        "graine",
        "tentatives",
        "succes",
        "taux_succes"
    ]

    with open(chemin, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(resultats)

def analyser_resultats(resultats):
    """Calcule le taux global de réussite de chaque réglage."""

    groupes = {}

    for resultat in resultats:
        strategie = resultat["strategie"]
        temperature = resultat["temperature"]

        cle = (strategie, temperature)

        if cle not in groupes:
            groupes[cle] = {
                "succes": 0,
                "tentatives": 0
            }

        groupes[cle]["succes"] += resultat["succes"]
        groupes[cle]["tentatives"] += resultat["tentatives"]

    analyses = []

    for (strategie, temperature), donnees in groupes.items():
        taux = (
            donnees["succes"] / donnees["tentatives"]
        ) * 100

        analyses.append({
            "strategie": strategie,
            "temperature": temperature,
            "succes": donnees["succes"],
            "tentatives": donnees["tentatives"],
            "taux_succes": taux
        })

    return analyses

def tracer_graphique(analyses, chemin):
    """Trace le taux de réussite de Softmax selon la température."""

    temperatures = []
    taux_softmax = []
    taux_uniforme = None

    for analyse in analyses:
        if analyse["strategie"] == "softmax":
            temperatures.append(analyse["temperature"])
            taux_softmax.append(analyse["taux_succes"])

        elif analyse["strategie"] == "uniforme":
            taux_uniforme = analyse["taux_succes"]

    # Trier les températures dans l'ordre croissant
    donnees = sorted(zip(temperatures, taux_softmax))
    temperatures = [element[0] for element in donnees]
    taux_softmax = [element[1] for element in donnees]

    plt.figure(figsize=(9, 5))

    plt.plot(
        temperatures,
        taux_softmax,
        marker="o",
        label="Softmax"
    )

    plt.axhline(
        y=taux_uniforme,
        linestyle="--",
        label="Stratégie uniforme"
    )

    plt.xlabel("Température (T)")
    plt.ylabel("Taux de réussite (%)")
    plt.title("Taux de réussite en fonction de la température")
    plt.legend()
    plt.grid(True)

    plt.savefig(chemin, dpi=300, bbox_inches="tight")
    plt.close()




#Lancer le protocole experomentale complet et affiche le nombre
#total de l'experience ainsi que le nombre totale de tentative effectuees
instance = charger_instance("instances/compromis_10.json")

objets = instance["objets"]
K = instance["capacite"]
V = instance["cible"]

scores = calculer_scores_densite(objets)

resultats = lancer_protocole(objets, K, V, scores)

print("\nNombre total d'expériences :", len(resultats))
print("Nombre total de tentatives :", sum(
    resultat["tentatives"] for resultat in resultats
))



#enregistrer les resultat dans un fichier csv
enregistrer_resultats(
    resultats,
    "resultats/partie3_compromis10.csv"
)
print("\nFichier CSV enregistré avec succès.")



analyses = analyser_resultats(resultats)
print("\n===== ANALYSE GLOBALE =====")

for analyse in analyses:
    print(
        analyse["strategie"],
        "| T =", analyse["temperature"],
        "| Succès =", analyse["succes"],
        "| Taux =", round(analyse["taux_succes"], 2), "%"
    )


tracer_graphique(
    analyses,
    "resultats/courbe_temperature.png"
)

print("Graphique enregistré avec succès.")