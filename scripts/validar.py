#!/usr/bin/env python3
"""Valida o plugin foundry: plugin.json, skills, agents, hooks, rules e ADRs (apenas biblioteca padrão).

Uso: python scripts/validar.py   (sai com código 1 se houver erro)
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ERROS, AVISOS = [], []

TOOLS_DEVIN = {"read", "edit", "grep", "glob", "exec"}
EVENTOS_HOOK = {"PreToolUse", "PostToolUse", "PermissionRequest", "UserPromptSubmit", "Stop",
                "PostCompaction", "SessionStart", "SessionEnd"}
CAMPOS_AGENT = {"name", "description", "model", "allowed-tools", "tools", "max-nesting"}
NOMES_RESERVADOS = {"subagent_explore", "subagent_general"}
# Resquícios do repositório anterior que não podem voltar
PROIBIDOS = [r"\bexj\b", r"\.claude/skills", r"examples/java", r"validation/java", r"docs/catalogo",
             r"apps/expurgo", r"\bmonorepo\b"]
STATUS_ADR = ("proposta", "aceita", "substituída", "descontinuada")


def erro(msg):
    ERROS.append(msg)


def aviso(msg):
    AVISOS.append(msg)


def rel(p):
    return p.relative_to(RAIZ).as_posix()


def ler(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


# ---------- frontmatter (parser mínimo: chaves de topo; valores inline ou blocos crus) ----------
def limpar(bruto):
    bruto = bruto.strip()
    if len(bruto) >= 2 and bruto[0] == bruto[-1] and bruto[0] in "\"'":
        return bruto[1:-1]
    return bruto


def frontmatter(texto):
    """Devolve (dict, corpo). Valores: str; lista (inline `[a, b]` ou bloco `- x`); dict para blocos de mapa."""
    m = re.match(r"---\n(.*?)\n---\n", texto, re.S)
    if not m:
        return None, texto
    dados, chave = {}, None
    for linha in m.group(1).split("\n"):
        if not linha.strip():
            continue
        if not linha.startswith(" "):
            k, _, v = linha.partition(":")
            chave = k.strip()
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                dados[chave] = [limpar(x) for x in v[1:-1].split(",") if x.strip()]
            elif v:
                dados[chave] = limpar(v)
            else:
                dados[chave] = None  # bloco: lista ou mapa, definido pelas linhas seguintes
        elif chave is not None:
            s = linha.strip()
            if s.startswith("- "):
                if not isinstance(dados[chave], list):
                    dados[chave] = []
                dados[chave].append(limpar(s[2:]))
            else:
                if not isinstance(dados[chave], dict):
                    dados[chave] = {}
                k, _, v = s.partition(":")
                dados[chave][k.strip()] = limpar(v)
    return dados, texto[m.end():]


# ---------- links e termos proibidos ----------
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def links_quebrados(arquivo, texto):
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for destino in LINK.findall(sem_codigo):
        if destino.startswith(("http://", "https://", "mailto:", "#")):
            continue
        caminho = destino.split("#")[0]
        if caminho and not (arquivo.parent / caminho).resolve().exists():
            erro(f"{rel(arquivo)}: link quebrado -> {destino}")


def proibidos(arquivo, texto):
    for padrao in PROIBIDOS:
        if re.search(padrao, texto, re.IGNORECASE):
            erro(f"{rel(arquivo)}: referência proibida (resquício do catálogo anterior): /{padrao}/")


# ---------- plugin ----------
def validar_plugin():
    p = RAIZ / ".devin-plugin" / "plugin.json"
    if not p.exists():
        return erro(".devin-plugin/plugin.json ausente")
    try:
        d = json.loads(ler(p))
    except ValueError as e:
        return erro(f"plugin.json inválido: {e}")
    if not re.fullmatch(r"[a-z0-9]+([.-][a-z0-9]+)*", d.get("name", "")):
        erro("plugin.json: 'name' obrigatório (minúsculas, alfanuméricos, '-' ou '.')")
    for c in d.get("skills", []):
        if not (RAIZ / c).exists():
            erro(f"plugin.json: caminho de skills inexistente: {c}")


# ---------- skills ----------
def validar_skills():
    pastas = sorted(p for p in (RAIZ / "skills").iterdir() if p.is_dir())
    nomes = {p.name for p in pastas}
    for pasta in pastas:
        sk = pasta / "SKILL.md"
        if not sk.exists():
            erro(f"{rel(pasta)}: SKILL.md ausente")
            continue
        texto = ler(sk)
        fm, _ = frontmatter(texto)
        if fm is None:
            erro(f"{rel(sk)}: frontmatter ausente")
            continue
        if fm.get("name") != pasta.name:
            erro(f"{rel(sk)}: name '{fm.get('name')}' difere da pasta '{pasta.name}'")
        desc = fm.get("description") or ""
        if not desc:
            erro(f"{rel(sk)}: description ausente")
        elif len(desc) > 1024:
            erro(f"{rel(sk)}: description com {len(desc)} caracteres (máx. 1024)")
        if "Uso: agent" in desc or "não carregar proativamente" in desc:
            erro(f"{rel(sk)}: description com sufixo de convenção antiga")
        if len(texto.splitlines()) > 500:
            erro(f"{rel(sk)}: {len(texto.splitlines())} linhas (máx. 500)")
        rel_skills = (fm.get("metadata") or {}).get("related-skills", "")
        if isinstance(rel_skills, str):
            rel_skills = [x.strip() for x in rel_skills.strip("[]").split(",") if x.strip()]
        for s in rel_skills:
            if s not in nomes:
                aviso(f"{rel(sk)}: related-skills cita skill inexistente: {s}")
        refs = pasta / "references"
        if refs.is_dir():
            for f in sorted(refs.iterdir()):
                if f.is_dir():
                    erro(f"{rel(f)}: subpasta em references/ (só um nível)")
                elif f.suffix == ".md":
                    if f"references/{f.name}" not in texto:
                        erro(f"{rel(f)}: não linkado a partir de {rel(sk)}")
                    conteudo = ler(f)
                    if len(conteudo.splitlines()) > 300 and "## Sumário" not in conteudo:
                        aviso(f"{rel(f)}: >300 linhas sem '## Sumário'")
        evals = pasta / "evals" / "evals.json"
        if evals.exists():
            try:
                json.loads(ler(evals))
            except ValueError as e:
                erro(f"{rel(evals)}: JSON inválido: {e}")
        for f in pasta.rglob("*"):
            if f.is_file() and f.suffix in (".md", ".json", ".yaml", ".yml"):
                t = ler(f)
                proibidos(f, t)
                if f.suffix == ".md":
                    links_quebrados(f, t)


# ---------- agents ----------
def validar_agents():
    skills = {p.name for p in (RAIZ / "skills").iterdir() if p.is_dir()}
    vistos = set()
    for f in sorted((RAIZ / "agents").glob("*.md")):
        texto = ler(f)
        fm, corpo = frontmatter(texto)
        if fm is None:
            erro(f"{rel(f)}: frontmatter ausente")
            continue
        extras = set(fm) - CAMPOS_AGENT
        if extras:
            erro(f"{rel(f)}: campos não suportados pelo Devin: {sorted(extras)}")
        nome = fm.get("name", "")
        if nome != f.stem:
            erro(f"{rel(f)}: name '{nome}' difere do arquivo")
        if nome in vistos or nome in NOMES_RESERVADOS:
            erro(f"{rel(f)}: nome duplicado/reservado: {nome}")
        vistos.add(nome)
        if not fm.get("description"):
            erro(f"{rel(f)}: description ausente")
        tools = fm.get("allowed-tools") or fm.get("tools") or []
        if not isinstance(tools, list) or not tools:
            erro(f"{rel(f)}: allowed-tools ausente")
            tools = []
        for t in tools:
            if t not in TOOLS_DEVIN and not t.startswith("mcp__"):
                erro(f"{rel(f)}: tool inválida '{t}' (use {sorted(TOOLS_DEVIN)})")
        trecho = re.search(r"## Skills relevantes\n\n([^\n]+)", corpo)
        if not trecho:
            aviso(f"{rel(f)}: sem seção '## Skills relevantes'")
        else:
            for s in re.findall(r"`([^`]+)`", trecho.group(1)):
                if s not in skills:
                    erro(f"{rel(f)}: skill citada não existe: {s}")
        proibidos(f, texto)
        links_quebrados(f, texto)


# ---------- hooks ----------
def validar_hooks():
    p = RAIZ / "hooks.json"
    if not p.exists():
        return aviso("hooks.json ausente")
    try:
        d = json.loads(ler(p))
    except ValueError as e:
        return erro(f"hooks.json inválido: {e}")
    d = d.get("hooks", d)
    for evento, grupos in d.items():
        if evento not in EVENTOS_HOOK:
            erro(f"hooks.json: evento desconhecido: {evento}")
        for g in grupos:
            for h in g.get("hooks", []):
                if h.get("type") not in ("command", "prompt"):
                    erro(f"hooks.json: type inválido em {evento}: {h.get('type')}")
                m = re.search(r"(hooks/[\w./-]+\.py)", h.get("command", ""))
                if m and not (RAIZ / m.group(1)).exists():
                    erro(f"hooks.json: script inexistente: {m.group(1)}")


# ---------- rules ----------
def validar_rules():
    for f in sorted((RAIZ / "rules").glob("*.md")):
        fm, _ = frontmatter(ler(f))
        if not fm or fm.get("trigger") not in ("always_on", "manual", "model_decision", "agent", "glob"):
            erro(f"{rel(f)}: trigger ausente ou inválido")
        elif fm.get("trigger") == "glob" and not fm.get("globs"):
            erro(f"{rel(f)}: trigger glob sem 'globs'")


# ---------- ADRs ----------
def validar_adrs():
    pasta = RAIZ / "docs" / "ADRs"
    indice = ler(pasta / "README.md") if (pasta / "README.md").exists() else ""
    for f in sorted(pasta.glob("[0-9][0-9][0-9][0-9]-*.md")):
        if f.name.startswith("0000-"):
            continue
        m = re.search(r"\*\*Status:\*\*\s*(\S+)", ler(f))
        if not m or m.group(1).lower() not in STATUS_ADR:
            erro(f"{rel(f)}: Status ausente ou inválido")
        if f.name not in indice:
            erro(f"{rel(f)}: não consta no índice docs/ADRs/README.md")
    # template único: a cópia distribuída na skill deve ser idêntica
    copia = RAIZ / "skills" / "adr-padroes-java" / "assets" / "adr-template.md"
    if not copia.exists() or ler(copia) != ler(pasta / "0000-template.md"):
        erro("skills/adr-padroes-java/assets/adr-template.md difere de docs/ADRs/0000-template.md (copie o template)")


# ---------- IDs de regras verificáveis ----------
ID_RE = r"[A-Z]{2,4}(?:-[A-Z0-9]{2,4})+-\d{2}"


def validar_ids_regras():
    """Todo ID citado com prefixo registrado deve existir numa tabela de checklist-*.md (sem citação órfã)."""
    registro = set()
    for f in (RAIZ / "skills" / "revisao-de-codigo-java" / "references").glob("checklist-*.md"):
        registro.update(re.findall(r"^\|\s*`(" + ID_RE + r")`", ler(f), re.M))
    if not registro:
        return erro("registro de regras vazio (checklist-*.md sem tabelas 'Regras verificáveis')")
    prefixos = {i.split("-")[0] for i in registro}
    arquivos = list((RAIZ / "skills").rglob("*.md")) + list((RAIZ / "skills").rglob("evals.json")) + list((RAIZ / "agents").glob("*.md"))
    for f in arquivos:
        for i in set(re.findall(r"\b(" + ID_RE + r")\b", ler(f))):
            if i.split("-")[0] in prefixos and i not in registro:
                erro(f"{rel(f)}: ID de regra inexistente no registro: {i}")


# ---------- documentos da raiz ----------
def validar_docs_raiz():
    for nome in ("AGENTS.md", "README.md", "CLAUDE.md"):
        p = RAIZ / nome
        if not p.exists() or not p.read_text(encoding="utf-8").strip():
            erro(f"{nome} ausente ou vazio")
    ag = RAIZ / "AGENTS.md"
    if ag.exists() and len(ag.read_bytes()) > 16 * 1024:
        erro("AGENTS.md excede 16 KiB (o Devin injeta só os primeiros 16384 bytes)")


def main():
    validar_plugin()
    validar_skills()
    validar_agents()
    validar_hooks()
    validar_rules()
    validar_adrs()
    validar_ids_regras()
    validar_docs_raiz()
    for a in AVISOS:
        print("AVISO:", a)
    for e in ERROS:
        print("ERRO:", e)
    print(f"\n{len(ERROS)} erro(s), {len(AVISOS)} aviso(s)")
    sys.exit(1 if ERROS else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
