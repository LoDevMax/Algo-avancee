<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** [À COMPLÉTER PAR LE GROUPE] · **Mention et niveau :** IGGLIA niveau M1

Les membres indiqués dans le dépôt sont Loïc, Aristen, Josoa et Rigo. Les informations personnelles d’Aristen ont été complétées à partir de son profil GitHub.

| Membre (nom complet)             | Compte GitHub                              |
| -------------------------------- | ------------------------------------------ |
| Loïc — [nom complet à compléter] | [À COMPLÉTER PAR LE GROUPE]                |
| SINA Aristen Yannis              | [@Aristen10](https://github.com/Aristen10) |
| DIADEMANATOLOTRA Josoa           | jouss12                                    |
| Rigo — [nom complet à compléter] | [À COMPLÉTER PAR LE GROUPE]                |

| Information                                                                                                                                               | Valeur                                                                                                                    |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| **Dépôt**                                                                                                                                                 | https://github.com/LoDevMax/Algo-avancee                                                                                  |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | [À CONFIRMER PAR LE GROUPE : Oui ou Non]                                                                                  |
| **Dernier commit observé**                                                                                                                                | `83dc113` — l’horodatage Git indiqué est le 2026-11-18, postérieur à la date système de la vérification; **à confirmer**. |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| Élément                              | Information vérifiée                                                                                                                                                                                  |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Langage et version**               | Python dans l’environnement utilisé pour la vérification.                                                                                                                                             |
| **Bibliothèques**                    | Les Parties 1 et 2 utilisent la bibliothèque standard. `mesure_partie3.py` utilise aussi Matplotlib pour tracer la courbe. Matplotlib n’est pas installé dans l’environnement de vérification actuel. |
| **Générateur pseudo-aléatoire**      | `random.Random(graine)`. Un générateur est initialisé avec chaque graine puis réutilisé pour les tentatives de cette série.                                                                           |
| **Graines**                          | 101, 202 et 303 pour les mesures principales. La vérification de fréquence de la Partie 2 utilise également 100 000 tirages avec la graine 101.                                                       |
| **Tentatives par graine et réglage** | 300 pour les expériences des Parties 1, 2 et 3; 100 000 tirages pour la vérification de la liste fixe de la Partie 2.                                                                                 |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```text
py --version
py -m pip install matplotlib
py -m unittest discover -s tests -v
py mesure_partie1.py
py tests/partie2.py
py mesure_partie3.py
```

Il n’y a pas de fichier `requirements.txt` dans le dépôt. Matplotlib est nécessaire seulement pour exécuter `mesure_partie3.py` et régénérer la figure. `mesure_partie1.py` réécrit les deux CSV de la Partie 1; `mesure_partie3.py` réécrit le CSV de la Partie 3 et la courbe.

Organisation du dépôt (un mot par fichier ou dossier) :

```text
.
├── sac_a_dos.py                 fonctions des Parties 1 et 3
├── mesure_partie1.py            mesures uniformes et solveur à budget
├── mesure_partie3.py            protocole, CSV et courbe de température
├── instances/                   instances JSON du devoir
├── tests/
│   ├── test_sac_a_dos.py        tests unittest de la Partie 1
│   └── partie2.py               calculs et expériences des questions 5 et 6
├── resultats/
│   ├── partie1_controle.csv
│   ├── partie1_solveur.csv
│   ├── mesures_qualite_6_partie_2.csv
│   ├── partie3_compromis10.csv
│   └── courbe_temperature.png
├── README.md                    fichier d’identification présent à la racine
└── RENDU_README.md              présent compte rendu
```

Sens des colonnes et volume des données :

| Fichier                          | Colonnes et sens                                                                                | Données                                                                                                                                                                  |
| -------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `partie1_controle.csv`           | `instance`, `politique`, `graine`, `tentatives`, `succes`, `taux` (taux sous forme de fraction) | 3 lignes, une par graine. Le total présenté ci-dessous est calculé à partir de ces lignes; le CSV ne contient pas la ligne `Total` supplémentaire demandée par le sujet. |
| `partie1_solveur.csv`            | `instance`, `graine`, `budget`, `reponse`, `temoin`, `tentatives_utilisees`                     | 6 lignes : 2 instances × 3 graines.                                                                                                                                      |
| `mesures_qualite_6_partie_2.csv` | `instance`, `reglage`, `graine`, `tentatives`, `succes`, `taux` (taux sous forme de fraction)   | 9 lignes : 3 réglages × 3 graines.                                                                                                                                       |
| `partie3_compromis10.csv`        | `strategie`, `temperature`, `graine`, `tentatives`, `succes`, `taux_succes` (pourcentage)       | 21 lignes : 7 réglages × 3 graines.                                                                                                                                      |

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison)                                      |
| ---------- | -------- | -------------------- | ---------------------- | ---------------------------------------------------------------------- |
| (1, 1, 0)  | {A, B}   | 7                    | 12                     | Refusé : le poids 7 dépasse la capacité 6.                             |
| (1, 0, 0)  | {A}      | 4                    | 7                      | Refusé : la valeur 7 est inférieure à la cible 10.                     |
| (0, 1, 1)  | {B, C}   | 6                    | 10                     | Accepté : le poids respecte la capacité et la valeur atteint la cible. |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Au premier tirage, A, B et C ont chacun une probabilité de 1/3. Si A est choisi, les deux petits objets ne rentrent plus dans la capacité restante et la tentative échoue. Si B ou C est choisi, l’autre petit objet est le seul candidat encore admissible et la tentative réussit. La probabilité théorique de succès est donc `2/3`, soit environ 66,67 %.

