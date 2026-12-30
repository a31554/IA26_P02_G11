"""Cria o ZIP de submissão IA26_P02_G##.zip com todo o projeto.

Uso (na raiz do repositório):
    python criar_zip.py 11          ->  IA26_P02_G11.zip
"""
import sys
import zipfile
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("Uso: python criar_zip.py <numero_do_grupo>   (ex.: python criar_zip.py 11)")

grupo = sys.argv[1]
raiz = Path(__file__).resolve().parent
pasta_zip = f"IA26_P02_G{grupo}"
nome_zip = raiz / f"{pasta_zip}.zip"

obrigatorios = [*(raiz / f"{n}.ipynb" for n in ["01_eda", "02_classify", "03_clusters", "04_assoc_rules"]),
                raiz / "readme.txt", raiz / "data" / "german_credit_legivel.csv"]
em_falta = [f for f in obrigatorios if not f.exists()]
if em_falta:
    sys.exit("Faltam ficheiros:\n  " + "\n  ".join(str(f.relative_to(raiz)) for f in em_falta))

excluir = {".git", "__pycache__", ".ipynb_checkpoints", ".vscode", "processados"}
ficheiros = [f for f in sorted(raiz.rglob("*"))
             if f.is_file() and not (set(f.relative_to(raiz).parts) & excluir) and f.suffix != ".zip"]

with zipfile.ZipFile(nome_zip, "w", zipfile.ZIP_DEFLATED) as z:
    for f in ficheiros:
        z.write(f, Path(pasta_zip) / f.relative_to(raiz))
        print("  +", f.relative_to(raiz))

print("\nCriado:", nome_zip.name)
