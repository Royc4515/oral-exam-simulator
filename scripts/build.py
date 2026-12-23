#!/usr/bin/env python3
"""Build step for exercise packs (stdlib only).

Run after adding or editing anything under exercises/:

    python3 scripts/build.py          # validate + write everything
    python3 scripts/build.py --check  # validate only; exit 1 if generated files are stale

What it does:
1. Validates every exercises/<id>/pack.json.
2. Embeds all packs into index.html (between the packs-data <script> tags), so the
   single-file page keeps working offline, from file://, on GitHub Pages and on claude.ai.
3. Copies ready packs into skills/oral-exam/packs/ for coding agents.
4. Syncs the examiner text (index.html's tpl-examiner) into examiner-prompt.md and SKILL.md,
   and writes prompts/<id>.md: the chat examiner prompt plus that exercise's blueprint,
   ready to paste into ChatGPT / Gemini / Claude.
5. Copies the page to skills/oral-exam/assets/exam.html (the agent-mode exam screen).
6. Writes skills/oral-exam/packs/index.json: the list the web app's update button and the
   skill's "update exercises" command fetch from GitHub. Bump a pack's "updated" date
   (YYYY-MM-DD) whenever you change it, so existing installs pick the change up.
7. Writes skills/oral-exam/manifest.json: a version derived from the content and a SHA-256 for
   every skill file. The skill's `update` command and the exam page's update button compare it
   with the copy on GitHub, so any change to the skill reaches installed copies.
"""
import hashlib
import json
import re
from datetime import date
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXERCISES = ROOT / "exercises"
INDEX = ROOT / "index.html"
SKILL_DIR = ROOT / "skills" / "oral-exam"
SKILL_PACKS = SKILL_DIR / "packs"
MANIFEST = SKILL_DIR / "manifest.json"
PROMPTS = ROOT / "prompts"
CHAT_PROMPT = ROOT / "examiner-prompt.md"

STATUSES = {"ready", "coming_soon"}
QTYPES = {"TRACE", "MECHANISM", "MUTATION", "DELETION", "WHY", "DESIGN"}


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def bilingual(pack_id, field, value):
    if not (isinstance(value, dict) and value.get("he") and value.get("en")):
        fail(f"{pack_id}: '{field}' must be an object with non-empty 'he' and 'en'")


def validate(pack, folder):
    pid = pack.get("id")
    if pid != folder.name:
        fail(f"{folder.name}/pack.json: id '{pid}' must equal the folder name")
    try:
        date.fromisoformat(str(pack.get("updated")))
    except ValueError:
        fail(f"{pid}: 'updated' must be a YYYY-MM-DD date")
    if pack.get("status") not in STATUSES:
        fail(f"{pid}: status must be one of {sorted(STATUSES)}")
    for field in ("course", "title", "term"):
        bilingual(pid, field, pack.get(field))
    if pack["status"] != "ready":
        return
    for field in ("language", "expected_files", "parts", "global_rules"):
        if not pack.get(field):
            fail(f"{pid}: a ready pack needs a non-empty '{field}'")
    part_ids = set()
    for part in pack["parts"]:
        for field in ("id", "files", "spec", "focus", "edge_cases"):
            if not part.get(field):
                fail(f"{pid}: part {part.get('id', '?')} needs '{field}'")
        bilingual(pid, f"parts[{part['id']}].title", part.get("title"))
        unknown = set(part["files"]) - set(pack["expected_files"]) - set(pack.get("optional_files", []))
        if unknown:
            fail(f"{pid}: part {part['id']} lists files not in expected_files: {sorted(unknown)}")
        part_ids.add(part["id"])
    for seed in pack.get("seed_questions", []):
        if seed.get("part") not in part_ids:
            fail(f"{pid}: seed question points at unknown part '{seed.get('part')}'")
        if seed.get("type") not in QTYPES:
            fail(f"{pid}: seed question type must be one of {sorted(QTYPES)}")


def load_packs():
    packs = []
    for folder in sorted(p for p in EXERCISES.iterdir() if p.is_dir() and not p.name.startswith("_")):
        f = folder / "pack.json"
        if not f.exists():
            fail(f"{folder.name}: missing pack.json")
        try:
            pack = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            fail(f"{f}: invalid JSON ({e})")
        validate(pack, folder)
        packs.append(pack)
    return packs


