#!/usr/bin/env python3
"""Run what CI runs, locally, before committing.

Four commits in a row went red here, each for a different step, and none of
the failures were hard to find once CI reported them. They were hard to find
beforehand because the pre-commit routine was a list of scripts held in
someone's head, and CI's list is longer than anyone remembers: it installs
packages this machine already has, it runs guards from inside the workflow
file rather than from a script, and it checks built artifacts for staleness
against the generators that build them.

A list of checks maintained separately from CI's list will drift from it.
This keeps no list. It reads the workflow and runs the steps it finds, in
order, so a step can only escape local verification by leaving CI.

Usage:
    python .github/scripts/preflight.py                 # everything
    python .github/scripts/preflight.py --job scripts   # one job
    python .github/scripts/preflight.py --list          # show, do not run

Commit first, then run this, then push only if it is green. CI runs on push,
and the drift step compares the working tree against HEAD, so it reports
uncommitted work as drift. Amend if this fails.

Four things differ from the runner, and each is reported rather than assumed:

  "python" becomes this interpreter. The runner's "python" is a real
  interpreter; here it is the Microsoft Store stub, which exits without
  running anything. A step that silently does nothing is worse than one that
  fails.

  "bash" becomes Git Bash by absolute path. "bash" on PATH here is the WSL
  launcher, and on this machine it never returns at all, so the first
  version of this script stopped dead on CI's one shell step and reported
  nothing.

  Dependency installs are dropped, but only the install lines. Treating a
  whole step as provisioning because one of its lines was lost three real
  checks that install and then verify in the same block.

  Globs are expanded, because there is no shell to expand them. Without it
  pyflakes is handed a literal "*.py", matches nothing, and passes.

Nothing runs through a shell: none of this workflow's command lines needs
one, and introducing one brought in the WSL bash that hangs.

Two of CI's gates are marketplace actions. Their command-line equivalents
are built from the step's own "with:" values, so a glob or skip list changed
in CI changes what runs here. Steps with no local equivalent are counted and
named rather than omitted, because a summary that says everything passed
while covering a third of the workflow is what let those four commits
through.
"""

import argparse
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("preflight needs PyYAML: pip install pyyaml")

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"

# Steps whose only purpose is to provision the runner.
PROVISION = re.compile(r"\bpip install\b|\bapt-get\b|\bplaywright install\b")

# Generated directories that exist in this working copy but not in CI's
# fresh checkout, so a glob CI leaves wide open has to be narrowed here.
NOT_IN_A_FRESH_CHECKOUT = ("_site", "site-src")

# A limit matters more than its value: the first version had none, inherited
# a bash that never returns, and sat there reporting nothing.
STEP_TIMEOUT = 600

GREEN, RED, DIM, YELLOW, OFF = (
    "\033[32m", "\033[31m", "\033[2m", "\033[33m", "\033[0m")


def find_bash():
    """A bash that returns, or None.

    "bash" on PATH is C:\\Windows\\System32\\bash.exe, the WSL launcher,
    which hangs indefinitely here: `bash -c "echo alive"` never prints and
    never exits. Git Bash is installed under the user's own Programs
    directory and is not on PATH.
    """
    for c in (Path.home() / "AppData/Local/Programs/Git/bin/bash.exe",
              Path("C:/Program Files/Git/bin/bash.exe"),
              Path("C:/Program Files (x86)/Git/bin/bash.exe")):
        if c.exists():
            return str(c)
    found = shutil.which("bash")
    return found if found and "System32" not in found else None


def resolve(program):
    """An executable this machine can actually spawn, or None.

    With no shell, "npx" does not resolve on Windows: the file is npx.cmd,
    and subprocess reports only "cannot find the file specified", which
    reads like the step's own failure rather than this script's.
    """
    if program == "python":
        return sys.executable
    if program == "bash":
        return find_bash()
    return shutil.which(program)


def from_action(uses, params):
    """A local argv equivalent to a marketplace action, or None.

    The markdown job's two gates are actions, so they were reported as not
    runnable and went unverified before every push. Both have a
    command-line form, built here from the step's own "with:" values so
    they cannot drift from CI's configuration.
    """
    action = uses.split("@")[0]
    if action == "DavidAnson/markdownlint-cli2-action":
        return (["npx", "-y", "markdownlint-cli2@0.24.2",
                 "--config", params["config"], params.get("globs", "**/*.md")]
                + [f"!{d}/**" for d in NOT_IN_A_FRESH_CHECKOUT])
    if action == "codespell-project/actions-codespell":
        skip = ",".join([params.get("skip", "")]
                        + [f"./{d}" for d in NOT_IN_A_FRESH_CHECKOUT])
        return ["codespell", "--skip", skip, "."]
    return None


def steps(workflow):
    """(job, name, argvs, note) per step, in workflow order.

    argvs is None when the step cannot run here; note then says why.
    """
    spec = yaml.safe_load(workflow.read_text(encoding="utf-8"))
    for job, jspec in (spec.get("jobs") or {}).items():
        for i, step in enumerate(jspec.get("steps") or [], 1):
            name = step.get("name") or step.get("uses") or f"step {i}"
            if step.get("run"):
                yield (job, name) + shell_step(step["run"])
            elif step.get("uses"):
                local = from_action(step["uses"], step.get("with") or {})
                if local is None:
                    yield job, name, None, "action, no local equivalent"
                else:
                    yield (job, name) + fixed_step(local)
            else:
                yield job, name, None, "nothing to run"


