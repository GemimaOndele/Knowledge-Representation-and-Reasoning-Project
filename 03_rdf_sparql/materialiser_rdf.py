#!/usr/bin/env python3
"""Matérialisation pédagogique d'un fragment OWL/RDFS de l'ontologie G9.

Ce script ne remplace PAS le raisonneur complet OWL 2 HermiT. Il matérialise :
- relations rdfs:subClassOf entre classes nommées ;
- chaînage de propriétés simples [contient, aPourSousIngrédient] -> contient ;
- restrictions de type Plat and (contient some TypeIngrédient) pour les
  classes equivalentes présente dans la source ;
- 2 inclusions de classes résultant des restrictions imbriquées.
Les règles SWRL sont conservées dans l'OWL source mais NON exécutées ici.
"""
from pathlib import Path
import json
from collections import defaultdict
from rdflib import Graph, Namespace, BNode, URIRef
from rdflib.namespace import RDF, RDFS, OWL

BASE=Namespace("http://www.example.org/menus-contraintes#")
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'01_ontologie/Menus_Contraintes_G9_Protege.owl'
OUT=ROOT/'03_rdf_sparql'

def liste_rdf(g, head):
    result=[]
    while head and head != RDF.nil:
        result.append(g.value(head,RDF.first)); head=g.value(head,RDF.rest)
    return result

def analyser_restrictions(g):
    """Extract C ≡ Plat ∩ ∃contient.T from the ontology, without hard-coding C."""
    defs={}
    for c,expr in g.subject_objects(OWL.equivalentClass):
        inter=g.value(expr,OWL.intersectionOf)
        if inter is None: continue
        operands=liste_rdf(g,inter)
        if BASE.Plat not in operands: continue
        for operand in operands:
            if g.value(operand,OWL.onProperty)==BASE.contient:
                ty=g.value(operand,OWL.someValuesFrom)
                if ty is not None: defs[c]=ty
    return defs

def materialiser(g):
    gr=Graph()
    for item in g: gr.add(item)
    justifications={}
    def add(triple,why):
        if triple in gr: return False
        gr.add(triple)
        justifications[str(len(justifications)+1)]={"triple": [str(z) for z in triple],"justification":why}
        return True
    defs=analyser_restrictions(g)
    # Subclass transitive closure and individual inherited types.
    any_change=True
    while any_change:
        any_change=False
        for a,b in list(gr.subject_objects(RDFS.subClassOf)):
            if not isinstance(a,URIRef) or not isinstance(b,URIRef): continue
            for c in list(gr.objects(b,RDFS.subClassOf)):
                if add((a,RDFS.subClassOf,c),"transitivité rdfs:subClassOf"): any_change=True
        for x,t in list(gr.subject_objects(RDF.type)):
            if not isinstance(t,URIRef): continue
            for parent in gr.objects(t,RDFS.subClassOf):
                if add((x,RDF.type,parent),"héritage du type"):any_change=True
        # Construit ici une chaîne contenir(a,b) et sousIngredient(b,c)
        # seulement si l'axiome source est déclaré.
        chain=list(g.objects(BASE.contient,OWL.propertyChainAxiom))
        if any(liste_rdf(g,h)==[BASE.contient,BASE.aPourSousIngrédient] for h in chain):
            for x,y in list(gr.subject_objects(BASE.contient)):
                for z in list(gr.objects(y,BASE.aPourSousIngrédient)):
                    if add((x,BASE.contient,z),"chaîne de propriétés OWL"):any_change=True
        #  Déduire C si Plat(x) ET contient(x,y) ET Ty(y)
        for c,ty in defs.items():
            for x in set(gr.subjects(RDF.type,BASE.Plat)):
                if any((y,RDF.type,ty) in gr for y in gr.objects(x,BASE.contient)):
                    if add((x,RDF.type,c),"classe équivalente avec restriction existentielle"):any_change=True
        # c1 <= c2 si la classe d'ingrédient correspondante implique l'autre
        for c1,t1 in defs.items():
            for c2,t2 in defs.items():
                if c1 != c2 and (t1,RDFS.subClassOf,t2) in gr:
                    if add((c1,RDFS.subClassOf,c2),"subsomption de restrictions existentielles"):any_change=True
    return gr,justifications,defs

def controles(g, gr, defs, just):
    # Pas un contrôle complet de satisfiabilité OWL 2.
    contradictions=[]
    for a,b in g.subject_objects(OWL.disjointWith):
        for ind in g.subjects(RDF.type,a):
            if (ind,RDF.type,b) in gr:contradictions.append((str(ind),str(a),str(b)))
        for ind in gr.subjects(RDF.type,a):
            if (ind,RDF.type,b) in gr:contradictions.append((str(ind),str(a),str(b)))
    assert (BASE.PouletRoti,RDF.type,BASE.PlatContenantViande) in gr
    assert (BASE.PatesSaumon,RDF.type,BASE.PlatContenantPoisson) in gr
    assert (BASE.Gratin,RDF.type,BASE.PlatContenantProduitAnimal) in gr
    assert (BASE.Gratin,BASE.contient,BASE.LaitEntier) in gr
    assert not contradictions, f"contradiction simple détectée : {contradictions}"
    return {"triples_source":len(g),"triples_materielises":len(gr),
      "triples_inferes_fragment":len(just),"classes_equivalentes_prises_en_charge":len(defs),
      "individus_nommes":len(set(g.subjects(RDF.type,OWL.NamedIndividual))),
      "classes_nommes":len(set(g.subjects(RDF.type,OWL.Class))-{z for z in g.subjects(RDF.type,OWL.Class) if isinstance(z,BNode)}),
      "proprietes_objet":len(set(g.subjects(RDF.type,OWL.ObjectProperty))),
      "swrl_implications_non_executees":len(set(g.subjects(RDF.type,URIRef('http://www.w3.org/2003/11/swrl#Imp')))),
      "contradictions_simples":len(contradictions),
      "hermit_execute":False,
      "portee":"Fragment RDFS + chaine OWL + définitions existentielles; pas un contrôle OWL complet."}

def run():
    g=Graph().parse(SRC,format='xml')
    gr,just,defs=materialiser(g)
    OUT.mkdir(parents=True,exist_ok=True)
    g.serialize(OUT/'graphe_assertions.ttl',format='turtle')
    gr.serialize(OUT/'graphe_apres_inference_fragment.ttl',format='turtle')
    report=controles(g,gr,defs,just)
    (ROOT/'04_tests_et_preuves/rapport_controles_owl.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
    (ROOT/'04_tests_et_preuves/justifications_triples.json').write_text(json.dumps(just,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return report

if __name__=='__main__':run()
