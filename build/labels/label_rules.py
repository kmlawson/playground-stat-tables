#!/usr/bin/env python3
"""English versions of row and column labels: shared rules (see docs/stages/labels.md).

A printed label is never changed. `Labeller(...).en(label, table)` returns its English or None:
decorations (footnote marks, numbering, units) are taken off, dates and place names are done by rule from the place
glossary, and what is left is looked up in the dictionary (build/labels/<series>/dict.json), with overrides for a
family of similar tables or a single table."""
import json
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SIMP = json.load(open(os.path.join(HERE, "..", "simplify", "tables.json"), encoding="utf-8"))["ja"]
EXTRA = {"步": "歩", "內": "内", "敎": "教", "衞": "衛", "吿": "告", "旣": "既", "淸": "清", "靑": "青", "緖": "緒", "塲": "場",
         "產": "産", "竝": "並", "晝": "昼", "仝": "同", "箇": "箇", "劵": "券", "錄": "録", "橫": "横", "黃": "黄", "戶": "戸"}
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff々]")
KD = {c: i for i, c in enumerate("〇一二三四五六七八九")}
KD.update({"○": 0, "元": 1, "壹": 1, "貳": 2, "弐": 2, "參": 3, "参": 3, "零": 0})
ERA = {"明治": 1867, "大正": 1911, "昭和": 1925, "慶応": 1864, "嘉永": 1847, "安政": 1853, "文久": 1860, "元治": 1863, "万延": 1859}
NUMC = "0-9〇○零元一二三四五六七八九十百千廿卅壹貳弐參参"
UNITS = {"円": "yen", "圓": "yen", "千円": "1,000 yen", "百万円": "million yen", "万円": "10,000 yen", "銭": "sen", "厘": "rin", "人": "persons", "千人": "1,000 persons",
         "貫": "kan", "千貫": "1,000 kan", "石": "koku", "千石": "1,000 koku", "斤": "kin", "千斤": "1,000 kin", "百斤": "100 kin", "噸": "tons", "トン": "tons",
         "千噸": "1,000 tons", "町": "chō", "反": "tan", "歩": "bu", "坪": "tsubo", "哩": "miles", "粁": "km", "米": "m", "瓩": "kg", "%": "%", "％": "%",
         "割": "wari (10%)", "尺": "shaku", "間": "ken", "里": "ri", "方里": "square ri", "枚": "sheets", "個": "pieces", "本": "pieces", "頭": "head", "羽": "birds",
         "件": "cases", "戸": "households", "日": "days", "回": "times", "隻": "vessels", "冊": "volumes", "通": "items", "度": "degrees", "平方粁": "sq. km", "立方米": "cubic m",
         "ヤード": "yards", "碼": "yards", "千碼": "1,000 yards", "封度": "pounds", "ポンド": "pounds", "吋": "inches", "呎": "feet", "匁": "momme", "台": "units", "箇": "pieces",
         "割分厘": "wari-bu-rin", "分厘": "bu-rin", "銭厘毛": "sen-rin-mō", "銭厘": "sen-rin", "町歩": "chōbu", "町反": "chō-tan", "町反畝歩": "chō-tan-se-bu", "ヘクタール": "hectares", "升": "shō",
         "立": "litres", "瓦": "g", "粍": "mm", "糎": "cm", "棟": "buildings", "校": "schools", "名": "persons", "馬力": "horsepower", "打": "dozen", "疋": "rolls/head", "反数": "tan", "延人員": "person-days",
         "‰": "‰", "人数": "persons", "弗": "dollars", "磅": "pounds", "時": "hours", "分": "minutes", "秒": "seconds", "年": "years", "月": "months", "箱": "boxes", "梱": "bales", "俵": "bales", "足": "pairs", "組": "sets"}
MONTH = " January February March April May June July August September October November December".split(" ")


def norm(s):
    """Lookup key: new character forms, no spaces, half-width punctuation."""
    s = unicodedata.normalize("NFKC", str(s))
    s = "".join(EXTRA.get(c, SIMP.get(c, c)) for c in s)
    return re.sub(r"\s+", "", s).replace("〔", "[").replace("〕", "]")


