# Guide technique — G9

## Résultats vérifiés

- 14 classes, 12 propriétés objet, 41 individus, 3 définitions équivalentes et 13 règles SWRL dans la session HermiT.
- Journal HermiT 1.4.3.456 fourni : `CONSISTENT=true`, 0 classe nommée insatisfiable, 266 axiomes → 387 axiomes matérialisés. Deux captures Protégé fournies (hiérarchie et explication).
- Moteur Python : 12 règles, 18 faits initiaux → 30 faits au point fixe, profondeur maximale 3 ; traçabilité R1→R2→R3.
- 9 requêtes SPARQL exécutées sur 3 graphes (855 triplets assertés, 892 dans le fragment Python, 971 dans l'export HermiT).
- 9 tests automatisés réussis. L'export HermiT est contrôlé contre son journal et ses assertions ; il n'a pas été recalculé dans cet environnement.
- Q3 : 0 → 5 plats contenant un produit animal ; Q7 : 0 → 14 incompatibilités dans HermiT ; Q9 : 14 motifs couvrant les 14 conflits.
- Q8 : 36 couples plat/personne, 14 incompatibles, 1 vérification nécessaire, 3 signalements lactose, 18 informations insuffisantes ; aucune compatibilité positive affirmée. Le monde ouvert empêche de conclure à l'absence d'allergène à partir d'une donnée manquante.

## Arborescence

| Dossier | Contenu |
|---|---|
| `01_ontologie/` | OWL principal validé, procédure de répétition et code Java HermiT |
| `02_regles_et_moteur/` | Règles du premier ordre, Prolog, moteur Python explicable |
| `03_rdf_sparql/` | 3 graphes Turtle, 9 requêtes, matérialisation partielle et exécution SPARQL |
| `04_tests_et_preuves/` | Tests, 27 CSV, journal HermiT expurgé des chemins personnels, traces et justifications |
| `07_sources_et_consigne/` | Fiche de cadrage au format Markdown |
| `08_demo/` | Démonstration HTML locale des statuts calculés et de leurs motifs |

## Exécution rapide

Depuis la racine du dossier extrait (Python 3 ; sous Windows `py` peut remplacer `python`) :

```bash
python -m pip install -r requirements.txt
python 02_regles_et_moteur/moteur_chaine_avant.py --sortie 04_tests_et_preuves/trace_chaine_avant.txt
python 03_rdf_sparql/materialiser_rdf.py
python 03_rdf_sparql/executer_sparql.py
python -m pytest -q --disable-warnings 04_tests_et_preuves
```

Ou double-cliquer sur `EXECUTER_SOUS_WINDOWS.bat`. La matérialisation Python ne réexécute pas SWRL. Les requêtes sur HermiT utilisent son export existant. Les résultats CSV et JSON se régénèrent avec les scripts. Pour rejouer HermiT, suivre `01_ontologie/VALIDATION_PROTEGE.md`.


## Limites scientifiques

Prototype académique sur recettes et personnes fictives. Les deux jeux Python et OWL ne partagent pas nécessairement les mêmes individus ; les résultats ne doivent pas être fusionnés. Le modèle historique classe le lactose dans les allergènes ; une modélisation biomédicale rigoureuse le distinguerait des protéines du lait. Une composition non déclarée n'est pas une preuve d'absence. Les statuts SPARQL sont une politique de lecture prudente sur les assertions disponibles, et non des certificats médicaux. Les nombres de triplets ne sont pas comparables aux nombres d'axiomes. L'export HermiT est un ensemble de conséquences nommées matérialisées par le programme, non l'ensemble de toutes les conséquences logiques possibles.

## Références principales

- DGCCRF, « Étiquetage des denrées alimentaires : les règles à connaître », https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/etiquetage-des-denrees-alimentaires-les-regles-connaitre
- DGCCRF/Santé.fr, « Allergènes alimentaires », https://www.sante.fr/allergenes-alimentaires
- Supports KRR ECE (référencés, non redistribués), « Fondements et logique propositionnelle » (diapos 33–38), séances 3–5 et fiche de suivi G9.

Les captures originales, la fiche de suivi de l’enseignante, les documents de cours et les livrables finaux en attente de relecture restent hors de ce dépôt public. Les chemins personnels ont été masqués dans le journal HermiT ; les lignes d’inférence et les résultats sont inchangés.
