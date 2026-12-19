"""Build the app from content/*.json + texts fetched from Sefaria.

Usage:  python3 build.py            -> writes build/data.json, build/app.html (claude.ai version) and ../index.html (standalone, data inlined)
"""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch import text_of, clean, links_of, comm_piece, COMM, heb_num

COMM_YD = [("Siftei Kohen on Shulchan Arukh, Yoreh De'ah", "shach", "ש\"ך"),
           ("Turei Zahav on Shulchan Arukh, Yoreh De'ah", "taz", "ט\"ז"),
           ("Pitchei Teshuva on Shulchan Arukh, Yoreh De'ah", "pt", "פתחי תשובה")]
# sections of the app; a content file says which one it belongs to ("sec", default chanukah)
SECS = {
    "chanukah": {"title": "הלכות חנוכה", "sub": "שולחן ערוך אורח חיים, סימנים תר״ע–תרפ״ד", "book": "אורח חיים",
                 "sa": "Shulchan Arukh, Orach Chayim", "tur": "Tur, Orach Chayim", "by": "Beit Yosef, Orach Chayim",
                 "sa_url": "Shulchan_Arukh,_Orach_Chayim", "tur_url": "Tur,_Orach_Chayim", "by_url": "Beit_Yosef,_Orach_Chayim",
                 "comm": COMM, "sched": "schedule.json", "sched_title": "לוח הלימוד עד חנוכה",
                 "countdown": {"date": "2026-12-04T16:00:00+02:00", "before": "עוד {d} ימים לנר ראשון (ערב שבת, כ״ה בכסלו)", "after": "חנוכה שמח"}},
    "aveilut": {"title": "הלכות אבלות", "sub": "הכנה למבחן הרבנות · יורה דעה ש״מ–שס״ח, שע״ה–ת״ג", "book": "יורה דעה",
                "sa": "Shulchan Arukh, Yoreh De'ah", "tur": "Tur, Yoreh Deah", "by": "Beit Yosef, Yoreh Deah",
                "sa_url": "Shulchan_Arukh,_Yoreh_De'ah", "tur_url": "Tur,_Yoreh_Deah", "by_url": "Beit_Yosef,_Yoreh_Deah",
                "comm": COMM_YD, "sched": "schedule_aveilut.json", "sched_title": "לוח הלימוד", "exam": True,
                "sikum_src": "סיכום הלכות – אבלות, הרב שמואל אהרן ברוכיאן (ישיבת מרכז הרב, תש\"פ). העמודים לפי הספר."},
    "issur": {"title": "איסור והיתר", "sub": "הכנה למבחן הרבנות · יורה דעה ס״ט–ע״ח, פ״ז–קי״א: מליחה, בשר בחלב, תערובות", "book": "יורה דעה",
              "sa": "Shulchan Arukh, Yoreh De'ah", "tur": "Tur, Yoreh Deah", "by": "Beit Yosef, Yoreh Deah",
              "sa_url": "Shulchan_Arukh,_Yoreh_De'ah", "tur_url": "Tur,_Yoreh_Deah", "by_url": "Beit_Yosef,_Yoreh_Deah",
              "comm": COMM_YD, "sched": "schedule_issur.json", "sched_title": "לוח הלימוד", "exam": True,
              "sikum_src": "סיכום הלכות – איסור והיתר, הרב שמואל אהרן ברוכיאן (ישיבת מרכז הרב, מהדורה חמישית, תשרי תשפ\"ג). העמודים לפי הספר."},
}
from excerpt import excerpt

LABELS = [("Rashi on", "רש\"י"), ("Tosafot on", "תוספות"), ("Rashba on", "רשב\"א"), ("Rif ", "רי\"ף"),
          ("Rosh on", "רא\"ש"), ("Ran on", "ר\"ן"), ("Meiri on", "מאירי"), ("Ritva on", "ריטב\"א"),
          ("Ramban on", "רמב\"ן"), ("Rabbeinu Chananel on", "ר\"ח"), ("Terumat HaDeshen", "תרומת הדשן"), ("Abudarham", "אבודרהם"), ("Kol Bo", "כל בו"), ("Torat HaAdam", "רמב\"ן, תורת האדם"), ("Mishneh Torah", "רמב\"ם"), ("Tosefta", "תוספתא")]