def num(s):
    if re.fullmatch(r"\d+", s):
        return int(s)
    if not s or not re.fullmatch("[%s]+" % NUMC, s) or re.search(r"\d", s):
        return None
    if not re.search("[十百千廿卅]", s):
        return int("".join(str(KD[c]) for c in s))
    s = s.replace("廿", "二十").replace("卅", "三十")
    tot = cur = 0
    for c in s:
        if c in "十百千":
            tot += (cur or 1) * {"十": 10, "百": 100, "千": 1000}[c]
            cur = 0
        else:
            cur = KD[c]
    return tot + cur


N = "([%s]+)" % NUMC
DATE = re.compile("^(自|至)?(昨|本|同|明治|大正|昭和|慶応|安政|嘉永|文久|元治|万延)?(?:%s(?:箇|ヶ)?(年度|年|年中))?(同年|本年|翌年)?(?:%s月)?(?:%s日)?(末|末日|末現在|現在|中|以降|以後|以前|迄|まで)?(至|自)?$" % (N, N, N))
SUF = {"末": "end of ", "末日": "end of ", "末現在": "end of ", "現在": "as of ", "中": "", "以降": "from ", "以後": "from ", "以前": "up to ", "迄": "to ", "まで": "to "}


CTR = "歳才年月日円圓人時町坪犯等種級噸回番条款項目号期部畳週階区組割分厘銭里哩尺寸貫石斤反歩畝箇個ヶヘ戸名件度%％本頭艘隻枚学"
TNUM = re.compile("(第)?([0-9][0-9.,]*[0-9]|[0-9]|[〇○一二三四五六七八九十百千廿卅]+)(万?)(?=[%s])" % CTR)


def template(k):
    """(key with the numbers before a counter as {}, [numbers]) — 三年以上五年以下 -> {}年以上{}年以下, ['3', '5']."""
    ns = []

    def f(m):
        v = m[2] if m[2][0].isdigit() else num(m[2])
        if v is None or (m[3] and "." in str(v)):
            return m[0]
        v = int(str(v).replace(",", "")) * 10000 if m[3] else v
        ns.append("{:,}".format(v) if isinstance(v, int) and k[m.end():m.end() + 1] not in ("年", "号") else str(v))
        return (m[1] or "") + "{}"
    t = TNUM.sub(f, k)
    return (t, ns) if ns and t != "{}" and CJK.search(t) else (None, None)


def western(s):
    """Years of an era to the calendar year: "Shōwa 10, total" -> "1935, total"."""
    return re.sub(r"\b(Meiji|Taishō|Shōwa) (\d{1,2})\b(?!,\d)", lambda m: str({"Meiji": 1867, "Taishō": 1911, "Shōwa": 1925}[m[1]] + int(m[2])), s)


def fill(t, ns):
    for i, n in enumerate(ns, 1):
        t = t.replace("{%d}" % i, n)
    t = re.sub(r"(?<![\d.,])1 (year|month|day|hour|person|household|school|case|time|vessel|ton|week|room|mat|pound|class)(?:e?s)\b", r"1 \1", t)
    return re.sub(r"\b(\d+)(?:st|nd|rd|th)\b", lambda m: m[1] + ("th" if m[1][-2:] in ("11", "12", "13") else {"1": "st", "2": "nd", "3": "rd"}.get(m[1][-1], "th")), t)


