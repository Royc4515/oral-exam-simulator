#!/usr/bin/env python3
"""Exam-screen helper for the oral-exam skill (stdlib only). Same CLI as oral_exam.mjs.

  python3 oral_exam.py session --questions .oral-exam/questions.json --code part1.c part2.c part3.c \
      [--pack biu-os-5787-ex2] [--mode exam|drill] [--lang he|en] [--duration 20] [--oral-weight 75] [--open]
  python3 oral_exam.py wait [--timeout 110]
  python3 oral_exam.py grade --grade .oral-exam/grade.json
  python3 oral_exam.py update        # replace this installed skill with the latest from GitHub
  python3 oral_exam.py version       # installed version, and whether a newer one exists

`session` validates the agent's questions against the real files (every referenced line must exist),
copies the exam page to .oral-exam/exam.html and writes .oral-exam/session.js with the code embedded,
so the agent never has to escape source code by hand. It also starts a small local server
(127.0.0.1 only, random token) and opens the page through it, so the student's "finish" button hands
the answers straight to the agent: `wait` prints them, and after `grade` the page shows the grade by
itself. With --no-serve, or when a sandbox blocks the server, the page opens as a file and the student
copies the answers into the chat instead.
"""
import argparse
import hashlib
import json
import os
import secrets
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from pathlib import PurePosixPath
from urllib.parse import parse_qs, quote, urlsplit
from urllib.request import Request, urlopen

SKILL = Path(__file__).resolve().parent.parent
PAGE = SKILL / "assets" / "exam.html"
OUT = Path(".oral-exam")
TYPES = {"TRACE", "MECHANISM", "MUTATION", "DELETION", "WHY", "DESIGN"}
SERVER = OUT / "server.json"
ANSWERS = OUT / "answers.json"
SERVER_TTL = 4 * 3600          # a forgotten server stops by itself
MAX_BODY = 2_000_000
REMOTE = "https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/skills/oral-exam/"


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


def check_real(questions, pack_id):
    """Agents tend to skip a rule that is only written in SKILL.md, so the quota of real questions is checked here too."""
    pack = read_json(SKILL / "packs" / f"{Path(pack_id).name}.json") if pack_id else None
    # don't touch / a leading "[" marks a really asked question (same rule as realQuestions() in the page)
    if not pack or not any(k.startswith("[") for k in pack.get("known_patterns", [])):
        return []
    need = -(-len(questions) * 2 // 3)
    have = sum(str(q.get("source", "")).strip().lower() == "real" for q in questions)
    return [] if have >= need else [
        f"questions: only {have} of {len(questions)} have \"source\": \"real\", need at least {need}. Base them on different "
        f"entries of known_patterns in packs/{pack_id}.json that start with '[' and fit the student's code"]


def open_page(target):
    try:
        if sys.platform.startswith("darwin"):
            subprocess.Popen(["open", str(target)])
        elif os.name == "nt":
            os.startfile(str(target))  # type: ignore[attr-defined]
        else:
            subprocess.Popen(["xdg-open", str(target)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except Exception:
        return False


def unwrap_js(path):
    """window.NAME = {...}; -> the object (None for the grade placeholder)."""
    text = path.read_text(encoding="utf-8")
    return json.loads(text[text.index("=") + 1:].rstrip().rstrip(";"))   # JSON decodes \u003c by itself


def session_id():
    sjs = OUT / "session.js"
    if not sjs.exists():
        die("no .oral-exam/session.js: run 'session' first")
    return unwrap_js(sjs)["id"]


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def start_server():
    """Start `serve` as a detached process and return the page URL, or None if it cannot run here."""
    token = secrets.token_urlsafe(18)
    SERVER.unlink(missing_ok=True)   # an older server sees its token gone and exits
    kw = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "cwd": os.getcwd()}
    if os.name == "nt":
        kw["creationflags"] = 0x00000008 | 0x00000200   # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    else:
        kw["start_new_session"] = True   # don't touch / survives the agent's shell call ending
    try:
        proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "serve", "--token", token], **kw)
    except Exception:
        return None
    # don't touch / 15s: a cold Python start behind antivirus on Windows can take several seconds
    for _ in range(150):
        info = read_json(SERVER)
        if info and info.get("token") == token:
            return f"http://127.0.0.1:{info['port']}/exam.html?t={token}"
        if proc.poll() is not None:
            return None
        time.sleep(0.1)
    return None


class UpdateError(Exception):
    pass


def fetch(url, timeout):
    with urlopen(Request(url, headers={"User-Agent": "oral-exam-skill"}), timeout=timeout) as r:
        return r.read()


def local_manifest():
    return read_json(SKILL / "manifest.json") or {}


def remote_manifest(timeout):
    m = json.loads(fetch(REMOTE + "manifest.json", timeout))
    if not (isinstance(m, dict) and isinstance(m.get("version"), str) and isinstance(m.get("files"), dict) and m["files"]):
        raise UpdateError("the published manifest is malformed")
    return m


