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
    try:
        return p.relative_to(RAIZ).as_posix()
    except ValueError:  # fixture de teste fora do repositório
        return p.as_posix()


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


# ---------- ADRs de time (docs/ADrsTeam) ↔ registro de regras ----------
def registro_regras():
    """ID -> (nível, severidade, ajustável), lido das tabelas dos checklist-*.md."""
    reg = {}
    for f in (RAIZ / "skills" / "revisao-de-codigo-java" / "references").glob("checklist-*.md"):
        for linha in ler(f).split("\n"):
            m = re.match(r"\|\s*`(" + ID_RE + r")`\s*\|(.*)", linha)
            if m:
                c = [x.strip() for x in ("|" + m.group(2)).split("|")][1:]
                reg[m.group(1)] = (c[1], c[2], c[3])
    return reg


def validar_adrs_time():
    pasta = RAIZ / "docs" / "ADrsTeam"
    if not pasta.is_dir():
        return
    reg = registro_regras()
    indice = ler(pasta / "README.md") if (pasta / "README.md").exists() else ""
    if not indice:
        erro("docs/ADrsTeam/README.md ausente")
    vistos = set()
    for f in sorted(pasta.glob("[0-9][0-9][0-9][0-9]-*.md")):
        t = ler(f)
        m = re.search(r"\*\*Status:\*\*\s*(\S+)", t)
        if not m or m.group(1).lower() not in STATUS_ADR:
            erro(f"{rel(f)}: Status ausente ou inválido")
        if f.name not in indice:
            erro(f"{rel(f)}: não consta no índice docs/ADrsTeam/README.md")
        pref = re.search(r"\*\*Assunto/prefixo:\*\*.*`([A-Z]{2,4})`", t)
        if not pref:
            erro(f"{rel(f)}: Assunto/prefixo ausente")
            continue
        corpo = t.split("### Regras verificáveis")[1].split("\n## ")[0] if "### Regras verificáveis" in t else ""
        ids = set()
        for linha in corpo.split("\n"):
            r = re.match(r"\|\s*`(" + ID_RE + r")`\s*\|(.*)", linha)
            if not r:
                continue
            c = [x.strip() for x in ("|" + r.group(2)).split("|")][1:]
            rid = r.group(1)
            ids.add(rid)
            if rid in vistos:
                erro(f"{rel(f)}: ID duplicado entre ADRs de time: {rid}")
            vistos.add(rid)
            if rid.split("-")[0] != pref.group(1):
                erro(f"{rel(f)}: {rid} não pertence ao prefixo {pref.group(1)}")
            if rid not in reg:
                erro(f"{rel(f)}: ID inexistente no registro: {rid}")
            elif (c[1], c[2], c[3]) != reg[rid]:
                erro(f"{rel(f)}: {rid} diverge do registro (ADR={tuple(c[1:4])}, registro={reg[rid]})")
        if not ids:
            erro(f"{rel(f)}: sem tabela 'Regras verificáveis'")
        completos = {i for i in reg if i.split("-")[0] == pref.group(1)}
        if ids and completos - ids:
            erro(f"{rel(f)}: regras do registro ausentes na ADR: {sorted(completos - ids)}")
        ajustes = t.split("## Ajustes do projeto")[1].split("\n## ")[0] if "## Ajustes do projeto" in t else ""
        for rid in re.findall(r"`(" + ID_RE + r")`", ajustes):
            if rid in reg and reg[rid][2].lower() != "sim":
                erro(f"{rel(f)}: ajuste em regra não ajustável: {rid}")
    # índice: total de regras
    mt = re.search(r"Total: (\d+) regras", indice)
    if not mt or int(mt.group(1)) != len(reg):
        erro(f"docs/ADrsTeam/README.md: Total {mt.group(1) if mt else '?'} difere do registro ({len(reg)}); rode scripts/gerar_adrs_time.py")
    # checklist-pr: exatamente as regras DEVE / NÃO DEVE
    cpr = pasta / "checklist-pr.md"
    if cpr.exists():
        no_pr = set(re.findall(r"`(" + ID_RE + r")`", ler(cpr)))
        criticas = {i for i, v in reg.items() if v[0] in ("DEVE", "NÃO DEVE")}
        if no_pr != criticas:
            erro(f"docs/ADrsTeam/checklist-pr.md diverge das regras DEVE/NÃO DEVE: {sorted(no_pr ^ criticas)[:5]}")
    # exemplos ❌/✅ citam ID do prefixo da própria ADR e ADR de time usa a citação ADR-TIME
    for f in sorted(pasta.glob("[0-9][0-9][0-9][0-9]-*.md")):
        t = ler(f)
        pref = re.search(r"\*\*Assunto/prefixo:\*\*.*`([A-Z]{2,4})`", t)
        for ex in re.findall(r"\*\*[❌✅] (" + ID_RE + r")\*\*", t):
            if pref and ex.split("-")[0] != pref.group(1):
                erro(f"{rel(f)}: exemplo com ID de outro prefixo: {ex}")
        if re.search(r"\(ADR-\d{4}\)", t):
            erro(f"{rel(f)}: citação ambígua (use ADR-TIME-NNNN para ADR de time)")
    # cópia embutida na skill de review deve ser idêntica
    emb = RAIZ / "skills" / "revisao-de-codigo-java" / "assets" / "adrs-time"
    nomes_orig = sorted(x.name for x in pasta.glob("*.md"))
    nomes_emb = sorted(x.name for x in emb.glob("*.md")) if emb.is_dir() else []
    if nomes_orig != nomes_emb or any(ler(pasta / n) != ler(emb / n) for n in nomes_orig if (emb / n).exists()):
        erro("skills/revisao-de-codigo-java/assets/adrs-time difere de docs/ADrsTeam (rode scripts/gerar_adrs_time.py)")
    # todo ID do registro deve estar coberto por alguma ADR de time (escopo: 16 assuntos)
    if vistos:
        faltam = sorted(set(reg) - vistos)
        if faltam:
            aviso(f"docs/ADrsTeam: {len(faltam)} regra(s) do registro sem ADR de time: {faltam[:5]}...")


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


