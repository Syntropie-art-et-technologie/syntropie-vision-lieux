import json
import os
import tempfile
import unittest

from vision_lieux.simulation import simuler
from vision_lieux.suivi import SuiviCentroides
from vision_lieux.synthetique import generer_trajectoires, rendre_frame
from vision_lieux.mouvement import detecter_mouvement
from vision_lieux.export import exporter_csv, exporter_json


class TestSimulation(unittest.TestCase):
    def test_deterministe(self):
        a, b = simuler(), simuler()
        self.assertEqual(a.compte, b.compte)
        self.assertEqual(a.trajectoires, b.trajectoires)

    def test_compte_cinq_passages(self):
        suivi = simuler(nb_frames=120, graine=7)
        self.assertEqual(suivi.compte, 5)


class TestSuivi(unittest.TestCase):
    def test_deux_objets_distincts(self):
        suivi = SuiviCentroides()
        for f in range(10):
            suivi.mettre_a_jour(f, [(10.0 + f * 3, 50.0), (300.0 - f * 3, 200.0)])
        self.assertEqual(suivi.compte, 2)
        self.assertTrue(all(len(points) == 10 for points in suivi.trajectoires.values()))


class TestMouvement(unittest.TestCase):
    def test_detecte_un_deplacement(self):
        frames = generer_trajectoires(nb_frames=40, graine=7)
        trouve = False
        for f in range(1, 40):
            avant = rendre_frame(frames[f - 1])
            apres = rendre_frame(frames[f])
            if detecter_mouvement(avant, apres):
                trouve = True
                break
        self.assertTrue(trouve)


class TestExport(unittest.TestCase):
    def test_fichiers_anonymises(self):
        suivi = simuler(nb_frames=60)
        with tempfile.TemporaryDirectory() as dossier:
            csv_path = os.path.join(dossier, "trajectoires.csv")
            json_path = os.path.join(dossier, "comptages.json")
            exporter_csv(suivi, csv_path)
            exporter_json(suivi, json_path, mode="test")
            self.assertTrue(os.path.exists(csv_path))
            with open(json_path, encoding="utf-8") as f:
                donnees = json.load(f)
            self.assertEqual(donnees["images_conservees"], 0)
            self.assertEqual(donnees["passages_comptes"], suivi.compte)


if __name__ == "__main__":
    unittest.main()