### Questions 2 et 3 — nos choix d'implémentation

Dans [sac_a_dos.py](./sac_a_dos.py), `valider` vérifie les indices, les doublons, le poids total et la valeur totale. `choisir` renvoie `None` si aucun candidat n’est disponible; sinon, `rng.choice` effectue un choix uniforme. `tentative` construit progressivement une sélection vide, n’ajoute que des objets admissibles et retourne un témoin valide ou `None` si elle échoue. `solveur_budget` réutilise le générateur et s’arrête au premier témoin : il renvoie `OUI` avec le témoin, ou `INCONNU` si le budget est épuisé. `INCONNU` n’est pas une preuve d’impossibilité.

L’utilisation de `random.Random(seed)` rend les tirages reproductibles : avec le même protocole et la même graine, le même flux pseudo-aléatoire est obtenu.

Les 19 tests de `tests/test_sac_a_dos.py` couvrent les indices valides et invalides, les doublons, la capacité et la cible, le choix dans une liste vide, la reproductibilité, l’échec d’une tentative et les réponses du solveur à budget.

### Contrôle uniforme et solveur à budget

|            Graine | Succès / tentatives | Taux observé |
| ----------------: | ------------------: | -----------: |
|               101 |           196 / 300 |      65,33 % |
|               202 |           198 / 300 |      66,00 % |
|               303 |           201 / 300 |      67,00 % |
| **Total calculé** |       **595 / 900** |  **66,11 %** |

Ce résultat est proche de la prédiction `2/3 ≈ 66,67 %`. Le CSV `partie1_controle.csv` contient les trois lignes par graine, mais pas la ligne `Total` supplémentaire demandée dans l’énoncé; le total ci-dessus est recalculé à partir de ces lignes.

Dans `partie1_solveur.csv`, les trois essais sur `cours_3` répondent `OUI` : témoins `2 1`, `1 2` et `2 1`, trouvés après 1, 1 et 3 tentatives. Sur `impossible_3`, la cible 11 dépasse l’optimum 10 inscrit dans l’instance. Les trois essais épuisent le budget de 100 et renvoient `INCONNU`, sans présenter cet épuisement comme une preuve d’impossibilité. Le témoin `[1, 2]` a été validé sur `cours_3` et rejeté sur `impossible_3`.

---

## 2. Partie 2 — qualités et tirage pondéré

### `qualite_6` : prévision avant exécution

