from pathlib import Path
import re
from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import RDF, RDFS, OWL
ROOT=Path(__file__).resolve().parents[1]
NS=Namespace('http://www.example.org/menus-contraintes#')
SRC=ROOT/'01_ontologie/Menus_Contraintes_G9_Protege.owl'
TTL=ROOT/'03_rdf_sparql/graphe_apres_hermit.ttl'
LOG=ROOT/'04_tests_et_preuves/hermit_validation_finale.log'

def graph(): return Graph().parse(TTL)

def term(s): return URIRef(s) if s.startswith('http://') else NS[s]

def test_journal_et_export_concordants():
    g=graph(); src=Graph().parse(SRC)
    log=LOG.read_text(encoding='utf-8',errors='replace')
    assert 'CONSISTENT=true' in log and 'UNSATISFIABLE_NAMED_CLASSES=0' in log
    assert 'AXIOMS=266 CLASSES=14 INDIVIDUALS=41' in log
    assert 'SWRL=13 EQUIVALENCES=3' in log and 'MATERIALIZED_AXIOMS=387' in log
    assert len(set(src.subjects(RDF.type,OWL.NamedIndividual)))==41
    for line in log.splitlines():
        if line.startswith('INFERRED_TYPE='):
            x,t=line.split('=',1)[1].split(' : '); assert (term(x),RDF.type,term(t)) in g,line
        elif line.startswith('INFERRED_PROPERTY='):
            x,p,y=line.split('=',1)[1].split(' '); assert (term(x),term(p),term(y)) in g,line
    # Every explicit named class assertion and named object-property assertion is preserved.
    inds=set(src.subjects(RDF.type,OWL.NamedIndividual)); props=set(src.subjects(RDF.type,OWL.ObjectProperty))
    for s,p,o in src:
        if s in inds and ((p==RDF.type and isinstance(o,URIRef)) or p in props): assert (s,p,o) in g,(s,p,o)

def test_inferences_metier():
    g=graph()
    for t in [(NS.Gratin,NS.contient,NS.LaitEntier),(NS.Gratin,NS.contientAllergène,NS.Allergène_Lait),(NS.Gratin,NS.estIncompatibleAvec,NS.Alice),(NS.BarreChocolat,NS.verificationNecessairePour,NS.Farid),(NS.PlatContenantViande,RDFS.subClassOf,NS.PlatContenantProduitAnimal),(NS.PatesSaumon,RDF.type,NS.PlatContenantPoisson)]: assert t in g
    assert (NS.BarreChocolat,NS.estIncompatibleAvec,NS.Farid) not in g
    assert len(list(g.subject_objects(NS.estIncompatibleAvec)))==14

def test_statuts_monde_ouvert():
    g=graph(); q=(ROOT/'03_rdf_sparql/requetes/08_decisions_prudentes.sparql').read_text(encoding='utf-8')
    rows={(r.plat,r.personne):str(r.statut) for r in g.query(q)}
    assert rows[NS.Gratin,NS.Alice]=='incompatible'
    assert rows[NS.BarreChocolat,NS.Farid]=='verification_necessaire'
    assert 'informations_insuffisantes' in rows.values()
    assert 'compatible' not in rows.values()

def test_justifications_couvrent_les_conflits():
    g=graph(); q=(ROOT/'03_rdf_sparql/requetes/09_justifications_conflits.sparql').read_text(encoding='utf-8')
    assert {(r.plat,r.personne) for r in g.query(q)}==set(g.subject_objects(NS.estIncompatibleAvec))
