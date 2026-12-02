#Partie 2 : qualités, glouton et softmax
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import math
import random
from sac_a_dos import tentative, valider

#Instances
cours_3 = {"objets": [[4, 7], [3, 5], [3, 5]], "K": 6, "V": 10}
qualite_6 = {"objets": [[9, 19], [2, 5], [2, 5], [2, 5], [2, 5], [2, 5]],
             "K": 10, "V": 25}


#La finction Qualités
def qualites(objets, critere):
    if critere == "valeur":
        return [v for (w, v) in objets]
    if critere == "densite":
        return [v / w for (w, v) in objets]
    raise ValueError("critère inconnu : " + str(critere))


def normaliser_minmax(q):
    mn, mx = min(q), max(q)
    if mx == mn:
        return [1.0] * len(q)
    return [(x - mn) / (mx - mn) for x in q]


#algo Softmax
def probas_softmax(scores, T):
    """P_i = exp((q_i - m)/T) / somme, avec m = max des scores."""
    m = max(scores)
    a = [math.exp((s - m) / T) for s in scores]
    S = sum(a)
    return [x / S for x in a]


#Choix glouton T = 0 et softmax T > 0
#candidats = indices admissibles et q = scores de tous les objets
def choisir_pondere(candidats, q, T, rng):
    if not candidats:
        return None
    if T == 0:
        m = max(q[j] for j in candidats)
        meilleurs = [j for j in candidats if q[j] == m]
        return meilleurs[int(rng.random() * len(meilleurs))]
    P = probas_softmax([q[j] for j in candidats], T)
    u = rng.random()                
    cumul = 0.0
    for j, p in zip(candidats, P):
        cumul += p
        if cumul > u:            
            return j
    return candidats[-1]


#Tentative pondérée
def tentative_ponderee(objets, K, V, q, T, rng):
    n = len(objets)
    pris = []
    poids = valeur = 0
    while True:
        if valeur >= V:
            return pris if valider(objets, K, V, pris) else None
        F = [j for j in range(n)
             if j not in pris and poids + objets[j][0] <= K]
        if not F:
            return None
        j = choisir_pondere(F, q, T, rng)
        pris.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]


#Mesure du taux de succès
def taux(inst, q=None, T=0, graines=(101, 202, 303), essais=300):
    """q=None -> tentative uniforme de la partie 1 ; sinon pondérée."""
    objets, K, V = inst["objets"], inst["K"], inst["V"]
    succes = 0
    for g in graines:
        rng = random.Random(g)
        for _ in range(essais):
            if q is None:
                t = tentative(objets, K, V, rng)
            else:
                t = tentative_ponderee(objets, K, V, q, T, rng)
            if t is not None:
                succes += 1
    return succes / (len(graines) * essais)


if __name__ == "__main__":
    # Question 5 : cours_3, densités brutes, T = 0,10
    dens = qualites(cours_3["objets"], "densite")
    P = probas_softmax(dens, 0.10)
    print("Q5 P(A,B,C) =", [round(p, 4) for p in P], "   somme =", round(sum(P), 6))
    u, cumul = 0.60, 0.0
    for nom, p in zip("ABC", P):
        cumul += p
        if cumul > u:
            print("Q5 u = 0,60 ->", nom)
            break

    # Question 6a : fréquences observées contre probabilités
    rng = random.Random(101)
    N = 100_000
    comptes = [0, 0, 0]
    for _ in range(N):
        comptes[choisir_pondere([0, 1, 2], dens, 0.10, rng)] += 1
    print("Q6a fréquences =", [round(c / N, 4) for c in comptes])

    # Question 6b : qualite_6
    q_val = qualites(qualite_6["objets"], "valeur")
    q_den = qualites(qualite_6["objets"], "densite")
    print("Q6b uniforme        :", taux(qualite_6))
    print("Q6b glouton valeur  :", taux(qualite_6, q_val, 0))
    print("Q6b glouton densité :", taux(qualite_6, q_den, 0))
