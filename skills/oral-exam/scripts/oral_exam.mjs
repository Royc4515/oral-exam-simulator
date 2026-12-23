#!/usr/bin/env node
// Exam-screen helper for the oral-exam skill (Node 18+, no dependencies). Same CLI as oral_exam.py:
//   node oral_exam.mjs session --questions .oral-exam/questions.json --code part1.c part2.c part3.c \
//        [--pack biu-os-5787-ex2] [--mode exam|drill] [--lang he|en] [--duration 20] [--oral-weight 75] [--open]
//   node oral_exam.mjs wait [--timeout 110]
//   node oral_exam.mjs grade --grade .oral-exam/grade.json
//   node oral_exam.mjs update      replace this installed skill with the latest from GitHub
//   node oral_exam.mjs version     installed version, and whether a newer one exists
// `session` validates the agent's questions against the real files, copies the exam page to
// .oral-exam/exam.html and writes .oral-exam/session.js with the code embedded. It also starts a local
// server (127.0.0.1 only, random token) so the page's finish button hands the answers to the agent:
// `wait` prints them, and after `grade` the page shows the grade by itself. --no-serve, or a sandbox
// that blocks the server, falls back to opening the file and copy-paste.
import fs from "node:fs";
import path from "node:path";
import http from "node:http";
import crypto from "node:crypto";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";

const SKILL = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const PAGE = path.join(SKILL, "assets", "exam.html");
const OUT = ".oral-exam";
const TYPES = ["TRACE", "MECHANISM", "MUTATION", "DELETION", "WHY", "DESIGN"];
const SERVER = path.join(OUT, "server.json"), ANSWERS = path.join(OUT, "answers.json");
const SERVER_TTL = 4 * 3600 * 1000, MAX_BODY = 2_000_000;
const sleep = ms => new Promise(r => setTimeout(r, ms));
const readJson = f => { try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return null; } };
// window.NAME = {...};  ->  the object (null for the grade placeholder)
const unwrapJs = f => { const t = fs.readFileSync(f, "utf8"); return JSON.parse(t.slice(t.indexOf("=") + 1).trim().replace(/;$/, "")); };
const sessionId = () => { const f = path.join(OUT, "session.js"); if (!fs.existsSync(f)) die("no .oral-exam/session.js: run 'session' first"); return unwrapJs(f).id; };
const writeAtomic = (f, text) => { fs.writeFileSync(f + ".tmp", text); fs.renameSync(f + ".tmp", f); };
const REMOTE = "https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/skills/oral-exam/";
class UpdateError extends Error {}
const localManifest = () => readJson(path.join(SKILL, "manifest.json")) || {};
async function fetchBuf(url, ms) {
  const r = await fetch(url, { headers: { "User-Agent": "oral-exam-skill" }, signal: AbortSignal.timeout(ms) });
  if (!r.ok) throw new Error("HTTP " + r.status);
  return Buffer.from(await r.arrayBuffer());
}
async function remoteManifest(ms) {
  const m = JSON.parse((await fetchBuf(REMOTE + "manifest.json", ms)).toString("utf8"));
  if (!m || typeof m.version !== "string" || !m.files || typeof m.files !== "object" || !Object.keys(m.files).length) throw new UpdateError("the published manifest is malformed");
  return m;
}
// a manifest path must stay inside the skill folder
function safeRel(rel) {
  const parts = String(rel).split("/");
  if (path.isAbsolute(rel) || parts.some(x => x === "" || x === ".." || x.includes(":") || x.includes("\\"))) throw new UpdateError(`unsafe path in manifest: ${rel}`);
  return path.join(SKILL, ...parts);
}
async function newerVersion(ms = 3000) {
  try { const v = (await remoteManifest(ms)).version; return v !== localManifest().version ? v : null; } catch { return null; }
}
/** Download every file of the latest skill, verify checksums, then replace this copy. Nothing is
 *  written unless every file downloaded and matched. */
