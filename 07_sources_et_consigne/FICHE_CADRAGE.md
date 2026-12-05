# Fiche de cadrage — Groupe G9

Transcription textuelle du document de cadrage fourni par le groupe.

Yaye Aminata DIAGNE2026-11-24T11:22:00Modifications effectuéesSuppression de la deuxième liste et du tableau de symboles.Conservation des règles générales.Séparation de la règle viande / poisson.Ajout des règles générales sur le pescétarisme et l'intolérance au lactose.Séparation des deux conclusions concernant les traces d'allergènes.Reformulation avec « incompatible avec ».Suppression du texte de consigne dans l'en-tête.Conservation de la distinction entre « non renseigné » et « absent ».Maintien des sources et du formalisme envisagé.Important :les règles concernant les informations manquantes et la composition complète restent volontairement à formaliser avec l'enseignante en séance 3, comme elle l'a demandé.KNOWLEDGE REPRESENTATION AND REASONING

Modifications effectuées

Suppression de la deuxième liste et du tableau de symboles.

Conservation des règles générales.

Séparation de la règle viande / poisson.

Ajout des règles générales sur le pescétarisme et l'intolérance au lactose.

Séparation des deux conclusions concernant les traces d'allergènes.

Reformulation avec « incompatible avec ».

Suppression du texte de consigne dans l'en-tête.

Conservation de la distinction entre « non renseigné » et « absent ».

Maintien des sources et du formalisme envisagé.

Important :les règles concernant les informations manquantes et la composition complète restent volontairement à formaliser avec l'enseignante en séance 3, comme elle l'a demandé.

FICHE DE CADRAGE | Groupe G9 — Sujet 7

Sujet

Menus et contraintes alimentaires

Membres

Gemima ONDELE POUROU · Omar KRARTI · Elias CREMNITER · Yaye Aminata DIAGNE

Rendu

24novembre 2026

Séance 2

1 · Domaine et objectif

Concevoir un système de représentation des connaissances qui analyse la composition de plats et détermine leur compatibilité avec les allergies, les exclusions et les régimes déclarés d’une personne. Le système doit expliquer ses conclusions et distinguer les données connues des informations manquantes.

2 · Questions auxquelles le système répondra

1. Un plat contient-il un allergène auquel une personne est sensible ?

2. Quels plats conviennent à un régime végétarien, végétalien, pescétarien ou sans gluten ?

3. Pourquoi un plat est-il déclaré incompatible avec les contraintes d’une personne ?

4. Peut-on conclure à la compatibilité ou manque-t-il des informations sur sa composition ?

3 · Règles métier générales

R1. Si un sous-ingrédient contient un allergène, alors l’ingrédient qui le contient est porteur de cet allergène.

R2. Si un plat contient un ingrédient porteur d’un allergène, alors ce plat contient cet allergène.

R3. Si une personne est allergique à un allergène présent dans un plat, alors ce plat est incompatible avec cette personne.

R4. Si un plat contient un ingrédient explicitement exclu par une personne, alors ce plat est incompatible avec cette personne.

R5. Si un plat contient de la viande, alors ce plat est incompatible avec une personne végétarienne.

R6. Si un plat contient du poisson, alors ce plat est incompatible avec une personne végétarienne.

R7. Si un plat contient un produit d’origine animale, alors ce plat est incompatible avec une personne végétalienne.

R8. Si un plat contient du gluten, alors ce plat est incompatible avec une personne suivant un régime sans gluten.

R9. Si une personne est pescétarienne et qu’un plat contient de la viande, alors ce plat est incompatible avec cette personne.

R10. Si une personne est intolérante au lactose et qu’un plat contient du lactose, alors la présence de lactose doit être signalée à cette personne.

R11. Si l’étiquetage indique qu’un plat peut contenir des traces d’un allergène auquel une personne est allergique, alors la compatibilité du plat n’est pas validée.

R12. Si l’étiquetage indique qu’un plat peut contenir des traces d’un allergène auquel une personne est allergique, alors une vérification est nécessaire avant de conclure à sa compatibilité.

4 · Formalisme envisagé et démonstration attendue

Logique du premier ordre : les règles sont générales et utilisent des variables pour représenter toute personne, tout plat, tout ingrédient et tout allergène. Chaque règle comporte une seule conclusion ; ses conditions sont reliées par ET. Les cas « composition non renseignée » et « composition complète sans conflit » seront formalisés avec l’enseignante en séance 3, sans déduire une absence à partir d’une absence d’information.

Ontologie OWL (Protégé) : classes Personne, Plat, Ingrédient, Allergène et Régime ; relations contient, contientAllergène, estAllergiqueÀ, exclutIngrédient et suitRégime. Règles (Datalog / moteur Python) : déductions et explications à partir des faits. RDF / SPARQL : interrogation des connaissances à la séance 5.

Chaînage visé : un sous-ingrédient contient du lait → l’ingrédient est porteur de l’allergène lait → le plat contient l’allergène lait → le plat est incompatible avec une personne allergique au lait (R1, R2 et R3).

Précaution :« non renseigné » ≠ « absent ». L’absence de preuve ne vaut pas preuve d’innocuité ; les risques de traces restent à vérifier.

5 · Sources et références

[1] DGCCRF (23 juillet 2026), « Étiquetage des denrées alimentaires : les règles à connaître », economie.gouv.fr/dgccrf.

[2] DGCCRF, publié sur Santé.fr (11 juin 2019), « Allergènes alimentaires », sante.fr/allergenes-alimentaires.

[3] Support de cours « Fondements et logique propositionnelle », partie 6 : « Synthèse et lancement du projet », diapositives 33–38.