def patterns_text(p):
    """Keep in sync with patternsBlock() in index.html."""
    known = p.get("known_patterns", [])
    # don't touch / a leading "[" marks a question that was really asked; the rest are notes (see CONTRIBUTING.md)
    real = [k for k in known if k.startswith("[")]
    notes = [k for k in known if not k.startswith("[")]
    if not real:
        return "Patterns from real exams:\n" + ("\n".join(f"- {k}" for k in notes) or "- (none collected yet)")
    return (
        "Notes about the real exam:\n" + "\n".join(f"- {k}" for k in notes)
        + "\n\nREAL EXAM QUESTIONS (reported by students or taken from the examiner's feedback; highest priority):\n"
        + "\n".join(f"- R{i} {k}" for i, k in enumerate(real, 1))
    )


def pack_text(p):
    """Plain-text blueprint. Keep in sync with packBlock() in index.html."""
    parts = []
    for x in p["parts"]:
        parts.append(
            f"PART {x['id']} ({', '.join(x['files'])}): {x['title']['en']}\n"
            f"Spec: {x['spec']}\n"
            "Focus areas:\n" + "\n".join(f"- {f}" for f in x["focus"]) + "\n"
            f"Edge cases from the spec: {'; '.join(x['edge_cases'])}"
        )
    fmt = p.get("exam_format")
    optional = p.get("optional_files", [])
    return (
        f"<exercise_pack id=\"{p['id']}\">\n"
        "This is a KNOWN exercise. Use this blueprint to aim the questions. Every question must still be "
        "anchored to the student's ACTUAL code and quote it exactly. Adapt the seed templates to their "
        "implementation and skip any that do not apply. If the official assignment text is also provided, it wins.\n"
        f"Course: {p['course']['en']} · {p['title']['en']} · {p['term']['en']}\n"
        f"Language: {p['language']}\n"
        f"Expected files: {', '.join(p['expected_files'])}" + (f" (optional: {', '.join(optional)})" if optional else "") + "\n"
        f"Exam format: " + (f"{fmt['questions']} questions, {fmt['minutes']} minutes. {fmt.get('notes', '')}" if fmt else "unknown") + "\n"
        f"General rules: {p['global_rules']}\n\n"
        + "\n\n".join(parts) + "\n\n"
        + patterns_text(p) + "\n\n"
        "Seed question templates ("
        + ("UNVERIFIED guesses, lower priority than the real questions; " if any(k.startswith("[") for k in p.get("known_patterns", [])) else "")
        + "adapt, do not copy):\n"
        + "\n".join(f"- [{q['part']}/{q['type']}] {q['template']}" for q in p.get("seed_questions", []))
        + "\n</exercise_pack>"
    )


def examiner_core(html):
    m = re.search(r'<script type="text/plain" id="tpl-examiner">(.*?)</script>', html, re.S)
    if not m:
        fail("index.html: tpl-examiner block not found")
    return m.group(1).strip()


def sync_core(text, core, start, end, where):
    """Replace the examiner text between two anchors, so every copy follows index.html."""
    a = text.find(start)
    b = text.find(end, a + 1) if a >= 0 else -1
    if a < 0 or b < 0:
        fail(f"{where}: cannot find the examiner text between '{start[:30]}' and '{end[:30]}'")
    return text[:a] + core + "\n\n" + text[b:]


