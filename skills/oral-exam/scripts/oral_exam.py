#!/usr/bin/env python3
"""Exam-screen helper for the oral-exam skill (stdlib only). Same CLI as oral_exam.mjs.

  python3 oral_exam.py session --questions .oral-exam/questions.json --code part1.c part2.c part3.c \
      [--pack biu-os-5787-ex2] [--mode exam|drill] [--lang he|en] [--duration 20] [--oral-weight 75] [--open]
  python3 oral_exam.py grade --grade .oral-exam/grade.json

`session` validates the agent's questions against the real files (every referenced line must exist),
copies the exam page to .oral-exam/exam.html and writes .oral-exam/session.js with the code embedded,
so the agent never has to escape source code by hand. `grade` wraps the agent's grade JSON into
.oral-exam/grade.js for the same session; the student refreshes the page to see it.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
PAGE = SKILL / "assets" / "exam.html"
OUT = Path(".oral-exam")
TYPES = {"TRACE", "MECHANISM", "MUTATION", "DELETION", "WHY", "DESIGN"}


def die(msg):
    print("error: " + msg, file=sys.stderr)
    sys.exit(1)


def js_wrap(name, data):
    # don't touch / '<' escaped so a "</script>" inside student code can't end the page's script tag
    return f"window.{name} = " + json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c") + ";\n"


def check_questions(qs, files, where):
    problems = []
    names = {p: t.count("\n") + (0 if t.endswith("\n") else 1) for p, t in files.items()}
    by_base = {Path(p).name: p for p in names}
    for i, q in enumerate(qs):
        tag = f"{where}[{i}]"
        if not str(q.get("question", "")).strip():
            problems.append(f"{tag}: empty 'question'")
        if str(q.get("type", "")).upper() not in TYPES:
            problems.append(f"{tag}: 'type' must be one of {sorted(TYPES)}")
        refs = q.get("refs") or []
        if not refs:
            problems.append(f"{tag}: needs at least one ref {{file,start,end,focus}}")
        for r in refs:
            f = r.get("file", "")
            path = f if f in names else by_base.get(Path(f).name)
            if not path:
                problems.append(f"{tag}: ref file '{f}' is not one of the code files {sorted(names)}")
                continue
            r["file"] = path
            n = names[path]
            try:
                start, end = int(r.get("start")), int(r.get("end", r.get("start")))
            except (TypeError, ValueError):
                problems.append(f"{tag}: ref start/end must be integers")
                continue
            if not (1 <= start <= end <= n):
                problems.append(f"{tag}: lines {start}-{end} are outside {path} (1-{n})")
            for x in r.get("focus") or []:
                if not (isinstance(x, int) and start <= x <= end):
                    problems.append(f"{tag}: focus line {x} must be inside {start}-{end}")
        if not q.get("expected_points"):
            problems.append(f"{tag}: needs 'expected_points' (used for grading)")
    return problems


def open_page(page):
    try:
        if sys.platform.startswith("darwin"):
            subprocess.Popen(["open", str(page)])
        elif os.name == "nt":
            os.startfile(str(page))  # type: ignore[attr-defined]
        else:
            subprocess.Popen(["xdg-open", str(page)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except Exception:
        return False


def cmd_session(a):
    if not PAGE.exists():
        die(f"exam page not found at {PAGE} (reinstall the skill)")
    try:
        spec = json.loads(Path(a.questions).read_text(encoding="utf-8"))
    except Exception as e:
        die(f"cannot read {a.questions} as JSON: {e}")
    files = {}
    for c in a.code:
        p = Path(c)
        if not p.is_file():
            die(f"code file not found: {c}")
        files[p.as_posix()] = p.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    questions, pool = spec.get("questions") or [], spec.get("pool") or []
    if not questions:
        die("questions.json needs a non-empty 'questions' list (the exam, in order)")
    problems = check_questions(questions, files, "questions") + check_questions(pool, files, "pool")
    if problems:
        die("fix questions.json and run again:\n- " + "\n- ".join(problems))
    OUT.mkdir(exist_ok=True)
    (OUT / ".gitignore").write_text("*\n", encoding="utf-8")
    shutil.copyfile(PAGE, OUT / "exam.html")
    # placeholder, so the page doesn't log a missing-file error before grading; also clears an old grade
    (OUT / "grade.js").write_text("window.ORAL_GRADE = null;\n", encoding="utf-8")
    session = {
        "version": 1, "id": time.strftime("%Y%m%d-%H%M%S"), "mode": a.mode, "lang": a.lang,
        "pack_id": a.pack or "", "parts": spec.get("parts") or [],
        "settings": {"duration": a.duration, "oralWeight": a.oral_weight},
        "code": [{"path": p, "text": t} for p, t in files.items()],
        "questions": questions, "pool": pool,
    }
    (OUT / "session.js").write_text(js_wrap("ORAL_SESSION", session), encoding="utf-8")
    page = (OUT / "exam.html").resolve()
    opened = open_page(page) if a.open else False
    print(f"session {session['id']}: {len(questions)} questions, {len(files)} code files")
    print(f"exam page: {page}" + (" (opened in the browser)" if opened else " (open it in a browser)"))


def cmd_grade(a):
    sjs = OUT / "session.js"
    if not sjs.exists():
        die("no .oral-exam/session.js: run 'session' first")
    text = sjs.read_text(encoding="utf-8")
    sid = json.loads(text[text.index("=") + 1:].rstrip().rstrip(";").replace("\\u003c", "<"))["id"]
    try:
        grade = json.loads(Path(a.grade).read_text(encoding="utf-8"))
    except Exception as e:
        die(f"cannot read {a.grade} as JSON: {e}")
    if not isinstance(grade.get("per_question"), list):
        die("grade JSON needs 'per_question' (see SKILL.md)")
    grade["session_id"] = sid
    (OUT / "grade.js").write_text(js_wrap("ORAL_GRADE", grade), encoding="utf-8")
    print(f"grade written for session {sid}: ask the student to refresh the exam page (F5)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("session")
    s.add_argument("--questions", required=True)
    s.add_argument("--code", nargs="+", required=True)
    s.add_argument("--pack", default="")
    s.add_argument("--mode", choices=["exam", "drill"], default="exam")
    s.add_argument("--lang", choices=["he", "en"], default="he")
    s.add_argument("--duration", type=int, default=20)
    s.add_argument("--oral-weight", type=int, default=75)
    s.add_argument("--open", action="store_true")
    g = sub.add_parser("grade")
    g.add_argument("--grade", required=True)
    a = ap.parse_args()
    cmd_session(a) if a.cmd == "session" else cmd_grade(a)


if __name__ == "__main__":
    main()
