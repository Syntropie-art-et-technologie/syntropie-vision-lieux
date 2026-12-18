# Compétences de Brendon Silva mobilisées dans ce dépôt

Chaque module de ce toolkit prolonge une expérience professionnelle documentée de **Brendon Silva**, data scientist senior associé de Syntropie (Rio de Janeiro). Son terrain d'origine pour la vision par ordinateur : les caméras d'une métropole, en production, pendant trois ans.

| Module | Ce qu'il fait ici | Expérience prouvée de Brendon |
|---|---|---|
| `vision_lieux/detecteur_yolo.py` | Architecture prête pour YOLO (ultralytics, dépendance optionnelle) : détection des personnes, sortie en centroïdes uniquement | **Centro de Operações Rio** (juillet 2022 – août 2025) : solutions de vision par ordinateur avec **YOLO** pour la détection et le comptage automatisés de véhicules à partir de caméras urbaines. YOLO figure dans ses compétences techniques aux côtés de la régression, de la classification et du clustering |
| `vision_lieux/suivi.py` | Suivi par centroïdes : identifiants éphémères, trajectoires anonymisées, compteur de passages | **Centro de Operações Rio** : comptage automatisé en continu et suivi opérationnel en temps réel à partir des flux de caméras de la ville |
| `vision_lieux/mouvement.py` | Détection de mouvement par différence d'images, en numpy pur : le régime de repli sans aucune dépendance lourde | Vision par ordinateur appliquée à des flux réels au **Centro de Operações Rio**, où le système produit ses résultats en production, avec les moyens du bord et en continu |
| `vision_lieux/synthetique.py` et `vision_lieux/simulation.py` | Scènes synthétiques déterministes : des personnes traversent un espace, le tracker les compte, aucune image produite | Pratique des pipelines de données et de machine learning déployés et maintenus en production au **Centro de Operações Rio** (Python, SQL, Apache Airflow, PySpark, MLflow) : tester une chaîne sur des données contrôlées avant de la brancher au réel |
| `vision_lieux/export.py` | Exports anonymisés : compteurs JSON et trajectoires CSV, zéro image conservée | **Centro de Operações Rio** : intégration des données opérationnelles dans des pipelines analytiques et des tableaux de bord Power BI, avec communication d'informations exploitables à la direction — des nombres et des trajectoires, livrés à ceux qui décident |
| `vision_lieux/cli.py` | Chaîne complète en une commande : simulation, comptage, exports | Construction, déploiement et maintenance de pipelines en production au **Centro de Operações Rio** ; cycle de vie complet des modèles, de la préparation des données au suivi, à chaque poste de son parcours |

## La compétence centrale

La vision par ordinateur en production : Brendon compte et suit des flux réels depuis 2022 au Centro de Operações Rio, avec YOLO comme outil de détection. Ce dépôt transpose cette pratique aux lieux culturels en ajoutant la contrainte qui la rend publiable et partageable : les sorties sont des compteurs et des trajectoires anonymisées, et le système conserve zéro image.
