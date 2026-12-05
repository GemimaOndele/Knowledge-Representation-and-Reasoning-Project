# Rendu 5 — ontologie validée (G9)

**Fichier de dépôt :** `Menus_Contraintes_G9_Protege.owl`. Ouvrir le fichier dans Protégé, choisir HermiT 1.4.3.456, puis Reasoner → Start reasoner. Dans Entities → Classes, sélectionner la hiérarchie Inferred. Sélectionner Plat contenant de la viande, puis l'explication de sa relation de sous-classe avec Plat contenant un produit d’origine animale. Comparer les captures conservées dans l’archive privée du groupe.

La session précédente a produit un journal de calcul et deux captures d’interface ; le journal public est conservé dans `04_tests_et_preuves/`, avec les chemins personnels masqués ; les captures originales restent dans le dossier privé du groupe. Le journal mentionne 266 axiomes, 14 classes, 41 individus, 13 règles SWRL, 3 équivalences, CONSISTENT=true, zéro classe nommée insatisfiable et 387 axiomes matérialisés. L'export est `03_rdf_sparql/graphe_apres_hermit.ttl`. Les 98 lignes d'inférence positive du journal et les assertions nommées ont été confrontées à cet export par les tests locaux, sans réexécution de HermiT.

Le code Java `ValidateOntology.java` permet de refaire le calcul si les JAR HermiT/OWLAPI et leurs dépendances de Protégé sont présents dans le classpath Java. Les dépendances Windows ne sont pas redistribuées. Le code de validation est fourni à titre de reproductibilité ; les tests Python ne dépendent pas de Java. Une nouvelle exécution dans Protégé est conseillée pour la démonstration en direct, mais n'est pas nécessaire pour lire les résultats archivés.

Exemple en ligne de commande, avec un classpath déjà configuré dans la variable CLASSPATH et un JDK : `javac -encoding UTF-8 ValidateOntology.java`, puis `java ValidateOntology Menus_Contraintes_G9_Protege.owl menus_hermit_recalcule.ttl`. Ne pas remplacer l'export archivé sans relancer les tests.

Échéance Boostcamp : 5 décembre 2026 à 23 h 59. Le rendu indiqué est le fichier OWL ; utiliser les preuves complémentaires si la plateforme le permet.
