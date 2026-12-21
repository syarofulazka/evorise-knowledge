"""Rakit basis data dan halaman dasbor Evorise Knowledge.
Jalankan: python3 src/build.py  ->  data/frameworks.json, data/frameworks.csv, index.html"""
import csv, json, os, re, sys
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, "..")
sys.path.insert(0, H)
from rows_b1 import R as R1
from sum_b1 import S1, G1, U1
from rows_b2 import R2
from rows_b3 import R3, GROUPS, FAM
from rows_b4 import R4, USE4, STATUS4, NEEDS
from rows_b5 import R5, SUM5, URL5, USE5, STATUS5
from rows_b6 import R6, STATUS6, USE6
from rows_b7 import R7, STATUS7, USE7, SUM7
from rows_b8 import R8, STATUS8, USE8, SUM8
from rows_b9 import STATUS9, USE9, SUM9, YEAR9, NAME9
from rows_b10 import R10

rows, cnt = [], {}
for (fam, name, use, form, pub, year, prio, access, url) in R1:
    cnt[fam] = cnt.get(fam, 0) + 1
    fid = f"FW-{fam}-{cnt[fam]:02d}"
    inti, pts = S1[fid]
    if fid in U1:
        url, access = U1[fid]
    rows.append(dict(id=fid, fam=fam, name=name, use=G1.get(fid, use), form=form, pub=pub, year=year,
                     prio=prio, access=access, status="Katalog saja", url=url, inti=inti, pts=pts, new=False))
for src_rows, is_new in ((R2, False), (R3, False), (R4, True), (R5, True), (R6, True), (R7, True), (R8, True), (R10, True)):
    for (fid, name, use, form, pub, year, prio, access, url, inti, pts) in src_rows:
        status = STATUS4.get(fid, "Fakta kunci diekstrak" if fid == "FW-25-06" else "Katalog saja")
        rows.append(dict(id=fid, fam=fid.split("-")[1], name=name, use=use, form=form, pub=pub, year=year, prio=prio,
                         access=access, status=status, url=url, inti=inti, pts=pts, new=is_new))

for r in rows:
    i = r["id"]
    r["use"] = USE9.get(i, USE8.get(i, USE7.get(i, USE6.get(i, USE5.get(i, USE4.get(i, r["use"]))))))
    r["status"] = STATUS9.get(i, STATUS8.get(i, STATUS7.get(i, STATUS6.get(i, STATUS5.get(i, r["status"])))))
    if i in SUM5:
        r["inti"], r["pts"] = SUM5[i]
    if i in SUM7:
        r["inti"], r["pts"] = SUM7[i]
    if i in SUM8:
        r["inti"], r["pts"] = SUM8[i]
    if i in SUM9:
        r["inti"], r["pts"] = SUM9[i]
    r["year"] = YEAR9.get(i, r["year"])
    r["name"] = NAME9.get(i, r["name"])
    if i in URL5:
        r["url"], r["access"] = URL5[i]
assert (set(USE4) | set(USE5) | set(STATUS5) | set(SUM5) | set(URL5)) <= {r["id"] for r in rows}

# pemeriksaan
ids = [r["id"] for r in rows]; urls = [r["url"] for r in rows]
assert len(ids) == len(set(ids)) and len(urls) == len(set(urls))
assert set(S1) == set(ids[:len(R1)])
fam_of = {f: g for g, _, fs in GROUPS for f in fs}
assert set(fam_of) == set(FAM) == {r["fam"] for r in rows}
for f in FAM:
    nums = sorted(int(r["id"][-2:]) for r in rows if r["fam"] == f)
    assert nums == list(range(1, len(nums) + 1)), (f, nums)
PROJ = re.compile(r"\b(FOCUS|REVIVE|TERBIT|WVI|INCLUSION|IESR|Supernova|Starmap|Holsecfem|Jenggala|MFP5|Arummi|Timbulsloko|Sekolah Iklim|GOR-TL|SIMPUL|KEMITRAAN|YKAN|Beyco|CISDI|CHAI|IJMI|Pekalongan|Sumba|Humanis)\b")
assert not [r["id"] for r in rows if PROJ.search(r["use"] + " " + r["inti"])]
for n in NEEDS:
    assert not n[2] or n[2] in ids, n
for r in rows:
    assert r["inti"] and r["url"].startswith("http") and r["prio"] in "ABC"
    r["group"] = fam_of[r["fam"]]
rows.sort(key=lambda r: r["id"])

os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
with open(os.path.join(ROOT, "data", "frameworks.json"), "w") as f:   # satu array, satu entri per baris
    f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows) + "\n]\n")
gname = {g: n for g, n, _ in GROUPS}
with open(os.path.join(ROOT, "data", "frameworks.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Kelompok", "Keluarga", "Framework / modul", "Kegunaan", "Inti", "Poin kunci", "Bentuk", "Penerbit", "Tahun", "Prioritas", "Akses", "Status baca", "URL"])
    for r in rows:
        w.writerow([r["id"], gname[r["group"]], f"F{r['fam']} {FAM[r['fam']][0]}", r["name"], r["use"], r["inti"], " | ".join(r["pts"]),
                    r["form"], r["pub"], r["year"] or "", r["prio"], r["access"], r["status"], r["url"]])
cfg = dict(meta=dict(updated="2026-12-21", total=len(rows),
                     note="Ringkasan ditulis dari pengetahuan umum Claude tentang tiap framework, kecuali entri berstatus dibaca penuh atau dibaca sebagian, yang ditulis dari sumbernya. Cek sumber asli sebelum mengutip."),
           groups=[dict(id=g, name=n, fams=fs) for g, n, fs in GROUPS],
           families=[dict(code=f, name=FAM[f][0], desc=FAM[f][1], group=fam_of[f]) for f in sorted(FAM)],
           needs=[dict(item=a, why=b, ref=c, prio=d) for a, b, c, d in NEEDS])
tpl = open(os.path.join(H, "index.template.html")).read()
assert tpl.count("/*__CFG__*/") == 1
html = tpl.replace("/*__CFG__*/", json.dumps(cfg, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
open(os.path.join(ROOT, "index.html"), "w").write(html)
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
print("entri", len(rows), "| baru", sum(r["new"] for r in rows), "| ringkasan belajar", sum(1 for r in rows if r["pts"]),
      "| prioritas", dict(Counter(r["prio"] for r in rows)), "| kebutuhan", len(NEEDS))
print("index.html", len(html) // 1024, "KB | frameworks.json", os.path.getsize(os.path.join(ROOT, "data", "frameworks.json")) // 1024, "KB")