def fixed_step(argv):
    """An argv written here, resolved but never glob-expanded.

    markdownlint takes its globs as arguments and matches them itself.
    Expanding them first handed it 150 absolute paths, including the
    site-src copies the exclusions were there to drop.
    """
    exe = resolve(argv[0])
    if exe is None:
        return None, f"{argv[0]} not found on this machine"
    return [[exe] + argv[1:]], f"{argv[0]} resolved locally"


def shell_step(run):
    """CI's run block as argv lists for this machine."""
    notes = set()
    # Join the shell's line continuations: the drift step spreads one git
    # command over two lines, and splitting on the newline leaves a bare
    # backslash that shlex refuses outright.
    run = re.sub(r"\\\s*\n\s*", " ", run)
    argvs = []
    for line in run.splitlines():
        line = line.strip()
        if not line or PROVISION.search(line):
            if line:
                notes.add("dependency installs dropped")
            continue
        argv = shlex.split(line, posix=True)
        exe = resolve(argv[0])
        if exe is None:
            why = ("no bash that returns; WSL's hangs"
                   if argv[0] == "bash" else f"{argv[0]} not found here")
            return None, why
        if exe != argv[0]:
            notes.add(f"{argv[0]} -> {Path(exe).name}")
        argv[0] = exe
        expanded = []
        for word in argv[1:]:
            if any(c in word for c in "*?[") and not word.startswith("-"):
                hits = sorted(str(p.relative_to(ROOT))
                              for p in ROOT.glob(word))
                if hits:
                    notes.add("globs expanded in place of the shell")
                    expanded += hits
                    continue
            expanded.append(word)
        argvs.append([argv[0]] + expanded)
    if not argvs:
        return None, "provisions the runner only"
    return argvs, "; ".join(sorted(notes))


def readable_console():
    """Let this script print what a failing step printed.

    A failing step's output is quoted verbatim below, and that output can
    contain anything the repository holds: the Japanese page's text, an
    en dash, a box-drawing character from a diff. On Windows the console
    encoding is cp1252, so printing any of it raises UnicodeEncodeError
    from inside the failure report, and the traceback replaces the
    diagnosis the report existed to give. The same class of bug once took
    out check_metadata.py's output. Reporting a failure must not be able
    to fail.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass


def main():
    readable_console()
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", help="only this job")
    ap.add_argument("--list", action="store_true", help="show, do not run")
    ap.add_argument("--workflow", default="checks.yml")
    args = ap.parse_args()

    wf = WORKFLOWS / args.workflow
    if not wf.exists():
        sys.exit(f"no such workflow: {wf}")

    todo = [s for s in steps(wf) if args.job in (None, s[0])]
    if not todo:
        sys.exit(f"no steps in {args.workflow}"
                 + (f" for job {args.job}" if args.job else ""))

    ran = failed = unrunnable = 0
    failures, notes, job_seen = [], set(), None

    for job, name, argvs, note in todo:
        if job != job_seen:
            print(f"\n  {DIM}job {job}{OFF}")
            job_seen = job
        label = name if len(name) <= 52 else name[:49] + "..."

        if argvs is None:
            unrunnable += 1
            print(f"    {DIM}{label:54} {note}{OFF}")
            continue
        if note:
            notes.add(note)
        if args.list:
            shown = "; ".join(" ".join(a) for a in argvs)
            for long, short in ((sys.executable, "python"),):
                shown = shown.replace(long, short)
            print(f"    {label:54} {shown[:62]}")
            continue

        print(f"    {label:54} ", end="", flush=True)
        ran += 1
        bad = None
        for argv in argvs:
            try:
                p = subprocess.run(argv, cwd=ROOT, capture_output=True,
                                   text=True, encoding="utf-8",
                                   errors="replace", timeout=STEP_TIMEOUT)
            except subprocess.TimeoutExpired:
                bad = (argv, [f"no output in {STEP_TIMEOUT}s; killed"])
                break
            except OSError as e:
                bad = (argv, [f"could not run: {e}"])
                break
            if p.returncode != 0:
                bad = (argv, (p.stdout + p.stderr).strip().splitlines())
                break
        if bad is None:
            print(f"{GREEN}OK{OFF}")
        else:
            failed += 1
            print(f"{RED}FAIL{OFF}")
            cmd = " ".join(bad[0]).replace(sys.executable, "python")
            failures.append((job, name, cmd[:150], bad[1][-12:]))

    if args.list:
        return 0

    print()
    for note in sorted(n for n in notes if n):
        print(f"  {DIM}{note}{OFF}")
    for job, name, cmd, tail in failures:
        print(f"\n  {RED}FAILED{OFF} {job}: {name}")
        print(f"    {DIM}$ {cmd}{OFF}")
        for line in tail:
            print(f"    {line[:160]}")

    print(f"\n  {ran} step(s) run, {failed} failed; "
          f"{unrunnable} could not run here")
    if failed:
        print(f"  {RED}do not push{OFF}")
        return 1
    if unrunnable:
        print(f"  {YELLOW}every runnable step passed{OFF}; the "
              f"{unrunnable} above only run on the runner")
    else:
        print(f"  {GREEN}every step in {args.workflow} passed{OFF}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
