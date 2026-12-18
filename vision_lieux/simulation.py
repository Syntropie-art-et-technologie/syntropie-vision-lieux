"""Mode démonstration : trajectoires synthétiques + bruit de mesure léger,
suivies par le tracker. Entièrement déterministe, aucune image produite."""
import numpy as np

from .synthetique import generer_trajectoires
from .suivi import SuiviCentroides


def simuler(nb_frames: int = 120, graine: int = 7) -> SuiviCentroides:
    rng = np.random.default_rng(graine + 1000)
    suivi = SuiviCentroides()
    for f, centres in enumerate(generer_trajectoires(nb_frames, graine)):
        mesures = [(x + rng.normal(0, 1.5), y + rng.normal(0, 1.5)) for x, y in centres]
        suivi.mettre_a_jour(f, mesures)
    return suivi
