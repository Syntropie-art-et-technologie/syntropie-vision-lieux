"""Détection de mouvement par différence d'images, sans aucune dépendance lourde.

Principe : la différence absolue entre deux frames successives fait apparaître
les zones en mouvement ; un regroupement sur grille grossière en extrait les
centroïdes. Les frames ne sont jamais écrites sur disque.
"""
import numpy as np


def detecter_mouvement(frame_precedente: np.ndarray, frame_courante: np.ndarray,
                        seuil: int = 40, cellule: int = 24) -> list:
    """Retourne les centroïdes (x, y) des zones en mouvement."""
    diff = np.abs(frame_courante.astype(int) - frame_precedente.astype(int)) > seuil
    h, w = diff.shape
    gh, gw = h // cellule, w // cellule
    grille = diff[:gh * cellule, :gw * cellule].reshape(gh, cellule, gw, cellule).any(axis=(1, 3))
    visites = np.zeros_like(grille, dtype=bool)
    centroïdes = []
    for i in range(gh):
        for j in range(gw):
            if not grille[i, j] or visites[i, j]:
                continue
            # Composante connexe par parcours en largeur sur la grille.
            pile, cellules = [(i, j)], []
            visites[i, j] = True
            while pile:
                a, b = pile.pop()
                cellules.append((a, b))
                for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    na, nb = a + da, b + db
                    if 0 <= na < gh and 0 <= nb < gw and grille[na, nb] and not visites[na, nb]:
                        visites[na, nb] = True
                        pile.append((na, nb))
            xs = [(b + 0.5) * cellule for _, b in cellules]
            ys = [(a + 0.5) * cellule for a, _ in cellules]
            centroïdes.append((float(np.mean(xs)), float(np.mean(ys))))
    return centroïdes
