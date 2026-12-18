# Vision par ordinateur pour lieux culturels — vie privée par conception

Un toolkit de Syntropie pour compter les passages et lire les trajectoires du public dans un lieu culturel, avec une règle fondatrice : le système produit des compteurs et des trajectoires anonymisées, et ne conserve aucune image.

## Français

### Principes

- **Aucun visage stocké, aucune image conservée en mode comptage.** Les frames traversent la mémoire et disparaissent ; les sorties sont des points (frame, x, y) et des compteurs.
- **Identifiants éphémères.** Un identifiant désigne un passage pendant une session, jamais une personne ; il s'efface avec la session.
- **Trois régimes de détection.** Simulation déterministe sur frames synthétiques (démonstration, zéro matériel), détection de mouvement par différence d'images (numpy, aucune dépendance lourde), architecture prête pour YOLO via ultralytics en dépendance optionnelle pour un lieu qui choisit ce régime.

### Démarrage

```bash
pip install -r requirements.txt
python -m vision_lieux.cli --sortie resultats/demo
python -m unittest discover -s tests -v
```

Sorties dans `resultats/demo/` : `comptages.json` (compteur de passages, zéro image conservée) et `trajectoires.csv` (points anonymisés).

### Qui porte ce dépôt

- **Brendon Silva**, data scientist senior associé de Syntropie (Rio de Janeiro) : vision par ordinateur en production — au Centro de Operações Rio, il a construit la détection et le comptage automatisés à partir de caméras urbaines ; ce toolkit transpose cette pratique aux espaces culturels, sous contrainte de vie privée.
- **Jackson Cardoso Leite**, fondateur de Syntropie (Paris) : scénographie et installations interactives — les trajectoires deviennent chez lui matière de dispositif : une installation qui dessine ce que la machine voit, un lieu qui lit ses propres circulations.
- **Syntropie**, agence de production et d'ingénierie culturelle, Paris : ce dépôt outille ses installations réactives et ses rapports de fréquentation documentés pour les lieux partenaires.

### Usage pour un lieu culturel

Comptage d'entrées d'une exposition, lecture des zones d'attention, documentation chiffrée d'une fréquentation pour un bilan ou un dossier de financement — chaque usage livre des nombres et des trajectoires, et le public reste hors de toute base d'images.

### Compétences mobilisées

Chaque module de ce dépôt prolonge une expérience professionnelle documentée de Brendon Silva — vision par ordinateur YOLO et comptage automatisé au Centro de Operações Rio (2022–2025), pipelines en production, restitution aux décideurs. Le détail, module par module : voir `COMPETENCES-BRENDON.md`.

## English

### Principles

- **No face stored, no image kept in counting mode.** Frames pass through memory and disappear; outputs are points (frame, x, y) and counters.
- **Ephemeral identifiers.** An identifier names a passage during one session, never a person; it vanishes with the session.
- **Three detection regimes.** Deterministic simulation on synthetic frames (demonstration, zero hardware), motion detection by frame differencing (numpy, no heavy dependency), and a ready architecture for YOLO via ultralytics as an optional dependency for a venue that chooses that regime.

### Quick start

```bash
pip install -r requirements.txt
python -m vision_lieux.cli --sortie resultats/demo
python -m unittest discover -s tests -v
```

### Who carries this repository

- **Brendon Silva**, senior data scientist associated with Syntropie (Rio de Janeiro): computer vision in production — at the Centro de Operações Rio he built automated detection and counting from city cameras; this toolkit transposes that practice to cultural spaces, under a privacy constraint.
- **Jackson Cardoso Leite**, founder of Syntropie (Paris): scenography and interactive installations — trajectories become device material in his hands: an installation that draws what the machine sees, a venue that reads its own circulations.
- **Syntropie**, cultural production and engineering agency, Paris: this repository powers its reactive installations and its documented attendance reports for partner venues.

Licence MIT — voir `LICENSE`. Contributions : voir `CONTRIBUTING.md`. Tâches pour les IA : voir `TACHES-IA.md`.
