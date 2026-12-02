<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** … (5 étudiants au plus) · **Mention et niveau :** …

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| … | @… |
| … | @… |
| … | @… |

| | |
|---|---|
| **Dépôt** | https://github.com/… |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui / Non |
| **Date du dernier commit** | … |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | … |
| **Bibliothèques utilisées** (et pourquoi) | … |
| **Générateur pseudo-aléatoire** | … (lequel, comment il est initialisé) |
| **Graines** | … |
| **Tentatives par graine et par réglage** | … |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
…
```

Organisation du dépôt (un mot par fichier ou dossier) :

```
…
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

…

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | … | … | … |
| (1, 0, 0) | {A} | … | … | … |
| (0, 1, 1) | {B, C} | … | … | … |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

…

### Questions 2 et 3 — nos choix d'implémentation

### `qualite_6` : prévision AVANT exécution

.Premier choix du glouton par valeur : 
  -objet (9, 19), car sa valeur 19 est supérieure à 5 ; 
  -conséquence sur le remplissage : le sac contient un poids de 9 sur 10, il reste 1 de capacité et un objet (2, 5) ne rentre (9 + 2 = 11 > 10). On a 19 < 25, donc échec.
.Premier choix du glouton par densité : un objet (2, 5), car sa densité 5/2 = 2,5 est supérieure à 19/9 = 2,11
  -conséquence sur le remplissage : l'objet (9, 19) ne rentre plus (2 + 9 = 11 > 10), donc ils restent les 5 candidats, on obtient le poids 10 ≤ 10 et la valeur 25 ≥ 25, donc succès.

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

Pour T = 0 (glouton), nous cherchons le meilleur score m parmi les candidats admissibles, nous gardons ceux dont le score vaut exactement m, puis nous tirons uniformément parmi eux.

Pour T > 0 (softmax), nous calculons m = max des scores des candidats, puis ai = exp((qi − m) / T) et Pi = ai / som(aj) (soustraire m évite les dépassements.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ                                         | Pᵢ                       | Cumul  |
| A   | 7/4 = 1,75   | exp(0) = 1                                 | 1 / 1,8692 ≈ 0,5350      | 0,5350 |
| B   | 5/3 ≈ 1,6667 | exp(−0,0833 / 0,10) = exp(−0,833) ≈ 0,4346 | 0,4346 / 1,8692 ≈ 0,2325 | 0,7675 |
| C   | 5/3 ≈ 1,6667 | exp(−0,833) ≈ 0,4346                       | 0,4346 / 1,8692 ≈ 0,2325 | 1,0000 |

Somme des probabilités : 0,5350 + 0,2325 + 0,2325 = 1 · Objet tiré pour u = 0,60 : B (le cumul de A, 0,5350, n'est pas > 0,60, celui de B, 0,7675, l'est)

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

100 000 tirages sur [A, B, C], T = 0,10, graine 101.

| Objet | Probabilité attendue | Fréquence observée |
| A     | 0,5350               | 0,5323             |
| B     | 0,2325               | 0,2349             |
| C     | 0,2325               | 0,2329             |


Mesures sur `qualite_6` (scores normalisés) :

Graines 101, 202, 303 ; 300 tentatives par graine, soit 900 tentatives par politique.

| Politique | Succès / tentatives | Taux |
| Uniforme | 751 / 900 | 83,4 % |
| Glouton par valeur | 0 / 900 | 0 % |
| Glouton par densité | 900 / 900 | 100 % |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

Oui. Le glouton par valeur prend toujours l'objet (9, 19) en premier, ce qui bloque le sac (poids 9, reste 1) et donne une valeur de 19 < 25 : 0 % de succès. Le glouton par densité prend toujours un objet (2, 5) en premier, puis complète avec les autres petits objets (poids 10, valeur 25) : 100 % de succès. La densité est donc la meilleure qualité sur `qualite_6`, car elle tient compte du poids, ce que la valeur seule ignore. L'uniforme se situe entre les deux : il n'échoue que si l'objet (9, 19) est tiré en premier (probabilité 1/6), car après un petit objet le gros ne rentre plus. Son taux mesuré (83,4 %) est très proche de la valeur théorique 5/6 ≈ 83,3 %. La normalisation min-max ne changeant pas l'ordre des scores, les résultats des gloutons sont identiques avec les scores bruts et normalisés.
…

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

…

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | … | … |
| Glouton par densité (T = 0) | … | … |
| T = 0,05 | … | … |
| T = 0,15 | … | … |
| T = 0,30 | … | … |
| T = 0,70 | … | … |
| T = 2 | … | … |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](chemin/vers/notre_courbe.png)

**Meilleur réglage essayé :** …

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

…

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : …

1. Deux cibles sur la même instance : …
2. Les trois tailles à fraction d'optimum fixée : …
3. Comparaison des deux familles : …
4. Effet de la taille, conclusion : …
5. Comment interpréter un taux mesuré de 0 % : …

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

…

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

…

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [ ] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| … | … | … | … |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. …
2. …

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| … | … | … | … |

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

…

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| … | … |
| … | … |
| … | … |

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

…

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| … | … |
| … | … |
| … | … |
