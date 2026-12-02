"""SessionStart: injeta no contexto a lista de ADRs aceitas do projeto (docs/ADRs, docs/ADrsTeam, docs/adr ou adr)."""
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _comum import ler_evento, responder_contexto  # noqa: E402

PASTAS = ("docs/ADRs", "docs/ADrsTeam", "docs/adr", "adr")
LIMITE = 40  # evita inflar o contexto em projetos com muitas ADRs


def resumo(arquivo):
    """Devolve (titulo, status) lendo só o cabeçalho."""
    titulo, status = arquivo.stem, "?"
    try:
        for linha in arquivo.read_text(encoding="utf-8", errors="replace").splitlines()[:15]:
            if linha.startswith("# "):
                titulo = linha[2:].strip()
            m = re.match(r"-?\s*\**Status:?\**:?\s*(.+)", linha, re.IGNORECASE)
            if m:
                status = m.group(1).strip().strip("*")
    except OSError:
        pass
    return titulo, status


def main():
    ler_evento()
    raiz = Path(os.environ.get("DEVIN_PROJECT_DIR") or os.getcwd())
    blocos = []
    for pasta in PASTAS:
        base = raiz / pasta
        if not base.is_dir():
            continue
        itens = []
        for arq in sorted(base.glob("[0-9][0-9][0-9][0-9]-*.md")):
            if arq.name.startswith("0000-"):
                continue
            titulo, status = resumo(arq)
            if status.lower().startswith("aceita"):
                itens.append(f"- {titulo} ({arq.relative_to(raiz).as_posix()})")
        if itens:
            blocos.append(f"{len(itens)} ADR(s) aceita(s) em {pasta}/:\n" + "\n".join(itens[:LIMITE]))
    if blocos:
        responder_contexto("SessionStart", "foundry: respeite as ADRs aceitas do projeto ao implementar e ao revisar.\n" + "\n".join(blocos))


if __name__ == "__main__":
    main()
