"""PreToolUse (exec): bloqueia comandos destrutivos óbvios. Exit 2 = bloqueia; qualquer outro caminho libera."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _comum import bloquear, ler_evento  # noqa: E402

# Padrões deliberadamente estreitos: só o que é quase sempre um erro.
PERIGOSOS = [
    (r"\brm\s+(-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r)[a-zA-Z]*\s+(/|~|\$HOME|\*)(\s|$)", "remoção recursiva da raiz/home"),
    (r"\bgit\s+push\b.*(--force\b|\s-f\b).*\b(main|master)\b", "push forçado para main/master"),
    (r"\bgit\s+push\b.*\b(main|master)\b.*(--force\b|\s-f\b)", "push forçado para main/master"),
    (r"\bgit\s+reset\s+--hard\s+origin\b", "reset --hard descartaria trabalho local"),
    (r"\bDROP\s+(DATABASE|SCHEMA)\b", "DROP DATABASE/SCHEMA"),
    (r"\bterraform\s+(apply|destroy)\b.*-auto-approve", "terraform sem aprovação"),
]


def main():
    evento = ler_evento()
    entrada = evento.get("tool_input") or {}
    comando = entrada.get("command", "") if isinstance(entrada, dict) else ""
    for padrao, motivo in PERIGOSOS:
        if re.search(padrao, comando, re.IGNORECASE):
            bloquear(f"foundry: comando bloqueado ({motivo}). Peça confirmação explícita ao usuário ou use uma alternativa segura.")


if __name__ == "__main__":
    main()