TRACT = {"Shabbat": "שבת", "Pesachim": "פסחים", "Bava Kamma": "בבא קמא", "Megillah": "מגילה", "Sukkah": "סוכה",
         "Berakhot": "ברכות", "Taanit": "תענית", "Rosh Hashanah": "ראש השנה", "Yoma": "יומא", "Menachot": "מנחות",
         "Eruvin": "עירובין", "Beitzah": "ביצה", "Bava Metzia": "בבא מציעא", "Sotah": "סוטה", "Avodah Zarah": "עבודה זרה",
         "Zevachim": "זבחים", "Arakhin": "ערכין", "Chullin": "חולין", "Moed Katan": "מועד קטן", "Nedarim": "נדרים",
         "Bekhorot": "בכורות", "Niddah": "נדה", "Sanhedrin": "סנהדרין", "Ketubot": "כתובות"}
MT = {"Scroll of Esther and Hanukkah": "הל' מגילה וחנוכה", "Sabbath": "הל' שבת", "Blessings": "הל' ברכות",
      "Prayer and the Priestly Blessing": "הל' תפילה", "Mourning": "הל' אבל", "Torah Study": "הל' תלמוד תורה", "Forbidden Foods": "הל' מאכלות אסורות",
      "Foreign Worship and Customs of the Nations": "הל' עבודה זרה", "Fasts": "הל' תעניות"}

def gim(s): return s[:-1] + "״" + s[-1] if len(s) > 1 else s + "׳"

def kind_label(ref):
    if ref.startswith("Jerusalem Talmud"):
        return "talmud", "ירושלמי"
    for p, l in LABELS:
        if ref.startswith(p):
            return ("rambam" if l == "רמב\"ם" else "rishon"), l
    return "talmud", "גמרא"

def place(ref):
    m = re.search(r"Jerusalem Talmud (\w[\w ]*?) (\d+):(\d+)", ref)
    if m and m.group(1) in TRACT:
        return f"{TRACT[m.group(1)]} פרק {heb_num(int(m.group(2)))} הלכה {heb_num(int(m.group(3)))}"
    m = re.search(r"Abudarham, Chanukah", ref)
    if m:
        return "הלכות חנוכה"
    m = re.search(r"Rif (\w[\w ]*?) (\d+)([ab])", ref)
    if m and m.group(1) in TRACT:
        return f"{TRACT[m.group(1)]} {heb_num(int(m.group(2)))} {'ע\"א' if m.group(3)=='a' else 'ע\"ב'} בדפי הרי\"ף"
    m = re.search(r"Ran on (\w[\w ]*?) (\d+)([ab])", ref)
    if m and m.group(1) in TRACT and m.group(1) != "Nedarim":
        return f"{TRACT[m.group(1)]} {heb_num(int(m.group(2)))} {'ע\"א' if m.group(3)=='a' else 'ע\"ב'} בדפי הרי\"ף"
    m = re.search(r"Kol Bo (\d+)", ref)
    if m:
        return f"סימן {heb_num(int(m.group(1)))}"
    m = re.search(r"Terumat HaDeshen, Part I (\d+)", ref)
    if m:
        return f"חלק א, סימן {heb_num(int(m.group(1)))}"
    m = re.search(r"Torat HaAdam, The Gate of Mortality, The Matter of Rending (\d+)", ref)
    if m:
        return "שער הסוף, ענין הקריעה"
    m = re.search(r"Tosefta (\w[\w ]*?) \(Lieberman\) (\d+):(\d+)", ref)
    if m and m.group(1) in TRACT:
        return f"{TRACT[m.group(1)]} פרק {heb_num(int(m.group(2)))} הלכה {heb_num(int(m.group(3)))}"
    m = re.search(r"Tractate Semachot (\d+):(\d+)", ref)
    if m:
        return f"מסכת שמחות {heb_num(int(m.group(1)))}, {heb_num(int(m.group(2)))}"
    m = re.search(r"Tractate Soferim (\d+):(\d+)", ref)
    if m:
        return f"מסכת סופרים {heb_num(int(m.group(1)))}, {heb_num(int(m.group(2)))}"
    m = re.search(r"Rosh on (\w[\w ]*?) (\d+):(\d+)", ref)
    if m and m.group(1) in TRACT:
        return f"{TRACT[m.group(1)]} פרק {heb_num(int(m.group(2)))} סימן {heb_num(int(m.group(3)))}"
    for en, he in TRACT.items():
        m = re.search(re.escape(en) + r" (\d+)([ab])", ref)
        if m:
            return f"{he} {heb_num(int(m.group(1)))} {'ע\"א' if m.group(2)=='a' else 'ע\"ב'}"
    m = re.search(r"Mishneh Torah, (.+?) (\d+):(\d+)", ref)
    if m:
        return f"{MT.get(m.group(1), m.group(1))} {heb_num(int(m.group(2)))}, {heb_num(int(m.group(3)))}"
    return ""

