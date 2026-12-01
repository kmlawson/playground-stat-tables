"""takumu_series.py: (re)writes SERIES["japan-takumu"] in chapters.py from the published 拓務統計 volumes' chapters
(user, 2026-12-01: the volumes must group as one series). Re-run after each new volume, then build."""
import json, os, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(os.path.dirname(HERE))
TOPICS = [("Land and climate", ["土地及氣象", "土地"]), ("Population", ["人口"]), ("Justice and prisons", ["司法"]),
          ("Religion", ["宗教", "神社及宗敎", "神社及宗教", "宗教及教育"]), ("Education", ["教育", "敎育", "宗教及教育"]), ("Public health", ["衞生", "衛生"]),
          ("Finance", ["財政"]), ("Agriculture, fisheries, mining and industry", ["産業", "產業", "農林業", "水産業", "水產業", "鑛業及工業"]),
          ("Commerce and banking", ["商業及金融", "商工業及金融"]), ("Trade", ["貿易"]), ("Transport", ["交通"]), ("Communications", ["通信"]),
          ("South Manchuria Railway Company", ["南滿洲鐵道株式會社"]),
          ("Development companies (Oriental Development and others)", ["東洋拓殖株式會社", "東洋拓殖株式會社,臺灣拓殖株式會社,南洋拓殖株式會社", "東洋拓殖株式會社, 臺灣拓殖株式會社, 南洋拓殖株式會社"]),
          ("Emigration and Japanese abroad", ["移殖民及海外拓殖事業", "移植民及海外拓殖事業"])]
books = sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(SITE, "data", "japan-takumu-*.json")) if re.match(r"japan-takumu-\d{4}\.json$", os.path.basename(f)))
chs = {b: {t["chapter"] for t in json.load(open(os.path.join(SITE, "data", b + ".json")))} for b in books}
topics = {}
for name, cands in TOPICS:
    m = {b: [c for c in cands if c in chs[b]] for b in books}
    m = {b: v for b, v in m.items() if v}
    if len(m) >= 2: topics[name] = m
block = ('SERIES["japan-takumu"] = {"name": "拓務統計 (Statistics of the Ministry of Colonial Affairs)",\n  "books": ' + json.dumps(books) +
         ',\n  "topics": {\n' + ',\n'.join('    ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) for k, v in topics.items()) + '}}\n')
p = os.path.join(HERE, "chapters.py"); s = open(p).read()
s = re.sub(r'\nSERIES\["japan-takumu"\] = \{.*?\}\}\n', '\n', s, flags=re.S)
s = s.rstrip('\n') + '\n\n' + block
open(p, 'w').write(s)
unused = {b: sorted(c for c in chs[b] if not any(c in cs for _, cs in TOPICS)) for b in books}
print(len(books), 'books,', len(topics), 'topics; chapters not in any topic:', unused)