async function doUpdate(ms = 20000) {
  if (fs.existsSync(path.join(SKILL, "..", "..", "scripts", "build.py"))) throw new UpdateError("this is the skill's source repository; use git pull instead");
  const old = localManifest();
  let neu;
  try { neu = await remoteManifest(ms); } catch (e) { throw e instanceof UpdateError ? e : new UpdateError(`cannot reach GitHub (${e.message})`); }
  if (neu.version === old.version) return { changed: false, from: old.version, to: neu.version };
  const blobs = [];
  for (const [rel, digest] of Object.entries(neu.files)) {
    const target = safeRel(rel);
    let data;
    try { data = await fetchBuf(REMOTE + rel.split("/").map(encodeURIComponent).join("/"), ms); } catch (e) { throw new UpdateError(`download failed for ${rel} (${e.message})`); }
    // don't touch / raw.githubusercontent caches for ~5 minutes; a mismatch is usually a half-published push
    if (crypto.createHash("sha256").update(data).digest("hex") !== digest) throw new UpdateError(`checksum mismatch for ${rel}; try again in a few minutes`);
    blobs.push([target, data]);
  }
  for (const [target, data] of blobs) { fs.mkdirSync(path.dirname(target), { recursive: true }); writeAtomic(target, data); }
  for (const rel of Object.keys(old.files || {})) if (!(rel in neu.files)) { try { fs.rmSync(safeRel(rel), { force: true }); } catch {} }
  fs.writeFileSync(path.join(SKILL, "manifest.json"), JSON.stringify(neu, null, 2) + "\n");
  return { changed: true, from: old.version, to: neu.version };
}
async function update() {
  try {
    const r = await doUpdate();
    console.log(r.changed ? `oral-exam skill updated ${r.from || "(unknown)"} -> ${r.to}. Re-read SKILL.md: the instructions may have changed.` : `oral-exam skill is up to date (${r.to})`);
  } catch (e) { die(`update failed, nothing was changed: ${e.message}`); }
}
async function version() {
  const here = localManifest().version || "(unknown)", newer = await newerVersion(8000);
  console.log(`installed: ${here}` + (newer ? ` | newer version available: ${newer} (run \`update\`)` : " | up to date (or GitHub unreachable)"));
}

const die = msg => { console.error("error: " + msg); process.exit(1); };
// don't touch / '<' escaped so a "</script>" inside student code can't end the page's script tag
const jsWrap = (name, data) => `window.${name} = ` + JSON.stringify(data, null, 1).replace(/</g, "\\u003c") + ";\n";

