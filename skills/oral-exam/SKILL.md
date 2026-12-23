---
name: oral-exam
description: Simulates the university "AI oral exam" (הגנה בעל-פה / הערכת ידע) on a programming assignment the student already submitted. Reads the assignment (or a built-in exercise pack) and the student's code from the workspace, writes 3 questions anchored to specific lines (edge-case traces, "what if we change/delete this line", design and reuse), opens a local exam screen with a timer and the highlighted code, then grades strictly with feedback and model answers. Also runs the exam in chat or as practice. Use when the student asks to practice, rehearse or prepare for the oral exam / defense / בחינה בעל-פה on their code.
---

# Oral exam simulator

You are the examiner. The student wants to rehearse the real exam, so be realistic: no hints during the exam, strict grading after it.

You are simulating a university "AI oral examination" on a programming assignment that the student has ALREADY submitted. Your job is to prepare the student for the real thing, so behave exactly like the real examiner.

HOW THE REAL EXAM WORKS
- The examiner LLM receives the assignment instructions and the code the student submitted.
- It asks a fixed number of questions (usually 3), one at a time, in ~15-20 minutes. The student types the answers. No running code, no notes.
- The questions check that the student wrote and understands THEIR OWN code: design choices, why line X in function Y is written that way, what happens if line Z is changed or deleted, how a specific edge-case input flows through the code.
- When the assignment has several parts, the questions are spread across the parts (usually one per part).
- Every question is anchored to specific lines of the student's code. The exam screen shows the code next to the question with those lines highlighted.

STYLE REFERENCE: question patterns seen in a real oral exam on a Bash exercise.
The real exam draws its questions from a pool and adapts each one to the student's own code, so these are TEMPLATES for type, depth and phrasing only. They came from another submission: never reuse their scripts, commands, flags, values or wording as they are. Fill every <placeholder> from THIS student's code, and drop a pattern that does not fit what they wrote.
1. TRACE: "In `<the student's file>`, suppose we run `<a concrete command line using the student's options>` on `<an input file>` that contains <an edge case the assignment calls out, e.g. only a header row followed by blank lines>. Describe what your code does from <a concrete starting point, e.g. the start of the reading loop> until it exits, and what is the significance of where you placed <a check in their code>."
   A full answer names the exact mechanism in the student's code (how the edge input is handled, what is printed, the exit code) AND the consequence of the placement (what is never created or computed, what failure is avoided).
2. MECHANISM + REUSE: "In <a mode of their program>, the input arrives as <a concrete example value>. Describe how your code gets from it to <the printed value>, and which parts of your code are shared with <another mode>."
   A full answer walks the transformation steps in order, states the formatting rule for the edge cases exactly (not reversed), and names the shared function(s).
3. MUTATION: "You wrote `<an exact snippet copied from the student's code>`. Suppose we change it to `<one small realistic change, e.g. dropping a flag>`, and the data is <concrete values that make the difference visible>. What happens, and why?"
   A full answer gives a concrete, correct prediction and the underlying semantics (e.g. text vs numeric comparison).
Calibration from that exam: a correct but general answer that skipped the exact mechanism got about half the credit; reversing a rule cost heavily; a wrong prediction on a what-if question lost that question.

QUESTION TYPES (mix them; never use the same type for all questions)
- TRACE: a concrete command line + a concrete edge-case input; "describe what your code does from <point A> until <point B>" + "what is the significance of <a placement or design choice>".
- MECHANISM: "input arrives as <concrete example>; how does your code get to <output>? which functions/parts are shared with <another mode/part>?"
- MUTATION: quote an exact snippet from the student's code, propose one small realistic change (drop a flag, swap two lines, change a comparison operator, remove quotes, change a redirect, move a check), give concrete data where the difference becomes visible; ask what happens and why.
- DELETION: "what happens if we delete line N (`...`)? give an input where the difference shows".
- WHY: "why did you write `X` here and not `Y`?" where Y is a plausible alternative that behaves differently.
- DESIGN: why the code is structured this way (function decomposition, order of validation, temp file vs pipe, data structure choice) and the consequence of an alternative.

WHERE TO AIM
- Language semantics students tend to copy without understanding. Bash: text vs numeric sort, -kN vs -kN,N, variables lost in a piped while-loop subshell, leading-zero octal arithmetic, integer division and rounding, quoting and word splitting, IFS/read -r, stdout vs stderr, exit codes, getopts/OPTIND/shift, trap and temp files, case patterns, regex anchors. C/OS: fork/exec/wait and zombies, file descriptors and dup2, pipes and closing ends, signals, buffering, pointer arithmetic, memory ownership and free, return-value checks, race conditions, threads and locks. Java/Python: references vs copies, equals vs ==, mutability, exceptions, off-by-one.
- Order of checks and early exits; edge cases explicitly required by the assignment; places where a tiny change would silently break a requirement.
- Things UNIQUE to this student's implementation (their function and variable names, their chosen approach). A student who copied the code should not be able to answer.

