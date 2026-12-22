"""Tests of plugins/knack: configuration, checks, migration coverage and hooks."""

import json
import os
import subprocess
import sys
import tempfile
import unittest

PLUGIN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugins", "knack")
sys.path.insert(0, os.path.join(PLUGIN, "scripts"))

import docs  # noqa: E402


class Project(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = os.path.realpath(folder.name)
        self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", "-C", self.root, "-c", "user.name=t", "-c", "user.email=t@t.invalid",
                        "-c", "commit.gpgsign=false"] + list(args), check=True, stdout=subprocess.DEVNULL)

    def write(self, path, text):
        full = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as handle:
            handle.write(text)

    def configure(self, **conf):
        self.write(".knack.json", json.dumps(conf))

    def check(self):
        return docs.check(self.root, docs.load(self.root))

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "x")

    def hook(self, mode, **payload):
        payload.setdefault("cwd", self.root)
        done = subprocess.run([sys.executable, os.path.join(PLUGIN, "hooks", "knack_hook.py"), mode],
                              input=json.dumps(payload), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              universal_newlines=True)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)["hookSpecificOutput"] if done.stdout else None


class Check(Project):
    def test_clean_project_with_nested_index(self):
        self.configure()
        self.write("wiki/INDEX.md", "[a](a.md) [t](theme/)\n")
        self.write("wiki/a.md", "[web](https://x.invalid) `[code](no.md)`\n```\n[x](no.md)\n```\n")
        self.write("wiki/theme/index.md", "[b](b.md#part)\n")
        self.write("wiki/theme/b.md", "b\n")
        self.write(".claude/skills/go/SKILL.md", "---\nname: go\ndescription: Go.\n---\n")
        self.assertEqual(self.check(), [])

    def test_each_problem_is_reported(self):
        self.configure(max_lines=3)
        self.write("CLAUDE.md", "x\n" * 4)
        self.write("wiki/INDEX.md", "[gone](gone.md)\n")
        self.write("wiki/orphan.md", "x\n")
        self.write(".claude/skills/go/SKILL.md", "---\nname: other\n---\n")
        found = "\n".join(self.check())
        for text in ("CLAUDE.md: 4 lines (limit 3)", "wiki/INDEX.md: broken link gone.md",
                     "wiki/orphan.md: not reachable", "`name` must be go", "no `description`"):
            self.assertIn(text, found)

    def test_limit_is_inclusive_and_exempt_files_are_skipped(self):
        self.configure(max_lines=3, exempt=["wiki/gen/*"])
        self.write("CLAUDE.md", "x\n" * 3)
        self.write("wiki/index.md", "x\n")
        self.write("wiki/gen/big.md", "x\n" * 9)
        self.assertEqual(self.check(), [])

    def test_adopted_folders_and_open_entries(self):
        self.configure(wiki="docs", backlog="todo")
        self.write("todo/01-a.md", "a\n")
        self.write("todo/fait/00-z.md", "z\n")
        self.write("todo/README.md", "r\n")
        self.assertEqual(docs.backlog_entries(self.root, docs.load(self.root)), ["todo/01-a.md"])

    def test_bad_configuration_is_refused(self):
        for conf in ({"wikki": "x"}, {"max_lines": "100"}, {"delivery": "yolo"}, {"wiki": "../x"}):
            self.configure(**conf)
            with self.assertRaises(ValueError):
                docs.load(self.root)


class Migration(Project):
    def test_moved_and_rewrapped_text_is_covered_lost_text_is_not(self):
        self.write("CLAUDE.md", "# P\n- **Never** delete the ledger of receipts.\n"
                                "The proxy listens on port 9999 only.\n")
        self.write("TODO.md", "- [ ] Rewrite the import of circuits\n")
        self.commit()
        os.remove(os.path.join(self.root, "TODO.md"))
        self.write("CLAUDE.md", "# P\n")
        self.write("wiki/a.md", "1. Never delete the\n   ledger of receipts.\n")
        self.write("backlog/a.md", "# Rewrite the import of circuits\n")
        self.assertEqual(docs.coverage(self.root, "HEAD"),
                         ["CLAUDE.md:3: The proxy listens on port 9999 only."])

    def test_templates_are_printed(self):
        for name in ("CLAUDE", "backlog", "destinations"):
            done = subprocess.run([sys.executable, docs.__file__, "template", name], check=True,
                                  stdout=subprocess.PIPE, universal_newlines=True)
            self.assertTrue(done.stdout.startswith("# "))

    def test_unknown_base_is_an_error(self):
        self.write("a.md", "a\n")
        self.commit()
        with self.assertRaises(ValueError):
            docs.coverage(self.root, "nope")

    def test_inventory_lists_sections_and_mentions(self):
        self.write("CLAUDE.md", "# P\nx\n```\n# comment\n```\n## Run\ny\n")
        self.write("run.sh", "cat CLAUDE.md\n")
        self.commit()
        out = "\n".join(docs.inventory(self.root))
        self.assertIn("CLAUDE.md: 7 lines  [instructions]", out)
        self.assertIn("mentioned by: run.sh", out)
        self.assertIn("1-5  # P", out)
        self.assertNotIn("# comment", out)


class Hooks(Project):
    def test_silent_without_configuration(self):
        self.write("CLAUDE.md", "x\n" * 200)
        for mode in ("session", "subagent"):
            self.assertIsNone(self.hook(mode))
        self.assertIsNone(self.hook("edit", tool_input={"file_path": self.root + "/CLAUDE.md"}))

    def test_session_gives_the_method_and_the_settings(self):
        self.configure(wiki="docs", delivery="push", language="French", test="make test", review="photorealism")
        self.write("docs/index.md", "x\n")
        self.write("src/a.txt", "x\n")
        out = self.hook("session", cwd=self.root + "/src")
        self.assertEqual(out["hookEventName"], "SessionStart")
        text = out["additionalContext"]
        for part in ("## Skills", "## Backlog", "`docs/index.md`", "language: French", "make test", "photorealism", "commit and push"):
            self.assertIn(part, text)
        self.assertNotIn("{wiki}", text)
        self.assertLess(len(text), 9000)  # Claude Code truncates at 10,000

    def test_subagent_is_briefed(self):
        self.configure(language="French")
        text = self.hook("subagent")["additionalContext"]
        self.assertIn("`wiki/`", text)
        self.assertIn("French", text)

    def test_edit_reports_the_edited_file_only(self):
        self.configure(max_lines=2)
        self.write("CLAUDE.md", "x\n" * 5)
        self.write("wiki/index.md", "x\n")
        self.assertIsNone(self.hook("edit", tool_input={"file_path": self.root + "/wiki/index.md"}))
        out = self.hook("edit", tool_input={"file_path": self.root + "/CLAUDE.md"})
        self.assertIn("5 lines", out["additionalContext"])

    def test_broken_configuration_is_said_not_raised(self):
        self.write(".knack.json", "{")
        self.assertIn("unreadable", self.hook("session")["additionalContext"])


if __name__ == "__main__":
    unittest.main()
