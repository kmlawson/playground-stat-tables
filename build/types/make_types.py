"""make_types.py: build/book_types.json — the home page's Type view (user, 2026-12-01). Every book gets [type, section]:
type 'official' (general multi-topic statistical handbooks and reports by governments / statistical agencies),
'yearbook' (year books and other multi-theme collections), 'themed' (single-subject books, in sections of at least
two books, plus 'Other'). Rules below by slug; a book that matches nothing lands in themed/Other and is printed so it
can be placed. Re-run after adding a book (or add a rule), then build."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(os.path.dirname(HERE))
src = open(os.path.join(SITE, 'build', 'build_site.py')).read()
body = src[src.index('\nBOOKS = [\n'):src.index('\n]\n', src.index('\nBOOKS = [\n'))]
slugs = re.findall(r'\{"slug": "([^"]+)"', body)

OFFICIAL = [  # (section, regex)
 ('Statistical yearbooks and abstracts', r'^(japan-tokei|korea-tokanfu|korea-binran|taiwan-tokei|nanyo-tokei|china-tongji|japan-takumu|manchukuo-tekiyo|manchukuo-kokusei-graph|korea-hikaku|japan-fea|japan-toshi)-|^taiwan-1912$|^taiwan-koko-'),
 ('Annual reports of governments and administrations', r'^korea-1907$|^korea-19\d\d-\d\d$|^korea-1918-21$|^mandate-report-|^gyosei-nenpo-|^china-smc-|^korea-19(35|40|42|43|44)$|^taiwan-1905$|^taiwan-tochi-gaiyo-|^korea-shisei-'),
]
YEARBOOK = r'^japan-1[89]\d\d|^japan-19\d\d|^china-1[89]\d\d|^china-19\d\d|^china-cyb-|^manchuria-year-book-|^manchoukuo-19|^japan-manchoukuo-|^far-east-|^korea-nenkan-|^manchuria-19\d\d$|^japan-handbook-clement-|^japan-20th-century-|^taiwan-annai-|^china-provinces-'
THEMED = [
 ('Population and censuses', r'^korea-kokusei-|^korea-kani-kokusei-|^japan-population-pressure-|^japan-kakyo-gensei-|^japan-kyoto-chosen-'),
 ('Education and students', r'^japan-education-|^korea-education-|^taiwan-education-|^japan-gakusei-|^japan-jogakko-|^japan-shintai-|^japan-sotei-|^taiwan-kyoiku-|^taiwan-gakko-kyoiku-|^taiwan-shakai-kyoiku-|^china-education-'),
 ('Health and sanitation', r'^japan-sanitary|^korea-boeki-|^japan-shakai-eisei-'),
 ('Police, crime and censorship', r'^japan-keishicho-|^korea-hanzai-|^japan-film-kenetsu-'),
 ('Household budgets and time use', r'^japan-kakei-|^taiwan-kakei-|^japan-seikatsu-jikan-|^japan-nichiyohin-|^japan-kaji-|^taiwan-noka-shokuryo-'),
 ('Labour and women\'s work', r'^japan-labor-conditions-|^japan-industrial-labour-|^japan-rodo-nenkan-|^japan-shiyonin-|^japan-daishoten-|^japan-naishoku-|^japan-shokugyo-fujin|^japan-fujin-sensen-'),
 ('Social surveys and welfare', r'^korea-keishu-|^korea-domakumin-|^china-peking-|^manchukuo-minsei-|^china-farm-economy-|^china-flood-|^japan-jutaku-|^japan-goraku-|^japan-osaka-chosenjin-'),
 ('Economy, trade and industry', r'^japan-commercial-|^japan-military-industries-|^japan-ussbs-|^china-handbook-|^pacific-survey-|^daitoa-koeki-|^korea-fuzan-|^japan-hyakkaten-|^korea-economic-history-|^taiwan-kaiun-|^japan-railways-|^japan-tokyo-jokyaku-|^japan-kenchiku-|^japan-shinsai-|^japan-bukka-'),
 ('Cities and town planning', r'^korea-keijo-toshi-'),
 ('Travel and hotels', r'^japan-hotels-|^japan-kanko-|^japan-kankochi-|^japan-coupon-ryokan-'),
 ('Religion, missions and folk belief', r'^korea-ruiji-|^korea-fugeki-|^china-mission-|^china-christian-'),
 ('Reading and libraries', r'^japan-dokusho-|^japan-yomimono-'),
 ('Directories and who\'s who', r'^japan-directory-|^manchukuo-directory-|^manchuria-jinmeiroku-|^japan-tokyo-trade-'),
 ('Colonial rule and politics', r'^korea-shokumin-|^taiwan-teikokushugi-|^korea-case-of-korea-|^taiwan-aborigines-|^japan-press-politics-|^korea-modern-korea-'),
]
TYPES = [('official', 'Government statistical handbooks and reports'), ('yearbook', 'Year books and other multi-theme collections'),
         ('themed', 'Books on particular subjects')]
out = {}; other = []
for s in slugs:
    for sec, rx in OFFICIAL:
        if re.search(rx, s): out[s] = ['official', sec]; break
    else:
        if re.search(YEARBOOK, s) and not s.startswith(('japan-tokei', 'japan-takumu')): out[s] = ['yearbook', '']
        else:
            for sec, rx in THEMED:
                if re.search(rx, s): out[s] = ['themed', sec]; break
            else: out[s] = ['themed', 'Other']; other.append(s)
# sections with fewer than two books go to Other
from collections import Counter
c = Counter(tuple(v) for v in out.values())
for s, v in out.items():
    if v[0] == 'themed' and v[1] != 'Other' and c[tuple(v)] < 2: v[1] = 'Other'
order = {'official': [x for x, _ in OFFICIAL], 'yearbook': [''], 'themed': [x for x, _ in THEMED] + ['Other']}
json.dump({'types': TYPES, 'sections': order, 'books': out}, open(os.path.join(SITE, 'build', 'book_types.json'), 'w'), ensure_ascii=False, indent=1)
c = Counter(tuple(v) for v in out.values())
for t, _ in TYPES:
    for sec in order[t]: print(f"{t:9} {sec:52} {c[(t, sec)]}")
print('Other:', other)
