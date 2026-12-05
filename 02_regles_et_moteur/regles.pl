% ============================================================================
% Règles Prolog — Groupe G9, Sujet 7 : Menus et contraintes alimentaires
% Séance 3 — 24/11/2026
%
% Consignes du PDF : au moins 10 règles écrites (Datalog ou Python) et une
% conclusion obtenue par 2 règles enchaînées.
% Convention : MAJUSCULE = variable, minuscule = constante.
% Une seule conclusion par règle ; les conditions sont reliées par ET (',').
% ============================================================================

% ----------------------------------------------------------------------------
% Faits de base (extraits du notebook KRR_S3_Menus_Contraintes_Alimentaires)
% ----------------------------------------------------------------------------

% Composition des plats
contient(sauce, laitEcreme).
contient(menu1, sauce).
contient(menu1, poulet).
aAllergene(laitEcreme, lait).
contientViande(menu1).
origineAnimale(menu1).
contientLactose(menu1).
peutContenirTraces(menu1, arachide).
contientGluten(menu2).
contientPoisson(menu3).

% Personnes, allergies et régimes
estAllergiqueA(alice, lait).
estAllergiqueA(alice, arachide).
suitRegime(bob, vegetarien).
suitRegime(clara, vegetalien).
suitRegime(diane, sansGluten).
suitRegime(eric, pescetarien).
intoleranteLactose(fanny).
exclutIngredient(gerard, poulet).

% ----------------------------------------------------------------------------
% Règles (12 ≥ 10 demandées)
% ----------------------------------------------------------------------------

% R1. Un sous-ingrédient porteur d'un allergène rend l'ingrédient porteur.
porteurAllergene(I, A) :-
    contient(I, S),
    aAllergene(S, A).

% R2. Un plat contenant un ingrédient porteur contient l'allergène.
contientAllergene(D, A) :-
    contient(D, I),
    porteurAllergene(I, A).

% R3. Allergie déclarée à un allergène présent dans le plat.
incompatible(D, P) :-
    estAllergiqueA(P, A),
    contientAllergene(D, A).

% R4. Ingrédient explicitement exclu par la personne.
incompatible(D, P) :-
    contient(D, I),
    exclutIngredient(P, I).

% R5. Viande vs régime végétarien.
incompatible(D, P) :-
    contientViande(D),
    suitRegime(P, vegetarien).

% R6. Poisson vs régime végétarien.
incompatible(D, P) :-
    contientPoisson(D),
    suitRegime(P, vegetarien).

% R7. Origine animale vs régime végétalien.
incompatible(D, P) :-
    origineAnimale(D),
    suitRegime(P, vegetalien).

% R8. Gluten vs régime sans gluten.
incompatible(D, P) :-
    contientGluten(D),
    suitRegime(P, sansGluten).

% R9. Viande vs régime pescétarien.
incompatible(D, P) :-
    suitRegime(P, pescetarien),
    contientViande(D).

% R10. Intolérance au lactose : signalement obligatoire.
signalerLactose(P, D) :-
    intoleranteLactose(P),
    contientLactose(D).

% R11. Risque de traces sur un allergène déclaré : compatibilité non validée.
compatibiliteNonValidee(D, P) :-
    peutContenirTraces(D, A),
    estAllergiqueA(P, A).

% R12. Risque de traces sur un allergène déclaré : vérification nécessaire.
verificationNecessaire(D, P) :-
    peutContenirTraces(D, A),
    estAllergiqueA(P, A).

% ----------------------------------------------------------------------------
% Démonstration : conclusion obtenue par 2 règles enchaînées (R1 puis R2)
% ----------------------------------------------------------------------------

% ?- demonstration.
% Fait initial : contient(sauce, laitEcreme) ET aAllergene(laitEcreme, lait)
% R1 -> porteurAllergene(sauce, lait)
% R2 -> contientAllergene(menu1, lait)   <-- conclusion en 2 règles
% R3 -> incompatible(menu1, alice)       <-- extension en 3 règles

demonstration :-
    format('Fait initial : contient(sauce, laitEcreme) ET aAllergene(laitEcreme, lait)~n'),
    ( porteurAllergene(sauce, A1)
      -> format('R1 -> porteurAllergene(sauce, ~w)~n', [A1])
      ;  format('R1 -> aucun~n')
    ),
    ( contientAllergene(menu1, A2)
      -> format('R2 -> contientAllergene(menu1, ~w)  [2 règles enchaînées]~n', [A2])
      ;  format('R2 -> aucun~n')
    ),
    ( incompatible(menu1, P)
      -> format('R3 -> incompatible(menu1, ~w)  [3 règles]~n', [P])
      ;  format('R3 -> aucun~n')
    ).

% Requêtes utiles :
% ?- porteurAllergene(sauce, A).          % A = lait                    [R1]
% ?- contientAllergene(menu1, A).         % A = lait                    [R1 + R2]
% ?- incompatible(menu1, alice).          % true                        [R1 + R2 + R3]
% ?- signalerLactose(P, D).               % P = fanny, D = menu1        [R10]
% ?- verificationNecessaire(D, P).        % D = menu1, P = alice        [R12]
