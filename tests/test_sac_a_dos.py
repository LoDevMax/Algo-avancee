import random
import unittest

from sac_a_dos import choisir, tentative, valider


class ValiderTests(unittest.TestCase):
    def setUp(self):
        # Même format que les instances JSON : [poids, valeur].
        self.objets = [[4, 7], [3, 5], [3, 5]]

    def test_selection_valide(self):
        self.assertTrue(valider(self.objets, 6, 10, [1, 2]))

    def test_selection_vide_valide_si_la_cible_est_nulle(self):
        self.assertTrue(valider(self.objets, 6, 0, []))

    def test_indice_negatif_invalide(self):
        self.assertFalse(valider(self.objets, 6, 10, [-1]))

    def test_indice_hors_limites_invalide(self):
        self.assertFalse(valider(self.objets, 6, 10, [len(self.objets)]))

    def test_indice_non_entier_invalide(self):
        self.assertFalse(valider(self.objets, 6, 10, [1.0]))

    def test_indice_duplique_invalide(self):
        self.assertFalse(valider(self.objets, 6, 10, [1, 1]))

    def test_poids_superieur_a_la_capacite_invalide(self):
        self.assertFalse(valider(self.objets, 6, 10, [0, 1]))

    def test_valeur_inferieure_a_la_cible_invalide(self):
        self.assertFalse(valider(self.objets, 6, 10, [0]))


class ChoisirTests(unittest.TestCase):
    def test_liste_vide_renvoie_none(self):
        self.assertIsNone(choisir([], random.Random(101)))

    def test_renvoie_un_element_de_la_liste(self):
        candidats = ["A", "B", "C"]
        resultat = choisir(candidats, random.Random(101))
        self.assertIn(resultat, candidats)

    def test_meme_graine_reproduit_les_choix(self):
        candidats = ["A", "B", "C"]
        premier_rng = random.Random(202)
        second_rng = random.Random(202)

        premiers_choix = [choisir(candidats, premier_rng) for _ in range(10)]
        seconds_choix = [choisir(candidats, second_rng) for _ in range(10)]

        self.assertEqual(premiers_choix, seconds_choix)


class TentativeTests(unittest.TestCase):
    class GenerateurControle:
        def __init__(self, choix):
            self.choix = iter(choix)

        def choice(self, candidats):
            choix = next(self.choix)
            if choix not in candidats:
                raise AssertionError("Le choix prévu n'est pas dans les candidats.")
            return choix

    def test_tentative_trouve_b_puis_c(self):
        objets = [[4, 7], [3, 5], [3, 5]]
        rng = self.GenerateurControle([1, 2])

        resultat = tentative(objets, 6, 10, rng)

        self.assertEqual(resultat, [1, 2])

    def test_tentative_echoue_apres_un_choix_sans_issue(self):
        objets = [[4, 7], [3, 5], [5, 4]]
        rng = self.GenerateurControle([0])

        resultat = tentative(objets, 4, 12, rng)

        self.assertIsNone(resultat)

    def test_tentative_respecte_capacite_et_evite_les_doublons(self):
        objets = [[4, 7], [3, 5], [3, 5]]
        rng = self.GenerateurControle([1, 2])

        resultat = tentative(objets, 6, 10, rng)

        self.assertIsNotNone(resultat)
        self.assertEqual(len(resultat), len(set(resultat)))
        self.assertLessEqual(sum(objets[i][0] for i in resultat), 6)


if __name__ == "__main__":
    unittest.main()