# ---------- Pix Automático: ADRs PXA, cópia embutida, agenda, checklist e documentação ----------
# Decisão: ADR-PIXAUTO-0001 e ADR-0011. As funções recebem a raiz, para os testes usarem fixtures.
PXA_AREAS = {"VAR", "AUT", "GAU", "AGD", "GAG", "EFT", "DEV", "LIM", "CTA", "COM", "DEB"}
PXA_COLUNAS = ["ID", "Regra", "Nível", "Severidade", "Ajustável", "Variante", "Vigência",
               "Fonte normativa", "Como detectar", "Não é violação", "Explicação"]
PXA_NIVEL = {"Crítico": ("DEVE", "NÃO DEVE"), "Importante": ("DEVERIA", "NÃO DEVERIA"), "Menor": ("RECOMENDADO",)}
PXA_VARIANTES = {"direto", "indireto", "open-finance"}
PXA_ID_RE = re.compile(r"^PXA-([A-Z]{3})-\d{2}$")
PXA_CITA_RE = re.compile(r"\bPXA-[A-Z]{3}-\d{2}\b")
PXA_DEF_RE = re.compile(r"^\|\s*`(PXA-[A-Z]{3}-\d{2})`\s*\|", re.M)
PXA_VIG_RE = [re.compile(r"^desde (\d{4}-\d{2}-\d{2})$"), re.compile(r"^a partir de (\d{4}-\d{2}-\d{2})$"),
              re.compile(r"^(\d{4}-\d{2}-\d{2}) a (\d{4}-\d{2}-\d{2})$")]
PXA_INTERPRETACAO_RE = re.compile(r"\b[DL]\d{1,2}\b|interpreta|leitura nossa", re.I)
DOC_PIX = "docs/01-pix-auto-documentacao-vigente"
ADRS_PIX = "docs/ADRsPixauto"
ASSETS_PIX = "skills/pix-automatico-regras/assets"


def _ancoras_md(caminho):
    """Âncoras de um .md, com o mesmo critério do GitHub (títulos repetidos ganham sufixo -1, -2)."""
    contagem, saida, dentro = {}, set(), False
    for ln in ler(caminho).split("\n"):
        if ln.startswith("```"):
            dentro = not dentro
            continue
        if dentro:
            continue
        m = re.match(r"^#{1,6}\s+(.*)$", ln)
        if m:
            s = re.sub(r"[^\w\s-]", "", re.sub(r"[`*_]", "", m.group(1).strip().lower())).replace(" ", "-")
            n = contagem.get(s, 0)
            saida.add(s if n == 0 else f"{s}-{n}")
            contagem[s] = n + 1
    return saida


def _vigente(vig, ref):
    """True se a vigência cobre a data de referência; None se a vigência for malformada."""
    m = PXA_VIG_RE[2].match(vig)
    if m:
        return m.group(1) <= ref <= m.group(2)
    for rx in PXA_VIG_RE[:2]:
        m = rx.match(vig)
        if m:
            return m.group(1) <= ref
    return None


