#!/usr/bin/env python3
"""Mokus crew engines: which model runs each crab, and a harness to run a crab on another CLI.

    python3 crew.py table              # the crew with the engine each crab runs on
    python3 crew.py engine <crab>      # one crab's engine, e.g. claude:sonnet or agy:gemini-4-hydrogen-xhigh
    python3 crew.py run <crab> < brief # run a crab on its external engine (agy, codex, gemini)

Engines come from a preset plus per-crab overrides, read from ~/.claude/mokus.json and then
.claude/mokus.json in the current project (the project wins):

    {"preset": "mixed", "engines": {"zapper": "agy:gemini-4-neon-xhigh"}, "unattended": false}

An engine is "<harness>:<model>". The claude harness runs the crab as a Claude Code subagent with
that model (opus, sonnet, haiku, inherit, or a full model id). agy, codex and gemini run the crab's
instructions through that CLI, in a throwaway copy of the repo: the crab can read, run tests and
edit there, and the harness hands back its answer plus a diff of what it changed for Mokus to apply.
With "unattended": true, external crabs work in the real repo instead.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

AGENTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "agents")
ROLE = {"periscope": "Scout", "plotter": "Planner", "clamp": "Builder", "zapper": "Debugger",
        "prodder": "Tester", "pincer": "Reviewer", "bulwark": "Security", "glaze": "Designer",
        "snip": "Simplifier", "quill": "Scribe"}
ORDER = ["periscope", "plotter", "clamp", "zapper", "prodder", "pincer", "bulwark", "glaze", "snip", "quill"]

PRESETS = {
    # Each crab's own frontmatter model.
    "claude": {},
    # Opus plans, Sonnet builds, a Gemini model reviews and researches: a second model family
    # catches what the first one misses.
    "mixed": {
        "periscope": "agy:gemini-3.8-flash-high",
        "plotter": "claude:opus",
        "pincer": "agy:gemini-4-hydrogen-xhigh",
        "bulwark": "agy:gemini-4-hydrogen-xhigh",
        "quill": "claude:haiku",
    },
    # Everything but the leader on Gemini through agy.
    "gemini": {
        "periscope": "agy:gemini-3.8-flash-high",
        "plotter": "agy:gemini-4-hydrogen-xhigh",
        "clamp": "agy:gemini-4-neon-xhigh",
        "zapper": "agy:gemini-4-neon-xhigh",
        "prodder": "agy:gemini-4-neon-high",
        "pincer": "agy:gemini-4-hydrogen-xhigh",
        "bulwark": "agy:gemini-4-hydrogen-xhigh",
        "glaze": "agy:gemini-4-neon-high",
        "snip": "agy:gemini-4-neon-high",
        "quill": "agy:gemini-3.8-flash-high",
    },
    # Cheapest Claude crew: Sonnet plans, Haiku everywhere else.
    "budget": {c: "claude:haiku" for c in ORDER} | {"plotter": "claude:sonnet", "pincer": "claude:sonnet"},
}


def crab(name):
    path = os.path.join(AGENTS, name + ".md")
    if not os.path.exists(path):
        sys.exit(f"No crab named {name}. The crew: {', '.join(ORDER)}")
    text = open(path).read()
    front, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    meta = dict(line.split(":", 1) for line in front.splitlines() if ":" in line)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    return meta, body.strip()


def config():
    merged = {"preset": "claude", "engines": {}, "unattended": False}
    for path in (os.path.expanduser("~/.claude/mokus.json"), os.path.join(os.getcwd(), ".claude", "mokus.json")):
        if os.path.exists(path):
            try:
                c = json.load(open(path))
            except ValueError as e:
                sys.exit(f"{path} is not valid JSON: {e}")
            merged["engines"].update(c.get("engines", {}))
            for k in ("preset", "unattended"):
                if k in c:
                    merged[k] = c[k]
    if merged["preset"] not in PRESETS:
        sys.exit(f'Unknown preset "{merged["preset"]}". Presets: {", ".join(PRESETS)}')
    return merged


def engine(name, cfg):
    meta, _ = crab(name)
    return cfg["engines"].get(name) or PRESETS[cfg["preset"]].get(name) or f"claude:{meta.get('model', 'inherit')}"


def writes(meta):
    return "Write" in meta.get("tools", "") or "Edit" in meta.get("tools", "")


def table():
    cfg = config()
    print(f"Preset: {cfg['preset']}" + ("  (unattended: external crabs may edit files)" if cfg["unattended"] else ""))
    print("\n| Crab | Role | Engine | Runs as |\n|---|---|---|---|")
    for name in ORDER:
        meta, _ = crab(name)
        eng = engine(name, cfg)
        harness = eng.split(":", 1)[0]
        how = "Claude subagent" if harness == "claude" else f"{harness} CLI" + (
            "" if not writes(meta) or cfg["unattended"] else ", returns a diff")
        if harness != "claude" and not shutil.which(harness):
            how += f" ({harness} not installed)"
        print(f"| {name} | {ROLE[name]} | `{eng}` | {how} |")


def git(args, cwd, **kw):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, **kw)


def sandbox(repo, dest):
    """A private clone at HEAD with the working tree's changes laid on top, so `git diff` there shows
    the same uncommitted work as the real repo. Returns the tree id of that starting state."""
    git(["clone", "-q", "--no-hardlinks", repo, dest], repo)
    git(["remote", "remove", "origin"], dest)          # nothing the crab does can push back
    files = git(["ls-files", "-z", "-co", "--exclude-standard"], repo).stdout.split("\0")
    for f in filter(None, files):
        src = os.path.join(repo, f)
        if os.path.isfile(src):
            os.makedirs(os.path.dirname(os.path.join(dest, f)) or dest, exist_ok=True)
            shutil.copy2(src, os.path.join(dest, f))
    for f in filter(None, git(["ls-files", "-z", "-d"], repo).stdout.split("\0")):
        if os.path.exists(os.path.join(dest, f)):
            os.remove(os.path.join(dest, f))
    git(["add", "-A"], dest)
    start = git(["write-tree"], dest).stdout.strip()
    git(["reset", "-q"], dest)
    return start


def run(name):
    cfg = config()
    meta, instructions = crab(name)
    harness, _, model = engine(name, cfg).partition(":")
    if harness == "claude":
        sys.exit(f"{name} runs on Claude ({model}): dispatch it with the Agent tool, subagent_type mokus:{name}, model {model}.")
    if not shutil.which(harness):
        sys.exit(f"{harness} is not installed, so {name} cannot run on it. Install it or change the engine in mokus.json.")
    repo = git(["rev-parse", "--show-toplevel"], os.getcwd()).stdout.strip()
    if not repo:
        sys.exit("Run this inside a git repository: external crabs work on a copy of it.")
    brief = sys.stdin.read().strip()
    live = cfg["unattended"]
    where = "the repository" if live else "a private copy of the repository; nothing you change here reaches the user"
    rules = ("Edit files when the brief asks for a change; run the tests." if writes(meta)
             else "Read and run read-only commands only. Do not edit files.")
    prompt = (f"{instructions}\n\n---\nYou are working in {where}. {rules}\n\n"
              f"Cite files by their path relative to the repository root. Brief from Mokus, the crew leader:\n\n{brief}")
    with tempfile.TemporaryDirectory(prefix=f"mokus-{name}-") as tmp:
        cwd = repo if live else tmp
        if not live:
            tmp = os.path.join(tmp, "repo")
            cwd = tmp
            start = sandbox(repo, tmp)
        cmd = {
            "agy": ["agy", "-p", prompt, "--dangerously-skip-permissions", "--print-timeout", "900s"]
                   + (["--model", model] if model else []),
            "codex": ["codex", "exec", "--sandbox", "workspace-write", "-C", cwd] + (["-m", model] if model else []) + [prompt],
            "gemini": ["gemini", "--yolo", "-p", prompt] + (["-m", model] if model else []),
        }.get(harness)
        if not cmd:
            sys.exit(f'Unknown harness "{harness}". Use claude, agy, codex or gemini.')
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        print(r.stdout.strip() or "(no answer)")
        if r.returncode:
            print(r.stderr.strip()[-1500:], file=sys.stderr)
        if not live:
            git(["add", "-A"], tmp)
            diff = git(["diff", "--cached", "--binary", start], tmp).stdout
            if diff:
                fd, path = tempfile.mkstemp(prefix=f"mokus-{name}-", suffix=".diff")
                with os.fdopen(fd, "w") as f:
                    f.write(diff)
                files = git(["diff", "--cached", "--stat", start], tmp).stdout.strip()
                print(f"\n[{name} changed files in its copy]\n{files}\nApply with: git apply {path}")
    print(f"\n[{name} on {harness}:{model or 'default'}, exit {r.returncode}]")
    sys.exit(r.returncode)


def main(argv):
    if argv[:1] == ["table"]:
        return table()
    if argv[:1] == ["engine"] and len(argv) == 2:
        return print(engine(argv[1], config()))
    if argv[:1] == ["run"] and len(argv) == 2:
        return run(argv[1])
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
