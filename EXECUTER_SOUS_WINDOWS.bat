@echo off
chcp 65001 >nul
py -m pip install -r requirements.txt
if errorlevel 1 goto failed
py 02_regles_et_moteur/moteur_chaine_avant.py --sortie 04_tests_et_preuves/trace_chaine_avant.txt
if errorlevel 1 goto failed
py 03_rdf_sparql/materialiser_rdf.py
if errorlevel 1 goto failed
py 03_rdf_sparql/executer_sparql.py
if errorlevel 1 goto failed
py -m pytest -q --disable-warnings 04_tests_et_preuves
if errorlevel 1 goto failed
echo Tous les tests disponibles ont reussi. Export Hermit archive controle, sans relancer le raisonneur.
pause
exit /b 0
:failed
echo Une erreur est survenue. Voir la trace ci-dessus.
pause
exit /b 1