def date(s, era0=None):
    """明治三十五年十二月末日 -> end of December 1902; same-era 同三十六年 stays as an era year only when the era is unknown (None)."""
    m = re.match(r"^自(.+?)(?:至|〜|~|-)(.+)$", s) or re.match(r"^(.+?年度?)(?:至|〜|~|乃至)(.+)$", s)
    if m:
        a = date(m[1], era0)
        b = date(m[2], next((e for e in ERA if e in m[1]), era0))
        if b is None and re.fullmatch("%s月" % N, m[2]):
            b = date(m[2])
        return "%s–%s" % (a, b) if a and b else None
    m = re.fullmatch("(.+?年度?)[・/(]?((?:大正|昭和)元年度?)[)]?", s)
    if m:
        a, b = date(m[1], era0 or "明治"), date(m[2])
        return b if a == b.replace("FY ", "") or a == b else None
    m = re.fullmatch("(明治|大正|昭和)([0-9]+|[〇一二三四五六七八九十]+)", s)
    if m and num(m[2]) and num(m[2]) < 46:
        return str(ERA[m[1]] + num(m[2]))
    m = re.fullmatch(r"(明治|大正|昭和|同)?(\d{1,2})\.(\d{1,2})(?:\.(\d{1,2}))?", s)
    if m and m[1] and (m[1] in ERA or era0) and 1 <= int(m[3]) <= 12:
        return " ".join(x for x in (m[4], MONTH[int(m[3])], str(ERA[era0 if m[1] == "同" else m[1]] + int(m[2]))) if x)
    m = DATE.match(s)
    if not m or not (m[3] or m[6] or m[7]):
        return None
    pre, era, y, ky, same, mo, d, suf, post = m.groups()
    y, mo, d = (num(x) if x else None for x in (y, mo, d))
    if (m[3] and y is None) or (m[6] and (mo is None or not 1 <= mo <= 12)) or (m[7] and (d is None or not 1 <= d <= 31)):
        return None
    out = ""
    if y is not None:
        if era in (None, "同") and era0 and y < 65:
            era = era0
        if era in ERA:
            yy = ERA[era] + y
            out = "FY %d" % yy if ky == "年度" else str(yy)
        elif era is None and y > 1500:
            out = "FY %d" % y if ky == "年度" else str(y)
        else:
            return None
    if (mo is None) and d is not None:
        return None
    if same and not mo:
        return None
    if mo:
        out = " ".join(x for x in (str(d) if d else "", MONTH[mo], out) if x)
    out = SUF.get(suf, "") + out if suf else out
    if pre == "自" or post == "自":
        out = "from " + out
    if pre == "至" or post == "至":
        out = "to " + out
    return out


# the place glossary's own names that do not suit a label, or whose characters mean something else here
FIX = {"朝鮮": "Korea", "韓国": "Korea", "樺太": "Karafuto", "満洲": "Manchuria", "満州": "Manchuria", "満洲国": "Manchukuo", "満州国": "Manchukuo", "中華民国": "Republic of China",
       "支那": "China", "清国": "China", "宇治山田": "Uji-Yamada", "青島": "Qingdao", "香港": "Hong Kong", "平壌": "P'yŏngyang", "東山区": "Tōsan region", "東山": "Tōsan region", "台中": "Taichū (Taizhong)",
       "台東": "Taitō (Taidong)", "苗栗": "Byōritsu (Miaoli)", "鳳山": "Hōzan (Fengshan)", "彰化": "Shōka (Zhanghua)", "花蓮港": "Karenkō (Hualiangang)", "嘉義": "Kagi (Jiayi)", "斗六": "Toroku (Douliu)",
       "東京": "Tokyo", "大阪": "Osaka", "京都": "Kyoto", "神戸": "Kobe", "関東州": "Kwantung Leased Territory", "哈爾賓": "Harbin", "哈爾浜": "Harbin", "英領馬来": "British Malaya", "ルクセンブルク": "Luxembourg",
       "川内": "Sendai (Kagoshima)", "北海道": "Hokkaidō", "北海道庁": "Hokkaidō", "南洋群島": "South Seas Mandate", "山口県": "Yamaguchi Prefecture", "京城": "Kyŏngsŏng (Seoul)", "安東": "Andong", "広東": "Guangdong", "関東": "Kantō region"}
DROP = {"天台", "ヴィクトリア", "平", "港", "大正", "昭和", "北区", "南区", "東区", "西区", "中区", "旭", "中川", "中村", "浪速", "竜山", "池田", "西蔵", "金", "東京(tonkin)"}


