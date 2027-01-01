from contextlib import redirect_stdout
import io
import json
import unittest

from agentstack.catalog import CatalogError, build_plan, get_tool, list_tools, load_catalog, validate_catalog
from agentstack.cli import main


class TestAgentStack(unittest.TestCase):
    def _run(self, *args: str) -> tuple[int, dict]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(list(args))
        return code, json.loads(buf.getvalue())

    def test_catalog_valid_and_cli_commands(self) -> None:
        code, val = self._run("validate")
        self.assertEqual(code, 0)
        self.assertTrue(val["valid"])
        self.assertGreaterEqual(val["tools"], 10)

        code2, listed = self._run("list", "--layer", "guardrails")
        self.assertEqual(code2, 0)
        ids = {t["id"] for t in listed["tools"]}
        self.assertIn("smartbot", ids)
        self.assertIn("clipproof", ids)

        code3, plan = self._run("plan", "--preset", "solo-founder")
        self.assertEqual(code3, 0)
        step_ids = [s["id"] for s in plan["steps"]]
        self.assertEqual(step_ids, ["orca", "caveman", "smartbot", "context7"])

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

    def test_schema_rejects_non_github_url(self) -> None:
        data = load_catalog()
        data["tools"][0]["url"] = "http://evil.example/script.sh"
        with self.assertRaises(CatalogError):
            validate_catalog(data)

    def test_plan_markdown_contains_upstream_links_and_checkboxes(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["plan", "--preset", "solo-founder", "--format", "md"])
        self.assertEqual(code, 0)
        plan = build_plan(load_catalog(), "solo-founder")
        for step in plan["steps"]:
            self.assertIn(f"- [ ] [{step['name']}]({step['official_url']})", buf.getvalue())
        self.assertIn(plan["note"], buf.getvalue())


if __name__ == "__main__":
    unittest.main()
