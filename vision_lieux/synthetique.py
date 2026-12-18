"""Scènes synthétiques déterministes : des personnes traversent un espace.

Chaque personne suit une trajectoire rectiligne dans une voie horizontale
distincte ; les voies sont assez espacées pour que le suivi par centroïdes
reste sans ambiguïté. Aucune image réelle n'intervient ici.
"""
import numpy as np

LARGEUR, HAUTEUR = 640, 360


def generer_trajectoires(nb_frames: int = 120, graine: int = 7) -> list:
    """Retourne, par frame, la liste des centres (x, y) des personnes présentes."""
    rng = np.random.default_rng(graine)
    personnes = []
    for i in range(5):
        entree = int(rng.integers(0, 30))
        vitesse = float(rng.uniform(3.0, 5.0))
        voie_y = 60.0 + i * 60.0 + float(rng.uniform(-8, 8))
        sens = 1 if i % 2 == 0 else -1
        personnes.append((entree, vitesse, voie_y, sens))
    frames = []
    for f in range(nb_frames):
        centres = []
        for entree, vitesse, voie_y, sens in personnes:
            if f < entree:
                continue
            x = (f - entree) * vitesse if sens == 1 else LARGEUR - (f - entree) * vitesse
            if 0 <= x <= LARGEUR:
                centres.append((float(x), float(voie_y)))
        frames.append(centres)
    return frames


def rendre_frame(centres, largeur: int = LARGEUR, hauteur: int = HAUTEUR, rayon: int = 14) -> np.ndarray:
    """Dessine des disques blancs sur fond noir : une image synthétique, jamais conservée."""
    frame = np.zeros((hauteur, largeur), dtype=np.uint8)
    yy, xx = np.mgrid[0:hauteur, 0:largeur]
    for x, y in centres:
        frame[(xx - x) ** 2 + (yy - y) ** 2 <= rayon ** 2] = 255
    return frame