- **Glouton par valeur :** le premier choix est l’objet `(9, 19)`, car sa valeur 19 est supérieure à 5. Il reste une capacité de 1; aucun objet de poids 2 ne peut être ajouté. La valeur totale reste 19, sous la cible 25 : la tentative échoue.
- **Glouton par densité :** le premier choix est un objet `(2, 5)`, de densité 2,5, supérieure à `19/9 ≈ 2,11`. Le gros objet ne rentre ensuite plus; les cinq petits objets peuvent remplir exactement la capacité 10 et atteindre la valeur 25.

### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

Pour `T = 0` (glouton), nous cherchons le meilleur score `m` parmi les candidats admissibles, nous gardons ceux dont le score vaut `m`, puis nous tirons uniformément parmi eux.

Pour `T > 0` (Softmax), nous calculons `m = max(qᵢ)`, puis `aᵢ = exp((qᵢ − m) / T)` et `Pᵢ = aᵢ / Σaⱼ`. La soustraction de `m` limite les risques de débordement dans l’exponentielle. Le programme tire ensuite `u` dans `[0, 1[` et retient le premier candidat dont la probabilité cumulée est strictement supérieure à `u`; le dernier candidat sert de recours aux arrondis.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet |   Densité qᵢ |     aᵢ |     Pᵢ |  Cumul |
| ----- | -----------: | -----: | -----: | -----: |
| A     |   7/4 = 1,75 | 1,0000 | 0,5350 | 0,5350 |
| B     | 5/3 ≈ 1,6667 | 0,4346 | 0,2325 | 0,7675 |
| C     | 5/3 ≈ 1,6667 | 0,4346 | 0,2325 | 1,0000 |

La somme vaut 1 à l’arrondi près. Pour `u = 0,60`, le cumul après A (`0,5350`) ne dépasse pas `u`; après B (`0,7675`), il le dépasse. L’objet tiré est donc B.

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

100 000 tirages sur [A, B, C], T = 0,10, graine 101.

| Objet | Probabilité attendue | Fréquence observée |
| ----- | -------------------: | -----------------: |
| A     |               0,5350 |             0,5323 |
| B     |               0,2325 |             0,2349 |
| C     |               0,2325 |             0,2329 |

Mesures sur `qualite_6` (le script actuel utilise les scores bruts pour `T = 0`) :

Graines 101, 202, 303 ; 300 tentatives par graine, soit 900 tentatives par politique.

| Politique           | Succès / tentatives | Taux observé |
| ------------------- | ------------------: | -----------: |
| Uniforme            |           751 / 900 |      83,44 % |
| Glouton par valeur  |             0 / 900 |          0 % |
| Glouton par densité |           900 / 900 |        100 % |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

Le glouton par valeur prend l’objet (9, 19), ce qui laisse une capacité de 1 et ne permet pas d’atteindre la valeur 25. Le glouton par densité préfère un petit objet (2, 5), puis peut sélectionner les cinq petits objets pour atteindre un poids de 10 et une valeur de 25. Le taux uniforme observé (83,44 %) est proche de sa valeur théorique `5/6 ≈ 83,33 %`.

**Écart de protocole :** l’énoncé demande des scores normalisés pour les expériences de cette question. Le script calcule `q_val` et `q_den` à partir des qualités brutes et ne leur applique pas `normaliser_minmax`. Pour `T = 0`, cette normalisation conserve l’ordre et les égalités, donc les résultats gloutons de ce cas restent identiques. Le compte rendu décrit le script tel qu’il est, sans modifier l’algorithme.

Le script `tests/partie2.py` contient des copies des données de `cours_3` et `qualite_6` au lieu de les charger depuis les fichiers JSON. Il s’agit d’un script d’expériences, pas d’un module de tests découvert par `unittest`; aucun `tests/test_partie2.py` n’est présent dans cette version du dépôt.

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

