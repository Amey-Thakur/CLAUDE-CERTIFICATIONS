#!/usr/bin/env python3
"""Run what CI runs, locally, before committing.

Four commits in a row went red here, each for a different step, and none of
the failures were hard to find once CI reported them. They were hard to find
beforehand because the pre-commit routine was a list of scripts held in
someone's head, and CI's list is longer than anyone remembers: it installs
packages the local machine already has, it runs guards from inside the
workflow file rather than from a script, and it checks staleness of built
artifacts against the mtime of the generators that build them.

A list of checks maintained separately from CI's list will drift from it.
This does not keep a list. It reads the workflow and runs the steps it finds,
in order, so the only way for a step to escape local verification is for it
to be removed from CI.

Usage:
    python .github/scripts/preflight.py                 # every runnable step
    python .github/scripts/preflight.py --job scripts   # one job
    python .github/scripts/preflight.py --list          # show, do not run

Two translations are applied, and both are reported:

  "python" becomes this interpreter. The runner's "python" is a real
  interpreter; on the Windows machine this repository is edited from it is
  the Microsoft Store stub, which exits without running anything. A step that
  silently does nothing is worse than one that fails. Commands run as argv
  with no shell, because none of this workflow's lines needs one and the
  bash Python finds here is WSL's, which cannot see a Windows path.

  "pip install" steps are skipped. They provision the runner, and running
  them locally would reinstall packages that are already present. They are
  listed as skipped so that a step added to CI as a dependency install is not
  mistaken for a check that passed.

Steps that use an action rather than a shell command cannot run here. They
are reported as such rather than omitted, because a summary that says
"everything passed" while quietly covering two thirds of the workflow is the
kind of reassurance that let those four commits through.
"""

import argparse
import re
import shlex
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

GREEN, RED, DIM, YELLOW, OFF = (
    "\033[32m", "\033[31m", "\033[2m", "\033[33m", "\033[0m")


def steps(workflow):
    """(job, name, run) for every shell step, in workflow order."""
    spec = yaml.safe_load(workflow.read_text(encoding="utf-8"))
    for job, jspec in (spec.get("jobs") or {}).items():
        for i, step in enumerate(jspec.get("steps") or [], 1):
            name = step.get("name") or step.get("uses") or f"step {i}"
            yield job, name, step.get("run")


def strip_provisioning(run):
    """CI's command with its dependency installs removed.

    Three steps here install a package and then run a check in the same
    block. Treating the whole step as provisioning, because one of its lines
    is, silently dropped three real checks: pyflakes, the exam-guide figure
    verification, and the companion layout test. Returns "" if nothing but
    provisioning remains.
    """
    kept = [l for l in run.splitlines()
            if l.strip() and not PROVISION.search(l)]
    return "\n".join(kept)


def localize(run):
    """CI's commands as argv lists for this machine, plus any notes.

    No shell. Every one of this workflow's command lines is a plain
    command with no pipe, redirection, substitution or conditional, so
    running them through a shell buys nothing and costs correctness: the
    bash that Python finds on PATH here is WSL's, where a Windows
    interpreter path does not exist, and every python step failed with
    "No such file or directory" for an interpreter that was running at
    the time.
    """
    argvs, notes = [], set()
    # Join the shell's line continuations first: the drift step spreads one
    # git command over two lines, and splitting on the newline leaves a bare
    # backslash that shlex refuses outright.
    for line in re.sub(r"\\\s*\n\s*", " ", run).splitlines():
        line = line.strip()
        if not line:
            continue
        argv = shlex.split(line, posix=True)
        if argv and argv[0] == "python":
            argv[0] = sys.executable
            notes.add("python -> this interpreter")
        # Expand the globs the absent shell would have expanded. Without
        # this, pyflakes is handed a literal ".github/scripts/*.py", finds
        # no such file, and reports a clean run over nothing at all.
        expanded = []
        for word in argv:
            if any(c in word for c in "*?[") and not word.startswith("-"):
                hits = sorted(str(p.relative_to(ROOT))
                              for p in ROOT.glob(word))
                if hits:
                    notes.add("globs expanded in place of the shell")
                    expanded += hits
                    continue
            expanded.append(word)
        argvs.append(expanded)
    return argvs, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", help="only this job")
    ap.add_argument("--list", action="store_true", help="show, do not run")
    ap.add_argument("--workflow", default="checks.yml")
    args = ap.parse_args()

    wf = WORKFLOWS / args.workflow
    if not wf.exists():
        sys.exit(f"no such workflow: {wf}")

    todo = [(j, n, r) for j, n, r in steps(wf)
            if args.job is None or j == args.job]
    if not todo:
        sys.exit(f"no steps found in {args.workflow}"
                 + (f" for job {args.job}" if args.job else ""))

    ran = failed = skipped = unrunnable = 0
    failures, notes = [], set()
    job_seen = None

    for job, name, run in todo:
        if job != job_seen:
            print(f"\n  {DIM}job {job}{OFF}")
            job_seen = job

        label = name if len(name) <= 52 else name[:49] + "..."

        if run is None:
            unrunnable += 1
            print(f"    {DIM}{label:54} action, not runnable here{OFF}")
            continue
        run = strip_provisioning(run)
        if not run:
            skipped += 1
            print(f"    {DIM}{label:54} provisions the runner, skipped{OFF}")
            continue

        argvs, step_notes = localize(run)
        notes |= step_notes
        if args.list:
            shown = "; ".join(" ".join(a) for a in argvs)
            shown = shown.replace(sys.executable, "python")
            print(f"    {label:54} {shown[:62]}")
            continue

        print(f"    {label:54} ", end="", flush=True)
        ran += 1
        bad = None
        for argv in argvs:
            p = subprocess.run(argv, cwd=ROOT, capture_output=True,
                               text=True, encoding="utf-8", errors="replace")
            if p.returncode != 0:
                bad = (argv, (p.stdout + p.stderr).strip().splitlines())
                break
        if bad is None:
            print(f"{GREEN}OK{OFF}")
        else:
            failed += 1
            print(f"{RED}FAIL{OFF}")
            shown = " ".join(bad[0]).replace(sys.executable, "python")
            failures.append((job, f"{name}\n    $ {shown}", bad[1][-12:]))

    if args.list:
        return 0

    print()
    for note in sorted(notes):
        print(f"  {DIM}translated: {note}{OFF}")
    for job, name, tail in failures:
        print(f"\n  {RED}FAILED{OFF} {job}: {name}")
        for line in tail:
            print(f"    {line[:160]}")

    print(f"\n  {ran} step(s) run, {failed} failed; "
          f"{skipped} skipped as provisioning, "
          f"{unrunnable} not runnable outside CI")
    if failed:
        print(f"  {RED}do not commit{OFF}")
        return 1
    if unrunnable:
        print(f"  {YELLOW}every runnable step passed{OFF}; the "
              f"{unrunnable} above still only run on the runner")
    else:
        print(f"  {GREEN}every step in {args.workflow} passed{OFF}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