function parseArgs(argv) {
  const [cmd, ...rest] = argv, a = { cmd, code: [] };
  for (let i = 0; i < rest.length; i++) {
    const k = rest[i];
    if (k === "--code") { while (rest[i + 1] && !rest[i + 1].startsWith("--")) a.code.push(rest[++i]); }
    else if (k === "--open") a.open = true;
    else if (k === "--no-serve") a.noServe = true;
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

/** Agents tend to skip a rule that is only written in SKILL.md, so the quota of real questions is checked here too. */
function checkReal(questions, packId) {
  const pack = packId ? readJson(path.join(SKILL, "packs", path.basename(packId) + ".json")) : null;
  // don't touch / a leading "[" marks a really asked question (same rule as realQuestions() in the page)
  if (!pack || !(pack.known_patterns || []).some(k => k.startsWith("["))) return [];
  const need = Math.ceil(questions.length * 2 / 3), have = questions.filter(q => String(q.source || "").trim().toLowerCase() === "real").length;
  return have >= need ? [] : [`questions: only ${have} of ${questions.length} have "source": "real", need at least ${need}. Base them on different entries of known_patterns in packs/${packId}.json that start with '[' and fit the student's code`];
}

function openPage(page) {
  try {
    const [cmd, args] = process.platform === "darwin" ? ["open", [page]] : process.platform === "win32" ? ["cmd", ["/c", "start", "", page]] : ["xdg-open", [page]];
    spawn(cmd, args, { detached: true, stdio: "ignore" }).unref();
    return true;
  } catch { return false; }
}

/** Start `serve` detached and return the page URL, or null when it cannot run here. */
async function startServer() {
  const token = crypto.randomBytes(18).toString("base64url");
  fs.rmSync(SERVER, { force: true });   // an older server sees its token gone and exits
  let child, exited = false;
  try {
    // don't touch / detached + unref: the server outlives the agent's shell call
    child = spawn(process.execPath, [fileURLToPath(import.meta.url), "serve", "--token", token], { detached: true, stdio: "ignore", cwd: process.cwd(), windowsHide: true });
    child.on("exit", () => { exited = true; }); child.on("error", () => { exited = true; });
    child.unref();
  } catch { return null; }
  // don't touch / 15s: a cold start behind antivirus on Windows can take several seconds
  for (let i = 0; i < 150 && !exited; i++) {
    const info = readJson(SERVER);
    if (info && info.token === token) return `http://127.0.0.1:${info.port}/exam.html?t=${token}`;
    await sleep(100);
  }
  return null;
}

async function session(a) {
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
  const problems = [...checkQuestions(questions, files, "questions"), ...checkQuestions(pool, files, "pool"), ...checkReal(questions, a.pack)];
  if (problems.length) die("fix questions.json and run again:\n- " + problems.join("\n- "));
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, ".gitignore"), "*\n");
  fs.copyFileSync(PAGE, path.join(OUT, "exam.html"));
  fs.rmSync(ANSWERS, { force: true });
  fs.rmSync(SERVER, { force: true });   // don't touch / stops an older session's server even with --no-serve
  // placeholder, so the page doesn't log a missing-file error before grading; also clears an old grade
  fs.writeFileSync(path.join(OUT, "grade.js"), "window.ORAL_GRADE = null;\n");
  const d = new Date(), pad = n => String(n).padStart(2, "0");
  const ses = {
    version: 1, id: `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}-${crypto.randomBytes(2).toString("hex")}`,
    mode: a.mode === "drill" ? "drill" : "exam", lang: a.lang === "en" ? "en" : "he", pack_id: a.pack || "", parts: spec.parts || [],
    skill_version: localManifest().version || "",
    settings: { duration: parseInt(a.duration || 20), oralWeight: parseInt(a.oralWeight ?? 75) },
    code: Object.entries(files).map(([p, t]) => ({ path: p, text: t })), questions, pool,
  };
  fs.writeFileSync(path.join(OUT, "session.js"), jsWrap("ORAL_SESSION", ses));
  const page = path.resolve(OUT, "exam.html");
  const url = a.noServe || ses.mode === "drill" ? null : await startServer();
  const opened = a.open ? openPage(url || page) : false;
  console.log(`session ${ses.id}: ${questions.length} questions, ${Object.keys(files).length} code files`);
  console.log(`exam page: ${url || page}` + (opened ? " (opened in the browser)" : " (open it in a browser)"));
  if (url) console.log("answers come back automatically: now run `wait` (repeat it while it prints `still waiting`)");
  else if (ses.mode === "exam") console.log("no local server (blocked here or --no-serve): the student copies the answers into the chat");
  const newer = await newerVersion();
  if (newer) console.log(`note: a newer version of this skill exists (${newer}); the page offers an update button, or run \`update\` after the exam`);
}

function grade(a) {
  const sid = sessionId();
  let g;
  try { g = JSON.parse(fs.readFileSync(a.grade, "utf8")); } catch (e) { die(`cannot read ${a.grade} as JSON: ${e.message}`); }
  if (!Array.isArray(g.per_question)) die("grade JSON needs 'per_question' (see SKILL.md)");
  g.session_id = sid;
  fs.writeFileSync(path.join(OUT, "grade.js"), jsWrap("ORAL_GRADE", g));
  console.log(`grade written for session ${sid}: ` + (readJson(SERVER) ? "the exam page shows it by itself within a few seconds" : "ask the student to refresh the exam page (F5)"));
}

