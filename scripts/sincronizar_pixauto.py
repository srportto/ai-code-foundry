# Gera a cópia embutida do conhecimento do Pix Automático na skill pix-automatico-regras.
# Uso: python scripts/sincronizar_pixauto.py  (reescreve assets/; edite a fonte em docs/, não a cópia)
# Decisão: ADR-PIXAUTO-0001 e ADR-0011. O validar.py chama gerar() e exige cópia idêntica.
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM_DOC = RAIZ / "docs" / "01-pix-auto-documentacao-vigente"
ORIGEM_ADRS = RAIZ / "docs" / "ADRsPixauto"
ORIGEM_NORMAS = RAIZ / "docs" / "00-normas-gerais-vigentes"
ASSETS = RAIZ / "skills" / "pix-automatico-regras" / "assets"
SUBPASTAS = ("documentacao", "adrs-pixauto", "normas")

LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
EXTERNO = ("http://", "https://", "mailto:")


def destino_de(origem: Path, raiz_origem=None):
    """Caminho relativo a assets/ do arquivo de origem, ou None se ele não é copiado."""
    origem = origem.resolve()
    if origem.suffix != ".md":
        return None
    if ORIGEM_DOC in origem.parents and "_modelo" not in origem.relative_to(ORIGEM_DOC).parts:
        return Path("documentacao") / origem.relative_to(ORIGEM_DOC)
    if ORIGEM_ADRS in origem.parents:
        return Path("adrs-pixauto") / origem.relative_to(ORIGEM_ADRS)
    if ORIGEM_NORMAS in origem.parents:
        rel = origem.relative_to(ORIGEM_NORMAS)
        if len(rel.parts) == 1 or rel.name == "README.md":
            return Path("normas") / rel
    return None


def reescrever(texto: str, origem: Path, destino: Path) -> str:
    """Reescreve os links: entre arquivos copiados, relativos; para o restante, texto com o caminho no repositório."""
    def troca(m):
        rotulo, alvo = m.group(1), m.group(2)
        if alvo.startswith(EXTERNO) or alvo.startswith("#"):
            return m.group(0)
        caminho, _, ancora = alvo.partition("#")
        caminho = unquote(caminho)
        if not caminho:
            return m.group(0)
        src = (origem.parent / caminho).resolve()
        dst = destino_de(src)
        if dst is not None:
            rel = os.path.relpath(ASSETS / dst, start=(ASSETS / destino).parent).replace("\\", "/")
            return f"[{rotulo}]({rel}{'#' + ancora if ancora else ''})"
        if src.exists():
            # PDF, book, NotebookLM ou ADR do repositório: não copiado; mostra onde está
            return f"{rotulo} (`{src.relative_to(RAIZ).as_posix()}`)"
        return rotulo
    return LINK.sub(troca, texto)


def arquivos_de_origem():
    """Todos os .md que a cópia leva, na ordem de origem."""
    candidatos = []
    for base in (ORIGEM_DOC, ORIGEM_ADRS, ORIGEM_NORMAS):
        candidatos += sorted(base.rglob("*.md"))
    return [c for c in candidatos if destino_de(c) is not None]


def gerar() -> dict:
    """Mapa caminho relativo a assets/ (posix) -> texto esperado. Usado pelo validador."""
    saida = {}
    for src in arquivos_de_origem():
        dst = destino_de(src)
        texto = src.read_text(encoding="utf-8").replace("\r\n", "\n")
        saida[dst.as_posix()] = reescrever(texto, src, dst)
    return saida


def sincronizar() -> int:
    esperado = gerar()
    for sub in SUBPASTAS:
        alvo = ASSETS / sub
        if alvo.exists():
            shutil.rmtree(alvo)
    for rel, texto in esperado.items():
        caminho = ASSETS / rel
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(texto, encoding="utf-8", newline="\n")
    return len(esperado)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    n = sincronizar()
    print(f"cópia embutida: {n} arquivos .md em {ASSETS.relative_to(RAIZ).as_posix()}")
