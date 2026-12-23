# Contributing · תרומה לפרויקט

[עברית](#עברית) · [English](#english)

<div dir="rtl">

## עברית

### הוספת תרגיל חדש (חבילת תרגיל)

חבילה היא קובץ JSON אחד שמתאר תרגיל: החלקים, דרישות בניסוח שלכם, נקודות מיקוד, מקרי קצה מההוראות, דפוסי שאלות מבחינות אמיתיות ותבניות שאלה. היא מאפשרת לסטודנטים לבחור את התרגיל מרשימה ולהעלות רק את הקוד שלהם.

1. מעתיקים את `exercises/_template/` לתיקייה חדשה, למשל `exercises/biu-os-5787-ex3/`. שם התיקייה הוא ה-`id`.
2. ממלאים את `pack.json`.
   - **לא להדביק את טקסט המטלה הרשמי.** כותבים את הדרישות במילים שלכם. הטקסט הרשמי שייך לסגל, והסטודנטים יכולים להעלות אותו בעצמם.
   - **לא לכלול פתרון.** נקודות מיקוד מתארות מושגים ("למה הנעילה חייבת לכסות גם את ה-flush"), לא קוד.
3. מריצים:
   ```bash
   python3 scripts/build.py
   ```
   הסקריפט בודק את החבילה, מטמיע אותה ב-`index.html`, מעתיק אותה ל-Skill, יוצר הנחיית צ'אט ב-`prompts/`, ומעדכן את `skills/oral-exam/packs/index.json`. מהקובץ הזה כפתור העדכון באתר והפקודה "עדכן תרגילים" בסוכן מושכים חבילות חדשות.
   כשמשנים חבילה קיימת, מעדכנים את התאריך בשדה `updated` (YYYY-MM-DD). בלי זה, מי שכבר התקין לא יקבל את השינוי.
4. פותחים pull request.

### אחרי בחינה אמיתית: לשפר את החבילה

אחרי שנבחנתם, הוסיפו לשדה `known_patterns` של התרגיל תיאור **אנונימי** של השאלה שנשאלה ומה תשובה מלאה הייתה צריכה לכלול. לא שמות, לא ציונים, ולא קוד מלא של אף אחד. כך כל סטודנט שאחריכם מקבל שאלות קרובות יותר לבחינה.

שאלה שבאמת נשאלה מתחילה בסוגריים מרובעים עם החלק והסוג, למשל `[P2/WHY] ...`. לפי הסוגריים הסימולטור מזהה שאלות אמיתיות, ולפחות 2 מתוך 3 שאלות בבחינה נבנות מהן. הערה כללית על הבחינה כותבים בלי סוגריים, וניחושים שייכים ל-`seed_questions`.

</div>

## English

### Adding an exercise (exercise pack)

A pack is one JSON file that describes an exercise: its parts, the requirements in your own words, focus areas, edge cases from the spec, patterns from real exams and question templates. Students then pick the exercise from a list and upload only their code.

1. Copy `exercises/_template/` to a new folder such as `exercises/biu-os-5787-ex3/`. The folder name is the `id`.
2. Fill in `pack.json`.
   - **Don't paste the official assignment text.** Summarize the requirements in your own words. The official text belongs to the course staff, and students can upload it themselves.
   - **Don't include solutions.** Focus areas describe concepts ("why the lock must also cover the flush"), not code.
3. Run:
   ```bash
   python3 scripts/build.py
   ```
   It validates the pack, embeds it into `index.html`, copies it into the Skill, writes a chat prompt to `prompts/` and refreshes `skills/oral-exam/packs/index.json`. The website's update button and the agent's "update exercises" command pull new packs from that file.
   When you change an existing pack, bump its `updated` date (YYYY-MM-DD). Otherwise existing installs won't pick up the change.
4. Open a pull request.

### After a real exam: improve the pack

Once you've taken the exam, add an **anonymized** description of the question you got, and what a full answer needed, to that exercise's `known_patterns`. No names, no grades, and nobody's full code. Every student after you gets questions closer to the real exam.

Start a question that was really asked with its part and type in square brackets, for example `[P2/WHY] ...`. The simulator uses the brackets to recognize real questions, and builds at least 2 of the 3 exam questions from them. Write general notes about the exam without brackets, and put guesses in `seed_questions`.

### Code changes

`index.html` is a single file with no build step besides `scripts/build.py`. Interface strings in Hebrew go through `L()`, and their English lives in the `EN` dictionary in the same file. Check both languages and both themes before opening a PR.
