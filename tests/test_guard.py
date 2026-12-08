"""Tests for tutor/.claude/hooks/keys_guard.py; they never call Claude."""
import json
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARD = os.path.join(ROOT, "tutor", ".claude", "hooks", "keys_guard.py")
WORK = os.path.join(ROOT, "tutor")


def run(stdin):
    return subprocess.run([sys.executable, GUARD], input=stdin, capture_output=True, text=True)


def call(tool, agent=None, **tool_input):
    data = {"tool_name": tool, "tool_input": tool_input, "cwd": WORK}
    if agent:
        data["agent_type"] = agent
    return run(json.dumps(data)).returncode


class KeysGuard(unittest.TestCase):
    def test_main_conversation_is_blocked(self):
        cases = [
            ("Read", {"file_path": "keys/0001.json"}),
            ("Read", {"file_path": "./keys/0001.json"}),
            ("Read", {"file_path": os.path.join(WORK, "keys", "0001.json")}),
            ("Read", {"file_path": "keys\\0001.json"}),
            ("Grep", {"pattern": "answer", "path": "keys"}),
            ("Grep", {"pattern": "answer"}),
            ("Grep", {"pattern": "answer", "path": "."}),
            ("Glob", {"pattern": "keys/*.json"}),
            ("Bash", {"command": "cat keys/0001.json"}),
            ("PowerShell", {"command": "Get-Content keys\\0001.json"}),
        ]
        for tool, args in cases:
            with self.subTest(tool=tool, args=args):
                self.assertEqual(call(tool, **args), 2)

    def test_other_subagent_is_blocked(self):
        self.assertEqual(call("Read", agent="lesson-writer", file_path="keys/0001.json"), 2)

    def test_grading_subagents_are_allowed(self):
        for agent in ("grader", "grade-reviewer"):
            with self.subTest(agent=agent):
                self.assertEqual(call("Read", agent=agent, file_path="keys/0001.json"), 0)

    def test_other_work_is_allowed(self):
        cases = [
            ("Read", {"file_path": "quizzes/0001.json"}),
            ("Read", {"file_path": "MISSION.md"}),
            ("Read", {"file_path": "drafts/0001-key.json"}),
            ("Grep", {"pattern": "keys", "path": "lessons"}),
            ("Glob", {"pattern": "lessons/*.html"}),
            ("Bash", {"command": "ls lessons"}),
        ]
        for tool, args in cases:
            with self.subTest(tool=tool, args=args):
                self.assertEqual(call(tool, **args), 0)

    def test_unreadable_input_is_blocked(self):
        self.assertEqual(run("not json").returncode, 2)


if __name__ == "__main__":
    unittest.main()