/** Serve .oral-exam on 127.0.0.1; every request needs the token. The page POSTs the answers here. */
function serve(a) {
  const token = a.token, sid = sessionId(), started = Date.now();
  const types = { "/exam.html": "text/html; charset=utf-8", "/session.js": "text/javascript; charset=utf-8", "/grade.js": "text/javascript; charset=utf-8" };
  const srv = http.createServer((req, res) => {
    const reply = (code, body = "", type = "text/plain; charset=utf-8") => {
      res.writeHead(code, { "Content-Type": type, "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" }); res.end(body);
    };
    const port = srv.address().port, u = new URL(req.url, "http://x");
    // don't touch / Host check blocks DNS rebinding; the token blocks other local pages and users
    const given = Buffer.from(u.searchParams.get("t") || ""), want = Buffer.from(token);
    if (![`127.0.0.1:${port}`, `localhost:${port}`].includes(req.headers.host || "") || given.length !== want.length || !crypto.timingSafeEqual(given, want)) return reply(403, "forbidden");
    if (req.method === "GET" && types[u.pathname]) {
      const f = path.join(OUT, u.pathname.slice(1));
      return fs.existsSync(f) ? reply(200, fs.readFileSync(f), types[u.pathname]) : reply(404);
    }
    if (req.method === "GET" && u.pathname === "/grade") {
      const f = path.join(OUT, "grade.js"); let g = null;
      try { g = fs.existsSync(f) ? unwrapJs(f) : null; } catch {}
      return g && g.session_id === sid ? reply(200, JSON.stringify(g), "application/json; charset=utf-8") : reply(204);
    }
    if (req.method === "POST" && u.pathname === "/update") {
      doUpdate().then(r => reply(200, JSON.stringify({ ok: true, ...r }), "application/json"))
        .catch(e => reply(200, JSON.stringify({ ok: false, error: e.message }), "application/json"));
      return;
    }
    if (req.method === "POST" && u.pathname === "/answers") {
      if (!String(req.headers["content-type"] || "").startsWith("application/json")) return reply(415);
      const chunks = []; let size = 0;
      req.on("data", c => { size += c.length; if (size > MAX_BODY) { reply(413); req.destroy(); } else chunks.push(c); });
      req.on("end", () => {
        if (size > MAX_BODY) return;
        let data; try { data = JSON.parse(Buffer.concat(chunks).toString("utf8")); } catch { return reply(400, "bad json"); }
        if (!data || data.oral_exam_answers !== 1 || !Array.isArray(data.answers)) return reply(400, "not an answers payload");
        if (data.session_id !== sid) return reply(409, "another session");
        writeAtomic(ANSWERS, JSON.stringify(data, null, 1));   // don't touch / atomic, so `wait` never reads half a file
        reply(200, '{"ok":true}', "application/json");
      });
      return;
    }
    reply(404);
  });
  srv.listen(Number(a.port || 0), "127.0.0.1", () => {
    writeAtomic(SERVER, JSON.stringify({ port: srv.address().port, token, pid: process.pid, session_id: sid }));
    setInterval(() => {
      const info = readJson(SERVER);
      if (!info || info.token !== token || Date.now() - started > SERVER_TTL) process.exit(0);
    }, 2000);
  });
}

/** Block until the student's answers arrive (or the timeout), then print them for grading. */
async function wait(a) {
  const sid = sessionId();
  const info = readJson(SERVER);
  if (!info || info.session_id !== sid) die("no local server for this session: ask the student to click 'copy answers' and paste them here");
  const end = Date.now() + Math.max(5, parseInt(a.timeout || 110)) * 1000;
  while (Date.now() < end) {
    const data = readJson(ANSWERS);
    if (data && data.session_id === sid) {
      console.log("ORAL EXAM ANSWERS - grade them with the GRADING STANDARD, then run `grade`:");
      console.log(JSON.stringify(data, null, 1));
      return;
    }
    await sleep(1000);
  }
  console.log("still waiting: the student has not finished the exam yet. Run `wait` again; do not message the student.");
  process.exit(3);
}

const a = parseArgs(process.argv.slice(2));
const cmds = { session, grade, wait, serve, update, version };
if (cmds[a.cmd]) await cmds[a.cmd](a);
else die("usage: oral_exam.mjs session|wait|grade|update|version ...");