def url(ref): return "https://www.sefaria.org/" + ref.replace(" ", "_").replace(":", ".")

def next_ref(ref):
    m = re.match(r"^(.*) (\d+)([ab]):(\d+)$", ref)
    if not m: return None
    book, d, a, seg = m.group(1), int(m.group(2)), m.group(3), int(m.group(4))
    for c in (f"{book} {d}{a}:{seg+1}", f"{book} {d}b:1" if a == "a" else f"{book} {d+1}a:1"):
        t = text_of(c)
        if t: return clean(t)
    return None

def complete_sentence(ref, t):
    """Sefaria splits some sentences across an amud boundary; finish the sentence from the next segment."""
    if " on " in ref or not isinstance(t, str): return t
    plain = re.sub(r"<[^>]+>", "", t).strip()
    if not plain or plain[-1] in ".:?!\u05f4\"'": return t
    nx = next_ref(ref)
    if not nx or not isinstance(nx, str): return t
    m = re.search(r"^.*?[.:?!]", nx)
    return t + " " + (m.group(0) if m else nx)

def build_siman(C):
    n = C["n"]
    sec = C.get("sec", "chanukah"); X = SECS[sec]
    sa = text_of(f"{X['sa']} {n}") or []
    tur = text_of(f"{X['tur']} {n}") or []
    by = [clean(x) for x in (text_of(f"{X['by']} {n}") or [])]
    S = {"n": n, "sec": sec, "he": gim(heb_num(n)), "title": C["title"], "intro": C["intro"], "tur": [clean(x) for x in tur],
         "tur_note": C["tur_note"], "by_all": by, "total": len(sa), "seifim": []}
    shown = {}  # commentary key -> set of piece numbers shown in this siman (for the coverage check)
    linked = {}  # commentary key -> piece numbers linked by Sefaria to the seifim built here
    for sc in C["seifim"]:
        i = sc["n"]
        text = clean(sa[i - 1])
        if i == 1:
            text = re.sub(r"^<b>.*?</b>(<br>)?", "", text)
        bgc = sc.get("bg") or {}
        srcs = []
        for s in sc["sources"]:
            t = clean(text_of(s["ref"]))
            if t: t = complete_sentence(s["ref"], t)
            if not t:
                print("MISSING SOURCE", s["ref"], file=sys.stderr); continue
            k, l = kind_label(s["ref"])
            srcs.append({"kind": k, "label": l, "place": place(s["ref"]), "ref": s["ref"], "url": url(s["ref"]), "text": t,
                         "ex": excerpt(t, s["excerpt"]) if s.get("excerpt") else "", "pre": s.get("pre", ""), "post": s.get("post", ""), "fold": s.get("fold", False),
                         "bg": s["ref"] in bgc.get("sources", [])})
        # commentaries linked to this seif
        links = links_of(f"{X['sa']} {n}:{i}")
        CM = X["comm"]
        comms, ph, seen = {k: [] for _, k, _ in CM}, [], set()
        skip = set(sc.get("comm_skip", []))
        for l in links:
            r = l.get("ref", "")
            if r in seen: continue
            seen.add(r)
            if r.startswith("Peninei Halakhah, Zemanim"):
                ph.append(r)
            for book, k, _ in CM:
                if r.startswith(book + " "):
                    m = re.search(r" (\d+):(\d+)", r)
                    if m and int(m.group(1)) == n and r not in skip:
                        linked.setdefault(k, set()).add(int(m.group(2)))
                        comms[k].append(r)
        for r in sc.get("comm_extra", []):
            for book, k, _ in CM:
                if r.startswith(book + " ") and r not in comms[k]:
                    comms[k].append(r)
        notes = sc.get("comm_notes", {})
        cm = []
        for book, k, label in CM:
            ps = []
            for r in sorted(comms[k], key=lambda r: [int(x) for x in re.findall(r"\d+", r.split(" ")[-1])]):
                t = comm_piece(book, r)
                if t:
                    mm = re.search(r" \d+:(\d+)", r)
                    if mm: shown.setdefault(k, set()).add(int(mm.group(1)))
                    nt = notes.get(r, {})
                    ps.append({"ref": r, "text": t, "pre": nt.get("pre", ""), "post": nt.get("post", ""), "bg": r in bgc.get("comm", [])})
            if ps:
                cm.append({"key": k, "label": label, "pieces": ps, "noted": sum(1 for p in ps if p["pre"] or p["post"])})
        for r in notes:
            if not any(p["ref"] == r for c in cm for p in c["pieces"]):
                print("UNUSED COMM NOTE", n, i, r, file=sys.stderr)
        phs = []
        for r in ph:
            t = clean(text_of(r))
            m = re.search(r"Zemanim (\d+):(\d+)", r)
            if t: phs.append({"label": "פניני הלכה", "ref": r, "url": url(r), "text": t,
                              "place": f"זמנים {heb_num(int(m.group(1)))}, {heb_num(int(m.group(2)))}" if m else ""})
        bex = C.get("by_excerpts", {})
        bylist = [{"i": b, "text": by[b], "ex": excerpt(by[b], bex[str(b)]) if str(b) in bex else "", "bg": b in bgc.get("by", [])} for b in sc["by"]]
        bsum = sc.get("by_summary", [])
        bsum_bg_idx = bgc.get("by_summary", [])
        S["seifim"].append({
            "n": i, "he": heb_num(i), "title": sc["title"], "before": sc["before"], "sources": srcs,
            "after_sources": sc["after_sources"], "by": bylist, "by_note": sc["by_note"],
            "by_summary": [t for j, t in enumerate(bsum) if j not in bsum_bg_idx],
            "by_summary_bg": [t for j, t in enumerate(bsum) if j in bsum_bg_idx],
            "sa": text, "after_sa": sc["after_sa"], "comm": cm, "after_comm": sc["after_comm"], "overview": sc.get("overview", []), "flow": sc.get("flow", []), "story": sc.get("story", []), "mid": sc.get("mid", []),
            "concepts": sc.get("concepts", []), "yy": sc.get("yy", []), "ariel": sc.get("ariel", []), "sikum": sc.get("sikum", []), "yy_note": sc.get("yy_note", ""), "yy_src": sc.get("yy_src"), "ph": phs,
            "practice": sc.get("practice") or {"rules": [], "cases": []}, "questions": sc.get("questions", []),
            "figures": sc.get("figures", []), "compact": sc.get("compact", False),
            **({"bg": {"title": bgc["title"], "intro": bgc["intro"]}} if bgc else {}),
        })
    # coverage: every s"k between the first and last one shown must appear somewhere (exam sections need all of them)
    if X.get("exam"):
        for book, k, label in X["comm"]:
            have = shown.get(k, set())
            want = linked.get(k, set()) | have
            if not want: continue
            t = text_of(f"{book} {n}") or []
            for j in range(min(want), max(want) + 1):
                if j <= len(t) and clean(t[j - 1]) and j not in have:
                    print("COMM GAP", n, label, j, file=sys.stderr)
    return S

