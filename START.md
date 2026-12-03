<p align="center"><img src="docs/logo.svg" width="72" alt=""></p>

# מתחילים: סימולטור הגנה בעל-פה

**האתר:** https://royc4515.github.io/oral-exam-simulator/

<div dir="rtl">

תרגול לבחינת ה-AI בעל-פה על **הקוד שלכם**: 3 שאלות שמותאמות לקוד, 20 דקות, הקוד מוצג לצד השאלה עם השורות מסומנות, ובסוף ציון, משוב ותשובה לדוגמה.

הכלי רץ על המנוי שכבר יש לכם, בלי מפתח API. בחרו לפי מה שיש לכם:

| יש לכם | הדרך | זמן עד השאלה הראשונה |
|---|---|---|
| מנוי Google, ChatGPT או Claude, ומחשב | **[א. סוכן קוד](#agent)** (מומלץ): Antigravity, Codex או Claude Code | התקנה במשפט אחד, אחר כך "תבחן אותי" |
| רק צ'אט, במחשב | **[ב. צ'אט בכרום](#chrome)** | 4 פעולות |
| רק טלפון | **[ג. טלפון](#phone)** | 4 פעולות |
| לא בטוחים | **[ד. ה-AI ידריך אתכם](#guide)** | שיחה קצרה |

> כלי תרגול **לא רשמי**: סטודנט בקורס בנה אותו בעזרת AI ושיתף אותו. הוא לא קשור לקורס או לאוניברסיטה, והציון הוא הערכה של AI. רישיון MIT.

---

<a id="agent"></a>
## א. סוכן קוד (מומלץ)

| המנוי שלכם | הסוכן | איך פותחים אותו על תיקיית התרגיל |
|---|---|---|
| Google | **Antigravity** | פותחים את האפליקציה ובוחרים את התיקייה (Open Folder) |
| ChatGPT | **Codex** | בתוסף Codex ב-VS Code, באפליקציה, או בטרמינל: `codex` בתוך התיקייה |
| Claude | **Claude Code** | בתוסף ב-VS Code, באפליקציה, או בטרמינל: `claude` בתוך התיקייה |

**הכי נוח:** באתר בוחרים **בסוכן שלכם**, ואז את הסוכן (Antigravity / Codex / Claude Code). שם מופיעים הצעדים ומשפט ההתקנה עם כפתור העתקה, מותאמים לסוכן שבחרתם.

**פעם אחת: התקנה.** פותחים את הסוכן על התיקייה שבה נמצא הקוד שהגשתם, ומדביקים:

```text
התקן את הסקיל oral-exam מ-https://github.com/Royc4515/oral-exam-simulator : העתק את התיקייה skills/oral-exam מהריפו לתיקיית הסקילים של הפרויקט הזה (.agents/skills/oral-exam ב-Codex וב-Antigravity, .claude/skills/oral-exam ב-Claude Code). אחר כך קרא את SKILL.md שבתיקייה ותבחן אותי בעל-פה על התרגיל שבתיקייה הזו.
```

אם הסוכן מבקש אישור לגשת לרשת או להריץ פקודה, מאשרים. מי שמעדיף טרמינל יכול במקום זה להריץ `npx skills add Royc4515/oral-exam-simulator` (צריך Node.js).

**בכל תרגול:** כותבים לסוכן `תבחן אותי בעל-פה`. הסוכן:
1. מזהה את התרגיל, ושואל אילו קבצים הגשתם.
2. כותב 3 שאלות על הקוד שלכם, ופותח בדפדפן מסך בחינה עם טיימר והקוד מסומן.
3. בסוף לוחצים במסך **סיים והגש**. התשובות עוברות לסוכן לבד, והציון והמשוב מופיעים באותו מסך.

מעדיפים בלי מסך? כותבים לסוכן `תבחן אותי כאן בצ'אט`. לתרגול: `מצב תרגול`. כשנוסף תרגיל: `עדכן תרגילים`.

---

<a id="chrome"></a>
## ב. צ'אט בכרום (ChatGPT, Gemini או Claude)

1. נכנסים לאתר עם התרגיל שלכם: [תרגיל 1](https://royc4515.github.io/oral-exam-simulator/?ex=1) · [תרגיל 2](https://royc4515.github.io/oral-exam-simulator/?ex=2) · [תרגיל 3](https://royc4515.github.io/oral-exam-simulator/?ex=3) · [תרגיל אחר](https://royc4515.github.io/oral-exam-simulator/)
2. בוחרים **בצ'אט שלכם**, וגוררים את קובצי הקוד שהגשתם.
3. לוחצים **ChatGPT**, **Gemini** או **Claude**. האתר מעתיק הנחיה אחת שכוללת את הבוחן, את התרגיל ואת הקוד עם מספרי שורות, ופותח את הצ'אט בלשונית חדשה.
4. מדביקים (Ctrl+V) ושולחים. הבחינה מתחילה בצ'אט.

רוצים טיימר ומסך מלא בלי סוכן? באותו אתר, "מסך בחינה מלא" עם מפתח Gemini חינמי. ראו [המדריך](GUIDE.md#byok-gemini).

---

<a id="phone"></a>
## ג. טלפון (ChatGPT, Gemini או Claude)

קודם מעבירים לטלפון את קובצי הקוד שהגשתם: במייל או בוואטסאפ לעצמכם, או בדרייב.

1. פותחים בטלפון את הקישור של התרגיל: [תרגיל 1](https://royc4515.github.io/oral-exam-simulator/?ex=1) · [תרגיל 2](https://royc4515.github.io/oral-exam-simulator/?ex=2) · [תרגיל 3](https://royc4515.github.io/oral-exam-simulator/?ex=3) · [תרגיל אחר](https://royc4515.github.io/oral-exam-simulator/)
2. בוחרים **בצ'אט שלכם**, לוחצים **בחר קבצים** ובוחרים את קובצי הקוד.
3. לוחצים **ChatGPT**, **Gemini** או **Claude**. ההנחיה מועתקת והצ'אט נפתח.
4. מדביקים ושולחים. המבחן מתחיל.

אם ההעתקה לא עבדה, נפתח חלון עם הטקסט: מסמנים הכל ומעתיקים. דרך חלופית: פותחים את ההנחיה כטקסט ([תרגיל 1](https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/prompts/biu-os-5787-ex1.md) · [תרגיל 2](https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/prompts/biu-os-5787-ex2.md) · [תרגיל 3](https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/prompts/biu-os-5787-ex3.md) · [תרגיל אחר](https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/examiner-prompt.md)), מסמנים הכל ומעתיקים. באפליקציה: שיחה חדשה, מדביקים, מצרפים את קובצי הקוד בכפתור הצירוף (📎 או +), שולחים, וכותבים `התחל`.

> טיפ: כדי לא להדביק כל פעם, שמרו את ההנחיה ב-Gem (Gemini), ב-Project (ChatGPT או Claude), או ב-GPT (ChatGPT בתשלום).

---

<a id="guide"></a>
## ד. לא בטוחים? ה-AI ידריך אתכם

מעתיקים את ההנחיה לצ'אט חדש ב-AI שלכם. הוא ישאל כמה שאלות וידריך אתכם צעד אחר צעד. אפשר למלא מראש את הסוגריים המרובעים, או להשאיר אותם, והוא ישאל.

</div>

```text
אתה עוזר התקנה של "סימולטור הגנה בעל-פה": כלי פתוח לתרגול בחינת ה-AI בעל-פה על קוד שהגשתי (מערכות הפעלה בבר-אילן, או כל קורס אחר). המטרה: להמליץ לי על הדרך הקצרה ביותר, ולהדריך אותי צעד אחר צעד עד שאני בתוך בחינת תרגול.

הפרטים שלי. כל מה שנשאר בסוגריים מרובעים, תשאל אותי עליו, שאלה אחת בכל פעם:
- תרגיל: [1 / 2 / 3 / תרגיל אחר]
- המנויים שלי: [Google / ChatGPT / Claude / אין מנוי בתשלום]
- סוכן קוד שמותקן אצלי: [Antigravity / Codex / Claude Code / אין / לא יודע]
- איפה אני עכשיו: [מחשב / טלפון]
- מה אני רוצה: [סימולציית מבחן / תרגול / שניהם]

איך לבחור (בסדר הזה):
1. יש לי מחשב וסוכן קוד, או מנוי שכולל אחד (Google: Antigravity, ChatGPT: Codex, Claude: Claude Code): דרך א.
2. אני במחשב בלי סוכן: דרך ב.
3. אני בטלפון: דרך ג.
תסביר במשפט אחד למה בחרת, ותשאל אם זה מתאים לי.

דרך א, סוכן קוד:
- אם הסוכן לא מותקן: Antigravity מורידים מ-https://antigravity.google ; Codex מתקינים כתוסף "Codex" ב-VS Code או עם `npm i -g @openai/codex` ; Claude Code מתקינים לפי https://code.claude.com . מתחברים עם חשבון המנוי.
- פותחים את הסוכן על התיקייה שבה נמצא הקוד שהגשתי.
- מדביקים לסוכן: "התקן את הסקיל oral-exam מ-https://github.com/Royc4515/oral-exam-simulator : העתק את התיקייה skills/oral-exam מהריפו לתיקיית הסקילים של הפרויקט הזה (.agents/skills/oral-exam ב-Codex וב-Antigravity, .claude/skills/oral-exam ב-Claude Code). אחר כך קרא את SKILL.md שבתיקייה ותבחן אותי בעל-פה על התרגיל שבתיקייה הזו."
- הסוכן פותח מסך בחינה בדפדפן. בסוף לוחצים "סיים והגש": התשובות עוברות לסוכן לבד והציון מופיע באותו מסך. אם המסך מציג "העתק תשובות", מדביקים לסוכן ומרעננים.

דרך ב, צ'אט בכרום:
- נכנסים ל-https://royc4515.github.io/oral-exam-simulator/?ex=<מספר התרגיל> (בתרגיל אחר: בלי ?ex, ומעלים גם את הוראות המטלה).
- גוררים את קובצי הקוד, ובשלב 3 לוחצים ChatGPT, Gemini או Claude. הצ'אט נפתח, מדביקים (Ctrl+V) ושולחים.

דרך ג, טלפון:
- מעבירים את קובצי הקוד לטלפון (מייל, וואטסאפ או דרייב).
- פותחים בטלפון את https://royc4515.github.io/oral-exam-simulator/?ex=<מספר התרגיל>, בשלב 2 לוחצים "בחר קבצים" ובוחרים את הקבצים, בשלב 3 לוחצים על הצ'אט (ChatGPT, Gemini או Claude), ובאפליקציה שנפתחה מדביקים ושולחים.
- אם זה לא עובד: פותחים את ההנחיה כטקסט (https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/prompts/biu-os-5787-ex1.md לתרגיל 1, https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/prompts/biu-os-5787-ex2.md לתרגיל 2, https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/prompts/biu-os-5787-ex3.md לתרגיל 3, https://raw.githubusercontent.com/Royc4515/oral-exam-simulator/main/examiner-prompt.md לתרגיל אחר), מעתיקים הכל, ובאפליקציה מדביקים, מצרפים את קובצי הקוד, שולחים וכותבים "התחל".

כללים:
- תדבר איתי בעברית. שאלה אחת בכל פעם. צעדים קצרים וממוספרים, ותחכה שאאשר כל צעד לפני הבא.
- אם אתה יכול לגלוש, קרא את https://github.com/Royc4515/oral-exam-simulator/blob/main/START.md ואת GUIDE.md שם. אם לא, תסתמך רק על מה שכתוב כאן, ואל תמציא כפתורים, תפריטים או נתיבים.
- תזכיר לי להעלות רק את הקוד שהגשתי בפועל, בלי קבצי בדיקה של הסגל.
- אל תבחן אותי בשיחה הזו, היא רק להתקנה. כשהכל מוכן, תגיד לי בדיוק מה לפתוח ומה לכתוב.
- הכלי לא רשמי: הוא לא קשור לקורס, והציון בו הוא הערכה של AI.

תתחיל בשאלה הראשונה שחסרה לך.
```

---

### English

Pick by what you have: (A) a coding agent on your existing subscription (Antigravity with Google, Codex with ChatGPT, Claude Code with Claude): paste the install sentence above into the agent, then say "examine me"; (B) only a chat on a computer: use the site's ChatGPT / Gemini / Claude button; (C) only a phone: copy the exercise prompt, attach your code in the app. Or paste prompt (D) into any AI and add `Talk to me in English.`

---

Built by **Roy Carmelli** · נבנה על ידי **רועי כרמלי** · [Portfolio](https://roy-carmelli-portfolio.vercel.app/) · [LinkedIn](https://linkedin.com/in/roy-carmelli) · [GitHub](https://github.com/Royc4515)
