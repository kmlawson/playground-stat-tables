# Task: English for the row and column labels of a Japanese statistical yearbook series (1903–1940)

You translate short labels (column headings, row labels, words in table cells) from Japanese to English, from text only.
Do not open images, do not use the internet, do not run `rm`. Write your own words; do not generate them with a script.

Input: `in/<NAME>.txt`. Labels are numbered; they are written in modern character forms with spaces removed. In most
files they stand under the table (family of similar tables) they are used in: read the table's title first, it decides
the meaning. "Terms already fixed" at the top of a file must be used wherever the same word occurs inside a label.

Output: `out/<NAME>.tsv`, one line for every number, in order: `number<TAB>English`. Write it in pieces of about 300
lines as you go (first piece creates the file, the next ones append), not all at the end. Then run
`python3 check.py <NAME>` and correct what it reports. Your final message: only the number of lines and of `-` lines.

Rules
- Short, as a heading in a table: "Deaths", "Paid-up capital", "Persons engaged". Sentence case (first word capital).
  No full stop, no notes, no Japanese characters, no explanation. British spelling (Labour, licence).
- Translate what is printed, no more. Never use what you know about the table's figures.
- `{}` stands for a printed number: write `{1}`, `{2}` … in the place where the 1st, 2nd number belongs:
  `{}歳以上満{}歳` → `{1} to {2} years old`; `第{}種` → `Class {1}`; `{}年未満` → `Under {1} years`;
  `{}円以上{}円未満` → `{1} to under {2} yen`. Each number is used exactly once. Ordinals: `{1}th` is put right by the
  program (1st, 2nd). Example of the printed label is given behind `e.g.`
- 計 = Total (sub-total), 合計 = Total, 総計 = Grand total, 総数 = Total number, 其他 = Other, 同 / 同上 = Ditto.
  A name joined with 計 → "X, total".
- Places: Japan in Hepburn with macrons (but Tokyo, Osaka, Kyoto, Kobe); China and Manchuria in pinyin without tone marks;
  Korea in McCune–Reischauer; Taiwan in the Japanese reading with pinyin in brackets: 基隆 Kīrun (Jilong).
  県/府 Prefecture, 市 City, 区 Ward, 郡 District, 町 Town, 村 Village. Countries by the English name of the time (Siam,
  Dutch East Indies, French Indochina, British India). 関東州 = Kwantung Leased Territory. 内地 = Japan proper.
- Companies, banks, newspapers, railways, ships, persons: the established English name where you know it (日本郵船 Nippon Yūsen
  Kaisha), otherwise Hepburn + a plain word: 秋田鉄道 Akita Railway, 久留米電灯 Kurume Electric Light. 株式会社 = Co., Ltd.
- Old spellings are the same words (其他ノ = 其ノ他, 瓦斯 gas, 硝子 glass, 燐寸 matches, 莫大小 knitwear).
- Units: keep the unit name (koku, kan, kin, chō, tan, tsubo, ri), 円 yen, 噸 tons.
- Courts: 区裁判所 = Ward court, 地方裁判所 = District court, 控訴院 = Court of appeal, 大審院 = Great Court of Cassation.
  懲役 = Penal servitude, 禁錮 = Imprisonment, 拘留 = Detention, 罰金 = Fine, 科料 = Petty fine.
- **Never guess.** If a proper name's reading is not known to you, or a label is garbled, cut off or senseless by itself,
  write `-` as its English. If you can translate it but are not sure, add a third column `?`.
- Foreign places in kanji or odd kana: only if you recognise the name for certain from the characters themselves; a
  misprinted or unknown one gets `-`, never the nearest place you can think of. 上野 before a city of Gunma is Kōzuke.
- Era years: write `Meiji {1}`, `Taishō {1}`, `Shōwa {1}`; the program turns them into Western years.
- Words of the transcriber (English words, `[小字]`, `rows 1–88 …`) and stray figures: `-`.
- `?` goes into a third column after a TAB, never into the English.
- Different labels under the same table must not get the same English unless they mean the same.

## Only for the `core` files
These are the commonest labels of the whole series; after `|` stand the tables they are used in ([topic] behind). Your
English becomes the fixed term for everything that follows, so choose the most neutral word that is right in ALL these tables.
Where one English word cannot be right everywhere (人員 = persons / staff / passengers; 金 = gold / amount), give the
general one, and add an override for each topic that needs its own, on extra lines at the END of the file:
`@topic<TAB>number<TAB>English`, with the topic exactly as printed in the square brackets, e.g.
`@transport-and-communications	57	Passengers`. Only where it is really needed.
