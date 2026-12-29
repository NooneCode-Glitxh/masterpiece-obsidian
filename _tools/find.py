"""Search the whole vault.
  python find.py "naval combat waves"              best 10 notes
  python find.py -n 20 --type game --year 1998-2006 "fear sanity ship"
  python find.py --brief "one sentence game idea"  what to read first, sorted into jobs
  python find.py --build                           after notes changed (only reads changed notes)"""
import sqlite3, sys, os, re, pathlib, json, argparse, concurrent.futures as cf, time
V = pathlib.Path(__file__).resolve().parent.parent; DB = V / "_data" / "search.db"
def lp(p): return "\\\\?\\" + os.path.abspath(p) if os.name == "nt" else str(p)
STOP = set("a an and are as at be but by can could do for from game games get have how i in into is it like make me my of on or our play player players put so that the their them then there they this to up use very want we what when where which who will with you your where roblox".split())
def read(r):
    try: t = open(lp(V / r), encoding="utf8", errors="replace").read()
    except OSError: return r, "", 0, "", ""
    m = re.match(r"---\n(.*?)\n---\n", t, re.S); fm = m[1] if m else ""; ty = re.search(r"^type: (\w+)", fm, re.M); y = re.search(r"^year: (\d+)", fm, re.M)
    top = r.split("/")[0]; kind = ty[1] if ty and top not in ("Make Games",) else {"Make Games": "howto", "Docs": "guide"}.get(top, "other")
    return r, kind, int(y[1]) if y else 0, fm, re.split(r"\n## Where the facts come from", t[m.end() if m else 0:])[0]
def build():
    t0 = time.time(); DB.parent.mkdir(exist_ok=True); db = sqlite3.connect(DB); db.executescript("PRAGMA journal_mode=WAL; CREATE TABLE IF NOT EXISTS n(id INTEGER PRIMARY KEY, path UNIQUE, kind, year, m); CREATE VIRTUAL TABLE IF NOT EXISTS f USING fts5(title, facts, body, " + ("content='', contentless_delete=1, " if sqlite3.sqlite_version_info >= (3, 43) else "") + "tokenize='porter unicode61');")  # older SQLite: same search, bigger file
    old = {p: (i, m) for i, p, m in db.execute("SELECT id,path,m FROM n")}; now = {}
    for d, ds, fs in os.walk(lp(V)):
        ds[:] = [x for x in ds if x[0] not in "._"]; r = os.path.relpath(d, lp(V)).replace("\\", "/")
        for e in os.scandir(d):
            if e.name.endswith(".md"): now[(r + "/" if r != "." else "") + e.name] = int(e.stat().st_mtime)
    gone = [p for p in old if p not in now or old[p][1] != now[p]]; new = [p for p in now if p not in old or old[p][1] != now[p]]
    for p in gone: db.execute("DELETE FROM f WHERE rowid=?", (old[p][0],)); db.execute("DELETE FROM n WHERE id=?", (old[p][0],))
    with cf.ThreadPoolExecutor(16) as ex:
        for r, k, y, fm, t in ex.map(read, new):
            i = db.execute("INSERT INTO n(path,kind,year,m) VALUES(?,?,?,?)", (r, k, y, now[r])).lastrowid
            db.execute("INSERT INTO f(rowid,title,facts,body) VALUES(?,?,?,?)", (i, r.rsplit("/", 1)[-1][:-3], fm, t))
    db.commit(); print(f"{len(now)} notes in search, {len(new)} read, {len(gone)} old ones dropped, {time.time()-t0:.0f} s, {DB.stat().st_size/1e6:.0f} MB")
