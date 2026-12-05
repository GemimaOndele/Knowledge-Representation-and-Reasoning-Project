import sys
from pathlib import Path
import importlib.util
import pytest
from rdflib import Graph, Namespace
from rdflib.namespace import RDF, OWL
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'02_regles_et_moteur'))
sys.path.insert(0,str(ROOT/'03_rdf_sparql'))
import moteur_chaine_avant as regles
import materialiser_rdf as rdf
import executer_sparql as sparql
NS=Namespace('http://www.example.org/menus-contraintes#')

def test_12_regles_pleinement_actives():
    facts,tr=regles.chainage_avant(regles.faits_initiaux,regles.regles)
    assert len(regles.regles)==12
    assert len(regles.faits_initiaux)==18
    assert len(tr)==12
    assert set(r[2] for r in tr)==set('R'+str(i) for i in range(1,13))
    assert ('incompatible','menu1','alice') in facts

def test_profondeur_deduction_trois_etapes():
    facts,tr=regles.chainage_avant(regles.faits_initiaux,regles.regles)
    depths={fact:prof for _,fact,_,_,prof in tr}
    assert depths[('porteurAllergene','sauce','lait')]==1
    assert depths[('contientAllergene','menu1','lait')]==2
    assert depths[('incompatible','menu1','alice')]==3

def test_monde_ouvert_pas_de_surete_automatique():
    facts,tr=regles.chainage_avant(regles.faits_initiaux,regles.regles)
    assert not any(f[0]=='compatible' for f in facts)
    assert ('compatibiliteNonValidee','menu1','alice') in facts

def test_preservation_owl_et_classification_partielle():
    g=Graph().parse(rdf.SRC)
    gr,just,defs=rdf.materialiser(g)
    assert len(defs)==3
    assert len(set(g.subjects(RDF.type,OWL.NamedIndividual)))==41
    assert (NS.Gratin,NS.contient,NS.LaitEntier) in gr
    assert (NS.PouletRoti,RDF.type,NS.PlatContenantViande) in gr
    assert (NS.PatesSaumon,RDF.type,NS.PlatContenantPoisson) in gr
    assert (NS.Gratin,RDF.type,NS.PlatContenantProduitAnimal) in gr
    assert (NS.Gratin,RDF.type,NS.PlatContenantProduitAnimal) not in g
    assert rdf.controles(g,gr,defs,just)['contradictions_simples']==0

def test_sparql_modifie_par_inference_fragment():
    res=sparql.lancer()
    assert len(res)>=3
    assert res['03_classe_inferree_produits_animaux.sparql']['avant']==0
    assert res['03_classe_inferree_produits_animaux.sparql']['apres']>=3