def safe_rel(rel):
    """A manifest path must stay inside the skill folder."""
    p = PurePosixPath(rel)
    if p.is_absolute() or not p.parts or any(x in ("..", "") or ":" in x or "\\" in x for x in p.parts):
        raise UpdateError(f"unsafe path in manifest: {rel!r}")
    return p


def newer_version(timeout=3):
    """The published version when it differs from this copy; None when equal or unreachable."""
    try:
        v = remote_manifest(timeout)["version"]
        return v if v != local_manifest().get("version") else None
    except Exception:
        return None


def do_update(timeout=20):
    """Download every file of the latest skill, verify its checksum, then replace this copy.
    Nothing is written unless every file downloaded and matched. Returns (changed, old, new)."""
    if (SKILL.parent.parent / "scripts" / "build.py").exists():
        raise UpdateError("this is the skill's source repository; use git pull instead")
    old = local_manifest()
    try:
        new = remote_manifest(timeout)
    except UpdateError:
        raise
    except Exception as e:
        raise UpdateError(f"cannot reach GitHub ({e})")
    if new["version"] == old.get("version"):
        return False, old.get("version"), new["version"]
    blobs = {}
    for rel, digest in new["files"].items():
        safe_rel(rel)
        try:
            data = fetch(REMOTE + quote(rel), timeout)
        except Exception as e:
            raise UpdateError(f"download failed for {rel} ({e})")
        if hashlib.sha256(data).hexdigest() != digest:
            # don't touch / raw.githubusercontent caches for ~5 minutes; a mismatch is usually a half-published push
            raise UpdateError(f"checksum mismatch for {rel}; try again in a few minutes")
        blobs[rel] = data
    for rel, data in blobs.items():
        target = SKILL / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_name(target.name + ".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, target)
    for rel in set(old.get("files", {})) - set(new["files"]):
        try:
            (SKILL / safe_rel(rel)).unlink(missing_ok=True)
        except UpdateError:
            pass
    (SKILL / "manifest.json").write_text(json.dumps(new, indent=2) + "\n", encoding="utf-8")
    return True, old.get("version"), new["version"]


def cmd_update(a):
    try:
        changed, old, new = do_update()
    except UpdateError as e:
        die(f"update failed, nothing was changed: {e}")
    if changed:
        print(f"oral-exam skill updated {old or '(unknown)'} -> {new}. Re-read SKILL.md: the instructions may have changed.")
    else:
        print(f"oral-exam skill is up to date ({new})")


def cmd_version(a):
    here = local_manifest().get("version", "(unknown)")
    newer = newer_version(timeout=8)
    print(f"installed: {here}" + (f" | newer version available: {newer} (run `update`)" if newer else " | up to date (or GitHub unreachable)"))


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
    problems = check_questions(questions, files, "questions") + check_questions(pool, files, "pool") + check_real(questions, a.pack)
    if problems:
        die("fix questions.json and run again:\n- " + "\n- ".join(problems))
    OUT.mkdir(exist_ok=True)
    (OUT / ".gitignore").write_text("*\n", encoding="utf-8")
    shutil.copyfile(PAGE, OUT / "exam.html")
    ANSWERS.unlink(missing_ok=True)
    SERVER.unlink(missing_ok=True)   # don't touch / stops an older session's server even with --no-serve
    # placeholder, so the page doesn't log a missing-file error before grading; also clears an old grade
    (OUT / "grade.js").write_text("window.ORAL_GRADE = null;\n", encoding="utf-8")
    session = {
        "version": 1, "id": time.strftime("%Y%m%d-%H%M%S-") + secrets.token_hex(2), "mode": a.mode, "lang": a.lang,
        "pack_id": a.pack or "", "parts": spec.get("parts") or [],
        "skill_version": local_manifest().get("version", ""),
        "settings": {"duration": a.duration, "oralWeight": a.oral_weight},
        "code": [{"path": p, "text": t} for p, t in files.items()],
        "questions": questions, "pool": pool,
    }
    (OUT / "session.js").write_text(js_wrap("ORAL_SESSION", session), encoding="utf-8")
    page = (OUT / "exam.html").resolve()
    url = None if a.no_serve or a.mode == "drill" else start_server()
    opened = open_page(url or page) if a.open else False
    print(f"session {session['id']}: {len(questions)} questions, {len(files)} code files")
    print(f"exam page: {url or page}" + (" (opened in the browser)" if opened else " (open it in a browser)"))
    if url:
        print("answers come back automatically: now run `wait` (repeat it while it prints `still waiting`)")
    elif a.mode == "exam":
        print("no local server (blocked here or --no-serve): the student copies the answers into the chat")
    newer = newer_version()
    if newer:
        print(f"note: a newer version of this skill exists ({newer}); the page offers an update button, or run `update` after the exam")


def cmd_grade(a):
    sid = session_id()
    try:
        grade = json.loads(Path(a.grade).read_text(encoding="utf-8"))
    except Exception as e:
        die(f"cannot read {a.grade} as JSON: {e}")
    if not isinstance(grade.get("per_question"), list):
        die("grade JSON needs 'per_question' (see SKILL.md)")
    grade["session_id"] = sid
    (OUT / "grade.js").write_text(js_wrap("ORAL_GRADE", grade), encoding="utf-8")
    if read_json(SERVER):
        print(f"grade written for session {sid}: the exam page shows it by itself within a few seconds")
    else:
        print(f"grade written for session {sid}: ask the student to refresh the exam page (F5)")


def cmd_serve(a):
    """Serve .oral-exam on 127.0.0.1. Every request needs the token; the page POSTs answers here."""
    token = a.token
    sid = session_id()
    static = {"/exam.html": "text/html; charset=utf-8", "/session.js": "text/javascript; charset=utf-8", "/grade.js": "text/javascript; charset=utf-8"}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, code, body=b"", ctype="text/plain; charset=utf-8"):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def allowed(self):
            port = self.server.server_address[1]
            # don't touch / Host check blocks DNS rebinding; the token blocks other local pages and users
            if self.headers.get("Host", "") not in (f"127.0.0.1:{port}", f"localhost:{port}"):
                return None
            u = urlsplit(self.path)
            ok = secrets.compare_digest(parse_qs(u.query).get("t", [""])[0], token)
            return u.path if ok else None

        def do_GET(self):
            path = self.allowed()
            if path is None:
                return self.reply(403, b"forbidden")
            if path in static:
                f = OUT / path.lstrip("/")
                return self.reply(200, f.read_bytes(), static[path]) if f.exists() else self.reply(404)
            if path == "/update":
                return self.reply(405)
            if path == "/grade":
                g = unwrap_js(OUT / "grade.js") if (OUT / "grade.js").exists() else None
                if not g or g.get("session_id") != sid:
                    return self.reply(204)
                return self.reply(200, json.dumps(g, ensure_ascii=False).encode(), "application/json; charset=utf-8")
            self.reply(404)

        def do_POST(self):
            path = self.allowed()
            if path == "/update":
                try:
                    changed, old, new = do_update()
                    body = {"ok": True, "changed": changed, "from": old, "to": new}
                except UpdateError as e:
                    body = {"ok": False, "error": str(e)}
                return self.reply(200, json.dumps(body).encode(), "application/json")
            if path != "/answers":
                return self.reply(403 if path is None else 404)
            if not self.headers.get("Content-Type", "").startswith("application/json"):
                return self.reply(415)
            n = int(self.headers.get("Content-Length") or 0)
            if not 0 < n <= MAX_BODY:
                return self.reply(413)
            try:
                data = json.loads(self.rfile.read(n))
            except Exception:
                return self.reply(400, b"bad json")
            if not (isinstance(data, dict) and data.get("oral_exam_answers") == 1 and isinstance(data.get("answers"), list)):
                return self.reply(400, b"not an answers payload")
            if data.get("session_id") != sid:
                return self.reply(409, b"another session")
            tmp = ANSWERS.with_suffix(".tmp")
            tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, ANSWERS)   # don't touch / atomic, so `wait` never reads half a file
            self.reply(200, b'{"ok":true}', "application/json")

    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    tmp = SERVER.with_suffix(".tmp")
    tmp.write_text(json.dumps({"port": srv.server_address[1], "token": token, "pid": os.getpid(), "session_id": sid}), encoding="utf-8")
    os.replace(tmp, SERVER)
    started = time.time()

    def watchdog():
        while True:
            time.sleep(2)
            info = read_json(SERVER)
            if not info or info.get("token") != token or time.time() - started > SERVER_TTL:
                srv.shutdown()
                return

    threading.Thread(target=watchdog, daemon=True).start()
    srv.serve_forever()


