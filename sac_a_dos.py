"""Fonctions de base pour le problème du sac à dos 0–1."""
import json
from pathlib import Path
import math 
import random

def valider(objets, K, V, indices):
    """Vérifie si les objets choisis respectent la capacité et la cible."""
    indices_vus = set()
    poids_total = 0
    valeur_totale = 0

    for indice in indices:
        if type(indice) is not int or indice < 0 or indice >= len(objets):
            return False
        if indice in indices_vus:
            return False

        indices_vus.add(indice)
        poids, valeur = objets[indice]
        poids_total += poids
        valeur_totale += valeur

    return poids_total <= K and valeur_totale >= V


def choisir(candidats, rng):
    """Choisit uniformément un candidat, ou None si la liste est vide."""
    if not candidats:
        return None
    return rng.choice(candidats)


def tentative(objets, K, V, rng):
    """Construit une tentative en choisissant parmi les objets admissibles."""
    indices = []
    poids_total = 0

    while not valider(objets, K, V, indices):
        candidats = []
        for indice, objet in enumerate(objets):
            poids, _ = objet
            if indice not in indices and poids_total + poids <= K:
                candidats.append(indice)

        indice_choisi = choisir(candidats, rng)
        if indice_choisi is None:
            break

        indices.append(indice_choisi)
        poids_total += objets[indice_choisi][0]

    if valider(objets, K, V, indices):
        return indices
    return None


def solveur_budget(objets, K, V, budget, rng):
    """Enchaîne au plus `budget` tentatives et s'arrête au premier témoin.

    Renvoie (réponse, témoin, tentatives utilisées) :
    ("OUI", témoin, n) ou ("INCONNU", None, budget).
    """
    for essai in range(1, budget + 1):
        temoin = tentative(objets, K, V, rng)
        if temoin is not None:
            return "OUI", temoin, essai
    return "INCONNU", None, budget



#================== PART-3 =====================


# charger une instance
def charger_instance(chemin):
    with open(chemin, "r", encoding="utf-8") as fichier:
        instance = json.load(fichier)
    return instance



def calculer_scores_densite(objets):

    densites = []

    # Calculer la densité de chaque objet
    for poids, valeur in objets:
        densite = valeur / poids
        densites.append(densite)

    minimum = min(densites)
    maximum = max(densites)

    scores = []

    # Normaliser les densités
    for densite in densites:

        if maximum == minimum:
            score = 1

        else:
            score = (densite - minimum) / (maximum - minimum)

        scores.append(score)

    return scores



def choisir_strategie(candidats, scores, strategie, rng, temperature=None):
    """Choisit un candidat selon la stratégie demandée."""

    # 1. Stratégie uniforme
    if strategie == "uniforme":
        return choisir(candidats, rng)

    # Récupérer les scores des candidats admissibles
    scores_candidats = [scores[i] for i in candidats]

    # 2. Stratégie gloutonne
    if strategie == "glouton":

        meilleur_score = max(scores_candidats)

        meilleurs = [
            candidats[j]
            for j in range(len(candidats))
            if scores_candidats[j] == meilleur_score
        ]

        return rng.choice(meilleurs)

    # 3. Stratégie Softmax
    if strategie == "softmax":

        if temperature is None or temperature <= 0:
            raise ValueError("La temperature doit etre positive.")

        maximum = max(scores_candidats)

        poids = [
            math.exp((score - maximum) / temperature)
            for score in scores_candidats
        ]

        total = sum(poids)

        probabilites = [p / total for p in poids]

        # Tirage pondéré
        u = rng.random()
        cumul = 0

        for j, probabilite in enumerate(probabilites):
            cumul += probabilite

            if u < cumul:
                return candidats[j]

        return candidats[-1]

    raise ValueError("Strategie inconnue.")




def tentative_partie3(objets, K, V, scores, strategie, rng, temperature=None):
    """Construit une tentative selon la stratégie choisie."""

    indices = []
    poids_total = 0
    valeur_totale = 0

    while valeur_totale < V:

        candidats = []

        # Identifier les objets admissibles
        for indice, (poids, valeur) in enumerate(objets):

            if indice not in indices and poids_total + poids <= K:
                candidats.append(indice)

        # Aucun objet admissible
        if not candidats:
            return None

        # Choisir un objet
        indice = choisir_strategie(
            candidats,
            scores,
            strategie,
            rng,
            temperature
        )

        # Ajouter l'objet au sac
        indices.append(indice)
        poids_total += objets[indice][0]
        valeur_totale += objets[indice][1]

    # Vérifier la solution obtenue
    if valider(objets, K, V, indices):
        return indices

    return None

















