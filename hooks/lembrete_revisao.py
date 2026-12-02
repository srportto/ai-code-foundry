"""PostToolUse (edit): ao editar .java, lembra da revisão guiada por ADR. Só lembrete, nunca bloqueia."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _comum import campo_arquivo, ler_evento, responder_contexto  # noqa: E402


def main():
    evento = ler_evento()
    arquivo = campo_arquivo(evento.get("tool_input"))
    if arquivo.endswith(".java"):
        responder_contexto(
            "PostToolUse",
            "foundry: código Java alterado. Antes de concluir, revise com /foundry:revisar (subagent java-revisor) — "
            "a revisão consulta as ADRs do projeto e aponta decisão arquitetural sem ADR.",
        )


if __name__ == "__main__":
    main()
