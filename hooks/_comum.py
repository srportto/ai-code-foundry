"""Utilitários comuns dos hooks do foundry (somente biblioteca padrão)."""
import json
import sys

# No Windows o console padrão não é UTF-8: força UTF-8 em stdin/stdout/stderr para o JSON chegar íntegro ao Devin.
for _fluxo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def ler_evento():
    """Lê o JSON do evento em stdin; devolve {} se vazio ou inválido (hook nunca deve quebrar a sessão)."""
    try:
        bruto = sys.stdin.read()
        return json.loads(bruto) if bruto.strip() else {}
    except (ValueError, OSError):
        return {}


def responder_contexto(evento, texto):
    """Injeta contexto adicional no agente (formato hookSpecificOutput do Devin CLI)."""
    saida = {"hookSpecificOutput": {"hookEventName": evento, "additionalContext": texto}}
    sys.stdout.write(json.dumps(saida, ensure_ascii=False))


def bloquear(motivo):
    """Bloqueia a ação: exit code 2 + decisão explícita."""
    sys.stdout.write(json.dumps({"decision": "block", "reason": motivo}, ensure_ascii=False))
    sys.stderr.write(motivo + "\n")
    sys.exit(2)


def campo_arquivo(tool_input):
    """Extrai o caminho do arquivo de um tool_input (o nome do campo varia entre ferramentas)."""
    if not isinstance(tool_input, dict):
        return ""
    for chave in ("file_path", "path", "filePath", "target_file"):
        if isinstance(tool_input.get(chave), str):
            return tool_input[chave]
    return ""
