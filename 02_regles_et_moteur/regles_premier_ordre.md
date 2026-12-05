# Menus et contraintes alimentaires — formalisation en logique du premier ordre

Groupe G9 — Sujet 7 · Séance 3 (24/11/2026).
Élaboré à partir de `Knowledge Representation and Reasoning Project.pdf` (fiche de cadrage) et de `KRR_S3_Menus_Contraintes_Alimentaires.ipynb` (moteur fourni).

## 1. Domaine et conventions

- Variables : `P` = personne, `D` = plat, `I` = ingrédient, `S` = sous-ingrédient, `A` = allergène, `R` = régime.
- Constantes utilisées dans les faits : `sauce`, `laitEcreme`, `lait`, `arachide`, `poulet`, `menu1`, `menu2`, `menu3`, `alice`, `bob`, `clara`, `diane`, `eric`, `fanny`, `gerard`, `vegetarien`, `vegetalien`, `sansGluten`, `pescetarien`.
- Chaque règle a **une seule conclusion** ; ses conditions sont reliées par **ET** (`∧`).
- `∀` porte sur les variables de la règle ; `∃` rend explicite la recherche d'un témoin (un sous-ingrédient, un ingrédient, un allergène) dans les prémisses. En Datalog, ces `∃` sont **implicites** : toute variable qui n'apparaît que dans les prémisses est existentiellement quantifiée.

## 2. Prédicats choisis

| Prédicat | Arité | Types des arguments | Signification |
|---|---:|---|---|
| `contient(x, y)` | 2 | `x` : Plat/Ingrédient, `y` : Ingrédient | `x` contient le (sous-)ingrédient `y` |
| `aAllergene(S, A)` | 2 | Ingrédient, Allergène | le sous-ingrédient `S` possède l'allergène `A` |
| `porteurAllergene(I, A)` | 2 | Ingrédient, Allergène | l'ingrédient `I` est porteur de `A` (déduit) |
| `contientAllergene(D, A)` | 2 | Plat, Allergène | le plat `D` contient `A` (déduit) |
| `estAllergiqueA(P, A)` | 2 | Personne, Allergène | `P` est allergique à `A` |
| `exclutIngredient(P, I)` | 2 | Personne, Ingrédient | `P` exclut explicitement `I` |
| `suitRegime(P, R)` | 2 | Personne, Régime | `P` suit le régime `R` |
| `contientViande(D)` | 1 | Plat | `D` contient de la viande |
| `contientPoisson(D)` | 1 | Plat | `D` contient du poisson |
| `origineAnimale(D)` | 1 | Plat | `D` contient un produit d'origine animale |
| `contientGluten(D)` | 1 | Plat | `D` contient du gluten |
| `contientLactose(D)` | 1 | Plat | `D` contient du lactose |
| `peutContenirTraces(D, A)` | 2 | Plat, Allergène | l'étiquetage signale un risque de traces de `A` |
| `intoleranteLactose(P)` | 1 | Personne | `P` est intolérante au lactose |
| `incompatible(D, P)` | 2 | Plat, Personne | `D` est incompatible avec `P` (déduit) |
| `signalerLactose(P, D)` | 2 | Personne, Plat | la présence de lactose doit être signalée (déduit) |
| `compatibiliteNonValidee(D, P)` | 2 | Plat, Personne | la compatibilité n'est pas validée (déduit) |
| `verificationNecessaire(D, P)` | 2 | Plat, Personne | une vérification est requise (déduit) |

## 3. Les 12 règles en logique du premier ordre