def places():
    """{region: {normalised printed name: English}} from the place glossary (build/names/glossary.json) and the
    Population finder's gazetteer (build/finders/places). Japan: Hepburn; China, Manchuria: pinyin; Taiwan: Hepburn
    (pinyin); Korea: McCune-Reischauer (docs/stages/translations.md)."""
    out = {}
    G = json.load(open(os.path.join(HERE, "..", "names", "glossary.json"), encoding="utf-8"))["entries"]
    byid, county = {}, set()
    for e in G:
        for r in e["rows"]:
            c = {}
            for k in ("cols", "added"):
                for col, v in (r.get(k) or {}).items():
                    c.setdefault(col, []).extend(v)
            hep, py, mr, std = (c.get(k, []) for k in ("hep", "py", "mr", "std"))
            reg = e["r"]
            if std:
                en = std[0]
            elif reg in ("China", "Manchuria", "Kwantung"):
                en = py[0] if py else None
            elif reg == "Korea":
                en = next((x for x in mr if re.search("[ŏŭ’ʼ]", x)), mr[0] if mr else None)
            elif reg == "Taiwan":
                en = None if not hep else hep[0] + (" (%s)" % py[0] if py and py[0] != hep[0] else "")
            elif reg in ("Japan", "Karafuto"):
                en = e["en"] if not r["former"] else (hep[0] if hep else None)
            else:
                en = e["en"]
            if not en:
                continue
            if reg in ("China", "Manchuria", "Kwantung") and not std:
                en = "".join(ch for ch in unicodedata.normalize("NFD", en) if ch not in "\u0300\u0301\u0304\u030c")
                en = unicodedata.normalize("NFC", en)
            en = en.replace("’", "'").replace("-si", "") if reg == "Korea" else en
            ward = e["k"] == "ward"
            if e["k"] in ("county", "settlement") and reg == "China":
                reg = "China county"     # never read as a place outside the tables about China (興業, 天保 …)
            byid.setdefault(e["id"], en)
            if reg == "China county":
                county.add(e["id"])
            for col in ("jo", "jn", "tc", "sc"):
                for f in c.get(col, []) + ([r["core"]] if CJK.search(r["core"]) else []):
                    f = norm(f)
                    if CJK.search(f) and "〃" not in f and not (ward and not f.endswith("区")):
                        out.setdefault(reg, {}).setdefault(f, en)
    J = json.load(open(os.path.join(HERE, "..", "places", "japan_prefectures.json"), encoding="utf-8"))["places"]
    for p in J.values():
        for f in [p["ja"]] + p["variants"]:
            if CJK.search(f) and p.get("kind") == "prefecture":
                out.setdefault("Japan", {})[norm(f)] = p["en"]
                byid.setdefault(p["en"], p["en"])
    A = json.load(open(os.path.join(HERE, "..", "finders", "places", "aliases.json"), encoding="utf-8"))["map"]
    REG = {"korea": "Korea", "japan": "Japan", "taiwan": "Taiwan", "china": "China", "manchuria": "Manchuria", "karafuto": "Karafuto", "kwantung": "Kwantung"}
    for k, i in A.items():
        r, f = k.split("|", 1)
        if CJK.search(f) and i in byid:
            out.setdefault("China county" if i in county else REG.get(r, r.title()), {}).setdefault(norm(f), byid[i])
    for r in out.values():
        for k in DROP:
            r.pop(k, None)
        for k, v in FIX.items():
            if k in r or r is out["Japan"]:
                r[k] = v
    return out


LOWER = {"Total", "Grand", "Male", "Female", "End", "Average", "Actual", "Same"}
ADMIN = [("府", "Prefecture"), ("県", "Prefecture"), ("州", "Province"), ("庁", "Prefecture"), ("市", "City"), ("区", "Ward"), ("郡", "District"), ("町", "Town"), ("村", "Village"), ("港", "Port"), ("駅", "Station")]
ERAS = re.compile("明治|大正|昭和")


def eras(labels):
    """The era in force at each label of a list read in order (同三年 takes the era printed before it)."""
    e = None
    for s in labels:
        s = norm(s)
        f = ERAS.findall(s)
        yield e if not f or s.startswith(("同", "仝")) else f[0]
        e = f[-1] if f else e


