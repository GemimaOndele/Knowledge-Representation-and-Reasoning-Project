"""
Moteur de chaînage avant — G9 / Sujet 7 : Menus et contraintes alimentaires
Séance 3 — 24/11/2026

Reprend le moteur fourni dans KRR_S3_Menus_Contraintes_Alimentaires.ipynb et
ajoute la traçabilité demandée : pour CHAQUE fait déduit, on affiche
  - la règle utilisée,
  - les faits qui l'ont déclenchée,
  - la profondeur de dérivation (0 = fait initial, 2 = 2 règles enchaînées).

Exécution : python moteur_chaine_avant.py
Sortie    : affichage console + fichier trace_deductions.txt
"""

# ---------------------------------------------------------------------------
# 1. Faits : un fait = un tuple (prédicat, arguments...)
# ---------------------------------------------------------------------------
faits_initiaux = {
    # Composition des plats
    ("contient", "sauce", "laitEcreme"),
    ("aAllergene", "laitEcreme", "lait"),
    ("contient", "menu1", "sauce"),
    ("contient", "menu1", "poulet"),
    ("contientViande", "menu1"),
    ("origineAnimale", "menu1"),
    ("contientLactose", "menu1"),
    ("peutContenirTraces", "menu1", "arachide"),
    ("contientGluten", "menu2"),
    ("contientPoisson", "menu3"),

    # Personnes, allergies et régimes
    ("estAllergiqueA", "alice", "lait"),
    ("estAllergiqueA", "alice", "arachide"),
    ("suitRegime", "bob", "vegetarien"),
    ("suitRegime", "clara", "vegetalien"),
    ("suitRegime", "diane", "sansGluten"),
    ("suitRegime", "eric", "pescetarien"),
    ("intoleranteLactose", "fanny"),
    ("exclutIngredient", "gerard", "poulet"),
}

# ---------------------------------------------------------------------------
# 2. Règles : (nom, conclusion, conditions). Majuscule = variable.
# ---------------------------------------------------------------------------
regles = [
    ("R1", ("porteurAllergene", "I", "A"),
     [("contient", "I", "S"), ("aAllergene", "S", "A")]),
    ("R2", ("contientAllergene", "D", "A"),
     [("contient", "D", "I"), ("porteurAllergene", "I", "A")]),
    ("R3", ("incompatible", "D", "P"),
     [("estAllergiqueA", "P", "A"), ("contientAllergene", "D", "A")]),
    ("R4", ("incompatible", "D", "P"),
     [("contient", "D", "I"), ("exclutIngredient", "P", "I")]),
    ("R5", ("incompatible", "D", "P"),
     [("contientViande", "D"), ("suitRegime", "P", "vegetarien")]),
    ("R6", ("incompatible", "D", "P"),
     [("contientPoisson", "D"), ("suitRegime", "P", "vegetarien")]),
    ("R7", ("incompatible", "D", "P"),
     [("origineAnimale", "D"), ("suitRegime", "P", "vegetalien")]),
    ("R8", ("incompatible", "D", "P"),
     [("contientGluten", "D"), ("suitRegime", "P", "sansGluten")]),
    ("R9", ("incompatible", "D", "P"),
     [("suitRegime", "P", "pescetarien"), ("contientViande", "D")]),
    ("R10", ("signalerLactose", "P", "D"),
     [("intoleranteLactose", "P"), ("contientLactose", "D")]),
    ("R11", ("compatibiliteNonValidee", "D", "P"),
     [("peutContenirTraces", "D", "A"), ("estAllergiqueA", "P", "A")]),
    ("R12", ("verificationNecessaire", "D", "P"),
     [("peutContenirTraces", "D", "A"), ("estAllergiqueA", "P", "A")]),
]


# ---------------------------------------------------------------------------
# 3. Unification et satisfaction des conditions
# ---------------------------------------------------------------------------
def est_variable(terme):
    """Une majuscule initiale marque une variable ; sinon c'est une constante."""
    return terme[:1].isupper()


def unifier(motif, fait, valeurs):
    """Retourne l'environnement étendu, ou None si l'unification échoue."""
    if motif[0] != fait[0] or len(motif) != len(fait):
        return None
    valeurs = dict(valeurs)
    for m, f in zip(motif[1:], fait[1:]):
        if est_variable(m):
            if valeurs.setdefault(m, f) != f:
                return None
        elif m != f:
            return None
    return valeurs


def satisfaire(conds, valeurs, declencheurs, base):
    """Énumère les affectations et les faits réellement utilisés."""
    if not conds:
        yield valeurs, declencheurs
        return
    for fait in sorted(base):
        v2 = unifier(conds[0], fait, valeurs)
        if v2 is not None:
            yield from satisfaire(conds[1:], v2, declencheurs + [fait], base)


# ---------------------------------------------------------------------------
# 4. Chaînage avant avec traçabilité
# ---------------------------------------------------------------------------
def chainage_avant(faits_initiaux, regles):
    faits = set(faits_initiaux)
    profondeur = {f: 0 for f in faits}       # 0 = fait initial
    trace = []                              # (génération, fait, règle, déclencheurs, profondeur)
    generation = 0

    while True:
        generation += 1
        base = set(faits)                   # instantané : une génération par tour
        nouveaux = []

        for nom, conclusion, conditions in regles:
            for valeurs, declencheurs in satisfaire(conditions, {}, [], base):
                fait = tuple(valeurs.get(t, t) for t in conclusion)
                if fait in faits:
                    continue                # déduit précédemment : on garde la 1re dérivation
                prof = 1 + max(profondeur[d] for d in declencheurs)
                faits.add(fait)
                profondeur[fait] = prof
                nouveaux.append((fait, nom, tuple(declencheurs), prof))
                trace.append((generation, fait, nom, tuple(declencheurs), prof))

        if not nouveaux:
            break

    return faits, trace



def formater(fait):
    return "{}({})".format(fait[0], ", ".join(fait[1:]))

# ----------------------------------------------------------------------------
# Exécution reproductible, distincte de l'import du module
# ----------------------------------------------------------------------------
from pathlib import Path
import argparse

def executer(chemin_trace):
    faits, trace = chainage_avant(faits_initiaux, regles)
    lignes = ["PROTOTYPE G9 — CHAÎNAGE AVANT", 
              "Faits initiaux : %d | faits inférés : %d | faits totaux : %d" % (len(faits_initiaux),len(trace),len(faits))]
    for generation, fait, nom, antecedents, profondeur in trace:
        decl = " + ".join(formater(f) for f in antecedents)
        lignes.append("G%d | %s | %s | prof=%d | %s" %(generation,formater(fait),nom,profondeur,decl))
    for required in [("porteurAllergene","sauce","lait"),("contientAllergene","menu1","lait"),("incompatible","menu1","alice")]:
        assert required in faits, "Une conclusion prévue manque : %s" % (required,)
    lignes += ["", "CHAÎNE R1 -> R2 -> R3", 
              "R1 : porteurAllergene(sauce, lait)",
              "R2 : contientAllergene(menu1, lait)",
              "R3 : incompatible(menu1, alice)",
              "IMPORTANT : l'absence de conflit déduit ne constitue pas un certificat d'innocuité."]
    Path(chemin_trace).write_text("\n".join(lignes)+"\n",encoding="utf-8")
    print("\n".join(lignes))
    return faits, trace

if __name__ == "__main__":
    ap=argparse.ArgumentParser(description="Moteur de règles du groupe G9")
    ap.add_argument("--sortie",default="trace_chaine_avant.txt",help="fichier trace de sortie")
    args=ap.parse_args()
    executer(args.sortie)