Le CSV montre que le choix glouton ne trouve aucune solution (0/900), tandis que les réglages Softmax donnent des taux variables selon la température. L’explication détaillée des objets admissibles après le premier choix dépend des poids et valeurs de `compromis_10`. **[À CONFIRMER PAR LE GROUPE : vérifier la composition de cette instance et indiquer précisément l’effet du premier choix.]**

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage                     | Succès / tentatives (total des 3 graines) | Taux    |
| --------------------------- | ----------------------------------------- | ------- |
| Uniforme                    | 19 / 900                                  | 2,11 %  |
| Glouton par densité (T = 0) | 0 / 900                                   | 0 %     |
| T = 0,05                    | 341 / 900                                 | 37,89 % |
| T = 0,15                    | 503 / 900                                 | 55,89 % |
| T = 0,30                    | 390 / 900                                 | 43,33 % |
| T = 0,70                    | 121 / 900                                 | 13,44 % |
| T = 2                       | 42 / 900                                  | 4,67 %  |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](resultats/courbe_temperature.png)

**Meilleur réglage essayé :** Softmax avec une température `T = 0,15`, avec un taux de réussite de 55,89 % (503 succès sur 900 tentatives).

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

Après chaque sélection, `tentative_partie3` recalcule les objets admissibles selon la capacité restante; le deuxième tirage dépend donc du premier. Les mesures montrent que `T = 0,15` donne ici le meilleur compromis observé entre préférence pour les meilleurs scores et exploration, alors que les taux baissent pour les températures testées au-dessus de 0,15. **[À COMPLÉTER PAR LE GROUPE après vérification de `compromis_10.json` : donner un exemple de premier choix, la capacité restante et les objets admissibles au tirage suivant.]**

La courbe et le CSV existaient déjà et leurs valeurs concordent. La génération n’a pas été relancée dans l’environnement de vérification, où Matplotlib est absent. Après installation de Matplotlib, `py mesure_partie3.py` régénère les deux fichiers.

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : "resultats/partie3_compromis10.csv"

Les expériences supplémentaires de cette section n'ont pas été réalisées dans le cadre de notre travail. Nous nous sommes concentrés sur le protocole expérimental principal de la partie 3.

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

Le mécanisme de tirage Softmax pourrait être réutilisé pour choisir le prochain token d'un modèle de langage, en attribuant une probabilité à chaque token possible puis en effectuant un tirage aléatoire selon ces probabilités. Les scores proviendraient alors du modèle de langage, qui les calcule à partir du contexte et de son apprentissage.

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

Dans nos expériences, la stratégie Softmax avec une température de 0,15 est celle qui trouve le plus souvent une solution, avec 503 succès sur 900 tentatives, soit un taux de réussite de 55,89 %.

Elle est nettement supérieure à la stratégie uniforme, qui obtient 19 succès sur 900 tentatives (2,11 %), et à la stratégie gloutonne, qui n'obtient aucun succès (0 %).

Les résultats montrent qu'un tirage favorisant les objets ayant les meilleurs scores, tout en conservant une part d'aléatoire, peut être plus efficace qu'un choix totalement uniforme ou qu'un choix systématiquement glouton.

Cependant, le meilleur réglage dépend de l'instance étudiée. La température 0,15 est le meilleur réglage parmi ceux testés sur `compromis_10`, et non une valeur optimale universelle.

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre           | Outil (nom, version ou modèle)                           | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…)                                                                                                                                                                                                                             | Parties concernées (fichiers, fonctions, questions)                                                      |
| ---------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Rigo             | ChatGPT — modèle/version à confirmer                     | Compréhension, conception, aide au codage et débogage — à confirmer par la personne concernée                                                                                                                                                                                                  | Partie 3 : `sac_a_dos.py`, `mesure_partie3.py`, expériences sur `compromis_10` — à confirmer             |
| Loïc             | ChatGPT — modèle/version à confirmer                     | Compréhension, aide au codage et débogage — à confirmer par la personne concernée                                                                                                                                                                                                              | Partie 2 : `sac_a_dos.py`, `tests/partie2.py` — à confirmer                                              |
| Aristen et Josoa | ChatGPT — modèle/version non précisé                     | Aide à la compréhension de l’algorithme, explications, réflexion sur l’implémentation et aide au débogage                                                                                                                                                                                      | Partie 1 : `sac_a_dos.py`, `tests/test_sac_a_dos.py`                                                     |
| Aristen          | GitHub Copilot dans VS Code — modèle/version non précisé | Assistance à la vérification de la Partie 1 : lancement de la suite de tests unitaires, lecture et interprétation des résultats (19 tests réussis), contrôle des comportements de `valider`, `choisir`, `tentative` et `solveur_budget`, puis aide à l’audit et à la rédaction du compte rendu | Partie 1 : `tests/test_sac_a_dos.py`, vérifications de `sac_a_dos.py` ; compte rendu : `RENDU_README.md` |

