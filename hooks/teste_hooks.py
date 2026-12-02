"""Testes dos hooks (stdlib). Executar: python -m unittest discover -s hooks -p "teste_*.py"."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

AQUI = Path(__file__).parent


def rodar(script, evento, env_extra=None):
    env = dict(os.environ, PYTHONIOENCODING="utf-8", **(env_extra or {}))
    return subprocess.run([sys.executable, str(AQUI / script)], input=json.dumps(evento), capture_output=True,
                          text=True, encoding="utf-8", env=env)


class TesteHooks(unittest.TestCase):
    def test_guarda_bloqueia_push_forcado_main(self):
        r = rodar("guarda_exec.py", {"tool_input": {"command": "git push --force origin main"}})
        self.assertEqual(r.returncode, 2)
        self.assertEqual(json.loads(r.stdout)["decision"], "block")

    def test_guarda_libera_build_normal(self):
        r = rodar("guarda_exec.py", {"tool_input": {"command": "mvn clean verify"}})
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, "")

    def test_guarda_tolera_evento_vazio(self):
        r = rodar("guarda_exec.py", {})
        self.assertEqual(r.returncode, 0)

    def test_skip_tests_gera_contexto(self):
        r = rodar("evidencia_build.py", {"tool_input": {"command": "mvn verify -DskipTests"}})
        self.assertEqual(r.returncode, 0)
        self.assertIn("TST-EVD-01", json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"])

    def test_edicao_java_gera_lembrete(self):
        r = rodar("lembrete_revisao.py", {"tool_input": {"file_path": "src/A.java"}})
        self.assertIn("java-revisor", json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"])

    def test_edicao_nao_java_fica_quieta(self):
        r = rodar("lembrete_revisao.py", {"tool_input": {"file_path": "README.md"}})
        self.assertEqual(r.stdout, "")

    def test_sessao_lista_adrs_aceitas(self):
        raiz = AQUI.parent
        r = rodar("contexto_adrs.py", {}, {"DEVIN_PROJECT_DIR": str(raiz)})
        self.assertEqual(r.returncode, 0)
        self.assertIn("ADR-0001", json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"])


    def test_sessao_lista_adrs_de_time_embutidas_sem_pasta_no_projeto(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            r = rodar("contexto_adrs.py", {}, {"DEVIN_PROJECT_DIR": d})
            ctx = json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]
            self.assertIn("ADR-TIME", ctx)
            self.assertIn("ADR-TIME-0005", ctx)

    def test_sessao_inclui_adrs_de_time_somente_aceitas(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            pasta = Path(d) / "docs" / "ADrsTeam"
            pasta.mkdir(parents=True)
            (pasta / "0001-a.md").write_text("# ADR-0001: Aceita\n\n- **Status:** Aceita\n", encoding="utf-8")
            (pasta / "0002-b.md").write_text("# ADR-0002: Proposta\n\n- **Status:** Proposta\n", encoding="utf-8")
            r = rodar("contexto_adrs.py", {}, {"DEVIN_PROJECT_DIR": d})
            ctx = json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]
            self.assertIn("ADR-0001", ctx)
            self.assertNotIn("ADR-0002", ctx)


if __name__ == "__main__":
    unittest.main()
