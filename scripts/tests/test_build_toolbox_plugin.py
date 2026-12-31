"""Checks for the generated Glee-fully Toolbox plugin."""
import importlib.util
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("toolbox_builder", ROOT / "scripts/build-toolbox-plugin.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class ToolboxPluginTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads((ROOT / builder.CONFIG).read_text(encoding="utf-8"))
        cls.plugin, cls.base, cls.files = builder.build(ROOT)
        cls.skills = {p.split("/")[3]: d.decode("utf-8") for p, d in cls.files.items() if p.endswith("/SKILL.md")}

    def test_committed_files_match_the_source(self):
        self.assertEqual(builder.main(["--check"]), 0)

    def test_seven_skills_cover_all_42_tool_ettes_once(self):
        self.assertEqual(len(self.skills), 7)
        tools = [tool["id"] for skill in self.config["skills"] for tool in skill["tools"]]
        self.assertEqual(len(tools), 42)
        self.assertEqual(len(set(tools)), 42)

    def test_headers_follow_the_agent_skills_limits(self):
        for name, text in self.skills.items():
            with self.subTest(name=name):
                self.assertRegex(name, r"\A[a-z0-9]+(?:-[a-z0-9]+)*\Z")
                self.assertIn(f"\nname: {name}\n", text)
                description = json.loads(re.search(r"(?m)^description: (.*)$", text).group(1))
                self.assertLessEqual(len(description), 1024)
                self.assertIn("Use when", description)
                self.assertRegex(description, r"Not for|not diagnosis")
                self.assertLess(len(text.splitlines()), 500)

    def test_every_link_and_named_reference_ships_with_its_skill(self):
        for path, data in self.files.items():
            if not path.endswith(".md") or "/skills/" not in path:
                continue
            text = data.decode("utf-8")
            folder = path.rsplit("/", 1)[0]
            targets = [t for t in re.findall(r"\]\(([^)]+)\)", text) if not t.startswith("https://")]
            targets += re.findall(r"`([a-z0-9-]+\.(?:md|csv))`", text)
            for target in targets:
                with self.subTest(path=path, target=target):
                    self.assertIn(f"{folder}/{target}", self.files)

    def test_runtime_text_has_no_repository_paths_or_retired_launch_links(self):
        for path, data in self.files.items():
            if "/skills/" in path:
                with self.subTest(path=path):
                    self.assertNotRegex(data.decode("utf-8"), r"(?:capabilities|inventory|governance|canon)/|chatgpt\.com|Custom GPT")

    def test_wellness_safety_comes_before_the_routing_table(self):
        text = self.skills["glee-fully-healthy-bee-ing"]
        self.assertLess(text.index("local emergency services now"), text.index("## Pick one reference"))
        self.assertLess(text.index("suicide or self-harm"), text.index("## Pick one reference"))

    def test_manifests_agree(self):
        manifests = [json.loads(self.files[f"{self.base}/{p}"]) for p in
                     ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json")]
        self.assertEqual(len({(m["name"], m["version"], m["description"], m["license"]) for m in manifests}), 1)
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            entry = json.loads(self.files[path])["plugins"][0]
            source = entry["source"] if isinstance(entry["source"], str) else entry["source"]["path"]
            self.assertEqual((entry["name"], source), (self.plugin["name"], f"./{self.base}"))

    def test_changed_provenance_or_edit_stops_the_build(self):
        pack = builder.packager(ROOT)
        products = pack.registry(ROOT)
        tool = dict(self.config["skills"][0]["tools"][0])
        with self.assertRaisesRegex(ValueError, "provenance section"):
            builder.tool_files(ROOT, pack, products, {**tool, "reviewedProvenance": "0"})
        with self.assertRaisesRegex(ValueError, "exactly once"):
            builder.tool_files(ROOT, pack, products, {**tool, "edits": [{"old": "not in the file", "new": ""}]})


if __name__ == "__main__":
    unittest.main()
