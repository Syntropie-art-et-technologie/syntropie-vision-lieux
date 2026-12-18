"""Suivi par centroïdes : identifiants éphémères, trajectoires anonymisées.

Un identifiant vit le temps d'une session de comptage et disparaît avec elle ;
il désigne un passage, jamais une personne.
"""


class SuiviCentroides:
    def __init__(self, distance_max: float = 40.0):
        self.distance_max = distance_max
        self._prochain_id = 1
        self._positions = {}      # id -> (x, y) dernière position
        self.trajectoires = {}    # id -> [(frame, x, y), ...]

    def mettre_a_jour(self, frame: int, detections: list) -> None:
        libres = set(self._positions)
        for x, y in detections:
            meilleur, meilleure_distance = None, self.distance_max
            for ident in libres:
                px, py = self._positions[ident]
                d = ((x - px) ** 2 + (y - py) ** 2) ** 0.5
                if d < meilleure_distance:
                    meilleur, meilleure_distance = ident, d
            if meilleur is None:
                meilleur = self._prochain_id
                self._prochain_id += 1
                self.trajectoires[meilleur] = []
            libres.discard(meilleur)
            self._positions[meilleur] = (x, y)
            self.trajectoires[meilleur].append((frame, round(x, 1), round(y, 1)))

    @property
    def compte(self) -> int:
        """Nombre de passages comptés pendant la session."""
        return len(self.trajectoires)
