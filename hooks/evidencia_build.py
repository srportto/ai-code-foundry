"""PostToolUse (exec): build com testes pulados não é evidência. Injeta lembrete; nunca bloqueia."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _comum import ler_evento, responder_contexto  # noqa: E402

PULA_TESTES = re.compile(r"-DskipTests|-Dmaven\.test\.skip|-DskipITs|\s-x\s+test\b", re.IGNORECASE)


def main():
    evento = ler_evento()
    entrada = evento.get("tool_input") or {}
    comando = entrada.get("command", "") if isinstance(entrada, dict) else ""
    if PULA_TESTES.search(comando):
        responder_contexto(
            "PostToolUse",
            "foundry: o build acabou de rodar com testes pulados. Isso NÃO é evidência de comportamento: "
            "no relatório, marque testes como PENDENTE (regra TST-EVD-01) e não declare a entrega aprovada.",
        )


if __name__ == "__main__":
    main()
