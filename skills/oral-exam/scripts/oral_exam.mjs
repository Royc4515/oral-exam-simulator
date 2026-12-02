#!/usr/bin/env node
// Exam-screen helper for the oral-exam skill (Node 18+, no dependencies). Same CLI as oral_exam.py:
//   node oral_exam.mjs session --questions .oral-exam/questions.json --code part1.c part2.c part3.c \
//        [--pack biu-os-5787-ex2] [--mode exam|drill] [--lang he|en] [--duration 20] [--oral-weight 75] [--open]
//   node oral_exam.mjs grade --grade .oral-exam/grade.json
// `session` validates the agent's questions against the real files, copies the exam page to
// .oral-exam/exam.html and writes .oral-exam/session.js with the code embedded. `grade` wraps the
// agent's grade JSON into .oral-exam/grade.js for the same session.
import fs from "node:fs";
import path from "node:path";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const SKILL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PAGE = path.join(SKILL, "assets", "exam.html");
const OUT = ".oral-exam";
const TYPES = ["TRACE", "MECHANISM", "MUTATION", "DELETION", "WHY", "DESIGN"];

const die = msg => { console.error("error: " + msg); process.exit(1); };
// don't touch / '<' escaped so a "</script>" inside student code can't end the page's script tag
const jsWrap = (name, data) => `window.${name} = ` + JSON.stringify(data, null, 1).replace(/</g, "\\u003c") + ";\n";

function parseArgs(argv) {
  const [cmd, ...rest] = argv, a = { cmd, code: [] };
  for (let i = 0; i < rest.length; i++) {
    const k = rest[i];
    if (k === "--code") { while (rest[i + 1] && !rest[i + 1].startsWith("--")) a.code.push(rest[++i]); }
    else if (k === "--open") a.open = true;
    else if (k.startsWith("--")) a[k.slice(2).replace(/-(\w)/g, (_, c) => c.toUpperCase())] = rest[++i];
  }
  return a;
}

function checkQuestions(qs, files, where) {
  const problems = [], lines = {}, byBase = {};
  for (const [p, t] of Object.entries(files)) { lines[p] = t.split("\n").length - (t.endsWith("\n") ? 1 : 0); byBase[path.basename(p)] = p; }
  qs.forEach((q, i) => {
    const tag = `${where}[${i}]`;
    if (!String(q.question || "").trim()) problems.push(`${tag}: empty 'question'`);
    if (!TYPES.includes(String(q.type || "").toUpperCase())) problems.push(`${tag}: 'type' must be one of ${TYPES.join(", ")}`);
    const refs = q.refs || [];
    if (!refs.length) problems.push(`${tag}: needs at least one ref {file,start,end,focus}`);
    for (const r of refs) {
      const p = lines[r.file] !== undefined ? r.file : byBase[path.basename(String(r.file || ""))];
      if (!p) { problems.push(`${tag}: ref file '${r.file}' is not one of the code files ${Object.keys(lines).join(", ")}`); continue; }
      r.file = p;
      const start = parseInt(r.start), end = parseInt(r.end ?? r.start), n = lines[p];
      if (!(start >= 1 && start <= end && end <= n)) problems.push(`${tag}: lines ${r.start}-${r.end} are outside ${p} (1-${n})`);
      for (const x of r.focus || []) if (!(Number.isInteger(x) && x >= start && x <= end)) problems.push(`${tag}: focus line ${x} must be inside ${start}-${end}`);
    }
    if (!(q.expected_points || []).length) problems.push(`${tag}: needs 'expected_points' (used for grading)`);
  });
  return problems;
}

function openPage(page) {
  try {
    const [cmd, args] = process.platform === "darwin" ? ["open", [page]] : process.platform === "win32" ? ["cmd", ["/c", "start", "", page]] : ["xdg-open", [page]];
    spawn(cmd, args, { detached: true, stdio: "ignore" }).unref();
    return true;
  } catch { return false; }
}

function session(a) {
  if (!fs.existsSync(PAGE)) die(`exam page not found at ${PAGE} (reinstall the skill)`);
  if (!a.questions || !a.code.length) die("usage: session --questions <file> --code <files...>");
  let spec;
  try { spec = JSON.parse(fs.readFileSync(a.questions, "utf8")); } catch (e) { die(`cannot read ${a.questions} as JSON: ${e.message}`); }
  const files = {};
  for (const c of a.code) {
    if (!fs.existsSync(c) || !fs.statSync(c).isFile()) die(`code file not found: ${c}`);
    files[c.split(path.sep).join("/")] = fs.readFileSync(c, "utf8").replace(/\r\n/g, "\n");
  }
  const questions = spec.questions || [], pool = spec.pool || [];
  if (!questions.length) die("questions.json needs a non-empty 'questions' list (the exam, in order)");
  const problems = [...checkQuestions(questions, files, "questions"), ...checkQuestions(pool, files, "pool")];
  if (problems.length) die("fix questions.json and run again:\n- " + problems.join("\n- "));
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, ".gitignore"), "*\n");
  fs.copyFileSync(PAGE, path.join(OUT, "exam.html"));
  // placeholder, so the page doesn't log a missing-file error before grading; also clears an old grade
  fs.writeFileSync(path.join(OUT, "grade.js"), "window.ORAL_GRADE = null;\n");
  const d = new Date(), pad = n => String(n).padStart(2, "0");
  const ses = {
    version: 1, id: `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`,
    mode: a.mode === "drill" ? "drill" : "exam", lang: a.lang === "en" ? "en" : "he", pack_id: a.pack || "", parts: spec.parts || [],
    settings: { duration: parseInt(a.duration || 20), oralWeight: parseInt(a.oralWeight ?? 75) },
    code: Object.entries(files).map(([p, t]) => ({ path: p, text: t })), questions, pool,
  };
  fs.writeFileSync(path.join(OUT, "session.js"), jsWrap("ORAL_SESSION", ses));
  const page = path.resolve(OUT, "exam.html"), opened = a.open ? openPage(page) : false;
  console.log(`session ${ses.id}: ${questions.length} questions, ${Object.keys(files).length} code files`);
  console.log(`exam page: ${page}` + (opened ? " (opened in the browser)" : " (open it in a browser)"));
}

function grade(a) {
  const sjs = path.join(OUT, "session.js");
  if (!fs.existsSync(sjs)) die("no .oral-exam/session.js: run 'session' first");
  const t = fs.readFileSync(sjs, "utf8"), sid = JSON.parse(t.slice(t.indexOf("=") + 1).trim().replace(/;$/, "").replace(/\\u003c/g, "<")).id;
  let g;
  try { g = JSON.parse(fs.readFileSync(a.grade, "utf8")); } catch (e) { die(`cannot read ${a.grade} as JSON: ${e.message}`); }
  if (!Array.isArray(g.per_question)) die("grade JSON needs 'per_question' (see SKILL.md)");
  g.session_id = sid;
  fs.writeFileSync(path.join(OUT, "grade.js"), jsWrap("ORAL_GRADE", g));
  console.log(`grade written for session ${sid}: ask the student to refresh the exam page (F5)`);
}

const a = parseArgs(process.argv.slice(2));
if (a.cmd === "session") session(a);
else if (a.cmd === "grade") grade(a);
else die("usage: oral_exam.mjs session|grade ...");
