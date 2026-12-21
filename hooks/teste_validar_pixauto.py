"""Testes das checagens do Pix Automático do validar.py (stdlib). Executar: python -m unittest discover -s hooks -p "teste_*.py"."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validar as V  # noqa: E402

CABECALHO = "| " + " | ".join(V.PXA_COLUNAS) + " |\n|" + "---|" * len(V.PXA_COLUNAS) + "\n"


def linha_regra(**campos):
    """Uma linha de regra PXA com valores válidos por padrão; campos sobrescrevem."""
    base = {"ID": "PXA-AUT-01", "Regra": "O recebedor DEVE confirmar a autorização.", "Nível": "DEVE",
            "Severidade": "Crítico", "Ajustável": "não", "Variante": "todas", "Vigência": "desde 2025-06-16",
            "Fonte normativa": "Res. BCB 1/2020, art. 11-T", "Como detectar": "Ausência de confirmação",
            "Não é violação": "Confirmação em tela", "Explicação": "[ver](../01-pix-auto-documentacao-vigente/autorizacao.md#regras)"}
    base.update(campos)
    return "| " + " | ".join(base[c] for c in V.PXA_COLUNAS) + " |"


class RepoPixFixture:
    """Monta um repositório mínimo com ADRs, checklist, documentação e a agenda."""

    def __init__(self, pasta, regras=None, checklist=None, readme_extra="", adr_extra=""):
        self.raiz = Path(pasta)
        adrs = self.raiz / V.ADRS_PIX
        adrs.mkdir(parents=True)
        (self.raiz / V.DOC_PIX).mkdir(parents=True)
        (self.raiz / V.DOC_PIX / "autorizacao.md").write_text("# Autorização\n\n## Regras\n\ntexto\n", encoding="utf-8")
        regras = regras if regras is not None else [linha_regra()]
        (adrs / "README.md").write_text(
            "---\nnormas_conferidas_em: 2026-12-20\n---\n\n# ADRs\n\n## Índice\n\n"
            "| ADR | Título |\n|---|---|\n| [ADR-PIXAUTO-0003](ADR-PIXAUTO-0003-autorizacao.md) | Autorização |\n\n"
            "## Agenda de vigência\n\n| Data | O que muda | Regras |\n|---|---|---|\n" + readme_extra,
            encoding="utf-8")
        (adrs / "ADR-PIXAUTO-0003-autorizacao.md").write_text(
            "# ADR-PIXAUTO-0003: Autorização\n\n- **Status:** Aceita\n\n## Regras verificáveis\n\n"
            + CABECALHO + "\n".join(regras) + "\n" + adr_extra, encoding="utf-8")
        if checklist is None:
            checklist = ["- [ ] PXA-AUT-01 (DEVE): O recebedor DEVE confirmar a autorização. (ADR-PIXAUTO-0003)"]
        (adrs / "checklist-validacao.md").write_text("\n".join(checklist) + "\n", encoding="utf-8")

    def checar(self):
        return V.checar_pixauto(self.raiz, copia=False, hoje="2026-12-20")


class ChecagemPixAutomatico(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.pasta = self._tmp.name

    def fixture(self, **kw):
        return RepoPixFixture(self.pasta, **kw)

    def test_sem_conhecimento_pix_automatico_nao_gera_erro(self):
        erros, avisos = V.checar_pixauto(Path(self.pasta), copia=False)
        self.assertEqual((erros, avisos), ([], []))

    def test_caso_valido_passa(self):
        self.assertEqual(self.fixture().checar()[0], [])

    def test_nivel_incoerente_com_severidade_e_erro(self):
        f = self.fixture(regras=[linha_regra(Nível="DEVERIA", Severidade="Crítico")])
        erros, _ = f.checar()
        self.assertTrue(any("incoerente com a severidade" in e for e in erros), erros)

    def test_ajustavel_sim_sem_citar_divergencia_e_erro(self):
        f = self.fixture(regras=[linha_regra(Ajustável="sim")])
        erros, _ = f.checar()
        self.assertTrue(any("Ajustável 'sim' sem citar" in e for e in erros), erros)

    def test_ajustavel_nao_citando_divergencia_e_erro(self):
        f = self.fixture(regras=[linha_regra(**{"Fonte normativa": "Res. BCB 1/2020 (divergência D6)"})])
        erros, _ = f.checar()
        self.assertTrue(any("Ajustável é 'não'" in e for e in erros), erros)

    def test_vigencia_malformada_e_erro(self):
        erros, _ = self.fixture(regras=[linha_regra(Vigência="2025-06-16")]).checar()
        self.assertTrue(any("Vigência malformada" in e for e in erros), erros)

    def test_link_de_explicacao_quebrado_e_erro(self):
        erros, _ = self.fixture(regras=[linha_regra(Explicação="[ver](../doc/nao-existe.md)")]).checar()
        self.assertTrue(any("link de Explicação quebrado" in e for e in erros), erros)

    def test_ancora_de_explicacao_inexistente_e_erro(self):
        erros, _ = self.fixture(regras=[linha_regra(Explicação="[ver](../01-pix-auto-documentacao-vigente/autorizacao.md#nao-existe)")]).checar()
        self.assertTrue(any("âncora de Explicação inexistente" in e for e in erros), erros)

    def test_checklist_sem_regra_critica_e_erro(self):
        f = self.fixture(checklist=["- [ ] PXA-AUT-99 (DEVE): outra (ADR-PIXAUTO-0003)"])
        erros, _ = f.checar()
        self.assertTrue(any("falta PXA-AUT-01" in e for e in erros), erros)
        self.assertTrue(any("PXA-AUT-99 listada" in e for e in erros), erros)

    def test_regra_com_vigencia_futura_fica_fora_do_checklist(self):
        futura = linha_regra(ID="PXA-AUT-02", Vigência="a partir de 2027-07-01",
                             Explicação="[ver](../01-pix-auto-documentacao-vigente/autorizacao.md#regras)")
        erros, _ = self.fixture(
            regras=[linha_regra(), futura],
            readme_extra="| 01/07/2027 | Mudança futura | PXA-AUT-02 |\n").checar()
        self.assertEqual(erros, [])

    def test_vigencia_futura_sem_agenda_e_erro(self):
        futura = linha_regra(ID="PXA-AUT-02", Vigência="a partir de 2027-07-01",
                             Explicação="[ver](../01-pix-auto-documentacao-vigente/autorizacao.md#regras)")
        erros, _ = self.fixture(regras=[linha_regra(), futura]).checar()
        self.assertTrue(any("sem linha na agenda" in e for e in erros), erros)

    def test_id_repetido_e_erro(self):
        erros, _ = self.fixture(regras=[linha_regra(), linha_regra()]).checar()
        self.assertTrue(any("ID repetido" in e for e in erros), erros)

    def test_citacao_orfa_em_skill_e_erro(self):
        skill = Path(self.pasta) / "skills" / "x"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("Veja PXA-GAU-09 para mais.\n", encoding="utf-8")
        erros, _ = self.fixture().checar()
        self.assertTrue(any("citação órfã, PXA-GAU-09" in e for e in erros), erros)

    def test_definicao_fora_de_adrs_e_erro(self):
        skill = Path(self.pasta) / "skills" / "x"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("| `PXA-AUT-01` | copiada | DEVE |\n", encoding="utf-8")
        erros, _ = self.fixture().checar()
        self.assertTrue(any("definição de regra PXA fora" in e for e in erros), erros)

    def test_svg_na_documentacao_e_erro(self):
        f = self.fixture()
        (f.raiz / V.DOC_PIX / "desenho.svg").write_text("<svg/>", encoding="utf-8")
        erros, _ = f.checar()
        self.assertTrue(any("proibido na documentação" in e for e in erros), erros)

    def test_adr_fora_do_indice_e_erro(self):
        f = self.fixture()
        (f.raiz / V.ADRS_PIX / "ADR-PIXAUTO-0009-nova.md").write_text(
            "# Nova\n\n- **Status:** Aceita\n", encoding="utf-8")
        erros, _ = f.checar()
        self.assertTrue(any("fora do índice" in e for e in erros), erros)

    def test_anatomia_com_coluna_faltando_e_erro(self):
        linha = "| PXA-AUT-01 | regra | DEVE |"
        erros, _ = self.fixture(regras=[linha]).checar()
        self.assertTrue(any("anatomia PXA" in e for e in erros), erros)


if __name__ == "__main__":
    unittest.main()
