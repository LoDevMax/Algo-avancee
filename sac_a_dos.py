"""Fonctions de base pour le problème du sac à dos 0–1 (parties 1 et 2)."""

import math


# ---------------------------------------------------------------------------
# Partie 1
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# Partie 2 : qualités
# ---------------------------------------------------------------------------

def qualites(objets, critere):
    """Renvoie la liste des scores bruts : 'valeur' -> v_i, 'densite' -> v_i / w_i."""
    if critere == "valeur":
        return [valeur for _, valeur in objets]
    if critere == "densite":
        return [valeur / poids for poids, valeur in objets]
    raise ValueError(f"critère inconnu : {critere!r}")


def normaliser(scores):
    """Normalisation min-max dans [0, 1], une fois par instance.

    Si tous les scores sont égaux, ils reçoivent tous la valeur 1.
    """
    mini, maxi = min(scores), max(scores)
    if maxi == mini:
        return [1.0] * len(scores)
    return [(q - mini) / (maxi - mini) for q in scores]


def probabilites_softmax(candidats, scores, T):
    """Probabilités softmax des candidats à la température T > 0."""
    m = max(scores[j] for j in candidats)
    a = [math.exp((scores[j] - m) / T) for j in candidats]
    total = sum(a)
    return [ai / total for ai in a]


# ---------------------------------------------------------------------------
# Partie 2 : choix (uniforme, glouton, softmax)
# ---------------------------------------------------------------------------

def choisir(candidats, rng, scores=None, T=0):
    """Choisit un indice parmi `candidats`, ou None si la liste est vide.

    - scores is None : tirage uniforme (partie 1) ;
    - T == 0 : glouton, tirage uniforme parmi les candidats de score maximal ;
    - T > 0 : softmax, un seul tirage u dans [0, 1[ et probabilités cumulées.
    """
    if not candidats:
        return None
    if scores is None:
        return rng.choice(candidats)

    if T == 0:
        meilleur = max(scores[j] for j in candidats)
        ex_aequo = [j for j in candidats if scores[j] == meilleur]
        return rng.choice(ex_aequo)

    probas = probabilites_softmax(candidats, scores, T)
    u = rng.random()
    cumul = 0.0
    for j, p in zip(candidats, probas):
        cumul += p
        if cumul > u:  # strictement
            return j
    return candidats[-1]  # repli si les arrondis empêchent tout dépassement


def tentative(objets, K, V, rng, scores=None, T=0):
    """Construit une tentative en partant du sac vide.

    Renvoie la liste d'indices (témoin validé) ou None.
    """
    indices = []
    poids_total = 0

    while not valider(objets, K, V, indices):
        candidats = []
        for indice, objet in enumerate(objets):
            poids, _ = objet
            if indice not in indices and poids_total + poids <= K:
                candidats.append(indice)

        indice_choisi = choisir(candidats, rng, scores, T)
        if indice_choisi is None:
            break

        indices.append(indice_choisi)
        poids_total += objets[indice_choisi][0]

    if valider(objets, K, V, indices):
        return indices
    return None


def solveur_budget(objets, K, V, budget, rng, scores=None, T=0):
    """Enchaîne au plus `budget` tentatives et s'arrête au premier témoin.

    Renvoie (réponse, témoin, tentatives utilisées) :
    ("OUI", témoin, n) ou ("INCONNU", None, budget).
    """
    for essai in range(1, budget + 1):
        temoin = tentative(objets, K, V, rng, scores, T)
        if temoin is not None:
            return "OUI", temoin, essai
    return "INCONNU", None, budget