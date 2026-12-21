#!/usr/bin/env python3
"""
Tests for publish_gate.py and guard_tiers.py --auto. Standard library only.

Each test copies the tracked pages and scripts into a throwaway git repository,
commits that as "main", branches, makes one change and asks the gate.

  python3 scripts/test_publish_gate.py
"""
import json, os, re, shutil, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COPY = ["index.html", "licensing.html", "changes.html", "sitemap.xml", "a365-data.js",
        "guide.js", "guide.css", "PLAN.md", "scripts/check_pages.py",
        "scripts/guard_tiers.py", "scripts/publish_gate.py"]


def run(cwd, *cmd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


class Gate(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="gate-")
        for rel in COPY:
            os.makedirs(os.path.dirname(os.path.join(self.dir, rel)), exist_ok=True)
            shutil.copy(os.path.join(ROOT, rel), os.path.join(self.dir, rel))
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "test")
        self.mode("on")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "base")
        self.git("checkout", "-q", "-b", "verify")

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def git(self, *args):
        r = run(self.dir, "git", *args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def mode(self, value):
        os.makedirs(os.path.join(self.dir, ".claude"), exist_ok=True)
        with open(os.path.join(self.dir, ".claude", "automation.json"), "w") as f:
            json.dump({"mode": value}, f)

    def edit(self, rel, old, new, count=1):
        path = os.path.join(self.dir, rel)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        self.assertIn(old, text, f"{old!r} not in {rel}")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text.replace(old, new, count))

    def tier(self, frm, to):
        """Move the first capability at tier `frm` to `to`, then sync the static copies."""
        path = os.path.join(self.dir, "a365-data.js")
        with open(path, encoding="utf-8") as f:
            text = f.read()
        m = re.search(r'\{\s*key:\s*"[^"]+".*?tier:\s*"%s"' % frm, text)
        self.assertTrue(m, f"no capability at tier {frm}")
        line = m.group(0)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text.replace(line, line[:-len(frm) - 1] + to + '"', 1))
        run(self.dir, sys.executable, "scripts/check_pages.py", "--fix")

    def gate(self):
        r = run(self.dir, sys.executable, "scripts/publish_gate.py", "--base", "main")
        return r.returncode, r.stdout

    # --- publish lane -----------------------------------------------------

    def test_untouched_branch_publishes(self):
        code, out = self.gate()
        self.assertEqual(code, 0, out)
        self.assertTrue(out.startswith("PUBLISH"))

    def test_note_edit_publishes(self):
        self.edit("a365-data.js", 'tier: "preview", sec:', 'tier: "preview", note: "checked on Learn", sec:')
        run(self.dir, sys.executable, "scripts/check_pages.py", "--fix")
        code, out = self.gate()
        self.assertEqual(code, 0, out)

    def test_tier_down_publishes(self):
        self.tier("ga", "preview")
        code, out = self.gate()
        self.assertEqual(code, 0, out)

    # --- hold lane --------------------------------------------------------

    def test_shadow_mode_holds(self):
        self.git("checkout", "-q", "main")
        self.mode("shadow")
        self.git("commit", "-q", "-am", "shadow")
        self.git("checkout", "-q", "verify")
        self.git("merge", "-q", "main")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn('"shadow"', out)

    def test_branch_cannot_switch_itself_on(self):
        self.git("checkout", "-q", "main")
        self.mode("shadow")
        self.git("commit", "-q", "-am", "shadow")
        self.git("checkout", "-q", "verify")
        self.git("merge", "-q", "main")
        self.mode("on")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn(".claude/automation.json", out)

    def test_tier_up_holds(self):
        self.tier("preview", "ga")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("moves up", out)

    def test_early_preview_to_preview_holds(self):
        self.tier("roadmap", "preview")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("moves up", out)

    def test_new_capability_holds(self):
        self.edit("a365-data.js", "  capabilities: [\n",
                  '  capabilities: [\n    { key: "zz-new", name: "New thing", tier: "roadmap", sec: "s5-1", where: "Entra" },\n')
        run(self.dir, sys.executable, "scripts/check_pages.py", "--fix")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("new capability zz-new", out)

    def test_field_note_holds(self):
        self.edit("index.html", "Inventory is not containment.", "Inventory is containment.")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("field note", out)

    def test_file_outside_lane_holds(self):
        self.edit("guide.js", "\n", "\n// touched\n")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("guide.js", out)

    def test_new_untracked_file_holds(self):
        with open(os.path.join(self.dir, "new-page.html"), "w") as f:
            f.write("<html></html>")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("new-page.html", out)

    def test_chapter_two_mismatch_holds(self):
        with open(os.path.join(self.dir, "index.html"), encoding="utf-8") as f:
            text = f.read()
        start = text.index('id="s2"')
        para = text.index("<p>", start)
        with open(os.path.join(self.dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(text[:para] + "<p>Only in the guide.</p>" + text[para:])
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("check_pages.py fails", out)

    def test_new_section_holds(self):
        self.edit("index.html", '<section class="block" id="s3"', '<section class="block" id="s2-9"></section>\n<section class="block" id="s3"')
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("s2-9", out)

    def test_big_change_holds(self):
        with open(os.path.join(self.dir, "index.html"), "a", encoding="utf-8") as f:
            f.write("\n".join("<!-- line %d -->" % i for i in range(130)) + "\n")
        code, out = self.gate()
        self.assertEqual(code, 1, out)
        self.assertIn("over the limit", out)


if __name__ == "__main__":
    unittest.main(verbosity=1)
