"""CLI de démonstration : comptage et trajectoires anonymisées, sans image.

Usage : python -m vision_lieux.cli --sortie resultats/demo
"""
import argparse
import os

from .simulation import simuler
from .export import exporter_csv, exporter_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Comptage anonymisé pour lieux culturels")
    parser.add_argument("--frames", type=int, default=120, help="Nombre de frames de la démonstration")
    parser.add_argument("--graine", type=int, default=7, help="Graine aléatoire (reproductibilité)")
    parser.add_argument("--sortie", default="resultats/demo", help="Dossier de sortie")
    args = parser.parse_args()

    os.makedirs(args.sortie, exist_ok=True)
    suivi = simuler(nb_frames=args.frames, graine=args.graine)
    exporter_csv(suivi, os.path.join(args.sortie, "trajectoires.csv"))
    exporter_json(suivi, os.path.join(args.sortie, "comptages.json"), mode="demonstration-simulation")

    print(f"Passages comptés : {suivi.compte}")
    print("Images conservées : 0")
    print(f"Exports écrits dans {args.sortie}/ (trajectoires.csv, comptages.json)")


if __name__ == "__main__":
    main()
