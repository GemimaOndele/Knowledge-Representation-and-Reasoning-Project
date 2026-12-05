#!/usr/bin/env python3
"""Exécute les requêtes SPARQL sur les assertions, le fragment Python et l’export HermiT fourni."""
from pathlib import Path
import csv
import json
from rdflib import Graph
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'03_rdf_sparql'
OUT=ROOT/'04_tests_et_preuves'

def lancer():
    graphs={}
    for etat,fichier in [('avant','graphe_assertions.ttl'),('apres','graphe_apres_inference_fragment.ttl'),('hermit','graphe_apres_hermit.ttl')]:
        graphs[etat]=Graph().parse(DATA/fichier,format='turtle')
    synth={}
    for f in sorted((DATA/'requetes').glob('*.sparql')):
        q=f.read_text(encoding='utf-8')
        vals={}
        for etat,graph in graphs.items():
            res=graph.query(q)
            rows=[{str(col):str(r[col]) if r[col] is not None else '' for col in res.vars} for r in res]
            rows.sort(key=lambda row:tuple(row.values()))
            vals[etat]=rows
            outfile=OUT/(f.stem+'_'+etat+'.csv')
            with outfile.open('w',newline='',encoding='utf-8') as fh:
                wr=csv.DictWriter(fh,fieldnames=[str(x) for x in res.vars]);wr.writeheader();wr.writerows(rows)
        synth[f.name]={k:len(v) for k,v in vals.items()}
        print(f.name,synth[f.name])
    assert synth['03_classe_inferree_produits_animaux.sparql']['avant']==0
    assert synth['03_classe_inferree_produits_animaux.sparql']['apres']>0
    (OUT/'resultats_sparql.json').write_text(json.dumps(synth,indent=2,ensure_ascii=False),encoding='utf-8')
    return synth

if __name__=='__main__':lancer()