def cmd_wait(a):
    """Block until the student's answers arrive (or the timeout), then print them for grading."""
    sid = session_id()
    info = read_json(SERVER)
    if not info or info.get("session_id") != sid:
        die("no local server for this session: ask the student to click 'copy answers' and paste them here")
    end = time.time() + max(5, a.timeout)
    while time.time() < end:
        data = read_json(ANSWERS)
        if data and data.get("session_id") == sid:
            print("ORAL EXAM ANSWERS - grade them with the GRADING STANDARD, then run `grade`:")
            print(json.dumps(data, ensure_ascii=False, indent=1))
            return
        time.sleep(1)
    print("still waiting: the student has not finished the exam yet. Run `wait` again; do not message the student.")
    sys.exit(3)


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
    s.add_argument("--no-serve", action="store_true", help="open the page as a file; answers come back by copy-paste")
    g = sub.add_parser("grade")
    g.add_argument("--grade", required=True)
    w = sub.add_parser("wait")
    w.add_argument("--timeout", type=int, default=110, help="seconds; keep it under your shell tool's limit")
    sub.add_parser("update", help="replace this installed skill with the latest from GitHub")
    sub.add_parser("version", help="installed version and whether a newer one exists")
    v = sub.add_parser("serve", help="internal: started by `session`")
    v.add_argument("--token", required=True)
    v.add_argument("--port", type=int, default=0)
    a = ap.parse_args()
    {"session": cmd_session, "grade": cmd_grade, "wait": cmd_wait, "serve": cmd_serve, "update": cmd_update, "version": cmd_version}[a.cmd](a)


if __name__ == "__main__":
    main()
