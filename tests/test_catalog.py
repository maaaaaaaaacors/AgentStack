from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest

from agentstack.catalog import CatalogError, load_catalog, validate_catalog
from agentstack.cli import main
from agentstack.doctor import build_agent_prompt, run_doctor


class TestAgentStack(unittest.TestCase):
    def _run_raw(self, *args: str) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(list(args))
        return code, buf.getvalue()

    def _run(self, *args: str) -> tuple[int, dict]:
        code, raw = self._run_raw(*args)
        return code, json.loads(raw)

    def test_catalog_valid_and_cli_commands(self) -> None:
        code, val = self._run("validate")
        self.assertEqual(code, 0)
        self.assertTrue(val["valid"])
        self.assertEqual(val["tools"], 14)

        code2, listed = self._run("list", "--layer", "guardrails")
        self.assertEqual(code2, 0)
        ids = {t["id"] for t in listed["tools"]}
        self.assertIn("smartbot", ids)
        self.assertIn("clipproof", ids)
        self.assertIn("ast-grep", ids)
        self.assertIn("repomix", ids)

        code3, plan = self._run("plan", "--preset", "solo-founder")
        self.assertEqual(code3, 0)
        step_ids = [s["id"] for s in plan["steps"]]
        self.assertEqual(step_ids, ["orca", "lidawake", "caveman", "ccusage", "smartbot", "context7"])

    def test_show_and_invalid_inputs_return_exit_2(self) -> None:
        code, item = self._run("show", "orca")
        self.assertEqual(code, 0)
        self.assertEqual(item["repo"], "stablyai/orca")

        code_bad, err = self._run("show", "does-not-exist")
        self.assertEqual(code_bad, 2)
        self.assertIn("error", err)

        code_bad_preset, err2 = self._run("plan", "--preset", "nonexistent")
        self.assertEqual(code_bad_preset, 2)
        self.assertIn("error", err2)

    def test_schema_rejects_bad_url_license_repo_mismatch_and_duplicates(self) -> None:
        data = load_catalog()
        data["tools"][0]["url"] = "http://evil.example/script.sh"
        with self.assertRaises(CatalogError):
            validate_catalog(data)

        data2 = load_catalog()
        data2["tools"][1]["job"] = data2["tools"][0]["job"]
        with self.assertRaises(CatalogError):
            validate_catalog(data2)

        data3 = load_catalog()
        data3["tools"][0]["license"] = "   "
        with self.assertRaises(CatalogError):
            validate_catalog(data3)

        data4 = load_catalog()
        data4["tools"][0]["repo"] = "someone/else"
        with self.assertRaises(CatalogError):
            validate_catalog(data4)

        data5 = load_catalog()
        data5["presets"]["solo-founder"]["tools"].append("orca")
        with self.assertRaises(CatalogError):
            validate_catalog(data5)

    def test_doctor_strict_detection_os_awareness_and_plain_prompt(self) -> None:
        data = load_catalog()
        with tempfile.TemporaryDirectory() as tmp:
            fake_home = Path(tmp)
            # Empty file named smartbot-disabled.txt must NOT be detected as an installed skill!
            skills_dir = fake_home / ".claude" / "skills"
            skills_dir.mkdir(parents=True)
            (skills_dir / "smartbot-disabled.txt").write_text("", encoding="utf-8")

            res_empty = run_doctor(
                data,
                preset="solo-founder",
                which_fn=lambda _cmd: None,
                home=fake_home,
                os_name="Darwin",
                check_mac_apps=False,
            )
            self.assertEqual(res_empty["score"], 0)
            self.assertEqual(res_empty["detected_count"], 0)

            # On Linux, lidawake is not_applicable and excluded from score denominator
            res_linux = run_doctor(
                data,
                preset="solo-founder",
                which_fn=lambda _cmd: None,
                home=fake_home,
                os_name="Linux",
                check_mac_apps=False,
            )
            self.assertEqual(res_linux["applicable_count"], 5)
            self.assertEqual([c["id"] for c in res_linux["not_applicable"]], ["lidawake"])

            # Real SKILL.md directories + binaries detected; missing Layer 4 must NOT claim all layers active!
            (skills_dir / "caveman").mkdir()
            (skills_dir / "caveman" / "SKILL.md").write_text("# Caveman\n", encoding="utf-8")
            (skills_dir / "smartbot-verify").mkdir()
            (skills_dir / "smartbot-verify" / "SKILL.md").write_text("# SmartBot\n", encoding="utf-8")

            res_partial = run_doctor(
                data,
                preset="solo-founder",
                which_fn=lambda cmd: f"/usr/bin/{cmd}" if cmd in {"orca", "lid-awake", "ccusage"} else None,
                home=fake_home,
                os_name="Darwin",
                check_mac_apps=False,
            )
            self.assertNotIn("skills-docs", res_partial["active_layers"])
            self.assertIn("Partial", res_partial["tier"])
            self.assertEqual(res_partial["detected_count"], 5)

            # `claude` alone must NOT mark `codex-cli`, and `sg` alone must NOT mark `ast-grep`
            res_audit = run_doctor(
                data,
                preset="codebase-audit",
                which_fn=lambda cmd: "/usr/bin/x" if cmd in {"claude", "sg"} else None,
                home=fake_home,
                os_name="Linux",
                check_mac_apps=False,
            )
            audit_detected_ids = {c["id"] for c in res_audit["detected"]}
            self.assertNotIn("codex-cli", audit_detected_ids)
            self.assertNotIn("ast-grep", audit_detected_ids)
            self.assertEqual(audit_detected_ids, {"smartbot"})

            # Plain-text prompt skips detected tools cleanly and contains zero escaped JSON newlines
            pr = build_agent_prompt(
                data,
                preset_name="solo-founder",
                skip_detected=True,
                which_fn=lambda cmd: f"/usr/bin/{cmd}" if cmd in {"orca", "lid-awake", "ccusage"} else None,
                home=fake_home,
                os_name="Darwin",
                check_mac_apps=False,
            )
            self.assertEqual(pr["tool_count"], 1)  # only context7 remains
            self.assertIn("Context7", pr["prompt"])
            self.assertNotIn("pip install", pr["prompt"])

        # CLI `prompt` outputs plain copyable text by default (not JSON)
        code_txt, txt = self._run_raw("prompt", "--preset", "solo-founder")
        self.assertEqual(code_txt, 0)
        self.assertIn("1. Orca", txt)
        self.assertNotIn('\\n', txt)

        # `doctor --preset all` must suggest a valid prompt preset (never invalid `--preset all`)
        code_all, doc_all = self._run("doctor", "--preset", "all")
        self.assertEqual(code_all, 0)
        self.assertNotIn("--preset all", doc_all["next_step"])
        self.assertIn("--preset solo-founder", doc_all["next_step"])


if __name__ == "__main__":
    unittest.main()
