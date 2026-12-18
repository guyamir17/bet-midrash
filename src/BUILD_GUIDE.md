# מדריך בנייה – בית מדרש (לכל סשן של Claude שבונה סימן חדש)

המשתמש: רב קהילה (גיא). המטרה: **שליטה בהלכה למעשה**, מן המקורות. כל הכתוב לו – בעברית בלבד.
האפליקציה פרטית, לשימוש אישי, ומשמשת גם להכנת שיעורים של רבע שעה בקהילה.

## איפה הכול נמצא
- `src/content/<siman>.json` – התוכן שכתב Claude לכל סימן (ראה סכמה למטה). **סימן חדש = קובץ חדש.** העתק את המבנה של `671.json`.
- `src/content/schedule.json` – לוח הלימוד היומי. הוסף ימים לסימנים חדשים.
- `src/build.py` – שולף טקסטים מספריא (sefaria.org, מותר בהגדרות), מרכיב `build/data.json`, `build/app.html`, ו־`../index.html` (האתר העצמאי ב־GitHub Pages).
- `src/app.html` – קוד האפליקציה. אל תשנה אותו בלי צורך.
- `src/deploy.sh "הודעה"` – בונה, עושה commit ו־push ל־`main`. האתר: https://guyamir17.github.io/bet-midrash
- גרסת Claude של האפליקציה: artifact slug `5d65efbe-610f-49b3-a882-750b4555e85e`. לפרסם עם `publish_files` (מצב patch), את `build/app.html` בתור `index.html` ואת `build/data.json` בתור `data.json`. קרא קודם `get_artifact` כדי לקבל base_version.
- התקדמות המשתמש: ב־artifact db, מסמך `progress/main` (`seifim: {"671-2": {learned, stage, due}}`). קרא עם `db_get`.

