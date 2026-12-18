"""Exports anonymisés : compteurs et trajectoires en CSV et JSON."""
import csv
import json


def exporter_csv(suivi, chemin: str) -> None:
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["passage_id", "frame", "x", "y"])
        for ident, points in sorted(suivi.trajectoires.items()):
            for frame, x, y in points:
                writer.writerow([f"P{ident:03d}", frame, x, y])


def exporter_json(suivi, chemin: str, mode: str) -> None:
    donnees = {
        "mode": mode,
        "passages_comptes": suivi.compte,
        "images_conservees": 0,
        "trajectoires": {
            f"P{ident:03d}": [list(p) for p in points]
            for ident, points in sorted(suivi.trajectoires.items())
        },
    }
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)