FOOT = re.compile(r"(?:[*※×†‡△◎]+|[(\[](?:[%s]{1,2}|[イロハニホヘトチリヌ甲乙丙丁a-zA-Z*※×])[)\]])+$" % NUMC)
LEADN = re.compile(r"^(?:[*※×†‡△◎]+|[(\[](?:[%s]{1,3}|[イロハニホヘトチリヌルヲワカヨタレソ甲乙丙丁戊己a-zA-Z*※×])[)\]]|\d{1,4}[.、,]?(?![%s](?:以|未|迄|ニ|満|超|間|目|[%s]|$))(?=[^\d.,年月日歳才時]))" % (NUMC, CTR, NUMC))


def region_of(t):
    ch = norm(t.get("chapter") or "") + norm(t.get("title") or "")
    for k, r in (("台湾", "Taiwan"), ("朝鮮", "Korea"), ("韓国", "Korea"), ("樺太", "Karafuto"), ("関東州", "Kwantung"), ("南洋", "South Seas"), ("満州", "Manchuria"), ("支那", "China"), ("清国", "China")):
        if k in ch:
            return r
    return "Japan"


class Labeller:
    def __init__(self, d, over=None, fam=None):
        self.P, self.D, self.O, self.F = places(), d, over or {}, fam or {}
        self.seen = None
        self.miss = None        # a set to collect the keys that are not known
        self.C, self.ex = {}, {}

    def place(self, k, reg):
        for r in dict.fromkeys([reg] + (["China county"] if reg == "China" else []) + ["Japan", "Korea", "Taiwan", "Karafuto", "Manchuria", "Kwantung", "China", "South Seas", "Other"]):
            v = self.P.get(r, {}).get(k)
            if v:
                return v
        return None

    def core(self, k, reg, ov, era=None):
        """English of a cleaned key; collects the key in self.miss when there is none."""
        if k in ov:
            return ov[k]
        if k in self.D:
            return self.D[k]
        if not CJK.search(k):
            return k
        m = re.search(r"[〃″]+$", k)
        if m and m.start():
            v = self.core(k[:m.start()], reg, ov, era)
            return v + " ″" if v else None
        m = re.match(r"^(.*年度?)(合計|計|平均|現在)$", k)
        if m:
            v = date(m[1], era)
            if v:
                return "%s, %s" % (v, {"平均": "average", "現在": "at present"}.get(m[2], "total")) if m[2] != "現在" else "as of " + v
        v = date(k, era)
        if not v and k not in FIX and k[-1] in "府県市郡町村州庁" and len(k) > 2:     # Osaka Prefecture, Osaka City
            v = self.place(k[:-1], "Taiwan" if k[-1] in "州庁" else reg)
            if v and "(" in v and k[-1] not in "州庁":
                v = None
            if v and not re.search("region|District|Ward|-ku", v):
                e = dict(ADMIN)[k[-1]]
                v = re.sub(r"( \(|$)", " " + e + r"\1", v, count=1)
            else:
                v = None
        v = v or self.place(k, reg)
        if v and self.seen is not None:
            self.seen[(k, v)] = self.seen.get((k, v), 0) + 1
        if v:
            return v
        for a, e in ADMIN:
            if k.endswith(a) and len(k) > 2:
                v = self.place(k[:-1], reg)
                if v:
                    return v + " " + e
        m = re.match(r"^\(([^()]+)\)$", k)
        if m:
            v = self.unit(m[1]) or self.core(m[1], reg, ov, era)
            return "(%s)" % v if v else None
        m = re.match(r"^(.+?)\((.+)\)$", k)
        if m and "(" not in m[1] and "(" not in m[2]:
            u = self.unit(m[2])
            a, b = self.core(m[1], reg, ov, era), u or self.core(m[2], reg, ov, era)
            return "%s (%s)" % (a, b) if a and b else None
        for sep, j in (("／", " / "), ("/", " / "), ("・", ", "), ("、", ", ")):
            xs = [x for x in k.split(sep)]
            if len(xs) > (1 if sep in "／/" else 3 if sep == "、" else 99) and all(xs) and "(" not in k:
                ys = [self.core(x, reg, ov, era) for x in xs]
                return j.join([ys[0]] + [y[:1].lower() + y[1:] if y and sep == "、" and y[1:2].islower() and not self.place(x, reg) else y for x, y in zip(xs[1:], ys[1:])]) if all(ys) else None
        m = re.match(r"^([^\d]+?)([\d][\d.,]*)$", k) or re.match(r"^\(([^\d]+?)\)([\d][\d.,]*)$", k)
        if m and m[1] in UNITS:
            return m[2] + " " + UNITS[m[1]]
        m = re.fullmatch(r"([南北])(\d{1,2})°?([東西])", k)
        if m:
            return "%s %s° %s" % ({"南": "S", "北": "N"}[m[1]], m[2], {"東": "E", "西": "W"}[m[3]])
        m = re.match(r"^(.*?[^\d.,(])(\d[\d.,]*)$", k)       # a word with a figure printed after it in the same cell
        if m and len(m[1]) > 1 and not re.search("[第大明昭同年月自至]$", m[1]):
            v = self.core(m[1], reg, ov, era)
            return v + " " + m[2] if v else None
        if "(" not in k:
            m = re.match(r"^(.{1,4}区)(\d{0,2})(.+?[府県道])$", k) or re.match(r"^(.{2,3}[府県])(\d{0,2})(.+)$", k)
            if m:
                a, b = (ov.get(m[1]) or self.D.get(m[1]) or self.place(m[1], reg)), self.place(m[3], reg) or self.place(m[3][:-1], reg)
                if a and b:
                    return "%s, %s%s" % (a, m[2] + " " if m[2] else "", b)
        m = re.match("^((?:明治|大正|昭和)(?:%s))(?:年)?([^0-9年月日〇一二三四五六七八九十元度].*)$" % N, k)
        if m and date(m[1]):
            v = self.core(m[len(m.groups())], reg, ov, era)
            return "%s, %s" % (date(m[1]), v[:1].lower() + v[1:] if v[1:2].islower() and not v[:1].isdigit() and v.split(" ")[0] in LOWER else v) if v else None
        t, ns = template(k)
        if t and (t in ov or t in self.D):
            v = ov.get(t) or self.D[t]
            return fill(v, ns) if v else None
        if self.miss is not None:
            self.miss.add(t or k)
            if t:
                self.ex[t] = k
        return None

    @staticmethod
    def unit(k):
        k = re.sub(r"^単位:?", "", k)
        if k in UNITS:
            return UNITS[k]
        xs = k.split("、")
        return ", ".join(UNITS[x] for x in xs) if len(xs) > 1 and all(x in UNITS for x in xs) else None

    def en(self, s, reg="Japan", keys=(), era=None):
        """English of one label as printed (one level of a heading, or one text cell); None when not known."""
        ck = (s, reg, keys, era if re.search('[同仝年.]', s) else None)
        if self.miss is None and ck in self.C:
            return self.C[ck]
        ov = {}
        for x in keys:
            ov.update(self.O.get(x, {}))
        parts = re.split(r"\s*—\s*", str(s))
        ys = [self._one(x, reg, ov, era) for x in parts if x.strip()]
        v = western(" — ".join(ys)) if ys and all(ys) else None
        self.C[ck] = v
        return v

    def _one(self, s, reg, ov, era=None):
        k = norm(s)
        if k in ov or k in self.D:
            return self.core(k, reg, ov, era)
        pre = post = ""
        m = LEADN.match(k)
        if m and CJK.search(k[m.end():]):
            pre, k = m[0].rstrip(".、,") + ("" if m[0][-1] in ")]" else ".") + " ", k[m.end():]
        m = FOOT.search(k)
        if m and m.start():
            post, k = " " + m[0], k[:m.start()]
        m = re.search(r"[〃″]+$", k)
        if m and m.start():
            post, k = " ″" + post, k[:m.start()]
        k = k.strip("、,.:。…‥・") or k
        m = re.match(r"^\[(.+?)\](.+)$", k)      # added group in square brackets
        if m:
            a, b = self.core(m[1], reg, ov, era), self._one(m[2], reg, ov, era)
            return pre + "[%s] %s" % (a, b) + post if a and b else None
        v = self.core(k, reg, ov, era)
        return pre + v + post if v else None
