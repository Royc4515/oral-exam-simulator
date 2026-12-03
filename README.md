<p align="center"><img src="docs/logo.svg" width="88" alt=""></p>

<h1 align="center">סימולטור הגנה בעל-פה · AI Oral Exam Simulator</h1>

<p align="center">
  <a href="https://royc4515.github.io/oral-exam-simulator/"><b>פתיחת האתר · Open the site</b></a> ·
  <a href="#עברית">עברית</a> ·
  <a href="#english">English</a>
</p>

<p align="center"><img src="docs/og.jpg" alt="סימולטור הגנה בעל-פה: שאלה על הקוד, טיימר וציון" width="100%"></p>

---

<div dir="rtl">

## עברית

> ⚠️ **כלי לא רשמי.** הכלי אינו קשור לקורס, לסגל או לאוניברסיטה. סטודנט בקורס בנה אותו בעזרת AI כדי להתכונן לבחינות, ושיתף אותו כדי שגם אחרים יוכלו להתכונן. השאלות, התשובות לדוגמה והציון נוצרים על ידי ה-AI שאתם בוחרים ומריצים, ולכן הם עלולים להיות לא נכונים. **אין אחריות** על התוצאות, על המודלים, או על האופן שבו משתמשים בכלי או מריצים אותו. ראו [רישיון](#license).

**תרגול לבחינת ה-AI בעל-פה על הקוד שהגשתם.** הכלי נבנה עבור סטודנטים למדעי המחשב בבר-אילן, למשל לבחינת ה-AI על התרגילים במערכות הפעלה. הוא מתאים לכל קורס שבוחנים בו בעל-פה על קוד.

מעלים את המטלה ואת הקוד, וה-AI בוחן אתכם כמו בבחינה האמיתית:
- 3 שאלות שמותאמות לקוד **שלכם**, ב-20 דקות.
- הקוד מוצג לצד השאלה, והשורות הרלוונטיות מסומנות.
- בסוף מקבלים ציון מפורט, משוב ותשובה לדוגמה לכל שאלה.

**▶ מתחילים: [START.md](START.md)**. בוחרים לפי מה שיש לכם, בלי מפתח API:

| יש לכם | הדרך |
|---|---|
| מנוי Google, ChatGPT או Claude, ומחשב | **סוכן קוד** (Antigravity, Codex או Claude Code): משפט התקנה אחד, ואז "תבחן אותי". הסוכן כותב את השאלות על הקוד שלכם ופותח מסך בחינה עם טיימר |
| רק צ'אט, במחשב או בטלפון | נכנסים ל[תרגיל 1](https://royc4515.github.io/oral-exam-simulator/?ex=1), ל[תרגיל 2](https://royc4515.github.io/oral-exam-simulator/?ex=2) או ל[תרגיל 3](https://royc4515.github.io/oral-exam-simulator/?ex=3), בוחרים "בצ'אט שלכם", מעלים את הקוד, לוחצים ChatGPT / Gemini / Claude, מדביקים ושולחים |

האתר הוא נקודת הכניסה לכל הדרכים: בשלב הראשון בוחרים איך לתרגל, והצעדים הבאים מותאמים לבחירה.
**📖 מדריך לכל הפלטפורמות:** [GUIDE.md](GUIDE.md)

### תרגילים מוכנים

| תרגיל | מה מעלים | הנחיה מוכנה לצ'אט |
|---|---|---|
| מערכות הפעלה · תרגיל 1: Bash | `grades.sh` `users.sh` `perms.sh` | [prompts/biu-os-5787-ex1.md](prompts/biu-os-5787-ex1.md) |
| מערכות הפעלה · תרגיל 2: סנכרון ו-I/O | `part1.c` `part2.c` `part3.c` (+ `REPORT.md` אם הגשתם) | [prompts/biu-os-5787-ex2.md](prompts/biu-os-5787-ex2.md) |
| מערכות הפעלה · תרגיל 3: סיגנלים ותזמון מעבד | `ex3.c` `Focus-Mode.c` `CPU-Scheduler.c` | [prompts/biu-os-5787-ex3.md](prompts/biu-os-5787-ex3.md) |
| כל תרגיל אחר | הוראות המטלה + הקוד | [examiner-prompt.md](examiner-prompt.md) |

בתרגיל מוכן בוחרים אותו מהרשימה ומעלים **רק את הקוד**. החבילה כבר כוללת:
- סיכום דרישות
- נקודות מיקוד
- מקרי קצה
- דפוסי שאלות מבחינות אמיתיות
- תבניות שאלה, שה-AI מתאים לקוד שלכם

**תרגיל חדש נוסף?** באתר הרשימה מתעדכנת לבד. בעותק שהורדתם לוחצים **עדכן** ליד רשימת התרגילים. בסוכן כותבים "עדכן את הסקיל oral-exam": הוא מוריד את הגרסה העדכנית של כל הסקיל (תרגילים, מסך הבחינה והוראות), בודק כל קובץ מול חתימה ורק אז מחליף. כשיש גרסה חדשה, גם מסך הבחינה של הסוכן מציג כפתור "עדכן עכשיו".

רוצים להוסיף תרגיל, או לשפר חבילה אחרי שנבחנתם? ראו [CONTRIBUTING.md](CONTRIBUTING.md).

### עם ה-AI שכבר יש לכם

| דרך | מה צריך | עלות |
|---|---|---|
| [צ'אט רגיל](GUIDE.md#chat) (ChatGPT / Gemini / Claude) | חשבון, גם חינמי | חינם |
| [האתר + העתק-הדבק](GUIDE.md#copy-paste) | חשבון צ'אט | חינם |
| [האתר + מפתח Gemini](GUIDE.md#byok-gemini) | חשבון Google | חינם |
| [האתר + מפתח API משלכם](GUIDE.md#byok) (Gemini, Claude, OpenAI, OpenRouter, Groq, Mistral, DeepSeek ועוד 11, מודל מקומי, או כל API) | מפתח | חינם או לפי שימוש |
| [Claude in Chrome](GUIDE.md#chrome) | התוסף | לפי המנוי |
| [Claude Code / Codex / Antigravity / Cursor](GUIDE.md#agents) | `npx skills add Royc4515/oral-exam-simulator` | לפי המנוי |

אין שרת: האתר הוא קובץ HTML אחד, והמפתח נשלח רק מהדפדפן שלכם ישירות לספק.

### מה יש בפנים

- **סימולציית מבחן:** הזדהות (מצלמה אופציונלית, שום דבר לא נשמר), בדיקת הגשה, הוראות, ואז 3 שאלות אחת-אחת בלי חזרה, עם טיימר.
  - כל שאלה על חלק אחר של המטלה, והשאלה הבאה נבחרת לפי התשובה הקודמת.
  - בסוף: ציון של 75% הגנה ו-25% איכות קוד, משוב, מה חסר, ותשובה לדוגמה לכל שאלה.
- **תרגילים מוכנים:** בוחרים תרגיל, מעלים רק קוד, והכלי בודק שכל הקבצים הצפויים הועלו.
- **מצב תרגול:** הרבה שאלות עם משוב מיידי, שאלת המשך אפשרית, וייצוא "דף הכנה".
- **משוב ממבחן קודם:** אם מדביקים אותו, השאלות מכוונות לאותן נקודות חולשה.
- **היסטוריה:** הכלי לא חוזר על שאלות שכבר תרגלתם על אותו קוד.
- **ספקים ומודלים:** Gemini כברירת מחדל (יש מסלול חינמי), ועוד 19 ספקים מוכנים, כל אחד עם הלוגו שלו. רשימת המודלים כוללת חיפוש, קיבוץ לפי חברה, 3 המודלים האחרונים שלכם למעלה, וכפתור "רק חינמיים". [פירוט](GUIDE.md#byok-models)
- **סוכן בלי העתק-הדבק:** בסוכן, "סיים והגש" מעביר את התשובות לסוכן לבד, והציון מופיע במסך כשהוא מסיים לבדוק.
- **מסך המתנה ברור:** מה ה-AI עושה עכשיו, כמה זמן עבר, ומתי הסוכן קיבל את התשובות.
- **עברית או אנגלית:** מתג השפה מחליף את כל הממשק.
- **מצב כהה כברירת מחדל**, עם מתג למצב בהיר. עובד גם בטלפון.
- **עיצוב:** רקע aurora עדין שזז לאט (נעצר אם המערכת מוגדרת להפחתת תנועה), כרטיסים בצבע משלהם לכל דרך תרגול, טבעות ציון במסך התוצאות, וכרטיס צבעוני לכל שאלה לפי הציון.
- **קישור לשיתוף:** קישור לאתר בוואטסאפ, בטלגרם או בלינקדאין מציג לוגו ותמונה מקדימה.

| הגדרות | מבחן | תוצאות |
|---|---|---|
| <img src="docs/setup.jpg" alt="מסך ההגדרות"> | <img src="docs/exam.jpg" alt="מסך הבחינה"> | <img src="docs/results.jpg" alt="מסך התוצאות"> |

<img src="docs/models.png" alt="רשימת המודלים: חיפוש, אחרונים, רק חינמיים" width="520">

### איך ה-AI יודע אילו שאלות ישאלו

ההנחיה לבוחן מבוססת על מה שידוע על הבחינה האמיתית: "design choices, why you wrote line X in function Y, what happens if line Z is changed or deleted", ועל דוגמאות של שאלות אמיתיות.

- **סוגי שאלות:**
  - מעקב ריצה עם קלט קצה
  - מנגנון ושימוש חוזר בקוד
  - "מה אם נשנה"
  - "מה אם נמחק"
  - "למה ככה"
  - החלטת תכנון
- **לאן מכוונים:** סמנטיקה שסטודנטים מעתיקים בלי להבין (מיון טקסט מול מספרי, משתנים שנעלמים ב-subshell, אפסים מובילים, fork/exec, file descriptors...), סדר בדיקות, מקרי קצה מהמטלה, ומה שייחודי למימוש שלכם.
- **ציון קשוח:**
  - תשובה נכונה אבל כללית: 50-70.
  - היפוך כלל: מינוס 20-35.
  - תחזית שגויה בשאלת "מה אם": 0-25.

### לנסות בלי קוד משלכם

ב-[`examples/bash-wordfreq`](examples/bash-wordfreq) יש מטלה קטנה ופתרון לדוגמה. אפשר גם לבחור ספק **דמו** כדי לראות את המסכים בלי AI.

### חשוב לדעת

- הקוד נשלח לספק ה-AI שבחרתם. בדקו את מדיניות ה-AI של הקורס, ובשכבות חינמיות שימו לב שהספק עשוי להשתמש בתוכן.
- זה להכנה. בבחינה עצמה אסור כל AI.
- מודלים לפעמים מצטטים שורה לא מדויקת. הכלי מתקן טווחים שלא קיימים, אבל כדאי לקרוא את השאלה מול הקוד.

</div>

---

## English

> ⚠️ **Unofficial tool.** It is not affiliated with the course, the course staff or the university. A student in the course built it with the help of AI to prepare for the exams, and shared it so others can prepare too. The questions, model answers and grades are generated by the AI you choose and run, so they may be wrong. **No warranty** and no responsibility is given for the results, the models, or how anyone uses or runs the tool. See the [license](#license).

**Practice the AI oral exam on the code you submitted.** Built for Bar-Ilan University computer science students, for example the AI oral exams on the Operating Systems exercises. It works for any course that examines you orally on your own code.

Upload the assignment and your code, and the AI examines you the way the real exam does:
- 3 questions tailored to **your** code, in 20 minutes.
- Your code is shown next to each question, with the relevant lines highlighted.
- At the end you get a detailed grade, feedback and a model answer for every question.

**▶ Start here: [START.md](START.md)**. Pick by what you have, no API key needed:

| You have | The way |
|---|---|
| A Google, ChatGPT or Claude subscription and a computer | **A coding agent** (Antigravity, Codex or Claude Code): one install sentence, then "examine me". The agent writes the questions on your code and opens an exam screen with a timer |
| Only a chat, on a computer or a phone | Open [Exercise 1](https://royc4515.github.io/oral-exam-simulator/?ex=1), [Exercise 2](https://royc4515.github.io/oral-exam-simulator/?ex=2) or [Exercise 3](https://royc4515.github.io/oral-exam-simulator/?ex=3), choose "In your chat", upload your code, click ChatGPT / Gemini / Claude, paste and send |

The site is the front door for every way: step one asks how you want to practice, and the next steps adapt to that choice.
**📖 Guide for every platform:** [GUIDE.md](GUIDE.md) (Hebrew)


### Ready exercises

| Exercise | What you upload | Ready chat prompt |
|---|---|---|
| Operating Systems · Exercise 1: Bash | `grades.sh` `users.sh` `perms.sh` | [prompts/biu-os-5787-ex1.md](prompts/biu-os-5787-ex1.md) |
| Operating Systems · Exercise 2: synchronization & I/O | `part1.c` `part2.c` `part3.c` (+ `REPORT.md` if you submitted one) | [prompts/biu-os-5787-ex2.md](prompts/biu-os-5787-ex2.md) |
| Operating Systems · Exercise 3: signals & CPU scheduling | `ex3.c` `Focus-Mode.c` `CPU-Scheduler.c` | [prompts/biu-os-5787-ex3.md](prompts/biu-os-5787-ex3.md) |
| Any other exercise | assignment instructions + your code | [examiner-prompt.md](examiner-prompt.md) |

For a ready exercise, pick it from the list and upload **only your code**. The pack already includes:
- a summary of the requirements
- focus areas
- edge cases
- question patterns from real exams
- question templates that the AI adapts to your code

**New exercise added?** The website updates by itself. In a downloaded copy, click **Update** next to the exercise list. In an agent, say "update the oral-exam skill": it downloads the latest version of the whole skill (exercises, exam screen, instructions), checks every file against its checksum, and only then replaces it. When a new version exists, the agent's exam screen also shows an "Update now" button.

Want to add an exercise, or improve a pack after your exam? See [CONTRIBUTING.md](CONTRIBUTING.md).

### Use the AI you already have

| Option | You need | Cost |
|---|---|---|
| [Plain chat](GUIDE.md#chat) (ChatGPT / Gemini / Claude) | an account, free works | free |
| [Website + copy-paste](GUIDE.md#copy-paste) | a chat account | free |
| [Website + Gemini key](GUIDE.md#byok-gemini) | a Google account | free tier |
| [Website + your own API key](GUIDE.md#byok) (Gemini, Claude, OpenAI, OpenRouter, Groq, Mistral, DeepSeek and 11 more, a local model, or any API) | a key | free or pay-per-use |
| [Claude in Chrome](GUIDE.md#chrome) | the extension | your plan |
| [Claude Code / Codex / Antigravity / Cursor](GUIDE.md#agents) | `npx skills add Royc4515/oral-exam-simulator` | your plan |

There is no server. The website is a single HTML file, and your API key goes straight from your browser to the provider you pick.

### Features

- **Exam simulation:** ID check (optional camera, nothing is stored), submission check, instructions, then 3 questions one at a time with no going back, under a timer.
  - Each question covers a different part of the assignment, and each one adapts to your previous answer.
  - At the end: a grade made of 75% oral defense and 25% code quality, feedback, what you missed, and a model answer per question.
- **Ready exercises:** pick the exercise, upload only your code, and the tool checks that every expected file is there.
- **Practice mode:** many questions with instant feedback, a likely follow-up question, and an exportable prep sheet.
- **Feedback from a previous exam:** paste it in and the questions target the same weak spots.
- **History:** the tool avoids repeating questions you already practiced on the same code.
- **Providers and models:** Gemini by default (it has a free tier), plus 19 more ready providers, each with its logo. The model list has search, grouping by maker, your last 3 models on top, and a "Free only" button. [Details](GUIDE.md#byok-models)
- **Agents without copy-paste:** in an agent, "Finish and submit" hands the answers to the agent by itself, and the grade appears on screen once it has graded.
- **Clear waiting screens:** what the AI is doing now, how long it has taken, and when the agent has received your answers.
- **Hebrew or English:** the language toggle switches the whole interface, and exams can be held in either language.
- **Dark mode by default**, with a light-mode toggle. Works on phones too.
- **Design:** a soft aurora backdrop that drifts slowly (it stops if your system asks for reduced motion), a color of its own for each way to practice, score rings on the results screen, and a card per question colored by its score.
- **Share link:** a link to the site in WhatsApp, Telegram or LinkedIn shows the logo and a preview image.

| Setup | Exam | Results |
|---|---|---|
| <img src="docs/setup-en.jpg" alt="Setup screen"> | <img src="docs/exam-en.jpg" alt="Exam screen"> | <img src="docs/results-en.jpg" alt="Results screen"> |

<img src="docs/models-en.png" alt="The model list: search, recent models, free only" width="520">

### How the examiner decides what to ask

The examiner prompt is modeled on what is known about the real exam ("design choices, why you wrote line X in function Y, what happens if line Z is changed or deleted") and on examples of real questions.

- **Question types:**
  - edge-case trace
  - mechanism and code reuse
  - "what if we change this"
  - "what if we delete this line"
  - "why this and not that"
  - design choice
- **What it targets:** language semantics students tend to copy without understanding (text vs. numeric sort, variables lost in a subshell, leading-zero octal, fork/exec, file descriptors...), the order of checks, the assignment's edge cases, and whatever is unique to your implementation.
- **Strict grading:**
  - correct but vague answer: 50-70
  - a reversed rule: minus 20-35
  - a wrong prediction on a what-if question: 0-25

### Try it without your own code

[`examples/bash-wordfreq`](examples/bash-wordfreq) has a small assignment and a sample solution. You can also pick the **Demo** provider to see the screens without any AI.

### Good to know

- Your code is sent to the AI provider you choose. Check your course's AI policy, and keep in mind that free tiers may use your content.
- It is for preparation only. No AI is allowed during the real exam.
- Models sometimes cite an inaccurate line. The tool fixes line ranges that don't exist, but read each question against your code.

---

<a id="author"></a>
## Author · יוצר

**Roy Carmelli · רועי כרמלי**, B.Sc. Computer Science and Brain Sciences, Bar-Ilan University.
סטודנט למדעי המחשב ומדעי המוח בבר-אילן.

[Portfolio · פורטפוליו](https://roy-carmelli-portfolio.vercel.app/) · [LinkedIn](https://linkedin.com/in/roy-carmelli) · [GitHub](https://github.com/Royc4515)

---

<a id="license"></a>
## License · רישיון

[MIT](LICENSE): free to use, copy, modify and share, provided "as is", without warranty of any kind.
חופשי לשימוש, העתקה, שינוי ושיתוף, ניתן "כמות שהוא" (AS IS), ללא אחריות מכל סוג.

Provider and model logos come from [lobehub/icons](https://github.com/lobehub/lobe-icons) (MIT). The logos and names are trademarks of their owners and are shown only to identify each service.
הלוגואים של הספקים והמודלים לקוחים מ-[lobehub/icons](https://github.com/lobehub/lobe-icons) (MIT). הלוגואים והשמות הם סימני מסחר של בעליהם, ומוצגים רק כדי לזהות כל שירות.

Contributions are welcome: open an issue or a pull request. · תרומות יתקבלו בברכה: issue או pull request.

## Repository layout

```
index.html                 the website (single file, no build)
GUIDE.md                   step-by-step guide for every platform + BYOK
START.md                   one setup prompt: your AI walks you through installation
examiner-prompt.md         the examiner as a prompt for any chat
skills/oral-exam/SKILL.md  the examiner as an Agent Skill (Claude Code, Codex, Antigravity, Cursor...)
exercises/<id>/pack.json   exercise packs (blueprints), see CONTRIBUTING.md
prompts/<id>.md            per-exercise chat prompts (generated)
scripts/build.py           validates packs and embeds them (python3, no dependencies)
examples/                  sample assignment
docs/                      screenshots, logo (logo.svg), share image (og.jpg)
CONTRIBUTING.md            adding exercises and real-exam patterns
LICENSE                    MIT
```
