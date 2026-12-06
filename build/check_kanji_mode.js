// check_kanji_mode.js [slug ...] — find tables shown half in kanji, half in Arabic figures.
// The page shows kanji numerals as Arabic (build/kanji_nums.js, display only), but by default it leaves a lone digit
// alone (九, 三: it may be a word or a name), so a figure column reads 九 | 29 | 三 (user, 2026-12-05). A book whose
// tables hold counts in kanji numerals needs "kanji_full": "digits" in its BOOKS entry ("cells" for listings with
// yen.sen prices such as 二、五〇). This lists every book (or the books named) where a table still has a cell that is
// one kanji digit and stays kanji while other cells of the same table convert. Run it before publishing a kanji book;
// it should print nothing. Exit status 1 when something is found.
// usage: node build/check_kanji_mode.js            (all books)
//        node build/check_kanji_mode.js japan-dokusho-keiko-1934
const fs = require("fs"), path = require("path");
const ROOT = path.join(__dirname, "..");
const KN = require("./kanji_nums.js");
const src = fs.readFileSync(path.join(__dirname, "build_site.py"), "utf8");
const mode = {};
for (const m of src.matchAll(/\{"slug": "([^"]+)"([\s\S]*?)(?=\{"slug": |$)/g)) {
  const k = m[2].match(/"kanji_full": (True|"cells"|"digits")/);
  mode[m[1]] = !k ? false : k[1] === "True" ? true : k[1].slice(1, -1);
}
const want = process.argv.slice(2);
const books = want.length ? want : fs.readdirSync(path.join(ROOT, "data"))
  .filter(f => /^[a-z].*\.json$/.test(f) && !/-toc\.json$/.test(f)).map(f => f.slice(0, -5));
let found = 0;
for (const b of books) {
  if (!(b in mode)) continue;
  let d;
  try { d = JSON.parse(fs.readFileSync(path.join(ROOT, "data", b + ".json"), "utf8")); } catch (e) { continue; }
  if (!Array.isArray(d)) continue;
  const hits = [];
  for (const t of d) {
    let lone = 0, conv = 0;
    for (const p of t.parts || []) for (const r of p.rows || []) for (const c of r.slice(1)) {
      if (typeof c !== "string") continue;
      const z = KN(c, mode[b]);
      if (z !== c) conv++;
      if (/^[一二三四五六七八九]$/.test(c.trim()) && z === c) lone++;
    }
    if (lone && conv) hits.push(`${t.id} (${lone})`);
  }
  if (hits.length) {
    found++;
    console.log(`${b}  kanji_full=${JSON.stringify(mode[b])}  ${hits.length} table(s): ${hits.slice(0, 8).join(", ")}${hits.length > 8 ? " …" : ""}`);
  }
}
process.exit(found ? 1 : 0);
