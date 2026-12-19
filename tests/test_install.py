#!/usr/bin/env python3
"""Tests for install.sh, run against a throwaway HOME.
Run: python3 -m unittest discover -s tests"""
import json
import os
import subprocess
import tempfile
import unittest

INSTALL = os.path.join(os.path.dirname(__file__), "..", "install.sh")
COMMANDS = ("cc-meter.md", "cc-meter-customize.md", "cc-meter-update.md")


def run_install(home):
    env = dict(os.environ, HOME=home)
    subprocess.run(["bash", INSTALL], env=env, check=True, capture_output=True)


class StandaloneCommands(unittest.TestCase):
    def setUp(self):
        self.home = tempfile.mkdtemp()
        self.claude = os.path.join(self.home, ".claude")
        self.cmds = os.path.join(self.claude, "commands")
        os.makedirs(self.cmds)

    def write_settings(self, data):
        with open(os.path.join(self.claude, "settings.json"), "w") as f:
            json.dump(data, f)

    def test_written_without_plugin(self):
        run_install(self.home)
        for name in COMMANDS:
            self.assertTrue(os.path.exists(os.path.join(self.cmds, name)), name)

    def test_removed_when_plugin_enabled(self):
        for name in COMMANDS:
            open(os.path.join(self.cmds, name), "w").close()
        self.write_settings({"enabledPlugins": {"cc-meter@cc-meter": True}})
        run_install(self.home)
        self.assertEqual(os.listdir(self.cmds), [])
        with open(os.path.join(self.claude, "settings.json")) as f:
            self.assertIn("statusLine", json.load(f))


if __name__ == "__main__":
    unittest.main()
