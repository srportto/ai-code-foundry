"""Remonta o conteúdo Pix Automático embutido no plugin, em três passos.

1. gerar_adrs_pixauto.py: ADRs 0001 a 0011, índice (README) e checklist em docs/ADRsPixauto.
2. sincronizar_pixauto.py: cópia da documentação e das normas em skills/pix-automatico-regras/assets.
3. validar.py: checagens do repositório, inclusive as do Pix Automático.

Escopo: só o Pix Automático. Não altera outras skills nem agents. Para na primeira falha.

Uso: python scripts/remontar_pixauto.py
"""
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASSOS = ["gerar_adrs_pixauto.py", "sincronizar_pixauto.py", "validar.py"]


def main():
    ambiente = dict(os.environ, PYTHONIOENCODING="utf-8")
    for nome in PASSOS:
        print(f"> python scripts/{nome}")
        r = subprocess.run([sys.executable, "-I", str(RAIZ / "scripts" / nome)], cwd=RAIZ, env=ambiente)
        if r.returncode != 0:
            print(f"falhou em {nome} (código {r.returncode}). A remontagem parou aqui.")
            return r.returncode
    print("remontagem do Pix Automático concluída")
    return 0


if __name__ == "__main__":
    sys.exit(main())
