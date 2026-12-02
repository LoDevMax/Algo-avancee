"""Mesure le contrôle uniforme de la partie 1."""

import csv
import json
import os
import random

from sac_a_dos import solveur_budget, tentative


def main():
    dossier_projet = os.path.dirname(os.path.abspath(__file__))
    dossier_instances = os.path.join(dossier_projet, "instances")

    chemin_cours = os.path.join(dossier_instances, "cours_3.json")
    with open(chemin_cours, encoding="utf-8") as fichier:
        cours = json.load(fichier)

    objets = cours["objets"]
    capacite = cours["capacite"]
    cible = cours["cible"]

    graines = (101, 202, 303)
    tentatives_par_graine = 300
    resultats = []

    for graine in graines:
        rng = random.Random(graine)
        succes = 0
        for _ in range(tentatives_par_graine):
            if tentative(objets, capacite, cible, rng) is not None:
                succes += 1

        taux = succes / tentatives_par_graine
        resultats.append(
            {
                "instance": cours["nom"],
                "politique": "uniforme",
                "graine": graine,
                "tentatives": tentatives_par_graine,
                "succes": succes,
                "taux": taux,
            }
        )

    dossier_resultats = os.path.join(dossier_projet, "resultats")
    os.makedirs(dossier_resultats, exist_ok=True)
    chemin_csv = os.path.join(dossier_resultats, "partie1_controle.csv")
    colonnes = [
        "instance",
        "politique",
        "graine",
        "tentatives",
        "succes",
        "taux",
    ]
    with open(chemin_csv, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=colonnes)
        writer.writeheader()
        writer.writerows(resultats)

    print("graine | tentatives | succès | taux")
    for resultat in resultats:
        print(
            f"{resultat['graine']} | {resultat['tentatives']} | "
            f"{resultat['succes']} | {resultat['taux']:.6f}"
        )

    tentatives_totales = sum(
        resultat["tentatives"] for resultat in resultats
    )
    succes_totaux = sum(resultat["succes"] for resultat in resultats)
    taux_total = succes_totaux / tentatives_totales
    print(
        f"TOTAL | {tentatives_totales} | {succes_totaux} | "
        f"{taux_total:.6f}"
    )

    chemin_impossible = os.path.join(dossier_instances, "impossible_3.json")
    with open(chemin_impossible, encoding="utf-8") as fichier:
        impossible = json.load(fichier)

    resultats_solveur = []
    for instance in (cours, impossible):
        for graine in graines:
            rng = random.Random(graine)
            reponse, temoin, tentatives_utilisees = solveur_budget(
                instance["objets"],
                instance["capacite"],
                instance["cible"],
                100,
                rng,
            )
            resultats_solveur.append(
                {
                    "instance": instance["nom"],
                    "graine": graine,
                    "budget": 100,
                    "reponse": reponse,
                    "temoin": "" if temoin is None else " ".join(
                        str(indice) for indice in temoin
                    ),
                    "tentatives_utilisees": tentatives_utilisees,
                }
            )

    chemin_solveur_csv = os.path.join(dossier_resultats, "partie1_solveur.csv")
    colonnes_solveur = [
        "instance",
        "graine",
        "budget",
        "reponse",
        "temoin",
        "tentatives_utilisees",
    ]
    with open(chemin_solveur_csv, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=colonnes_solveur)
        writer.writeheader()
        writer.writerows(resultats_solveur)

    print("instance | graine | budget | reponse | temoin | tentatives_utilisees")
    for resultat in resultats_solveur:
        print(
            f"{resultat['instance']} | {resultat['graine']} | "
            f"{resultat['budget']} | {resultat['reponse']} | "
            f"{resultat['temoin']} | {resultat['tentatives_utilisees']}"
        )


if __name__ == "__main__":
    main()
