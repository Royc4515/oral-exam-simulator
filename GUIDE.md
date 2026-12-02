# מדריך: כל הדרכים להריץ את הסימולטור

> ⚠️ כלי תרגול **לא רשמי**: סטודנט בקורס בנה אותו בעזרת AI ושיתף אותו. הוא לא קשור לקורס או לאוניברסיטה. התוצאות תלויות ב-AI שאתם מריצים ועלולות להיות שגויות, ואין אחריות על השימוש בכלי. רישיון MIT.

הכלי עובד עם ה-AI שכבר יש לכם. לא בטוחים מה לבחור? הדביקו את ההנחיה מ-[START.md](START.md) ב-AI שלכם, והוא ידריך אתכם. או בחרו כאן לבד:

| יש לי... | הדרך | עלות |
|---|---|---|
| חשבון ChatGPT / Gemini / Claude (גם חינמי) | **[הכי מהיר: כפתור הצ'אט באתר](#fastest)**, [צ'אט רגיל](#chat), או [מסך הבחינה במצב העתק-הדבק](#copy-paste) | חינם |
| חשבון Google | [מפתח Gemini חינמי](#byok-gemini) + [האתר](#site) | חינם |
| תוסף Claude in Chrome | [Claude in Chrome](#chrome) | לפי המנוי |
| Claude Code / Codex / Antigravity / Cursor | [Skill לסוכני קוד](#agents) | לפי המנוי |
| מפתח API (או מוכנים לפתוח אחד) | [האתר עם מפתח משלכם (BYOK)](#byok) | חינם או לפי שימוש |

**מה צריך בכל דרך:** הקוד **שהגשתם בפועל**, בלי קבצי בדיקה, נתונים או דמו של הסגל. בתרגיל מוכן (ראו ב-README) זה הכל. בכל תרגיל אחר צריך גם את קובצי המטלה (הוראות, md / pdf).

---

<a id="fastest"></a>
## 0. הכי מהיר: מהאתר ישר לצ'אט שלכם

1. נכנסים לקישור של התרגיל: [תרגיל 1](https://royc4515.github.io/oral-exam-simulator/?ex=1) · [תרגיל 2](https://royc4515.github.io/oral-exam-simulator/?ex=2) · [תרגיל 3](https://royc4515.github.io/oral-exam-simulator/?ex=3) · [תרגיל אחר](https://royc4515.github.io/oral-exam-simulator/). בתרגיל אחר מעלים גם את הוראות המטלה.
2. גוררים את קובצי הקוד, או בוחרים את התיקייה.
3. בשלב 3 ("איך מתחילים?") לוחצים ChatGPT, Gemini או Claude. האתר מעתיק הנחיה אחת שכוללת את הבוחן, את התרגיל ואת הקוד עם מספרי שורות, ופותח את הצ'אט בלשונית חדשה.
4. מדביקים (Ctrl+V) ושולחים. הבוחן מציג את ההוראות ושואל מיד את השאלה הראשונה.

> קישור ישיר עם ספק מוכן: `?ex=2&ai=gemini` בוחר גם את Gemini במסך הבחינה המלא.

---

<a id="site"></a>
## 1. האתר (מסך הבחינה המלא)

**כתובת:** https://royc4515.github.io/oral-exam-simulator/
אפשר גם להוריד את `index.html` ולפתוח אותו בדפדפן. הוא עובד בלי אינטרנט חוץ מהקריאות ל-AI.

1. בוחרים ספק AI. אם בחרתם ספק עם מפתח, ראו [BYOK](#byok).
2. מעלים את קובצי המטלה ואת הקוד: גרירה, בחירת תיקייה או zip.
3. **סימולציית מבחן:** הזדהות, בדיקת הגשה, הוראות, 3 שאלות ב-20 דקות, ציון ומשוב.
   **מצב תרגול:** 12 שאלות ועוד לפי בקשה, משוב מיידי אחרי כל תשובה, וייצוא דף הכנה.
4. אם יש לכם משוב ממבחן קודם, הדביקו אותו בהגדרות. ה-AI יכוון לאותן נקודות חולשה.

---

<a id="byok"></a>
## 2. BYOK: להביא מפתח API משלכם

המפתח נשלח רק מהדפדפן שלכם ישירות לספק. אין שרת באמצע. הוא נשמר בדפדפן רק אם סימנתם "לזכור".

**כללי אצבע:**
- צרו מפתח נפרד לכלי, הגדירו תקרת הוצאה (בספקים בתשלום), ומחקו את המפתח בסוף הסמסטר.
- לעולם אל תשתפו מפתח ואל תעלו אותו ל-git.
- **בשכבות חינמיות הספק עשוי להשתמש בתוכן כדי לשפר את המודלים.** אם מדיניות הקורס אוסרת להעלות קוד לשירותים כאלה, השתמשו בשכבה בתשלום או במודל מקומי.

**כמה זה עולה?** מבחן אחד שולח בערך 4 בקשות, ובכל אחת את כל הקוד וההוראות. לתרגיל בגודל בינוני (כ-12K טוקנים) זה בערך 50K טוקנים נכנסים ו-10K יוצאים. לפי מחירי Anthropic: Claude Haiku 5.5 כ-1 סנט, Claude Sonnet 5.5 כ-20 סנט, Claude Opus 5.5 כ-40 סנט למבחן. מצב תרגול עולה יותר, כי כל בדיקת תשובה היא בקשה.

<a id="byok-gemini"></a>
### Gemini (Google AI Studio) - יש שכבה חינמית

1. נכנסים ל-[aistudio.google.com/apikey](https://aistudio.google.com/apikey) עם חשבון Google.
2. לוחצים **Create API key** ומעתיקים.
3. באתר: ספק **Gemini**, מדביקים את המפתח. המודל המוצע `gemini-flash-latest` תמיד מצביע על ה-Flash העדכני (מהיר וחינמי). לרשימה המלאה לוחצים **טען מודלים**.

> אם מופיעה שגיאת 429, נגמרה המכסה החינמית לדקה או ליום. מחכים קצת או עוברים ל-flash.

### OpenRouter - מפתח אחד להרבה מודלים, חלקם חינמיים

1. נרשמים ב-[openrouter.ai](https://openrouter.ai), ואז **Settings → Keys → Create Key**.
2. **חינם:** ב-[רשימת המודלים](https://openrouter.ai/models?max_price=0) בוחרים מודל ששמו מסתיים ב-`:free` ומעתיקים את השם המלא. למודלים חינמיים יש מגבלה יומית.
3. **בתשלום:** מוסיפים קרדיט (Credits) ובוחרים כל מודל, כולל Claude, GPT ו-Gemini.
4. באתר: ספק **OpenRouter**, מדביקים את המפתח, לוחצים **טען מודלים** ובוחרים מהרשימה (או מקלידים שם).

### Claude (Anthropic API) - בתשלום

1. [console.anthropic.com](https://console.anthropic.com), ואז **Billing**. מוסיפים קרדיט מראש (prepaid).
2. **API Keys → Create Key**.
3. באתר: ספק **Claude · Anthropic API**. מודל: `claude-sonnet-5-5` (מומלץ), `claude-opus-5-5` (הכי חזק), `claude-haiku-5-5` (הכי זול).

> מנוי Claude Pro / Max **לא** כולל גישת API. עם מנוי משתמשים ב-[צ'אט](#chat), ב-[Claude in Chrome](#chrome) או ב-[Claude Code](#agents).

### ChatGPT (OpenAI API) - בתשלום

1. [platform.openai.com](https://platform.openai.com), ואז **Settings → Billing**. מוסיפים קרדיט.
2. [API keys](https://platform.openai.com/api-keys), ואז **Create new secret key**.
3. באתר: ספק **ChatGPT · OpenAI API**. אם המודל המוצע לא קיים בחשבון שלכם, הקלידו שם מודל אחר מהרשימה שלהם.

> מנוי ChatGPT Plus **לא** כולל גישת API. עם מנוי משתמשים ב-[צ'אט](#chat) או ב-[Codex](#agents).

### עוד ספקים מוכנים באתר

לכל אחד מהם: יוצרים מפתח בקישור, בוחרים את הספק ברשימה באתר, ומדביקים. הכתובת והפורמט כבר מוגדרים. שמות מודלים משתנים מהר, לכן אחרי שמדביקים מפתח כדאי ללחוץ **טען מודלים**: האתר מביא את הרשימה העדכנית ישירות מהספק.

| ספק | מפתח | חינם? | הערות |
|---|---|---|---|
| Groq | [console.groq.com/keys](https://console.groq.com/keys) | כן | מהיר מאוד. בחינם יש מגבלת טוקנים לדקה, וקוד ארוך יכול להחזיר 413 או 429 |
| Cerebras | [cloud.cerebras.ai](https://cloud.cerebras.ai) | כן | מהיר מאוד, מגבלת אורך בחינם |
| Mistral | [console.mistral.ai/api-keys](https://console.mistral.ai/api-keys) | כן (Experiment) | |
| Hugging Face | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) | קרדיט קטן | טוקן עם ההרשאה "Make calls to Inference Providers" |
| Cohere | [dashboard.cohere.com/api-keys](https://dashboard.cohere.com/api-keys) | מפתח ניסיון | |
| GLM (Z.ai) | [z.ai](https://z.ai/manage-apikey/apikey-list) | מודל Flash חינמי | |
| DeepSeek | [platform.deepseek.com/api_keys](https://platform.deepseek.com/api_keys) | בתשלום, זול מאוד | |
| Grok (xAI) | [console.x.ai](https://console.x.ai) | בתשלום | |
| Qwen (Alibaba) | [Model Studio](https://www.alibabacloud.com/help/en/model-studio/get-api-key) | בתשלום | |
| Kimi (Moonshot) | [platform.moonshot.ai](https://platform.moonshot.ai/console/api-keys) | בתשלום | |
| Together AI | [api.together.ai](https://api.together.ai/settings/api-keys) | בתשלום | מודלים פתוחים |
| Fireworks AI | [fireworks.ai](https://fireworks.ai/account/api-keys) | בתשלום | מודלים פתוחים |
| DeepInfra | [deepinfra.com](https://deepinfra.com/dash/api_keys) | בתשלום | מודלים פתוחים |
| Perplexity | [perplexity.ai/settings/api](https://www.perplexity.ai/settings/api) | בתשלום | מכוון לחיפוש, פחות מתאים לבחינה על קוד |

> כל הספקים ברשימה נבדקו (12/2026) ומאפשרים קריאה ישירה מהדפדפן (CORS). GitHub Models, SambaNova ו-NVIDIA לא מאפשרים, ולכן הם לא ברשימה ולא יעבדו גם דרך "אחר".

### Ollama או LM Studio - חינם, רץ אצלכם במחשב

**Ollama:**
1. מתקינים את [Ollama](https://ollama.com) ומורידים מודל, למשל `ollama pull qwen3-coder:30b` (או `gpt-oss:20b` למחשב חלש יותר).
2. מריצים עם הרשאה לדפדפן ועם חלון הקשר גדול: `OLLAMA_ORIGINS=* OLLAMA_CONTEXT_LENGTH=32768 ollama serve`. בלי ההגדלה Ollama חותך בשקט קוד ארוך.
3. באתר: ספק **Ollama**, לוחצים **טען מודלים** ובוחרים. אין צורך במפתח.

**LM Studio:** ב-Developer מפעילים את השרת ומסמנים **Enable CORS**, טוענים מודל עם Context Length של 16K לפחות, ובאתר בוחרים **LM Studio**.

> מודלים מקומיים חלשים יותר. הם מספיקים לתרגול, אבל השאלות והציון פחות מדויקים.

<a id="byok-other"></a>
### אחר: כל API

לספק שלא ברשימה (Novita, Hyperbolic, Chutes, Azure OpenAI, שרת vLLM או LiteLLM משלכם) בוחרים **אחר** וממלאים:
1. **פורמט ה-API:** OpenAI-compatible (`/chat/completions`, הנפוץ ביותר), Anthropic-compatible (`/messages`) או Gemini-compatible (`generateContent`).
2. **כתובת ה-API:** הבסיס, למשל `https://api.novita.ai/openai/v1`. האתר מוסיף את סוף הנתיב. כתובת מלאה שכבר מסתיימת ב-`/chat/completions` נשלחת כמו שהיא (כך עובדים עם Azure, כולל `?api-version=`).
3. **איך לשלוח את המפתח:** `Authorization: Bearer` (ברירת המחדל), `x-api-key`, `api-key` (Azure), `x-goog-api-key`, `?key=` בכתובת, או בלי מפתח.
4. מפתח ומודל, ואז **טען מודלים** כדי לוודא שהחיבור עובד.

> מאתר https הדפדפן חוסם כתובות `http://` חוץ מ-`localhost`. אם מופיעה השגיאה "הדפדפן לא הצליח להגיע לשרת", השרת כנראה לא מאפשר CORS.

---

<a id="chat"></a>
## 3. צ'אט רגיל: ChatGPT, Gemini, Claude (בלי מפתח, גם בחינם)

הקובץ [`examiner-prompt.md`](examiner-prompt.md) הופך כל צ'אט לבוחן. הבחינה מתנהלת בתוך השיחה: הבוחן מציג את השורות הרלוונטיות עם מספרי שורה, מחכה לתשובה, ובסוף נותן ציון ומשוב.

**לתרגיל מוכן** (למשל תרגיל 1 או 2 במערכות הפעלה) השתמשו בהנחיה המוכנה מ-[`prompts/`](prompts). היא כבר כוללת את חבילת התרגיל, ולכן מצרפים רק את הקוד.

**פעם אחת, בכל צ'אט:**
1. פותחים שיחה **חדשה**.
2. מדביקים את כל התוכן של `examiner-prompt.md` (מתחת לקו).
3. מצרפים או מדביקים את הקוד. בתרגיל שאין לו הנחיה מוכנה, מצרפים גם את קובצי המטלה.
4. כותבים "התחל".

**כדי לא להדביק כל פעם:**

### ChatGPT
- **Project:** יוצרים Project, ומדביקים את ההנחיה ב-Instructions. כל מבחן הוא שיחה חדשה בפרויקט.
- **Custom GPT:** יצירה דורשת מנוי בתשלום, אבל גם משתמשים חינמיים יכולים להשתמש ב-GPT ששותף איתם. סטודנט אחד יוצר (**Explore GPTs → Create**, ההנחיה ב-Instructions), משתף קישור, וכל הכיתה משתמשת.

### Gemini
- **Gem:** ב-[gemini.google.com](https://gemini.google.com) נכנסים ל-**Gems → New Gem**, מדביקים את ההנחיה ב-Instructions ושומרים.
- **שיתוף:** מה-Gem manager משתפים קישור, כמו בקובץ Drive. כך כל הכיתה מקבלת את הבוחן בלחיצה.

### Claude (claude.ai)
- **Project:** יוצרים Project, מדביקים את ההנחיה ב-**Project instructions**, ומעלים את הוראות המטלה ל-Project knowledge. כל מבחן הוא שיחה חדשה.
- אם מישהו שיתף איתכם את גרסת ה-Artifact של הכלי ב-claude.ai, היא רצה על חשבון ה-Claude שלכם בלי מפתח (ספק "Claude דרך החשבון שלך").

---

<a id="copy-paste"></a>
## 4. מסך הבחינה + חשבון הצ'אט שלכם (העתק-הדבק)

רוצים את הטיימר ואת הקוד המסומן, אבל בלי מפתח?

1. באתר בוחרים ספק **העתק-הדבק**.
2. כשנפתח החלון, לוחצים **העתק הנחיה**, פותחים צ'אט **חדש** (ChatGPT / Gemini / Claude) ומדביקים.
3. מעתיקים את התשובה (JSON) ומדביקים אותה בחלון. **אל תקראו את התשובה, היא מכילה את השאלות.**
4. במבחן מלא יש 2 עד 4 סבבים כאלה: הכנת שאלות, בחירת השאלות הבאות אם ההתאמה הדינמית דלוקה, ובדיקה.

---

<a id="chrome"></a>
## 5. Claude in Chrome

**א. מסך הבחינה, ו-Claude עושה את ההעתק-הדבק:**
1. פותחים את האתר ובוחרים **העתק-הדבק**.
2. כשנפתח החלון, פותחים את Claude בפאנל הצד וכותבים:
   "בעמוד הזה יש חלון העתק-הדבק עם הנחיה. קרא אותה, החזר רק את ה-JSON שהיא מבקשת, והדבק אותו בתיבת התשובה. אל תציג לי את התוכן."
3. לוחצים **המשך**.

**ב. בחינה בצ'אט על קוד שנמצא ב-GitHub:**
1. פותחים בלשונית את הקוד שלכם ב-GitHub ואת הוראות המטלה (למדה / PDF).
2. בפאנל של Claude מדביקים את `examiner-prompt.md` ומוסיפים: "את הקוד ואת המטלה קרא מהלשוניות הפתוחות". אחר כך כותבים "התחל".

> לא נבדק בפועל עם התוסף. אם Claude לא מצליח לכתוב בתיבה, העתיקו את התשובה שלו ידנית.

---

<a id="agents"></a>
## 6. סוכני קוד: Claude Code, Codex, Antigravity, Cursor ועוד

הבוחן ארוז כ-Agent Skill ב-[`skills/oral-exam/SKILL.md`](skills/oral-exam/SKILL.md). הסוכן קורא לבד את המטלה ואת הקוד מה-repo, ושואל רק אילו קבצים הגשתם.

| סוכן | עם איזה חשבון |
|---|---|
| Claude Code | מנוי Claude (Pro / Max) או מפתח API |
| Codex | חשבון ChatGPT |
| Antigravity | חשבון Google |
| Cursor ואחרים | המנוי של הכלי |

**התקנה במשפט אחד לסוכן** (בלי טרמינל): פותחים את הסוכן על התיקייה של התרגיל ומדביקים את משפט ההתקנה מ-[START.md](START.md#agent). הסוכן מוריד את הסקיל בעצמו.

**או בפקודה אחת** (צריך Node.js; מריצים בתיקיית ה-repo של המטלה):

```bash
npx skills add Royc4515/oral-exam-simulator
```

הכלי שואל לאילו סוכנים להתקין. מוסיפים `-g` כדי להתקין לכל הפרויקטים.

**התקנה ידנית:** מעתיקים את התיקייה `skills/oral-exam` ל:

| סוכן | בפרויקט | לכל הפרויקטים |
|---|---|---|
| Claude Code | `.claude/skills/oral-exam/` | `~/.claude/skills/oral-exam/` |
| Codex | `.agents/skills/oral-exam/` | `~/.codex/skills/oral-exam/` |
| Antigravity | `.agents/skills/oral-exam/` | `~/.gemini/config/skills/oral-exam/` (בגרסאות ישנות `~/.gemini/antigravity/skills/`) |

**שימוש:** פותחים את ה-repo של המטלה בסוכן וכותבים "תבחן אותי בעל-פה". הסוכן:
1. כותב 3 שאלות על הקוד שלכם, ובונה מסך בחינה מקומי (`.oral-exam/exam.html`) עם טיימר והקוד מסומן. הוא פותח אותו בדפדפן.
2. בסוף לוחצים במסך "סיים והגש". התשובות עוברות לסוכן לבד, והציון והמשוב מופיעים באותו מסך אחרי שהוא בודק. (אם הסוכן לא הצליח להפעיל שרת מקומי, המסך מציג כפתור "העתק תשובות": מדביקים לסוכן ומרעננים.)

בלי מסך: "תבחן אותי כאן בצ'אט". לתרגול: "מצב תרגול". התיקייה `.oral-exam/` לא נכנסת ל-git.

**עדכון כשנוסף תרגיל:** כותבים לסוכן "עדכן תרגילים", והוא מוריד מ-GitHub את החבילות החדשות. אם לסוכן אין גישה לרשת, מריצים `npx skills update`.

> סוכן בלי תמיכה ב-Skills (למשל CLI אחר) יכול פשוט לקבל את `examiner-prompt.md` כהודעה ראשונה.

---

## 7. פרטיות ויושר אקדמי

- הקוד שלכם נשלח לספק ה-AI שבחרתם. בדקו את מדיניות ה-AI של הקורס.
- העלו רק קוד שלכם.
- זה כלי **הכנה**. בבחינה האמיתית אסור כל AI או חומר עזר.
- הציון בכלי הוא הערכה של מודל שפה, לא של סגל הקורס.