### Principales invites (prompts)

Copiez les invites les plus importantes telles qu'elles ont été écrites, en indiquant le membre concerné. Les invites archivées ne permettent pas d’établir ici, de façon fiable, l’auteur membre ni le lien partageable.

1. [À COMPLÉTER PAR LE GROUPE : invite exacte, membre concerné et lien de partage éventuel.]
2. [À COMPLÉTER PAR LE GROUPE : invite exacte, membre concerné et lien de partage éventuel.]

### Ce que nous avons fait des réponses

| Partie   | Repris tel quel             | Modifié (comment, pourquoi) | Rejeté (pourquoi)           |
| -------- | --------------------------- | --------------------------- | --------------------------- |
| Partie 1 | [À CONFIRMER PAR LE GROUPE] | [À CONFIRMER PAR LE GROUPE] | [À CONFIRMER PAR LE GROUPE] |
| Partie 2 | [À CONFIRMER PAR LE GROUPE] | [À CONFIRMER PAR LE GROUPE] | [À CONFIRMER PAR LE GROUPE] |
| Partie 3 | [À CONFIRMER PAR LE GROUPE] | [À CONFIRMER PAR LE GROUPE] | [À CONFIRMER PAR LE GROUPE] |

### Comment nous avons vérifié

La suite de tests unitaires de la Partie 1 a été lancée avec `py -m unittest discover -s tests -v`, avec l’assistance de GitHub Copilot pour examiner le résultat : les 19 tests existants passent. Les comportements de `valider`, `choisir`, `tentative` et `solveur_budget` ont également été contrôlés. Les prédictions `2/3` pour `cours_3`, `5/6` pour `qualite_6` et les probabilités Softmax de la question 5 ont été comparées aux résultats observés. L’audit du dépôt a aussi relevé que le CSV de contrôle de la Partie 1 ne comporte pas la ligne `Total` demandée, que la normalisation prévue en question 6 n’est pas appliquée par le script actuel, et que Matplotlib manque dans l’environnement qui a servi à la vérification.

**Limite d’une réponse d’IA :** [À COMPLÉTER PAR LE GROUPE : donner un exemple concret d’erreur ou de limite dans une réponse utilisée, ou indiquer explicitement qu’aucune n’a été repérée après vérification.]

---

## 8. Répartition du travail

| Membre  | Contributions principales (parties, fichiers, fonctions) |
| ------- | -------------------------------------------------------- |
| Josoa   | Partie 1 — [contributions précises à confirmer]          |
| Aristen | Partie 1 — [contributions précises à confirmer]          |
| Loïc    | Partie 2 — [contributions précises à confirmer]          |
| Rigo    | Partie 3 — [contributions précises à confirmer]          |

---

## 9. Autres aides

Le brouillon du compte rendu déclare l’utilisation de ChatGPT et la consultation possible de la documentation officielle de Python et de ressources Git. **[À CONFIRMER PAR LE GROUPE : liste exhaustive des aides externes réellement utilisées, leurs versions si connues, et les ressources consultées.]**

---

Chaque membre doit vérifier les informations, compléter les marqueurs, puis confirmer personnellement que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et qu’il peut expliquer le code rendu.

| Membre  | Date                         |
| ------- | ---------------------------- |
| Aristen | [À COMPLÉTER À LA SIGNATURE] |
| Loïc    | [À COMPLÉTER À LA SIGNATURE] |
| Josoa   | [À COMPLÉTER À LA SIGNATURE] |
| Rigo    | [À COMPLÉTER À LA SIGNATURE] |
