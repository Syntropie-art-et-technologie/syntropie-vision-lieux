"""Architecture prête pour YOLO (ultralytics, dépendance optionnelle).

Le mode comptage du dépôt fonctionne sans poids de modèle ; ce module branche
un détecteur YOLO le jour où un lieu choisit ce régime, sous sa propre
responsabilité de configuration. Les sorties restent des centroïdes :
aucun visage, aucune image conservée.
"""


class DetecteurYOLO:
    def __init__(self, modele: str = "yolov8n.pt"):
        try:
            from ultralytics import YOLO
        except ImportError as erreur:
            raise RuntimeError(
                "ultralytics n'est pas installé : le mode démonstration et la "
                "détection de mouvement fonctionnent sans lui. "
                "Installation : pip install ultralytics"
            ) from erreur
        self._modele = YOLO(modele)

    def detecter(self, frame) -> list:
        """Retourne les centroïdes des personnes détectées dans une frame."""
        resultats = self._modele(frame, verbose=False)[0]
        centroïdes = []
        for boite, classe in zip(resultats.boxes.xyxy, resultats.boxes.cls):
            if int(classe) == 0:  # classe COCO 0 = personne
                x1, y1, x2, y2 = boite.tolist()
                centroïdes.append(((x1 + x2) / 2, (y1 + y2) / 2))
        return centroïdes