def _iso(dd_mm_aaaa):
    d, m, a = dd_mm_aaaa.split("/")
    return f"{a}-{m}-{d}"


def _regras_pxa(texto):
    """Linhas das tabelas com o cabeçalho de anatomia PXA, como lista de (linha_no, celulas)."""
    linhas = texto.split("\n")
    cab = "| " + " | ".join(PXA_COLUNAS) + " |"
    achadas = []
    i = 0
    while i < len(linhas):
        if linhas[i].strip() == cab:
            i += 2
            while i < len(linhas) and linhas[i].startswith("|"):
                achadas.append((i + 1, [c.strip() for c in linhas[i].strip().strip("|").split("|")]))
                i += 1
        i += 1
    return achadas


def _ler_adrs_pix(raiz):
    """(regras, erros_de_forma) das ADRs Pix Automático. Cada regra é dict com 'arquivo', 'linha' e os campos."""
    regras, erros = [], []
    for f in sorted((raiz / ADRS_PIX).glob("ADR-PIXAUTO-*.md")):
        for linha, celulas in _regras_pxa(ler(f)):
            if len(celulas) != len(PXA_COLUNAS):
                erros.append(f"{rel(f)}:{linha}: anatomia PXA com {len(celulas)} colunas; esperadas {len(PXA_COLUNAS)}")
                continue
            r = dict(zip(PXA_COLUNAS, celulas))
            r["arquivo"], r["linha"] = f, linha
            regras.append(r)
    return regras, erros


