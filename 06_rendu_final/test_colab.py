import nbformat
nb=nbformat.read('G9_Demo_Colab.ipynb', as_version=4)
ns={}
for cell in nb.cells:
    if cell.cell_type=='code' and not cell.source.startswith('%pip'):
        exec(compile(cell.source,'<notebook>','exec'),ns)
print('Notebook: toutes les cellules de démonstration exécutées.')