def outputs(packs):
    """Return {path: content} for every generated file."""
    out = {}
    html = INDEX.read_text(encoding="utf-8")
    # don't touch / index.html's tpl-examiner is the single source of the examiner text
    core = examiner_core(html)
    start = "You are simulating a university"
    chat_md = sync_core(CHAT_PROMPT.read_text(encoding="utf-8"), core, start, "HOW TO RUN THIS SESSION (chat mode)", "examiner-prompt.md")
    out[CHAT_PROMPT] = chat_md
    skill_md_path = ROOT / "skills" / "oral-exam" / "SKILL.md"
    out[skill_md_path] = sync_core(skill_md_path.read_text(encoding="utf-8"), core, start, "## Files in this skill", "SKILL.md")
    # don't touch / the page parses this block with JSON.parse, so '<' must stay escaped
    blob = json.dumps(packs, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    new_html, n = re.subn(
        r'(<script type="application/json" id="packs-data">).*?(</script>)',
        lambda m: m.group(1) + blob + m.group(2), html, count=1, flags=re.S)
    if n != 1:
        fail("index.html: packs-data <script> block not found")
    chat_src = chat_md
    marker = "HOW TO RUN THIS SESSION (chat mode)"
    if marker not in chat_src:
        fail(f"examiner-prompt.md: '{marker}' section not found")
    protocol = chat_src[chat_src.index(marker):].strip()
    # the page's "start in your chat" path uses the same protocol as examiner-prompt.md
    new_html, n = re.subn(
        r'(<script type="text/plain" id="tpl-chat">).*?(</script>)',
        lambda m: m.group(1) + "\n" + protocol + "\n" + m.group(2), new_html, count=1, flags=re.S)
    if n != 1:
        fail("index.html: tpl-chat <script> block not found")
    out[INDEX] = new_html
    # don't touch / the skill's agent mode copies this file to .oral-exam/exam.html in the student's project
    out[ROOT / "skills" / "oral-exam" / "assets" / "exam.html"] = new_html

    # don't touch / the web app and the skill fetch this exact file from GitHub to update themselves
    out[SKILL_PACKS / "index.json"] = json.dumps({
        "repo": "Royc4515/oral-exam-simulator",
        "packs": [{
            "id": p["id"], "status": p["status"], "updated": p["updated"],
            "course": p["course"], "title": p["title"],
            "expected_files": p.get("expected_files", []),
            "file": f"{p['id']}.json" if p["status"] == "ready" else None,
        } for p in packs],
    }, ensure_ascii=False, indent=2) + "\n"
    chat = chat_md
    head, sep, body = chat.partition("\n---\n")
    if not sep:
        fail("examiner-prompt.md: expected a '---' line before the prompt body")
    for p in packs:
        if p["status"] != "ready":
            continue
        out[SKILL_PACKS / f"{p['id']}.json"] = json.dumps(p, ensure_ascii=False, indent=2) + "\n"
        out[PROMPTS / f"{p['id']}.md"] = (
            f"# {p['title']['en']} - {p['course']['en']}\n\n"
            "Chat examiner prompt for this exercise (generated by scripts/build.py, do not edit by hand).\n"
            "Paste everything below the line into a new chat, then attach the code you submitted.\n\n"
            "---\n\n" + body.strip() + "\n\n" + pack_text(p) + "\n"
        )
    out[MANIFEST] = manifest(out)
    return out


def manifest(out):
    """Checksums of every file the skill ships, as they will be after this build."""
    paths = {p for p in SKILL_DIR.rglob("*") if p.is_file()} | {p for p in out if SKILL_DIR in p.parents}
    files = {}
    for p in sorted(paths):
        rel = p.relative_to(SKILL_DIR).as_posix()
        # don't touch / caches and the manifest itself are not part of the shipped skill
        if p == MANIFEST or "__pycache__" in p.parts or p.suffix == ".pyc":
            continue
        data = out[p].encode("utf-8") if p in out else p.read_bytes()
        files[rel] = hashlib.sha256(data).hexdigest()
    version = hashlib.sha256("\n".join(f"{k} {v}" for k, v in files.items()).encode()).hexdigest()[:12]
    return json.dumps({"name": "oral-exam", "version": version, "repo": "Royc4515/oral-exam-simulator",
                       "files": files}, indent=2) + "\n"


def main():
    check = "--check" in sys.argv
    packs = load_packs()
    stale = []
    for path, content in outputs(packs).items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            stale.append(path.relative_to(ROOT))
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    ready = sum(p["status"] == "ready" for p in packs)
    if check and stale:
        fail("generated files are stale, run scripts/build.py: " + ", ".join(map(str, stale)))
    print(f"{len(packs)} packs ({ready} ready). " + ("up to date" if not stale else f"updated: {', '.join(map(str, stale))}"))


if __name__ == "__main__":
    main()
