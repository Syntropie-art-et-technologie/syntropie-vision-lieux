# Tâches pour les intelligences artificielles

Chaque tâche est autonome : elle se réalise dans ce dépôt, sans contexte extérieur. Un changement livré garde les tests verts (`python -m unittest discover -s tests -v`), conserve le principe zéro image stockée, et coche la case de la tâche.

- [ ] **T1 — Zones d'attention.** Ajouter un module qui agrège les trajectoires en carte de chaleur par zones d'une grille (par exemple 8 × 5) et l'exporte en CSV. Critère : un test vérifie qu'une trajectoire immobile concentre son poids dans une seule zone ; la CLI gagne une option `--zones` qui écrit le fichier.
- [ ] **T2 — Entrées et sorties.** Ajouter le comptage directionnel : une ligne virtuelle configurable sépare l'espace, chaque trajectoire qui la franchit compte une entrée ou une sortie selon le sens. Critère : sur la simulation par défaut, entrées et sorties équilibrent le compte de passages ; un test le vérifie.
- [ ] **T3 — Lecture d'un dossier de frames.** Ajouter un mode `--frames DOSSIER` qui lit des images PNG triées, applique la détection de mouvement et le suivi, sans jamais réécrire d'image. Critère : un test génère des frames synthétiques dans un dossier temporaire et vérifie le compte obtenu.
- [ ] **T4 — Rapport de session.** Produire un `rapport-session.md` (durée, passages, heure de pointe par tranche de frames, zones les plus traversées) à partir des exports existants. Critère : la CLI écrit le rapport, un test vérifie la présence des quatre informations.
- [ ] **T5 — Garde-fou vie privée.** Ajouter un test d'audit qui parcourt le dossier de sortie après une démonstration et échoue si un fichier image (png, jpg, jpeg, mp4) s'y trouve. Critère : le test passe sur la démonstration standard et échoue sur un dossier piégé construit par le test lui-même.
