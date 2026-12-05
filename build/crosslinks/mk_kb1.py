import json
a,b='korea-binran-1921','korea-binran-1922'
pairs=[("Area and position","p0002_1","p0004_1"),("Temperature and rainfall","p0002_2","p0004_2"),
("Administrative divisions by province","p0002_3","p0004_3"),("Households by province","p0003_1","p0004_4"),
("Population by province","p0003_2","p0004_5"),("Birth and death rates","p0003_3","p0005_1"),
("Population of principal towns","p0003_4","p0005_2"),("Population by occupation","p0003_5","p0005_3"),
("Cultivated area","p0003_6","p0005_4"),("State uncultivated land leased","p0003_7","p0006_1"),
("Rice harvest by province","p0004_1","p0006_3"),("Wheat and barley harvest","p0004_2","p0006_4"),
("Pulses and miscellaneous grains harvest","p0004_3","p0007_1"),("Industrial crops harvest","p0004_4","p0007_2"),
("Improved fruit varieties harvest","p0004_5","p0007_3"),("Silkworm rearing","p0004_6","p0007_4"),
("Principal livestock by province","p0005_1","p0008_1"),("Forest and field area","p0005_2","p0008_2"),
("Forestry office operations","p0005_3","p0008_3"),("Mineral output","p0005_5","p0008_4"),
("Fish catch","p0006_1","p0008_5"),("Salt production and trade","p0006_2","p0009_1"),
("Retail prices","p0006_3","p0009_2"),("Wages","p0006_4","p0009_3"),("Banks","p0006_5","p0009_4"),
("Financial associations","p0006_6","p0010_1"),("Companies","p0006_7","p0010_2"),
("Exports and imports value","p0007_1","p0011_1"),("Principal export and import goods","p0007_2","p0011_2"),
("Harbour works","p0007_3","p0011_3"),("Roads","p0007_4","p0011_4"),("Railways","p0007_5","p0012_1"),
("Vessels","p0007_6","p0012_3"),("Government-ordered shipping routes","p0007_7","p0012_4"),
("Communication facilities","p0007_8","p0012_5"),("Postal matter","p0008_1","p0013_1"),
("Postal savings","p0008_2","p0013_2"),("Special account revenue budget","p0008_3","p0013_4"),
("Special account expenditure budget","p0008_4","p0013_5"),("Taxes","p0008_5","p0014_1"),
("Red ginseng monopoly","p0009_1","p0014_2"),("Local expenses budget","p0009_2","p0014_3"),
("Irrigation associations","p0009_3","p0015_1"),("School associations","p0009_4","p0015_2"),
("Schools and pupils","p0009_5","p0015_3"),("Relief hospital work","p0009_6","p0016_1"),
("Shrines and temples","p0010_1","p0016_2"),("Hospitals and physicians","p0010_2","p0016_4"),
("Infectious disease cases and deaths","p0010_3","p0016_5"),("Waterworks","p0010_4","p0017_1"),
("Courts and cases","p0010_6","p0017_2"),("Prisons and prisoners","p0010_7","p0017_4")]
notes={"p0006_2":"","p0007_4":"1922 adds third-class roads","p0009_5":"","p0003_3":"1921 gives 1918 rates only; 1922 gives 1921 and 1920"}
fam=[{"label":l,"members":[f"{a}/{x}",f"{b}/{y}"],"note":notes.get(x,"")} for l,x,y in pairs]
json.dump({"listing":"korea-binran--all-tables","families":fam},open('families/korea-binran--all-tables.json','w'),ensure_ascii=False,indent=1)
d={s:{t['id'] for t in json.load(open(f'../../data/{s}.json')).get('tables',[])} if isinstance(json.load(open(f'../../data/{s}.json')),dict) else {t['id'] for t in json.load(open(f'../../data/{s}.json'))} for s in(a,b)}
for f in fam:
    for m in f['members']:
        s,i=m.split('/')
        assert i in d[s],m
print(len(fam))