def terms(q): return [w for w in dict.fromkeys(re.findall(r"[\w']+", q.lower())) if w not in STOP and len(w) > 1]
def find(q, n=10, kind=None, years=None, under=None, mode=None):
    db = sqlite3.connect(DB); w = terms(q) or re.findall(r"\w+", q); out = []; got = set()
    for j in ((" AND ", " OR ") if not mode else (mode,)):
        m = j.join('"%s"' % x.replace('"', "") for x in w); c = "SELECT n.path, n.kind, n.year FROM f JOIN n ON n.id=f.rowid WHERE f MATCH ?"; a = [m]
        if kind: c += " AND n.kind IN (%s)" % ",".join("?" * len(kind.split(","))); a += kind.split(",")
        if years: c += " AND n.year BETWEEN ? AND ?"; a += years
        if under: c += " AND n.path LIKE ?"; a.append(under)
        for r in db.execute(c + " ORDER BY bm25(f, 8, 3, 1) LIMIT ?", a + [n * 2]):
            if r[0] not in got: got.add(r[0]); out.append(r)
        if len(out) >= n: break
    return out[:n]
def bit(p, q):
    t = read(p)[4]; w = terms(q); best = max((x for x in re.split(r"\n\s*\n", t) if len(x) > 60 and not x.startswith(("#", "|", "```"))), key=lambda x: sum(min(3, x.lower().count(y[:5])) for y in w) / (1 + len(x) / 1500), default="")
    return re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", re.sub(r"\s+", " ", best))[:300]
JOBS = [("Getting players on Roblox", dict(under="Make Games/5 Maker Vault/roblox/growth/%", n=3), "players retention discovery"), ("Games like it: read Gameplay, Development and Reception", dict(kind="game", n=8), ""), ("Ideas and rules of play behind it", dict(kind="idea,genre", n=6), ""), ("How to design it", dict(under="Make Games/5%", n=4), "design"), ("Feeling: fear, story, pacing", dict(under="Make Games/4%", n=3), "tension pacing"), ("How famous Roblox games did it", dict(under="Make Games/3%", n=4), ""), ("How to build it on Roblox", dict(under="Make Games/1%", n=6), "system"), ("Ready recipes", dict(under="Make Games/0%", n=5), "system"), ("Effects and movement", dict(under="Make Games/7%", n=3), "effect"), ("How other engines solve it", dict(kind="guide", n=3), "")]
FIXED = [("Always check before building", [("core loop first minutes onboarding retention", "Make Games/%"), ("low end phone memory performance budget", "Make Games/1%"), ("fair monetization game pass paid random items policy", "Make Games/%"), ("remote event server validation anti exploit", "Make Games/%"), ("thumbnail icon title click", "Make Games/%")])]
SEEN = []
def brief(q):
    print(f"# Brief: {q}\n\nRead the bold ones first. Notes are advice, the live Roblox page wins on rules and prices.")
    for h, k, plus in JOBS:
        r = find(q + " " + plus, mode=" OR ", **k)
        SEEN.extend(p for p, *_ in r[:2])
        if r: print(f"\n## {h}\n" + "\n".join(f"- {'**' if i < 2 else ''}{p}{'**' if i < 2 else ''}{f' ({y})' if y else ''}" + (f": {bit(p, q)}" if i < 2 else "") for i, (p, _, y) in enumerate(r)))
    for h, l in FIXED: print(f"\n## {h}\n" + "\n".join(f"- {find(x, 1, under=u)[0][0]}" for x, u in l if find(x, 1, under=u)))
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles cannot print every letter
    a = argparse.ArgumentParser(); a.add_argument("q", nargs="*"); a.add_argument("-n", type=int, default=10); a.add_argument("--type"); a.add_argument("--year"); a.add_argument("--build", action="store_true"); a.add_argument("--brief", action="store_true"); o = a.parse_args(); q = " ".join(o.q)
    if o.build: build()
    if o.brief: brief(q)
    elif q:
        y = [int(x) for x in o.year.split("-")] if o.year else None
        for i, (p, k, yr) in enumerate(find(q, o.n, o.type, y and [y[0], y[-1]]), 1): SEEN.append(p); print(f"{i}. [{k}{' ' + str(yr) if yr else ''}] {p}\n   {bit(p, q)}")
    if SEEN and pathlib.Path(__file__).with_name("log.py").exists(): import subprocess, sys; subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("log.py")), "found", *[f"[[{p[:-3]}]]" for p in SEEN[:10]]])
