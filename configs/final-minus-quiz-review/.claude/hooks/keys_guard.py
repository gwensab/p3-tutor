"""PreToolUse hook: only the grading subagents may read the answer keys in keys/.

Exit 0 lets the tool call run. Exit 2 blocks it, and the model sees stderr.
"""
import json
import os
import re
import sys

ALLOWED_AGENTS = {"grader", "grade-reviewer"}
KEYS_WORD = re.compile(r"(?<![\w-])keys(?![\w-])", re.IGNORECASE)


def names_keys(text):
    return bool(KEYS_WORD.search(str(text or "")))


def covers_whole_workspace(path, cwd):
    """True when a search of this path would also search keys/."""
    if not path:
        return True
    root = os.path.normcase(os.path.abspath(cwd or "."))
    target = os.path.normcase(os.path.abspath(os.path.join(root, path)))
    return root == target or root.startswith(target.rstrip(os.sep) + os.sep)


def reaches_keys(call):
    tool = call["tool_name"]
    args = call["tool_input"]
    if tool == "Read":
        path = os.path.normpath(str(args.get("file_path", "")))
        return names_keys(path)
    if tool == "Glob":
        return names_keys(args.get("pattern")) or names_keys(args.get("path"))
    if tool == "Grep":
        # The pattern is the text searched for, so only where it searches counts.
        return (
            names_keys(args.get("path"))
            or names_keys(args.get("glob"))
            or covers_whole_workspace(args.get("path"), call.get("cwd"))
        )
    if tool in ("Bash", "PowerShell"):
        return names_keys(args.get("command"))
    return False


def main():
    try:
        call = json.load(sys.stdin)
        if call.get("agent_type") in ALLOWED_AGENTS:
            return 0
        blocked = reaches_keys(call)
    except Exception as error:
        print(f"keys guard: blocked, could not read the call ({error})", file=sys.stderr)
        return 2
    if blocked:
        print(
            "keys guard: keys/ holds quiz answers and is closed here. "
            "Name a folder other than keys/ (such as lessons/) when searching. "
            "To grade a submission, use the grader subagent.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