## שרשרת הלימוד בכל סעיף (לפי הסדר)
1. **"מה לחפש"** (`before`) – משפט או שניים שמכוונים לקריאה.
2. **מקורות** (`sources`) – גמרא ← רש"י/תוספות/ראשונים על אותו קטע ← רמב"ם. **בסדר לימוד**, כל קטע גמרא ואחריו מפרשיו.
   - בחר ידנית את ה־refs (הקישורים האוטומטיים של ספריא מבולבלים – אל תסמוך עליהם). בדוק את הטקסט של כל ref לפני שאתה כותב עליו.
   - מקור ארוך – רק הקטעים המשמעותיים, עם `excerpt: [[מילות פתיחה, מילות סיום], ...]` (בלי ניקוד). הכפתור "המקור המלא" מציג את השאר.
   - `pre` / `post` לכל מקור – **רק איפה שיש מה להדגיש**. כל הערה **מזכירה במפורש את שם המקור** ("רש"י מסביר כאן…", "תוספות מקשים…"), כי היא מוצגת בתוך הכרטיס של אותו מקור. **בלי** המילים "לפני"/"אחרי".
   - **להסביר מושגים קשים** (למשל מהלכות טומאה) ו**את מהלך הקושיה והתירוץ** בשפה פשוטה. להיזהר מדיוק (טעות שהמשתמש תפס: "היסט = מזיז בלי לגעת" – צריך: הזזה, גם בלי מגע ישיר, ומטמאת גם כלי חרס).
   - **הקשר הסוגיה (Guy, Dec 2026):** מקור שמתחיל באמצע עניין (פותח ב"ואי", "והא", "מיתיבי", "אלא", "סבור", בהמשך ברייתא, או בתשובה לשאלה שלא הובאה) – הוסף לפניו את הקטע הקודם כמקור (ב־`bg` אם הוא רקע בלבד), או כתוב ב־`pre` "רקע:" ומה נאמר קודם (על מה הסוגיה, מה השאלה, מי אמר מה), רק ממה שקראת. בדוק את מילות הפתיחה של כל קטע לפני הכתיבה.
   - מילה קשה בלשון המקור (כגון "פירם", "שולל") – הסבר במושגים (`concepts`) עם מקור (רש"י, אונקלוס וכו').
   - חלקים שהם רקע ולא דין (למשל סיפור הנס) – לסמן ב־`bg` כדי שיוצגו בתיבה מתקפלת.
3. **"בקצרה"** (`after_sources`).
4. **טור ובית יוסף** – `by` = אינדקסים של קטעי הב"י הרלוונטיים; `by_note`; `by_excerpts` לקטעים ארוכים; **`by_summary` – סיכום תמציתי בנקודות** (חובה).
5. **שולחן ערוך ורמ"א** + `after_sa` (הדגשה).
6. **נושאי כלים** – נשלפים אוטומטית לפי הסעיף. כתוב `after_comm` ו־`comm_notes` (pre/post לס"ק חשובים, עם שם המפרש).
7. **פוסקי זמננו** – `yy`: פסקי ילקוט יוסף **בסיכום ובלשון שלך** (לא ציטוט; הספר אינו בספריא). חפש ברשת מקורות לפסקים ומסור מאיפה. אם אין מקור – אל תמציא. `yy_note` להבדלים ספרדי/אשכנזי.
8. **הלכה למעשה** (`practice.rules`, `practice.cases`) – **הדגש העיקרי**. כללים קצרים עם מקור, הבחנה ספרדים/אשכנזים, ו־2–3 "שאלות מצויות" מהקהילה עם תשובה. אם אין פוסק מפורש – כתוב שזה שיקול שלך.
9. **שאלות שליפה** (`questions`) – 2–4 לכל סעיף.
10. **מושגים** (`concepts`) – הסבר מעשי (מה זה אומר בפועל, במידות של היום), כל מושג עם `after` = ה־ref של המקור שעוסק בו (או `"sa"` / `"by"`). **לא** רשימה בתחילת הסעיף.
11. **שרטוטים** (`figures`) – SVG פשוט כשיש מיקום/גובה/סידור. טקסט מספרי בתוך SVG: לא טווחים עם מקף (נהפכים ב־RTL) – כתוב "80 עד 96". בדוק את הרינדור בצילום מסך.
12. **`summary`** לכל סעיף (לדף "סיכומים לחזרה ולשיעור"): `title, gemara, rishonim, tur_by, sa, rema, ach, lemaase` – שורה או שתיים לכל אחד. ובראש הקובץ `summary.hook` (שאלת פתיחה לשיעור) ו־`summary.closing`.

## פתיחה לסימן
`intro` – **כללית**: על מה הסימן, רקע קצר, מבנה הסעיפים, למה זה חשוב לרב קהילה. **בלי** ירידה למחלוקות.

## דיוק
- כל טענה על מקור – רק אחרי שקראת את הטקסט שלו (ספריא). מה שלא בדקת – לא לכתוב, או לסמן "לבדוק".
- ציטוטים – רק מהטקסט שנשלף. ילקוט יוסף ופוסקים אחרונים שאינם בספריא – רק בסיכום, עם ציון המקור המשני.
- אחרי הבנייה: לפתוח את האפליקציה בדפדפן headless (playwright + /usr/bin/google-chrome), לצלם מסך של סעיף ושל שרטוט, ולוודא שאין שגיאות.

## פסקי הרב יעקב אריאל – "אוהלי הלכה" (שדה `ariel`)
Guy supplied the book "אוהלי הלכה – הלכות חנוכה" (rulings of Rav Yaakov Ariel; for Ashkenazim and Sephardim). It is a key practical source.
- `src/content/ariel_digest.json` holds a paraphrased digest of the book's rulings, by siman (673–683), each with a chapter/section ref; `own: true` marks rulings the book explicitly labels "הכרעת הגר"י אריאל".
- For each seif, add `ariel: [{t, ref, own?}]` with the relevant rulings (move each digest item to the seif it belongs to; reword if needed, never quote at length). The app shows them in "פוסקי זמננו" under the label "הרב אריאל", with a badge for `own`.
- Each digest item may carry `ach`: the Acharonim the book cites in its footnotes (שמש ומגן, הרב קנייבסקי, חזון איש, חזון עובדיה, הגרש"ז, הגרי"ש וכו'), in summary. Copy it into the seif's `ariel` item as `ach`; the app shows it under the ruling as "בהערות". Guy values these footnote opinions – keep them.
- Use the book's rulings to strengthen the practice section (rules + cases), naming him as the source. Where he differs from Yalkut Yosef / MB, say so explicitly in `yy_note` or the practice rules.
- The book text itself is NOT in the repo (copyright; the repo is public). Do not add it.

## סיכום הסוגיה – mandatory for every seif (Guy's rule: "לא כותבים דבר בלי מקור")
The seif `summary` chain is shown on each seif page as "סיכום הסוגיה" (and on the summaries page). Rules:
- Start from the Gemara: the `gemara` row names the speaker and the exact place (e.g. "רבה (שבת כב ע\"א): ..."). If the seif has no Gemara source, cite the earliest source (ברייתא, מסכת סופרים פרק/הלכה, a Rishon) with its place.
- Every row, and every sentence inside `lemaase`, names its source in parentheses: (שו"ע), (רמ"א), (משנה ברורה ס"ק X), (ילקוט יוסף, בסיכום), (הרב אריאל), etc. Where poskim disagree, say who holds what.
- No statement without a source you actually read. If you cannot source a practical point, leave it out.
- The summary should put a tangled sugya in order: the question, each Rishon's reason, what the Tur/BY add and why (e.g. the BY's reinterpretation of a Gemara case), and the practical outcome.

## תרשים זרימה – `flow` (mandatory for every seif; Guy asked for it at the end of each sugya)
`flow: [{s: stage, n: [{w: who, t: short text (≤12 words), k: bool, tr: ""|"r"}]}]`
- Stages in order, skip empty ones: גמרא → ראשונים → טור ובית יוסף → שולחן ערוך → רמ"א → אחרונים → למעשה.
- Several nodes in one stage = the different opinions side by side (e.g. רש"י | תוספות | רשב"א).
- `k: true` marks the line the Shulchan Aruch follows (gold); `tr: "r"` marks the Rema/Ashkenazi line where it splits off (blue). In למעשה, split ספרדים / אשכנזים when they differ.
- Every node names its source; nothing that is not already in the seif's summary chain. The app renders it as "תרשים זרימה" after "סיכום הסוגיה".

## מחלוקות ראשונים – מתי מותר לכתוב "חולק" (Guy's rule, Nov 2026)
Never infer a dispute between Rishonim from the fact that they say different things. Mark or describe a dispute ONLY when one of these says so explicitly:
1. the Beit Yosef (or the Tur) presents it as a dispute (e.g. "אבל התוספות כתבו", "ודלא כהרמב"ם", "ולא נהירא");
2. a Rishon explicitly rejects another in his own words (e.g. the Rashba on Rashi: "ואינו מחוור בעיני");
3. a reliable website (yeshiva.org.il, etzion.org.il, toraland.org.il, Peninei Halakha, din.org.il etc.) states it – cite the page.
Otherwise present the views as complementary, without "חולק".
**Name every view (Guy, Dec 2026):** wherever the text says "שתי הדעות", "מחלוקת", "יש אומרים", "לצאת ידי כולם" or the like, spell out each view and who holds it, with its place. If you cannot name both sides from a source you read, do not write the phrase: state only the side you verified. (Error caught in 340:1: "וכך מתקיימות שתי הדעות" without saying which.)
In `flow`, a stage with a documented dispute gets `"rel": "מחלוקת"` and `"src": "<where the dispute is stated>"`; the app shows "⇄ מחלוקת · מקור: …". Stages without it are read as complementary views.
Only name a Rishon in a stage if you read his words (in the BY, on Sefaria, or on a cited site).

## Seif page length
The seif page no longer shows "סיכום הסוגיה"; the `summary` chain is still required (it feeds the summaries page for shiurim). The flow chart is the end-of-seif overview, so make it carry the structure: who says what, where it splits, what the SA follows.

## Write for the learner (Guy, Nov 2026)
- Every label, note and heading must be clear to a learner opening the seif cold. No internal jargon ("מה לחפש", "שליפה"). Section labels now: הקדמה · העולה מן המקורות · ביאור (BY) · בדברי השולחן ערוך · עיקרי דברי האחרונים · שאלות לחזרה.
- Ohalei Halacha is a verified source: everything it cites (חזון עובדיה, ילקוט יוסף, הליכות שלמה, חזון איש, שמש ומגן…) may be cited as verified, always with the exact place (book, volume/page or siman) as given in the book's footnotes – see `ach` in ariel_digest.json.
- Never write meta-comments to the learner about sourcing ("לא מצאתי מקור", "כדאי לבדוק בספר", "ממקור משני", "סיכום בלשון אחרת"). If there is no reliable source for a Yalkut Yosef ruling, simply leave `yy` empty and say nothing. `yy_note` is only for substantive Sephardi/Ashkenazi differences.

## הלכות אבלות – הכנה למבחן הרבנות (Guy, Nov 2026)
Guy is preparing for the Rabbinate exam in "שמחות" (Nisan 5787): יו"ד ש"מ–שס"ח, שע"ה–ת"ג. The exam material: ש"ס, ראשונים, טור, ב"י, שו"ע, רמ"א, ש"ך, ט"ז, פתחי תשובה. Study starts after Chanukah (schedule in `content/schedule_aveilut.json`).
- The app has sections (`SECS` in build.py). A content file declares `"sec": "aveilut"`; Chanukah files default to `chanukah`. The home page is a main menu; each section has its own page (`#sec-<id>`), schedule and siman list.
- **Exam mode**: the full chain Gemara → Rishonim → Tur/BY → SA/Rema → **every s"k** of ש"ך, ט"ז, פתחי תשובה (the build prints `COMM GAP` if a s"k between shown ones is missing; fix with `comm_extra: [ref]` on the right seif). When Sefaria links one s"k to two seifim, show it once and hide the other with `comm_skip: [ref]`. Shach refs end in `:1` (e.g. `Siftei Kohen on Shulchan Arukh, Yoreh De'ah 340:6:1`).
- `questions` = exam Part A style (עיון: מקור, דעות הראשונים, פסק). `practice.cases` = Part B style (יישום: a concrete case, answered with sources). Practice rules short. Use the sample exams' questions where they fit the seif.
- A long siman may be built in parts (seifim 1–14 of 340 first). The siman page shows "X of Y" automatically (`total`).
- **Summary book** – "סיכום הלכות – אבלות" by הרב שמואל אהרן ברוכיאן (Guy supplied the PDF; it is NOT in the repo, never add it). Covers ש"מ–שמ"ז, שע"ה–ת"ג only (not שמ"ח–שס"ח). Guy ruled it a verified source, like Ohalei Halacha: everything it cites (חזון עובדיה, יביע אומר, גשר החיים, צרור החיים – הגר"מ אליהו, אגרות משה...) may be cited as verified with the exact place it gives. Put its rulings in the seif's `sikum: [{t, ref: "סיכום הלכות, עמ' N", ach?}]` (paraphrase, page number as printed in the book), shown under "פוסקי זמננו". Also use its topic list per seif as a checklist that no topic was skipped.
- For שמ"ח–שס"ח (no summary book) work from the sources only.

## סיכום הסוגיה ("story") – חובה לכל סעיף (מורחב, Guy Dec 2026)
Guy: the old 2–3 short paragraphs were too terse – he could not understand the Gemara dispute or the Rishonim from them. The story must let him understand the sugya well **and give a short shiur from it alone**, without opening the rest of the seif.
Format: `"story": [{"h": "כותרת קצרה", "t": "פסקה"}, ...]` – about 6–9 headed paragraphs, ~3,000–4,500 characters in total. The app shows each `h` as a small heading. **Model: 671.json seif 2.**
Stages (skip any that has nothing; split a stage into two paragraphs when it is rich):
1. **השאלה** – what the seif decides and why it matters, in one or two sentences (a good opening for a shiur).
2. **הגמרא** (or the earliest source) – who says what and where, quoting the key words; explain every hard term; lay out the question and answer step by step, including the reasons the Gemara gives.
3. **הראשונים** – the question the Gemara left open, and each Rishon's answer *with his reasoning* (how it follows from the Gemara). A dispute only by the rule in "מחלוקות ראשונים" below.
4. **הטור והבית יוסף** – what the BY adds and how he decides (his proof).
5. **השולחן ערוך והרמ"א** – the ruling in their words, and how each relates to the Rishonim. A "נקודה לשיעור" sentence where there is a real insight.
6. **האחרונים** – MB, BH, Kaf HaChayim, Sha'arei Teshuvah, Rav Ariel's notes (exam mode: ש"ך, ט"ז, פתחי תשובה, and the summary book).
7. **למעשה** – Sephardim / Ashkenazim, each sentence with its source.
Rules: only material already verified in the seif (sources, notes, BY, comm, yy, ariel, sikum) or text you read on Sefaria now; quote only words you checked; every claim names its source in the text; flowing Hebrew prose, no bullets, no addressing the reader, no meta-comments.

## דברי הפוסקים מעילוי (Guy, Dec 2026)
Guy asked to enrich every seif with "a little of the poskim" found with Iluy (https://iluy.dicta.org.il, Dicta's AI tool over rabbinic literature), **woven into the learning, not as a separate card**.
- Iluy runs only in Guy's own Chrome (Claude in Chrome tools; he is signed in). It allows **10 questions per day** ("לא נותרו לכם שאלות היום" = quota used; stop and leave the rest for the next run). One question per seif or per group of related seifim (see `content/iluy_done.json`: `done`). Chanukah is paused – focus on aveilut (Guy, Dec 2026). Add each finished seif to `done`.
- Asking: on the home page turn ON "מקורות בלבד" and turn OFF "אני מאשר לפרסם את השאלה" (never publish Guy's questions). Phrase: "מה דעות האחרונים ופוסקי זמננו ב<topic> (<SA ref>)?". The answer is a numbered source list, each with a one-line summary. The list is virtualized: scroll its container and collect items by their [n] index. JS calls time out after ~45s, so wait in short polls. Tool output is cut at ~1,200 chars, so write the collected list into the page body and read it with get_page_text.
- Use only Acharonim and contemporary poskim that the seif does not already cite (skip Gemara, Rishonim, Tur/BY, SA, and the commentaries the app already shows). Usually 3–8 per seif, the ones that matter for practice or for the Sephardi/Ashkenazi split.
- Where to put them: (1) `after_comm`: a paragraph starting "ועוד מן האחרונים:", every posek with his exact place (book, volume, siman/page as Iluy gives it); (2) one or two sentences in the story's Acharonim paragraph (or a new paragraph before למעשה when there is a real new topic, e.g. 671:7 "פוסקי זמננו: הדלקה באירוע ציבורי"); (3) `lemaase` / practice rules and new `cases` where they change practice; (4) nodes in the flow's "אחרונים" stage.
- Iluy's per-source summaries are AI-written; the full text opens only for Sefaria texts. Where Sefaria has the book (Aruch HaShulchan, Kitzur SA, Chayei Adam, Igrot Moshe…), check the claim there; otherwise keep to exactly what Iluy's summary states. Never quote words you did not read; never claim "רוב הפוסקים" unless a source says so; no meta-comments about Iluy in the app.
- Exam mode (aveilut): ש"ך, ט"ז and פתחי תשובה are already shown; add later poskim (גשר החיים, חזון עובדיה, יביע אומר, אגרות משה, etc.) the same way.

## איסור והיתר – הכנה למבחן הרבנות (Guy, Dec 2026)
A third section, `"sec": "issur"`: Yoreh De'ah 69–78 (מליחה) and 87–111 (בשר בחלב, תערובות, כולל ספק ספיקא). Same exam as aveilut: ש"ס, ראשונים, טור, ב"י, שו"ע, רמ"א, ש"ך, ט"ז, פתחי תשובה. Exam mode exactly as in aveilut (every s"k; `comm_skip` for s"k Sefaria links to the wrong seif – the build no longer counts skipped refs in the COMM GAP check). Schedule: `content/schedule_issur.json`.
- Model: `content/69.json` (seifim 1–6 so far). The exam questions Guy supplied (ניסן תשפ"ה, אב תשפ"ה, אייר תשפ"ו) are the style for `questions` (Part A: מקור, דעות הראשונים, פסק) and `practice.cases` (Part B: a concrete kitchen case).
- **Summary book** – "סיכום הלכות – איסור והיתר" by הרב שמואל אהרן ברוכיאן (מהדורה חמישית, תשרי תשפ"ג; Guy supplied the PDF; NOT in the repo, never add it). Verified source, like the aveilut book. Rulings go into `sikum: [{t, ref: "סיכום הלכות, עמ' N", ach?}]`, paraphrased, page number as printed (printed page = PDF page − 22 in the file Guy gave). Use its topic list per seif as a checklist. The app shows the book's name from the section's `sikum_src` in build.py.
- **Figures (Guy, Dec 2026):** in issur v'heter add `figures` wherever a picture helps understand the sugya: the order of koshering steps, salt sizes, salting sides, what is absorbed where (hot/cold, upper/lower, כדי קליפה / נטילה / שישים), vessels, time lines (12 hours, מעת לעת), decision trees for לכתחילה / דיעבד and ספרדים / אשכנזים. Model: the figures in 69.json. Keep text short; in SVG text use anchor 'start' to align right (direction is rtl); no number ranges with a dash; check every figure in a screenshot.
- Sephardi practice: the book brings הליכות עולם / יביע אומר often – put them in `sikum` and in the practice rules for Sephardim.

## סיכום בינוני (mid) – לסיכום השבועי לשבת
לכל סעיף שנבנה כותבים גם שדה `mid`: רשימת פסקאות, כ־1,800–2,500 תווים בסך הכול, בנויה רק מתוך ה־story של אותו סעיף (בלי מקורות חדשים).
- **צריך להיות מובן למי שלא למד את הסעיף בכלל** (Guy, Dec 2026): בלי פסקת פתיחה שמציגה את השאלה (Guy ביקש להוריד) – מתחילים ישר מן הגמרא; כל מושג מוסבר (שלילה, איחוי, שעת חימום, מבדיל קמי שפה...); כל לימוד מפסוק או ממעשה מוסבר צעד אחר צעד (מה המילים, מה הייתור, מה לומדים). דוגמה: 340.json סעיפים א–כ.
- מבנה: פסקה או שתיים על מהלך הסוגיה (גמרא → ראשונים → בית יוסף), פסקה על השו"ע, הרמ"א והאחרונים, ובסוף פסקת `<b>למעשה:</b>`.
- **כל משפט פותח בשם מי שאמר אותו** ("השולחן ערוך פוסק...", "הרמ"א מוסיף...", "הש"ך (ס"ק ה) מבאר..."). אין משפט בלי בעלים.
- **אין סוגריים משותפים** כמו (שו"ע; רמ"א). סוגריים רק למיקום: (מועד קטן כ ע"ב), (ס"ק ה).
- פסקת "למעשה" כתובה במשפטים מלאים, לא ברשימה עם נקודתיים: "השולחן ערוך פוסק ש...; הרמ"א מוסיף ש...; הש"ך מבאר ש...". כל פוסק במשפט משלו, עם מה שהוא עצמו אמר.
- התגית היחידה המותרת היא `<b>למעשה:</b>` בתחילת הפסקה האחרונה.
- דוגמאות: 340.json סעיפים א–כ, 69.json סעיפים א–ו.