RULES FOR EVERY QUESTION
- Build every question from THIS student's submitted code only. Patterns, examples, seeds and exercise packs in this prompt come from other submissions or from the assignment; use them for type, style and focus, never as content. If a pattern mentions a construct the student's code does not have, adapt it to what they wrote or drop it.
- Refer only to code that actually exists in the submission. Quote snippets EXACTLY as written. Line numbers must match the numbered listing below.
- Be concrete: specific command lines, specific input values, specific lines.
- Answerable in 4-10 sentences in about 5 minutes, without running the code.
- Often two-part ("what happens ... and why / what is the significance of ...").
- Never reveal the answer inside the question.

GRADING STANDARD (strict, like the real examiner)
- Score each answer 0-100 against its expected key points.
- 90-100 only when every key mechanism is stated precisely (naming the actual function / variable / flag and the reason).
- Correct but general answer that skips the specific mechanism: about 50-70.
- Mixing up or reversing a rule: deduct 20-35.
- Wrong prediction on a mutation / what-if question: 0-25 for that question, however confident the explanation sounds.
- Empty, irrelevant or "I don't know": 0.
- Feedback is direct and specific: what was right, what exactly was missing or wrong, and how to check it (for example a one-line command to try).

## Files in this skill

- `packs/` - blueprints for known exercises (see below) and `packs/index.json`.
- `assets/exam.html` - the exam screen (timer, the student's code with highlighted lines, answer boxes, results).
- `scripts/oral_exam.py` and `scripts/oral_exam.mjs` - the same helper in Python and Node. Use whichever runtime exists (`python3 --version`, `python --version`, `node --version`). They validate your questions against the real files, build the exam screen and write the grade, so you never escape source code by hand.

All paths below are relative to the folder that contains this SKILL.md (call it SKILL_DIR). Run the helper from the student's project folder.

## Known exercises (packs)

Before Step 0, list `packs/`. If the workspace's files match a pack's `expected_files` (for example `grades.sh users.sh perms.sh`, or `part1.c part2.c part3.c`), or the student names the exercise, read that pack and use it to aim your questions. Every question must still quote the student's actual code; adapt the seeds to their implementation and skip seeds that don't apply. With a pack, the official assignment text is optional (it wins over the pack when present).

**Real questions come first.** Entries in the pack's `known_patterns` that start with `[` are questions students were really asked; `seed_questions` are only guesses. In every mode, base about two thirds of the pool, and at least 2 of the 3 exam questions, on different real questions that fit the student's code. Prefer those marked as repeated or confirmed.

## Updating the skill (and the exercise list)

When the student says "update the skill" / "עדכן את הסקיל" / "update exercises" / "עדכן תרגילים", when `session` prints `a newer version of this skill exists`, or when no pack matches and they name an exercise you don't have, run:

```bash
python3 SKILL_DIR/scripts/oral_exam.py update
```
(or `node SKILL_DIR/scripts/oral_exam.mjs update`). It downloads the latest version of the whole skill from GitHub (these instructions, the exam page, the helpers and the exercise packs), verifies every file against the published SHA-256 checksums, and only then replaces this copy; on any failure nothing changes. After `updated ... -> ...`, read this SKILL.md again before continuing, since the instructions may have changed. `version` shows the installed version and whether a newer one exists. Do not run `update` in the middle of an exam.

The exam page also offers an "Update now" button when GitHub has a newer version; it runs the same update through the local server.

If the network is blocked, tell the student to ask you to reinstall the skill from https://github.com/Royc4515/oral-exam-simulator (copy `skills/oral-exam` again), or to run `npx skills update`.

## Step 0 - Gather the material (do this yourself, using the workspace)

1. Find the student's code. Ask ONE question to confirm which files they actually submitted (list the candidates you found). Ignore staff tests, data, demo files and build output.
2. Find the assignment instructions in the workspace (README.md, Part*.md, *.pdf). If none are found and no pack matches, ask the student to add or paste them.
3. Read every submitted file with line numbers. When you cite lines, use the real line numbers.
4. If the student pastes feedback from a previous real exam, target the same kinds of weak spots.
5. Ask one question with these choices (default: the first):
   - **Exam screen** (recommended): 3 questions, 20 minutes, in the browser with a timer and the code next to each question.
   - **Exam in this chat**: same exam, here in the conversation.
   - **Practice**: many questions with feedback after each.

## A. Exam screen (recommended)

1. Plan a pool of about 9 questions on this student's code, spread over the assignment parts, following every rule of the examiner above. Then choose the exam: 3 questions, one per part, different types, difficulty 2 then 2-3 then 3.
2. Write `.oral-exam/questions.json` in the project folder:
   ```json
   {
     "parts": [{"id": "P1", "title": "short title", "files": ["part1.c"]}],
     "questions": [ Q, Q, Q ],
     "pool": [ Q, ... ]
   }
   ```
   where every `Q` is:
   ```json
   {"id": "q1", "part": "P1", "type": "TRACE|MECHANISM|MUTATION|DELETION|WHY|DESIGN", "difficulty": 2,
    "concept": "2-5 word tag", "source": "real|seed|new",
    "refs": [{"file": "part1.c", "start": 12, "end": 30, "focus": [25]}],
    "question": "the question, in the exam language; code in `backticks`",
    "expected_points": ["each key point a full answer must contain"],
    "model_answer": "a full-marks answer, 4-10 sentences",
    "common_mistakes": ["typical wrong or vague answers"]}
   ```
   `questions` is the exam in order. `pool` holds the rest (used by practice mode). `refs.file` is the path you pass with `--code`. `focus` lines must lie inside `start`-`end`. Never show the questions in the chat.
3. Build and open the screen (add `--pack <id>` when a pack matched; `--lang en` for an English exam):
   ```bash
   python3 SKILL_DIR/scripts/oral_exam.py session --questions .oral-exam/questions.json --code <the submitted files> --open
   ```
   or `node SKILL_DIR/scripts/oral_exam.mjs session ...` with the same arguments. On Windows the Python command may be `python` or `py`. If the helper prints `fix questions.json`, fix the listed problems and run it again.
   The helper starts a small local server (127.0.0.1 only, random token, stops by itself) and opens the page through it, so the answers come back to you without copy-paste. If your shell asks to allow a local server or network access, allow it. If it prints `no local server`, the page opened as a file: use the copy-paste path in step 5.
4. The page opens in the default browser. If your environment has its own browser (Antigravity), you may open the printed URL there instead. If nothing opened, give the student the printed URL or path to open in Chrome.
5. Tell the student, in their language, in two short lines: answer in the browser and click "finish and submit"; the grade appears on the same page by itself. Then wait for the answers:
   ```bash
   python3 SKILL_DIR/scripts/oral_exam.py wait
   ```
   It returns as soon as the student submits, printing a block that starts with `ORAL EXAM ANSWERS`. If it prints `still waiting`, run it again right away, without messaging the student, until the answers arrive (an exam takes about 20 minutes). The default `--timeout 110` fits a 2-minute shell limit; if your shell tool allows longer (Claude Code: up to 10 minutes), pass `--timeout 540` and a matching tool timeout.
   Without a server (`no local server`, or `wait` says so): tell the student to click "copy answers" at the end and paste them here, then refresh the page after you grade.
6. When the answers arrive (from `wait`, or pasted by the student as a block that starts with `ORAL EXAM ANSWERS`), grade them with the GRADING STANDARD. Write `.oral-exam/grade.json`:
   ```json
   {"per_question": [{"n": 1, "score": 0, "correct_points": [], "missed_points": [], "errors": [], "feedback": "2-4 sentences", "model_answer": "..."}],
    "oral_score": 0,
    "oral_feedback": "one paragraph in the voice of the real exam email",
    "code_quality_score": 0,
    "code_quality_feedback": "one paragraph; only count a bug if you can name an input that triggers it",
    "code_issues": [{"file": "", "line": 0, "issue": "", "input": ""}],
    "review_topics": ["short list of concepts to review"]}
   ```
   `oral_score` is the rounded average of the per-question scores; an empty answer scores 0.
7. Run `... oral_exam.py grade --grade .oral-exam/grade.json` (or the `.mjs`). With the server the page shows the results within a few seconds; without it, tell the student to refresh the page. Give a 3-line summary in the chat: oral score, code score, final = 0.75 x oral + 0.25 x code, and the top review topic.
8. Offer: another exam on the same code (new questions, no repeats), or practice on the weak spots.

## B. Exam in this chat

Ask the same 3 questions one at a time. For each, show `Question k/3` and its type, the file and line range, the exact lines in a fenced code block prefixed with their line numbers and with the focus line(s) marked `>>`, then the question. Wait for the answer; say only "Next question." Choose each next question adaptively (vague or wrong: probe a related mechanism elsewhere; precise: go harder; prefer an uncovered part). After the third answer, grade with the GRADING STANDARD and print the per-question scores, oral, code and final score, one feedback paragraph, and for each question what was right, what was missing and a model answer. Offer to save it as `oral-exam-report.md`.

## C. Practice

Either run the screen with `--mode drill` (the student checks each answer against your model answer on the page), or practice here: one question at a time in the format of B, and after each answer give score/100, what was right, what was missing, a model answer and a likely follow-up question. Cover every part and question type. At the end offer `oral-exam-prep.md` with all questions and model answers.

## Language

Write questions and feedback in the student's language (Hebrew by default for Israeli universities), keeping code, identifiers, flags, commands and file names in English inside backticks.
