import json
import unittest
from contextlib import redirect_stdout
from io import StringIO

from contrat import Contrat
from document import Document
from tache import Tache


class TestDocument(unittest.TestCase):
    def test_sauvegarder(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            Document("Rapport", "Texte").sauvegarder()
        self.assertIn("Validation OK", sortie.getvalue())
        self.assertIn("Rapport", sortie.getvalue())

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Document(" ", "Texte").sauvegarder()


class TestContrat(unittest.TestCase):
    def test_json_et_historique(self):
        contrat = Contrat(1, "Initial")
        with redirect_stdout(StringIO()):
            contrat.modifier("Révisé")
        self.assertEqual(contrat.historique[0][1], "Initial")
        self.assertEqual(json.loads(contrat.to_json()), {"id": 1, "description": "Révisé"})
        copie = Contrat.from_json(contrat.to_json())
        self.assertEqual(copie.description, "Révisé")
        self.assertEqual(copie.historique, [])


class TestTache(unittest.TestCase):
    def test_titre_obligatoire(self):
        with self.assertRaises(ValueError):
            Tache("", "Texte")

    def test_modifications(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            tache = Tache("Rapport", "Version 1")
            tache.mettre_a_jour("Version 2")
            tache.mettre_a_jour("Version 3")
            tache.afficher_historique()
        self.assertEqual([version for _, version in tache.historique], ["Version 1", "Version 2"])
        self.assertEqual(tache.description, "Version 3")
        self.assertIn("Création", sortie.getvalue())
        self.assertIn("Modification", sortie.getvalue())


if __name__ == "__main__":
    unittest.main()