**R1 — porteur d'allergène.**
`∀I ∀A [ (∃S (contient(I, S) ∧ aAllergene(S, A))) → porteurAllergene(I, A) ]`
*(équivalent à `∀I ∀S ∀A ((contient(I,S) ∧ aAllergene(S,A)) → porteurAllergene(I,A))`, car `S` n'apparaît pas dans la conclusion.)*

**R2 — propagation au plat.**
`∀D ∀A [ (∃I (contient(D, I) ∧ porteurAllergene(I, A))) → contientAllergene(D, A) ]`

**R3 — allergie déclarée.**
`∀D ∀P [ (∃A (estAllergiqueA(P, A) ∧ contientAllergene(D, A))) → incompatible(D, P) ]`

**R4 — ingrédient exclu.**
`∀D ∀P [ (∃I (contient(D, I) ∧ exclutIngredient(P, I))) → incompatible(D, P) ]`

**R5 — viande / végétarien.**
`∀D ∀P [ (contientViande(D) ∧ suitRegime(P, vegetarien)) → incompatible(D, P) ]`

**R6 — poisson / végétarien.**
`∀D ∀P [ (contientPoisson(D) ∧ suitRegime(P, vegetarien)) → incompatible(D, P) ]`

**R7 — origine animale / végétalien.**
`∀D ∀P [ (origineAnimale(D) ∧ suitRegime(P, vegetalien)) → incompatible(D, P) ]`

**R8 — gluten / sans gluten.**
`∀D ∀P [ (contientGluten(D) ∧ suitRegime(P, sansGluten)) → incompatible(D, P) ]`

**R9 — viande / pescétarien.**
`∀D ∀P [ (suitRegime(P, pescetarien) ∧ contientViande(D)) → incompatible(D, P) ]`

**R10 — lactose à signaler.**
`∀P ∀D [ (intoleranteLactose(P) ∧ contientLactose(D)) → signalerLactose(P, D) ]`

**R11 — compatibilité non validée (traces).**
`∀D ∀P [ (∃A (peutContenirTraces(D, A) ∧ estAllergiqueA(P, A))) → compatibiliteNonValidee(D, P) ]`

**R12 — vérification nécessaire (traces).**
`∀D ∀P [ (∃A (peutContenirTraces(D, A) ∧ estAllergiqueA(P, A))) → verificationNecessaire(D, P) ]`

> 12 règles ≥ 10 demandées. R11 et R12 ont des prémisses identiques mais deux conclusions distinctes, conformément à la fiche de cadrage.

## 4. Chaînage visé : conclusion obtenue par 2 règles enchaînées

Faits de départ : `contient(sauce, laitEcreme)`, `aAllergene(laitEcreme, lait)`, `contient(menu1, sauce)`, `estAllergiqueA(alice, lait)`.

1. **R1** : `∃S` avec `S = laitEcreme` → **porteurAllergene(sauce, lait)**.
2. **R2** : `∃I` avec `I = sauce` et le fait ci-dessus → **contientAllergene(menu1, lait)**. ✅ *conclusion en 2 règles enchaînées.*
3. *(extension)* **R3** : `∃A` avec `A = lait` → `incompatible(menu1, alice)` (3 règles enchaînées).

## 5. Précaution épistémique : « non renseigné » ≠ « absent »

L'absence de preuve ne vaut pas preuve d'innocuité. Le système ne déduit **jamais** `¬contientAllergene(D, A)` d'une absence de fait, et ne conclut pas `compatible(D, P)` uniquement parce qu'aucune incompatibilité n'a été trouvée. Une piste (à valider en séance avec l'enseignante) consisterait à introduire un prédicat explicite `compositionRenseignee(D)` et une règle non monotone du type :

`compatible(D, P) ← compositionRenseignee(D) ∧ ¬incompatible(D, P) ∧ ¬compatibiliteNonValidee(D, P) ∧ ¬verificationNecessaire(D, P)`

Cette règle sort du Datalog monotone et n'est donc **pas** implémentée dans le moteur fourni.

## 6. Fichiers livrés

- `regles_premier_ordre.md` : ce document (prédicats + règles ∀/∃).
- `regles.datalog` : les 12 règles en notation Datalog (compatible Prolog).
- `moteur_chaine_avant.py` : le moteur Python fourni, complété par la traçabilité (règle utilisée + faits déclencheurs + profondeur) pour chaque fait déduit.
- `trace_deductions.txt` : trace produite par l'exécution du moteur (généré automatiquement).