def main():
    files = sorted(glob.glob(os.path.join(HERE, "content", "[0-9]*.json")), key=lambda p: int(os.path.basename(p)[:-5]))
    sched = []
    for sid, X in SECS.items():
        fp = os.path.join(HERE, "content", X["sched"])
        if os.path.exists(fp):
            sched += [{**d, "sec": sid} for d in json.load(open(fp))]
    secs = [{"id": sid, **{k: v for k, v in X.items() if k not in ("comm", "sched", "sa", "tur", "by")}} for sid, X in SECS.items()]
    out = {"yy_src": json.load(open(os.path.join(HERE, "content", "yy_src.json"))), "sections": secs, "simanim": [], "summaries": {},
           "schedule": sched}
    for f in files:
        C = json.load(open(f))
        out["simanim"].append(build_siman(C))
        out["summaries"][str(C["n"])] = {"hook": C["summary"]["hook"], "closing": C["summary"]["closing"],
                                         "seifim": {str(s["n"]): s["summary"] for s in C["seifim"] if s.get("summary")}}
        print("built", C["n"], len(C["seifim"]), "seifim")
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
    data = json.dumps(out, ensure_ascii=False)
    open(os.path.join(HERE, "build", "data.json"), "w").write(data)
    app = open(os.path.join(HERE, "app.html")).read()
    open(os.path.join(HERE, "build", "app.html"), "w").write(app)
    old = 'fetch("data.json").then(r => r.json()).then(d => { DATA = d; render(); })'
    assert old in app
    st = app.replace(old, 'Promise.resolve(JSON.parse(document.getElementById("bm-data").textContent)).then(d => { DATA = d; render(); })')
    st = st.replace('<script>\n"use strict";', '<script type="application/json" id="bm-data">' + data.replace('</', '<\\/') + '</script>\n<script>\n"use strict";')
    open(os.path.join(HERE, "..", "index.html"), "w").write(st)
    print("wrote build/data.json, build/app.html, ../index.html")

if __name__ == "__main__":
    main()
