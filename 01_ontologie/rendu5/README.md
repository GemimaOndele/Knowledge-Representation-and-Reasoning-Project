# Rendu 5 – version de démonstration validée

Ontologie OWL dédiée à la consigne Boostcamp du 5 décembre 2026 : 12 classes, 5 propriétés objet, 10 individus, 3 définitions équivalentes et une contrainte existentielle explicite. La version complète à la racine du dossier 01_ontologie reste inchangée pour le projet final. Ne pas importer les deux ontologies ensemble.

## Fichiers à remettre

- [Ontologie OWL](G9_Rendu5_Ontologie_Simplifiee.owl)
- [Capture de la hiérarchie et de l'inclusion en jaune](preuves/G9_Preuve_01_Inclusion_Jaune.png)
- [Capture de l'explication obtenue avec le bouton ?](preuves/G9_Preuve_02_Explication_HermiT.png)

## Preuves complémentaires

- [Métriques dans Protégé](preuves/G9_Preuve_03_Metriques.png)
- [Journal HermiT de la CI](preuves/G9_HermiT_Rendu5_Validation.log) — [exécution réussie](https://github.com/GemimaOndele/Knowledge-Representation-and-Reasoning-Project/actions/runs/47541376164).

Les nouvelles captures sont issues d'une exécution effective dans Protégé Desktop 5.6.9 avec le plugin HermiT 1.4.3.456, sur le fichier réduit identique à celui testé par la CI (SHA-256 : d7a3f7c61ed8e411fc0f57b26eb620b13db6db75f5f2f97fa26b006f8f7c07c3). Elles montrent l'inclusion non déclarée PlatContenantViande ⊑ PlatContenantProduitAnimal, ainsi que l'individu PouletRoti inféré. La justification présente les deux équivalences et Viande ⊑ ProduitAnimal. La CI confirme en plus l'absence de classes insatisfiables et le conflit Gratin/Alice.

## Présentation du mardi 8 décembre

Ouvrir le fichier OWL dans Protégé, choisir HermiT, lancer le raisonneur, aller dans Entities > Classes > Inferred > PlatContenantViande et cliquer sur le ? de la ligne SubClass Of jaune. Le rapport scientifique est prévu pour le rendu final, pas pour ce rendu. Remise effective sur Boostcamp non confirmée.