def checar_pixauto(raiz, copia=True, hoje=None):
    """Checagens do Pix Automático. Devolve (erros, avisos). `copia=False` pula a comparação com a geração."""
    from datetime import date
    erros, avisos = [], []
    hoje = hoje or date.today().isoformat()
    adrs_dir = raiz / ADRS_PIX
    if not adrs_dir.exists():
        return erros, avisos  # repositório sem o conhecimento Pix Automático
    readme = adrs_dir / "README.md"
    fm, _ = frontmatter(ler(readme)) if readme.exists() else (None, "")
    ref = (fm or {}).get("normas_conferidas_em", "")
    if not ref:
        erros.append(f"{ADRS_PIX}/README.md: front matter sem normas_conferidas_em (data de referência)")
        return erros, avisos

    # 1) regras: anatomia, níveis, ajustável, vigência, fonte, explicação
    regras, erros_forma = _ler_adrs_pix(raiz)
    erros += erros_forma
    vistos = {}
    for r in regras:
        id_ = r["ID"]
        mid = PXA_ID_RE.match(id_)
        ref_r = f"{rel(r['arquivo'])}:{r['linha']} {id_}"
        if not mid:
            erros.append(f"{ref_r}: ID fora do padrão PXA-<AREA>-<NN>")
            continue
        if mid.group(1) not in PXA_AREAS:
            erros.append(f"{ref_r}: área {mid.group(1)} inválida")
        if id_ in vistos:
            erros.append(f"{ref_r}: ID repetido (também em {vistos[id_]})")
        vistos[id_] = rel(r["arquivo"])
        sev, niv = r["Severidade"], r["Nível"]
        if sev not in PXA_NIVEL or niv not in PXA_NIVEL[sev]:
            erros.append(f"{ref_r}: nível '{niv}' incoerente com a severidade '{sev}'")
        if r["Ajustável"] not in ("sim", "não"):
            erros.append(f"{ref_r}: Ajustável deve ser 'sim' ou 'não'")
        variantes = [v.strip() for v in r["Variante"].split(",")]
        if variantes != ["todas"] and not all(v in PXA_VARIANTES for v in variantes):
            erros.append(f"{ref_r}: Variante '{r['Variante']}' inválida")
        if _vigente(r["Vigência"], ref) is None:
            erros.append(f"{ref_r}: Vigência malformada: '{r['Vigência']}'")
        fonte = r["Fonte normativa"]
        if not re.search(r"\d", fonte):
            erros.append(f"{ref_r}: Fonte normativa sem versão, artigo ou seção")
        if re.search(r"NotebookLM", fonte, re.I) and not re.search(r"Res\.|IN |Manual|Catálogo|Regulamento|API|Requisitos|Guia", fonte):
            erros.append(f"{ref_r}: fonte só do NotebookLM (pista, não norma)")
        interpretativa = bool(PXA_INTERPRETACAO_RE.search(fonte))
        if r["Ajustável"] == "não" and interpretativa:
            erros.append(f"{ref_r}: fonte cita divergência ou lacuna, mas Ajustável é 'não'")
        if r["Ajustável"] == "sim" and not interpretativa:
            erros.append(f"{ref_r}: Ajustável 'sim' sem citar divergência (D*), lacuna (L*) ou interpretação na fonte")
        mexp = re.search(r"\[ver\]\(([^)]+)\)", r["Explicação"])
        if not mexp:
            erros.append(f"{ref_r}: coluna Explicação sem link")
        else:
            alvo_txt, _, ancora = mexp.group(1).partition("#")
            alvo = (r["arquivo"].parent / alvo_txt).resolve()
            if not alvo.exists():
                erros.append(f"{ref_r}: link de Explicação quebrado: {alvo_txt}")
            elif ancora and ancora not in _ancoras_md(alvo):
                erros.append(f"{ref_r}: âncora de Explicação inexistente: #{ancora}")

    # 2) agenda: toda data 'a partir de' precisa estar na agenda do README
    agenda = set()
    if readme.exists():
        for m in re.finditer(r"^\|\s*(\d{2}/\d{2}/\d{4})\s*\|", ler(readme), re.M):
            agenda.add(_iso(m.group(1)))
        if "## Agenda de vigência" not in ler(readme):
            erros.append(f"{ADRS_PIX}/README.md: seção 'Agenda de vigência' ausente")
    for r in regras:
        m = re.match(r"^a partir de (\d{4}-\d{2}-\d{2})$", r["Vigência"])
        if m and m.group(1) not in agenda:
            erros.append(f"{rel(r['arquivo'])}: {r['ID']} começa em {m.group(1)}, sem linha na agenda do README")

    # 3) índice: toda ADR no README, e status válido
    indexadas = set(re.findall(r"\[ADR-PIXAUTO-(\d{4})\]\(", ler(readme))) if readme.exists() else set()
    for f in sorted(adrs_dir.glob("ADR-PIXAUTO-*.md")):
        num = f.name.split("-")[2]
        if num not in indexadas:
            erros.append(f"{rel(f)}: ADR fora do índice de {ADRS_PIX}/README.md")
        st = re.search(r"^- \*\*Status:\*\*\s*(.+)$", ler(f), re.M)
        if not st or not st.group(1).strip().lower().startswith(STATUS_ADR):
            erros.append(f"{rel(f)}: Status ausente ou inválido")

    # 4) checklist = regras DEVE/NÃO DEVE vigentes na data de referência
    esperado = {r["ID"] for r in regras
                if r["Nível"] in ("DEVE", "NÃO DEVE") and _vigente(r["Vigência"], ref)}
    cl = adrs_dir / "checklist-validacao.md"
    if not cl.exists():
        erros.append(f"{ADRS_PIX}/checklist-validacao.md ausente")
    else:
        listado = set(re.findall(r"^- \[[ x]\] (PXA-[A-Z]{3}-\d{2}) \((?:DEVE|NÃO DEVE)\)", ler(cl), re.M))
        for i in sorted(esperado - listado):
            erros.append(f"checklist-validacao.md: falta {i} (regra DEVE/NÃO DEVE vigente)")
        for i in sorted(listado - esperado):
            erros.append(f"checklist-validacao.md: {i} listada, mas não é DEVE/NÃO DEVE vigente")

    # 5) definições fora de ADRsPixauto (a cópia embutida é permitida) e citações órfãs
    copia_rel = f"{ASSETS_PIX}/adrs-pixauto"
    definidos = set(vistos)
    for base in [raiz / "docs", raiz / "skills", raiz / "agents"]:
        if not base.exists():
            continue
        for f in base.rglob("*.md"):
            r_ = rel(f)
            if r_.startswith(ADRS_PIX) or r_.startswith(copia_rel):
                continue
            if PXA_DEF_RE.search(ler(f)):
                erros.append(f"{r_}: definição de regra PXA fora de {ADRS_PIX}")
    for base in [raiz / DOC_PIX, raiz / "skills", raiz / "agents", raiz / ADRS_PIX]:
        if not base.exists():
            continue
        arquivos = list(base.rglob("*.md")) + list(base.rglob("evals.json"))
        for f in arquivos:
            for i in sorted(set(PXA_CITA_RE.findall(ler(f)))):
                if i not in definidos:
                    erros.append(f"{rel(f)}: citação órfã, {i} não existe em {ADRS_PIX}")

    # 6) documentação: sem .drawio/.svg/.zip/desenhos, links resolvendo, catálogo e datas
    doc = raiz / DOC_PIX
    if doc.exists():
        for f in doc.rglob("*"):
            if f.suffix in (".drawio", ".svg", ".zip") or (f.is_dir() and f.name == "desenhos"):
                erros.append(f"{rel(f)}: arquivo ou pasta proibido na documentação (desenhos são Mermaid)")
        for f in doc.rglob("*.md"):
            t = ler(f)
            if re.search(r"\]\([^)]*\.svg\)", t):
                erros.append(f"{rel(f)}: imagem .svg remanescente")
            for m in re.finditer(r"\]\(([^)\s#]+)", t):
                alvo_txt = m.group(1)
                if alvo_txt.startswith(("http", "mailto")):
                    continue
                if not (f.parent / alvo_txt).exists():
                    erros.append(f"{rel(f)}: link quebrado para {alvo_txt}")
    books = raiz / "docs" / "01-todos-books-spi"
    if books.exists():
        for f in books.rglob("*.zip"):
            erros.append(f"{rel(f)}: .zip no repositório (use a pasta vX.Y.Z)")
        if (books / "compactados").exists():
            erros.append(f"{rel(books / 'compactados')}: pasta compactados/ não deve existir")
    catalogos = {}
    for f in (doc.rglob("*.md") if doc.exists() else []):
        m, _ = frontmatter(ler(f))
        if m and m.get("catalogo_spi"):
            catalogos.setdefault(m["catalogo_spi"], []).append(rel(f))
    ref_cat = (fm or {}).get("catalogo_spi")
    if len(catalogos) > 1 or (ref_cat and ref_cat not in catalogos):
        avisos.append(f"catalogo_spi divergente entre documentos: {sorted(catalogos)} (referência {ref_cat})")
    for f in ([doc / "README.md", raiz / "docs" / "00-normas-gerais-vigentes" / "README.md"] if doc.exists() else []):
        if not f.exists():
            continue
        m, _ = frontmatter(ler(f))
        for chave in ("revisar_ate", "proxima_revisao_obrigatoria"):
            if m and m.get(chave) and m[chave] < hoje:
                avisos.append(f"{rel(f)}: {chave} {m[chave]} vencida")

    # 7) cópia embutida idêntica à geração (só no repositório real)
    if copia and raiz == RAIZ:
        sys.path.insert(0, str(RAIZ / "scripts"))
        import sincronizar_pixauto as S
        esperado_copia = S.gerar()
        assets = raiz / ASSETS_PIX
        real = {}
        if assets.exists():
            for p in assets.rglob("*"):
                if p.is_file():
                    if p.suffix != ".md":
                        erros.append(f"{rel(p)}: binário ou arquivo que não é .md na cópia embutida")
                    else:
                        real[p.relative_to(assets).as_posix()] = ler(p)
        for k in sorted(set(esperado_copia) - set(real)):
            erros.append(f"{ASSETS_PIX}/{k}: ausente na cópia (rode scripts/sincronizar_pixauto.py)")
        for k in sorted(set(real) - set(esperado_copia)):
            erros.append(f"{ASSETS_PIX}/{k}: sobra na cópia (rode scripts/sincronizar_pixauto.py)")
        for k in sorted(set(esperado_copia) & set(real)):
            if esperado_copia[k] != real[k]:
                erros.append(f"{ASSETS_PIX}/{k}: diferente da geração (rode scripts/sincronizar_pixauto.py)")
    for irma in ("pix-automatico-fluxos", "pix-automatico-comparativo"):
        for nome in ("documentacao", "adrs-pixauto", "normas"):
            if (raiz / "skills" / irma / "assets" / nome).exists():
                erros.append(f"skills/{irma}/assets/{nome}: cópia duplicada; a skill lê ../pix-automatico-regras/assets")

    return erros, avisos


def main():
    validar_plugin()
    validar_skills()
    validar_agents()
    validar_hooks()
    validar_rules()
    validar_adrs()
    validar_adrs_time()
    validar_ids_regras()
    validar_docs_raiz()
    e_pix, a_pix = checar_pixauto(RAIZ)
    ERROS.extend(e_pix)
    AVISOS.extend(a_pix)
    for a in AVISOS:
        print("AVISO:", a)
    for e in ERROS:
        print("ERRO:", e)
    print(f"\n{len(ERROS)} erro(s), {len(AVISOS)} aviso(s)")
    sys.exit(1 if ERROS else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
