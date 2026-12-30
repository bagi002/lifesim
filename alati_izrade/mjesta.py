"""Raspored kuce i dvorista: sobe, vrata, mjesta gdje lik moze da stoji, sjedi ili lezi. Metri; x desno, z ka dvoristu.

Koriste ga ostale skripte u alati_izrade/ (gradnja u Blenderu) i pogon/ (slika, preko svijet/mjesta.json).
Uglovi (ry) su u stepenima: 0 gleda ka dvoristu (+z), 90 ka desno (+x), 180 ka kuhinjskom zidu (-z), -90 ka lijevo (-x).
"""
import math
import grad_plan as GR
import zgrade_plan as ZP
import lokali_plan as LP
import stanovi_plan as SP
VIS = 2.6
SOBE = {                                    # x0, z0, x1, z1
    "dnevna": (0, 0, 5.6, 5.2), "hodnik": (5.72, 2.4, 8.0, 5.2), "kupatilo": (5.72, 0, 8.0, 2.28), "spavaca": (8.12, 0, 12.6, 5.2),
    "koliba": (15.6, 8.6, 18.8, 11.6), "dvoriste": (-5, 5.5, 23, 19), "iza_kuce": (-5, -7, 23, -.3),
    # bolnica, prodavnica i auto stoje dalje od kuce i crtaju se samo kad su potrebni
    "bol_soba": (30.0, 0, 35.2, 3.5), "ordinacija": (35.32, 0, 39.2, 3.5), "bol_hodnik": (30.0, 3.62, 42.0, 5.8), "balkon": (28.3, 0, 29.75, 3.5), "bol_ispred": (26, 6.05, 46, 17),
    "prodavnica": (50, 0, 58, 6.0), "prod_ispred": (46.5, 6.25, 63, 17), "auto": (69, 5, 73, 13),
    "baka_kuh": (90.0, 0, 94.8, 4.4), "baka_dvor": (82, 4.65, 104, 17),          # starija kuca na selu: kuhinja i dvoriste
    "ulica": (GR.X0, GR.ZS, GR.X1, GR.ZJ),          # grad: raspored je u grad_plan.py
}
# Koji fajl nosi koju sobu. Ucita se samo ono sto treba.
PAKET = {"dnevna": "kuca", "hodnik": "kuca", "kupatilo": "kuca", "spavaca": "kuca", "koliba": "kuca", "dvoriste": "kuca", "iza_kuce": "kuca", "bol_soba": "bolnica", "ordinacija": "bolnica", "bol_hodnik": "bolnica", "balkon": "bolnica", "bol_ispred": "bolnica",
         "prodavnica": "prodavnica", "prod_ispred": "prodavnica", "auto": "auto", "baka_kuh": "baka", "baka_dvor": "baka", "ulica": "grad"}
# Mjesta pod nebom: dokle smije kamera (x0, z0, x1, z1). NIVO: visina tla ako nije 0.
VANI = {"dvoriste": (-4.6, 5.7, 22.6, 17.0), "iza_kuce": (-4.4, -6.2, 16.0, -.55), "bol_ispred": (26.4, 6.4, 45.6, 16.6), "prod_ispred": (47.0, 6.6, 62.6, 16.6), "balkon": (25.6, -.6, 29.6, 4.1), "baka_dvor": (83, 5.0, 103, 16.6), "ulica": (GR.X0 + .4, GR.ZS + .3, GR.X1 - .4, GR.ZJ - .3)}
NIVO = {"dvoriste": -.155, "iza_kuce": -.155}
KA = {"dnevna": "hodnik", "spavaca": "hodnik", "kupatilo": "hodnik", "hodnik": "dvoriste", "dvoriste": "hodnik", "iza_kuce": "dvoriste", "koliba": "dvoriste", "bol_soba": "bol_hodnik", "ordinacija": "bol_hodnik", "bol_hodnik": "bol_ispred", "bol_ispred": "bol_hodnik", "balkon": "bol_soba", "prodavnica": "prod_ispred", "prod_ispred": "prodavnica", "baka_kuh": "baka_dvor", "baka_dvor": "baka_kuh", "ulica": "ulica"}      # kuda se izlazi ako ne pise
# Porodicni auto. Mjere su u mjestima auta: x ka lijevoj strani, z naprijed, sredina auta je (0, 0). ry: kuda gleda.
AUTO = dict(d=4.30, s=1.76, v=1.54, pod=.27, sjediste=.31, volan=dict(c=(.37, .915, .455), nagib=-1.10, r=.180), sjedista={"vozac": (.37, .10), "suvozac": (-.37, .10), "pozadi_l": (.37, -.80), "pozadi_d": (-.37, -.80)},
            stoji={"auto": (71.0, 9.0, 0), "prod_ispred": (54.2, 10.05, -90), "bol_ispred": (35.6, 10.05, -90), "dvoriste": (9.6, 13.6, -90)})
SOBE_IMENA = {
    "dnevna": ["dnevna soba", "dnevna", "dnevni boravak", "kuhinja", "trpezarija", "dnevni"],
    "spavaca": ["spavaća soba", "spavaca soba", "spavaća", "spavaca", "soba", "dječija soba"],
    "kupatilo": ["kupatilo", "wc", "toalet", "kupatilo wc"], "hodnik": ["hodnik", "predsoblje", "ulaz"],
    "dvoriste": ["dvorište", "dvoriste", "napolju", "vani", "bašta", "ispred kuće"], "iza_kuce": ["iza kuće", "iza kuce"], "koliba": ["koliba", "šupa", "supa", "štala"],
    "bol_soba": ["bolnička soba", "bolesnička soba", "soba u bolnici", "bolnica", "soba"], "ordinacija": ["ordinacija", "ambulanta", "kod doktora"], "bol_hodnik": ["bolnički hodnik", "hodnik bolnice", "hodnik u bolnici", "čekaonica", "hodnik"],
    "balkon": ["balkon", "bolnički balkon", "balkon bolnice"], "bol_ispred": ["ispred bolnice", "parking bolnice", "dvorište bolnice", "napolju", "vani"],
    "prodavnica": ["prodavnica", "u prodavnici", "market", "samoposluga"], "prod_ispred": ["ispred prodavnice", "parking prodavnice", "ispred marketa", "napolju", "vani"], "auto": ["auto", "automobil", "u autu", "porodični auto"],
    "baka_kuh": ["bakina kuhinja", "bakina kuhinja", "kod bake", "kod bake", "kuhinja"], "baka_dvor": ["bakino dvorište", "bakino dvorište", "ispred bakine kuće", "ispred bakine kuće", "dvorište", "napolju", "vani"],
    "ulica": ["ulica", "grad", "na ulici", "napolju", "vani"],
}
VANI.update(SP.VANI)
for _P in (ZP, LP): SOBE.update(_P.SOBE); PAKET.update(_P.PAKET); SOBE_IMENA.update({n: [] for n in _P.SOBE}); KA.update({n: n for n in _P.SOBE})
# ime: (zid, duz zida od, do, sarka na strani, otvara se ka, sobe)  zid: ('x', x) ili ('z', z)
VRATA = {
    "ulazna": dict(osa="z", na=5.2, a=6.43, b=7.29, deb=.25, sarka="a", ka=-1, sobe=("hodnik", "dvoriste")),
    "dnevna": dict(osa="x", na=5.6, a=3.67, b=4.53, deb=.12, sarka="b", ka=-1, sobe=("dnevna", "hodnik")),
    "spavaca": dict(osa="x", na=8.0, a=3.67, b=4.53, deb=.12, sarka="b", ka=1, sobe=("hodnik", "spavaca")),
    "kupatilo": dict(osa="z", na=2.28, a=6.77, b=7.63, deb=.12, sarka="b", ka=-1, sobe=("kupatilo", "hodnik")),
    "koliba": dict(osa="x", na=15.5, a=9.6, b=10.5, deb=.1, sarka="b", ka=-1, sobe=("dvoriste", "koliba")),
    "bol_soba": dict(osa="z", na=3.5, a=33.55, b=34.45, deb=.12, sarka="b", ka=1, sobe=("bol_soba", "bol_hodnik")),
    "ordinacija": dict(osa="z", na=3.5, a=36.0, b=36.9, deb=.12, sarka="a", ka=1, sobe=("ordinacija", "bol_hodnik")),
    "balkon": dict(osa="x", na=29.75, a=2.25, b=3.1, deb=.25, sarka="a", ka=1, sobe=("balkon", "bol_soba")),
    "bolnica": dict(osa="z", na=5.8, a=38.2, b=39.2, deb=.25, sarka="b", ka=-1, sobe=("bol_hodnik", "bol_ispred")),
    "prodavnica": dict(osa="z", na=6.0, a=54.6, b=55.6, deb=.25, sarka="a", ka=-1, sobe=("prodavnica", "prod_ispred")),
    "baka": dict(osa="z", na=4.4, a=93.4, b=94.3, deb=.25, sarka="b", ka=-1, sobe=("baka_kuh", "baka_dvor")),
}
VRATA.update(ZP.VRATA); VRATA.update(LP.VRATA)
VRATA_IMENA = {"ulazna": ["ulazna vrata", "vrata od kuće", "vrata kuće", "ulaz"], "dnevna": ["vrata dnevne", "vrata dnevne sobe"], "spavaca": ["vrata spavaće", "vrata spavaće sobe"],
               "kupatilo": ["vrata kupatila", "vrata od kupatila"], "koliba": ["vrata kolibe", "vrata od kolibe"], "bol_soba": ["vrata bolničke sobe", "vrata sobe"], "ordinacija": ["vrata ordinacije"], "balkon": ["vrata balkona", "balkonska vrata"], "bolnica": ["vrata bolnice", "ulaz bolnice"], "prodavnica": ["vrata prodavnice", "ulaz prodavnice"], "baka": ["vrata bakine kuće", "vrata kuhinje"]}
PROZORI = {                                 # osa, na, a, b, dno, vrh, soba
    "dnevna": ("z", 5.2, 1.1, 2.8, .95, 2.2, "dnevna"), "kuhinja": ("z", 0, .45, 1.45, 1.2, 2.1, "dnevna"),
    "spavaca": ("x", 12.6, 2.08, 3.12, .95, 2.15, "spavaca"), "spavaca2": ("z", 5.2, 11.35, 12.25, 1.15, 2.15, "spavaca"), "kupatilo": ("z", 0, 6.25, 6.85, 1.6, 2.15, "kupatilo"),
    "bol_soba": ("z", 0, 32.15, 33.5, .95, 2.2, "bol_soba"), "bol_soba2": ("x", 29.75, 1.0, 1.95, .95, 2.2, "bol_soba"), "ordinacija": ("z", 0, 36.2, 37.6, .95, 2.2, "ordinacija"), "bol_hodnik": ("z", 5.8, 31.2, 33.4, 1.0, 2.25, "bol_hodnik"), "bol_hodnik2": ("z", 5.8, 39.45, 40.95, 1.0, 2.25, "bol_hodnik"),
    "izlog": ("z", 6.0, 50.5, 54.1, .55, 2.35, "prodavnica"), "izlog2": ("z", 6.0, 56.1, 57.5, .55, 2.35, "prodavnica"),
    "baka": ("z", 4.4, 91.0, 92.4, .95, 2.05, "baka_kuh"), "baka2": ("z", 0, 91.75, 93.05, 1.18, 2.10, "baka_kuh"),
}


def _s(soba, x, z, h, ry, *imena, prilaz=.55, tip="sjedi", **k): return dict(soba=soba, tip=tip, x=x, z=z, h=h, ry=ry, imena=list(imena), prilaz=prilaz, **k)


# tip sjedi: x,z je tacka gdje su kukovi, h visina sjedista. tip lezi: x,z sredina tijela, ry kuda gledaju stopala. tip stoji: gdje lik stoji
MJESTA = {
    # dnevna
    "ugaona_tv": _s("dnevna", .62, 3.35, .44, 90, "ugaona", "ugaona garnitura", "kauč", "kauc", "sofa", "garnitura", naslon=1),
    "ugaona_prozor": _s("dnevna", 1.75, 4.62, .44, 180, "ugaona kod prozora", "ugaona ispod prozora", "kauč kod prozora", "drugi kraj ugaone", naslon=1),
    "ugaona_kraj": _s("dnevna", 2.4, 4.62, .44, 180, "kraj ugaone", "ivica ugaone", naslon=1),
    "stolica1": _s("dnevna", 3.86, .60, .46, 0, "stolica", "stolica 1", "sto", "sto za ručavanje", naslon=1, prilaz=.36, sa=-90),          # izmedju frizidera i stolice je usko
    "stolica2": _s("dnevna", 4.54, .60, .46, 0, "stolica 2", naslon=1, prilaz=.5, sa=90),
    "stolica3": _s("dnevna", 3.86, 1.92, .46, 180, "stolica 3", "stolica preko puta", naslon=1, prilaz=.5, sa=90),
    "stolica4": _s("dnevna", 4.54, 1.92, .46, 180, "stolica 4", naslon=1, prilaz=.5, sa=-90),
    "sporet": _s("dnevna", 2.12, .98, 0, 180, "šporet", "sporet", "peć", tip="stoji", ruke=.90),
    "sudopera": _s("dnevna", .95, .93, 0, 180, "sudopera", "sudoper", "kuhinjski prozor", tip="stoji", ruke=.92),
    "radna_ploca": _s("dnevna", 1.38, .93, 0, 180, "radna ploča", "kuhinjski element", tip="stoji", ruke=.92),
    "frizider": _s("dnevna", 2.95, 1.05, 0, 180, "frižider", "frizider", tip="stoji", ruke=1.1),
    "tv": _s("dnevna", 4.6, 2.8, 0, 90, "tv", "televizor", tip="stoji"),
    "polica": _s("dnevna", .85, 1.75, 0, -90, "polica", "komoda sa slikama", "porodična slika", "slika", tip="stoji", ruke=1.0),
    "prozor_dnevna": _s("dnevna", 3.05, 4.55, 0, -25, "prozor", "prozor dnevne", tip="stoji"),
    "sredina_dnevna": _s("dnevna", 3.35, 2.75, 0, 0, "sredina dnevne", "sredina sobe", tip="stoji"),
    "vrata_dnevna": _s("dnevna", 4.85, 4.1, 0, -90, "kod vrata dnevne", "kod vrata", tip="stoji"),
    # hodnik
    "vjesalica": _s("hodnik", 6.25, 3.0, 0, -90, "vješalica", "vjesalica", "čiviluk", "civiluk", tip="stoji", ruke=1.6),
    "ogledalo": _s("hodnik", 7.35, 2.95, 0, 90, "ogledalo", "ogledalo u hodniku", tip="stoji"),
    "sredina_hodnik": _s("hodnik", 6.86, 3.9, 0, 0, "sredina hodnika", tip="stoji"),
    "ulaz_unutra": _s("hodnik", 6.86, 4.65, 0, 180, "kod ulaznih vrata", "uz ulazna vrata", tip="stoji"),
    # kupatilo
    "wc": _s("kupatilo", 6.55, .42, .42, 0, "wc šolja", "wc solja", "šolja", "wc", prilaz=.5),
    "lavabo": _s("kupatilo", 6.42, 1.45, 0, -90, "lavabo", "umivaonik", "ogledalo u kupatilu", tip="stoji", ruke=.92),
    "ves_masina": _s("kupatilo", 6.03, 1.02, 0, 180, "veš mašina", "ves masina", "mašina", tip="stoji", ruke=.9),
    "ormaric": _s("kupatilo", 6.0, .80, 0, 180, "ormarić za peškire", "ormarić", "ormarić sa peškirima", "peškiri", "ormar u kupatilu", tip="stoji", ruke=1.45),
    "uz_solju": _s("kupatilo", 6.76, .93, 0, -105, "pored šolje", "uz šolju", "kod šolje", "pored wc šolje", tip="stoji"),
    "tus": _s("kupatilo", 7.55, .48, 0, 0, "tuš", "tus", "tuš kabina", tip="stoji", unutra=1),
    "pod_kupatilo": _s("kupatilo", 7.78, 1.55, .0, -90, "pod kupatila", "na podu kupatila", tip="pod"),
    "pod_solja": _s("kupatilo", 6.98, 1.10, .0, -100, "pod pored šolje", "na podu pored šolje", "pod uz šolju", tip="pod"),
    # spavaca
    "krevet": _s("spavaca", 10.0, 1.35, .52, 90, "krevet", "bračni krevet", "bracni krevet", "ivica kreveta", prilaz=.6),
    "krevet_lijevo": _s("spavaca", 8.72, 1.35, .52, -90, "druga strana kreveta", "lijeva strana bračnog", prilaz=.42),
    "krevet_lezi": _s("spavaca", 9.77, 1.12, .52, 0, "leži na bračnom", tip="lezi", sa="krevet"),
    "krevet_lezi2": _s("spavaca", 8.95, 1.12, .52, 0, "leži na bračnom lijevo", tip="lezi", sa="krevet_lijevo"),
    "krevetic1": _s("spavaca", 11.80, 1.2, .46, -90, "djevojčicin krevet", "prvi dječiji krevet", "krevet djevojčice", "dječiji krevet", prilaz=.55),
    "krevetic1_lezi": _s("spavaca", 12.07, 1.05, .46, 0, "leži na djevojčicinom", tip="lezi", sa="krevetic1"),
    "krevetic2": _s("spavaca", 11.80, 3.95, .46, -90, "dječakov krevet", "drugi dječiji krevet", "krevet dječaka", prilaz=.55),
    "krevetic2_lezi": _s("spavaca", 12.07, 4.15, .46, 180, "leži na dječakovom", tip="lezi", sa="krevetic2"),
    "krevetic1_uz": _s("spavaca", 11.80, .92, .46, -114, "ivica djevojčicinog kreveta", "kraj djevojčice", prilaz=.55),
    "krevetic2_uz": _s("spavaca", 11.80, 4.30, .46, -66, "ivica dječakovog kreveta", "kraj dječaka", prilaz=.55),
    "pod_krevet": _s("spavaca", 9.36, 2.40, .0, 0, "pod kraj kreveta", "na podu kraj kreveta", "pod pored kreveta", "na podu pored kreveta", "pod uz krevet", tip="pod"),
    "ormar": _s("spavaca", 9.8, 4.0, 0, 0, "ormar", "garderober", tip="stoji", ruke=1.2),
    "prozor_spavaca": _s("spavaca", 11.95, 2.6, 0, 90, "prozor", "prozor spavaće", tip="stoji"),
    "sredina_spavaca": _s("spavaca", 10.7, 3.0, 0, -90, "sredina spavaće", "sredina sobe", tip="stoji"),
    "vrata_spavaca": _s("spavaca", 8.75, 4.1, 0, 90, "kod vrata spavaće", "kod vrata", tip="stoji"),
    # dvoriste
    "klupa": _s("dvoriste", 9.22, 5.95, .44, 0, "klupa", "klupa ispred kuće", naslon=1),
    "klupa2": _s("dvoriste", 9.85, 5.95, .44, 0, "drugi kraj klupe", naslon=1),
    "klupica": _s("dvoriste", 16.9, 12.04, .44, 0, "klupa iza kolibe", "klupica iza kolibe", "stara klupa", "klupica", naslon=1, prilaz=.55),
    "stepenik": _s("dvoriste", 7.4, 7.02, .0, 0, "stepenik", "stepenice", "prag", prilaz=.5),
    "ispred": _s("dvoriste", 6.86, 6.4, 0, 0, "ispred vrata", "ispred kuće", "terasa", tip="stoji"),
    "sredina_dvorista": _s("dvoriste", 7.4, 10.4, 0, 0, "sredina dvorišta", "dvorište", tip="stoji"),
    "kapija": _s("dvoriste", 6.86, 16.7, 0, 0, "kapija", "ograda", tip="stoji", ruke=1.0),
    "drvo": _s("dvoriste", 2.9, 9.6, 0, -60, "drvo", "jabuka", tip="stoji"),
    "iza_kolibe": _s("dvoriste", 14.4, 11.9, 0, 60, "iza kolibe", "pored kolibe", tip="stoji"),
    "ispred_kolibe": _s("dvoriste", 14.6, 10.05, 0, 90, "ispred kolibe", "do kolibe", "prema kolibi", "kolibi", tip="stoji"),
    # iza kuce: trava, zid kuce iza ledja i pogled na planinu
    "pod_iza_kuce": _s("iza_kuce", 3.9, -.62, .0, 180, "na zemlji", "zemlja", "na travi", "trava", "uz zid", "na zemlji iza kuće", tip="pod"),
    "sredina_iza_kuce": _s("iza_kuce", 3.0, -2.2, 0, 90, "iza kuće", tip="stoji"),
    "iza_ugao": _s("iza_kuce", -1.6, -1.6, 0, 90, "ugao kuće", "iza ugla", tip="stoji"),
    # koliba
    "stara_stolica": _s("koliba", 17.0, 11.02, .45, 180, "stara stolica", "stolica u kolibi", "stolica", naslon=1),
    "komoda": _s("koliba", 16.62, 9.5, 0, 180, "komoda", tip="stoji", ruke=.85),
    "stari_ormar": _s("koliba", 17.42, 10.0, 0, 90, "stari ormar", "ormar", tip="stoji", ruke=1.1),
    "koliba_sredina": _s("koliba", 16.8, 10.1, 0, -90, "sredina kolibe", tip="stoji"),
    "koliba_prozor": _s("koliba", 16.05, 11.0, 0, 0, "prozor kolibe", "prozor", tip="stoji"),
    # bolnicka soba
    "bol_krevet": _s("bol_soba", 31.83, 1.30, .56, 90, "bolnički krevet", "krevet", "ivica kreveta", prilaz=.58),
    "bol_krevet_lezi": _s("bol_soba", 31.575, 1.08, .56, 0, "leži na bolničkom krevetu", tip="lezi", sa="bol_krevet"),
    "bol_krevet2": _s("bol_soba", 33.82, 1.30, .56, -90, "drugi krevet", "drugi bolnički krevet", "krevet do vrata", prilaz=.58),
    "bol_krevet2_lezi": _s("bol_soba", 34.075, 1.08, .56, 0, "leži na drugom bolničkom krevetu", tip="lezi", sa="bol_krevet2"),
    "bol_stolica": _s("bol_soba", 30.52, 1.02, .46, 90, "stolica", "stolica pored kreveta", naslon=1, prilaz=.52, sa=0),
    "bol_prozor": _s("bol_soba", 32.82, .72, 0, 180, "prozor", "prozor bolničke sobe", tip="stoji"),
    "bol_lavabo": _s("bol_soba", 34.62, 2.75, 0, 90, "lavabo", "umivaonik", tip="stoji", ruke=.92),
    "sredina_bol_soba": _s("bol_soba", 32.6, 2.75, 0, 180, "sredina bolničke sobe", "sredina sobe", tip="stoji"),
    "vrata_bol_soba": _s("bol_soba", 33.7, 2.85, 0, 180, "kod vrata bolničke sobe", "kod vrata", tip="stoji"),
    # ordinacija
    "ord_doktor": _s("ordinacija", 36.95, .50, .47, 0, "doktorska stolica", "za stolom", "za radnim stolom", "stolica za stolom", naslon=1, prilaz=.62, sa=90),
    "ord_pacijent": _s("ordinacija", 36.95, 2.12, .46, 180, "stolica", "stolica za pacijente", "stolica preko puta doktora", naslon=1, prilaz=.55, sa=-90),
    "ord_pacijent2": _s("ordinacija", 37.68, 2.12, .46, 180, "druga stolica", naslon=1, prilaz=.55, sa=90),
    "ord_lezaj": _s("ordinacija", 38.72, 1.55, .62, -90, "ležaj", "ležaj za pregled", "krevet za pregled", prilaz=.55),
    "ord_lezaj_lezi": _s("ordinacija", 38.86, 1.50, .62, 0, "leži na ležaju", tip="lezi", sa="ord_lezaj"),
    "ord_ormar": _s("ordinacija", 36.0, .95, 0, -90, "ormar s lijekovima", "ormarić s lijekovima", tip="stoji", ruke=1.2),
    "sredina_ordinacija": _s("ordinacija", 36.35, 2.75, 0, 180, "sredina ordinacije", tip="stoji"),
    # bolnicki hodnik
    "cek1": _s("bol_hodnik", 31.75, 5.32, .45, 180, "stolica", "stolica u čekaonici", "klupa u čekaonici", "čekaonica", naslon=1, prilaz=.55),
    "cek2": _s("bol_hodnik", 32.33, 5.32, .45, 180, "druga stolica", "stolica pored", naslon=1, prilaz=.55),
    "cek3": _s("bol_hodnik", 32.91, 5.32, .45, 180, "treća stolica", naslon=1, prilaz=.55),
    "pult": _s("bol_hodnik", 40.05, 4.70, 0, 90, "pult", "prijemni pult", "šalter", tip="stoji", ruke=1.05),
    "iza_pulta": _s("bol_hodnik", 41.45, 4.70, 0, -90, "iza pulta", "iza šaltera", tip="stoji", ruke=1.05),
    "sredina_bol_hodnik": _s("bol_hodnik", 35.2, 4.7, 0, 90, "sredina hodnika", tip="stoji"),
    "bol_hodnik_prozor": _s("bol_hodnik", 39.85, 5.25, 0, 0, "prozor", tip="stoji"),
    # balkon
    "balkon_ograda": _s("balkon", 28.72, 1.75, 0, -90, "ograda", "ograda balkona", "sredina balkona", tip="stoji", ruke=1.02),
    "balkon_stolica": _s("balkon", 29.22, .62, .45, -90, "stolica", "stolica na balkonu", naslon=1, prilaz=.52, sa=0),
    # ispred bolnice
    "bol_klupa": _s("bol_ispred", 41.4, 6.62, .45, 0, "klupa", "klupa ispred bolnice", naslon=1),
    "bol_klupa2": _s("bol_ispred", 42.05, 6.62, .45, 0, "drugi kraj klupe", naslon=1),
    "bol_ulaz": _s("bol_ispred", 38.7, 7.3, 0, 0, "ispred vrata", "ulaz", "kod ulaza", tip="stoji"),
    "sredina_bol_ispred": _s("bol_ispred", 37.2, 7.9, 0, 0, "ispred bolnice", "trotoar", tip="stoji"),
    "bol_ulica": _s("bol_ispred", 29.2, 7.9, 0, -90, "ulica", "kraj ulice", tip="stoji"),
    # prodavnica
    "kasa": _s("prodavnica", 55.76, 3.75, 0, 90, "kasa", "kod kase", "pult", tip="stoji", ruke=.98),
    "iza_kase": _s("prodavnica", 57.34, 3.75, 0, -90, "iza kase", "za kasom", "iza pulta", tip="stoji", ruke=.98),
    "police": _s("prodavnica", 52.6, .98, 0, 180, "polica", "police", "rafovi", tip="stoji", ruke=1.25),
    "hljeb": _s("prodavnica", 55.3, .98, 0, 180, "hljeb", "hleb", "polica sa hljebom", "pecivo", tip="stoji", ruke=1.15),
    "prod_frizider": _s("prodavnica", 51.05, 1.75, 0, -90, "frižider", "piće", "frižider sa pićem", tip="stoji", ruke=1.2),
    "voce": _s("prodavnica", 52.2, 4.55, 0, 0, "voće", "povrće", "gajbe sa voćem", tip="stoji", ruke=.85),
    "sredina_prodavnica": _s("prodavnica", 55.0, 2.2, 0, 90, "sredina prodavnice", tip="stoji"),
    # ispred prodavnice
    "prod_ulaz": _s("prod_ispred", 55.1, 7.5, 0, 0, "ispred vrata", "ulaz", "kod ulaza", tip="stoji"),
    "sredina_prod_ispred": _s("prod_ispred", 53.4, 7.9, 0, 0, "ispred prodavnice", "trotoar", tip="stoji"),
    "prod_izlog": _s("prod_ispred", 52.2, 7.05, 0, 180, "izlog", "kod izloga", tip="stoji"),
    "prod_ulica": _s("prod_ispred", 48.2, 7.9, 0, -90, "ulica", "kraj ulice", tip="stoji"),
    # bakina kuhinja
    "baka_stolica1": _s("baka_kuh", 92.01, 1.96, .45, 0, "stolica", "stolica 1", "sto", naslon=1, prilaz=.45, sa=-90),
    "baka_stolica2": _s("baka_kuh", 92.69, 1.96, .45, 0, "stolica 2", "stolica pored", naslon=1, prilaz=.5, sa=90),
    "baka_stolica3": _s("baka_kuh", 92.01, 3.28, .45, 180, "stolica 3", "stolica preko puta", naslon=1, prilaz=.5, sa=-90),
    "baka_stolica4": _s("baka_kuh", 92.69, 3.28, .45, 180, "stolica 4", naslon=1, prilaz=.5, sa=90),
    "baka_otomana": _s("baka_kuh", 90.52, 2.60, .44, 90, "otomana", "stari kauč", "kauč", "klupa u kuhinji", naslon=1, prilaz=.55),
    "baka_otomana2": _s("baka_kuh", 90.52, 3.35, .44, 90, "drugi kraj otomane", naslon=1, prilaz=.55),
    "baka_sporet": _s("baka_kuh", 93.95, 1.05, 0, 180, "šporet", "šporet na drva", "peć", tip="stoji", ruke=.90),
    "baka_sudopera": _s("baka_kuh", 92.55, .96, 0, 180, "sudopera", "sudoper", tip="stoji", ruke=.92),
    "baka_kredenca": _s("baka_kuh", 90.60, .98, 0, 180, "kredenca", "ormar", tip="stoji", ruke=1.1),
    "baka_kraj": _s("baka_kuh", 90.76, 1.46, 0, 80, "ivica otomane", "pored otomane", "kraj otomane", tip="stoji"),
    "baka_prozor": _s("baka_kuh", 91.55, 3.92, 0, 0, "prozor", tip="stoji"),
    "baka_vrata": _s("baka_kuh", 93.80, 3.40, 0, 180, "kod vrata", tip="stoji"),
    "sredina_baka_kuh": _s("baka_kuh", 93.60, 2.30, 0, -90, "sredina kuhinje", "sredina sobe", tip="stoji"),
    # ispred majcine kuce
    "baka_klupa": _s("baka_dvor", 91.0, 4.99, .445, 0, "klupa", "klupa ispred kuće", naslon=1, prilaz=.55),
    "baka_klupa2": _s("baka_dvor", 91.68, 4.99, .445, 0, "drugi kraj klupe", naslon=1, prilaz=.55),
    "baka_ulaz": _s("baka_dvor", 93.85, 5.55, 0, 0, "ispred vrata", "prag", "ispred kuće", tip="stoji"),
    "sredina_baka_dvor": _s("baka_dvor", 93.2, 8.6, 0, 0, "sredina dvorišta", tip="stoji"),
    "baka_kapija": _s("baka_dvor", 93.85, 11.7, 0, 0, "kapija", "ograda", tip="stoji", ruke=.9),
}
MJESTA.update(GR.mjesta(_s)); MJESTA.update(ZP.mjesta(_s)); MJESTA.update(LP.mjesta(_s)); MJESTA.update(SP.mjesta(_s))
AUTO_IMENA = {"vozac": ["vozačko mjesto", "za volan", "za volanom", "vozač"], "suvozac": ["suvozačko mjesto", "mjesto suvozača", "suvozač", "naprijed u autu", "u autu", "auto"], "pozadi_l": ["zadnje sjedište", "pozadi u autu", "pozadi", "iza vozača"], "pozadi_d": ["pozadi desno", "iza suvozača"]}


def u_autu(soba, sj):                       # mjesto u autu (x lijevo, z naprijed) -> svijet
    cx, cz, ry = AUTO["stoji"][soba]; a = math.radians(ry); x, zz = AUTO["sjedista"][sj]; return round(cx + zz * math.sin(a) + x * math.cos(a), 3), round(cz + zz * math.cos(a) - x * math.sin(a), 3), ry


for _so in AUTO["stoji"]:                   # ko je u autu sjedi u njemu: auto_vozac, prod_ispred_vozac...
    for _sj, (_x, _z) in AUTO["sjedista"].items():
        X_, Z_, R_ = u_autu(_so, _sj); MJESTA[f"{_so}_{_sj}"] = _s(_so, X_, Z_, AUTO["sjediste"], R_, *AUTO_IMENA[_sj], naslon=1, prilaz=1.02, sa=(R_ + (90 if _x > 0 else -90)), y=AUTO["pod"] + NIVO.get(_so, 0), auto=_sj)
# Ormari koji se otvaraju. stoji: gdje stoji ko otvara (x, z, ugao); kutija: mjesto na polici gdje se nesto ostavi;
# krila: (dio kuce, sarka x z, ugao kad je otvoreno u radijanima, rucka x y z, koja ruka)
ORMARI = {
    "ormaric": dict(soba="kupatilo", stoji=(6.0, .80, 180), kutija=(5.985, 1.362, .170), krila=[("krilo_ormaric_1", 5.735, .250, -1.55, (5.957, 1.455, .285), "l"), ("krilo_ormaric_2", 6.235, .250, 1.75, (6.013, 1.455, .285), "r")]),
    "ormar": dict(soba="spavaca", stoji=(10.05, 4.17, 0), kutija=(10.30, 1.154, 4.735), krila=[("krilo_ormar_1", 10.687, 4.585, -1.85, (10.155, 1.11, 4.55), "l")]),
    "stari_ormar": dict(soba="koliba", stoji=(17.50, 10.05, 90), kutija=(18.16, 1.094, 9.84), krila=[("krilo_stari_1", 18.02, 9.106, -1.60, (18.00, .95, 9.97), "l"), ("krilo_stari_2", 18.02, 10.885, 1.60, (17.88, .88, 10.08), "r")]),
}
# stvari koje lik zaobilazi: x0, z0, x1, z1, visina (kamera ih gleda kao zaklon)
PREPREKE = [
    (0, 0, 1.64, .62, .92), (1.68, 0, 2.57, .66, .92), (2.6, 0, 3.26, .68, 1.82), (3.58, .88, 4.82, 1.64, .77), (3.63, .34, 4.09, .84, .9), (4.31, .34, 4.77, .84, .9), (3.63, 1.7, 4.09, 2.18, .9), (4.31, 1.7, 4.77, 2.18, .9),
    (5.18, 2.15, 5.6, 3.45, 1.2), (0, 2.6, 1.0, 4.2, .85), (0, 4.2, 2.8, 5.2, .85), (1.42, 3.02, 2.32, 3.6, .42), (0, 1.2, .42, 2.3, .95), (4.95, 4.68, 5.5, 5.2, 1.2),
    (7.62, 2.45, 8.0, 3.45, .9), (5.72, 2.5, 5.98, 3.5, 1.9),
    (5.72, 0, 6.34, .62, .87), (5.72, 0, 6.25, .30, 1.95), (6.36, 0, 6.76, .68, .8), (7.08, 0, 8.0, .92, 2.05), (5.72, 1.1, 6.18, 1.8, .9), (7.55, 1.85, 7.98, 2.25, .55),
    (8.5, 0, 10.2, 2.12, .6), (8.14, 0, 8.52, .46, .55), (10.2, 0, 10.6, .46, .55), (11.6, 0, 12.6, 2.05, .55), (11.6, 3.15, 12.6, 5.2, .55), (8.9, 4.58, 10.72, 5.2, 2.15),
    (8.75, 5.45, 10.2, 6.15, .85), (15.93, 8.6, 17.3, 9.15, .9), (17.82, 9.05, 18.8, 10.95, 1.9), (16.75, 10.8, 17.25, 11.3, .85), (18.9, 8.4, 19.7, 11.6, 1.3), (16.25, 11.70, 17.55, 12.20, .47), (2.1, 9.7, 2.7, 10.3, 2),
    (4.95, 7.0, 5.05, 7.11, 2.4), (8.94, 7.0, 9.06, 7.11, 2.4), (-2.8, 13.98, -2.4, 14.38, 2), (20.63, 14.42, 20.97, 14.77, 2),      # stubovi ispred kuce, stabla
    # bolnica: kreveti, ormarici, stolica, lavabo; sto, stolice, lezaj, ormar; cekaonica i pult; balkon; klupa
    (31.1, 0, 32.05, 2.12, .60), (33.6, 0, 34.55, 2.12, .60), (32.08, 0, 32.5, .42, .75), (33.15, 0, 33.57, .42, .75), (30.27, .78, 30.76, 1.26, .85), (34.85, 2.45, 35.2, 3.05, .9),
    (36.2, .95, 37.7, 1.62, .76), (36.14, 1.22, 36.62, 1.66, 1.27), (36.84, 1.02, 37.22, 1.42, 1.03), (36.7, .26, 37.2, .72, .95), (36.71, 1.90, 37.19, 2.36, .85), (37.44, 1.90, 37.92, 2.36, .85), (38.52, .55, 39.2, 2.5, .66), (35.32, .35, 35.72, 1.55, 1.85), (38.55, 0, 39.2, .45, .85),
    (31.45, 5.1, 33.2, 5.62, .82), (35.6, 5.1, 36.8, 5.62, .82), (40.45, 3.95, 41.0, 5.45, 1.08), (40.5, 4.0, 40.95, 4.35, 1.4), (40.5, 5.05, 40.95, 5.4, 1.4),
    (28.98, .38, 29.46, .86, .85), (40.95, 6.35, 42.5, 6.9, .85), (28.22, -.1, 28.32, 3.6, 1.05),
    # prodavnica: police uz zid, frizider, srednja polica, voce, kasa, polica iza kase
    (50, 0, 57.6, .48, 2.0), (50, .75, 50.62, 2.75, 2.0), (51.6, 2.35, 54.3, 3.15, 1.55), (50.6, 5.05, 53.7, 5.95, .9), (56.12, 2.7, 56.86, 4.95, .98), (56.2, 3.0, 56.8, 3.5, 1.45), (57.72, 2.2, 58, 5.3, 2.0),
    # bakina kuhinja i dvoriste
    (93.46, 0, 94.8, .70, .90), (94.40, .70, 94.8, 1.95, .45), (90.0, 0, 91.45, .76, 1.88), (91.05, 0, 93.12, .64, .92), (91.70, 2.22, 93.0, 3.02, .77), (91.78, 1.70, 92.24, 2.18, .9), (92.46, 1.70, 92.92, 2.18, .9), (91.78, 3.06, 92.24, 3.54, .9), (92.46, 3.06, 92.92, 3.54, .9), (90.0, 2.0, 90.80, 3.90, .82),
    (90.42, 4.65, 92.18, 5.2, .82), (89.52, 5.92, 89.68, 6.08, 2.6), (92.62, 5.92, 92.78, 6.08, 2.6), (95.22, 5.92, 95.38, 6.08, 2.6), (89.9, 5.75, 90.3, 6.2, .42), (92.0, 5.75, 92.4, 6.2, .42), (85.0, 8.2, 85.4, 8.6, 2), (102.0, 9.2, 102.4, 9.6, 2), (82, 12.4, 93.2, 12.6, .95), (94.5, 12.4, 104, 12.6, .95),
]
PREPREKE += GR.prepreke() + ZP.PREPREKE + LP.PREPREKE
AUTO_PREPREKA = {so: (x - (AUTO["d"] if ry else AUTO["s"]) / 2, z - (AUTO["s"] if ry else AUTO["d"]) / 2, x + (AUTO["d"] if ry else AUTO["s"]) / 2, z + (AUTO["s"] if ry else AUTO["d"]) / 2, 1.45) for so, (x, z, ry) in AUTO["stoji"].items() if so != "auto"}      # vazi samo dok je auto tu
# Vozilo hitne: gdje stoji (sredina, visina puta, ugao), i kud se u njega ulazi. Vrata su mu sa desne strane, ka dvoristu.
HITNA = {"baka_dvor": dict(mj=(94.22, -.13, 14.92, -90), vrata=(94.0, 13.42), unutra=(94.0, 14.62))}
AUTO_PREPREKA.update({so: (h["mj"][0] - 3.05, h["mj"][2] - 1.0, h["mj"][0] + 3.05, h["mj"][2] + 1.0, 2.5) for so, h in HITNA.items()})
ZIDOVI = []                                 # popunjava se ispod: (x0,z0,x1,z1) puni dijelovi zidova


def _zid(osa, na, deb, a, b):
    rupe = sorted((v["a"], v["b"]) for v in VRATA.values() if v["osa"] == osa and abs(v["na"] - na) < .02 and v["a"] >= a and v["b"] <= b)
    p = a
    for c, d in rupe + [(b, b)]:
        if c > p: ZIDOVI.append((p, na, c, na + deb) if osa == "z" else (na, p, na + deb, c))
        p = d


_zid("z", -.25, .25, -.25, 12.85); _zid("z", 5.2, .25, -.25, 12.85); _zid("x", -.25, .25, -.25, 5.45); _zid("x", 12.6, .25, -.25, 5.45)
_zid("x", 5.6, .12, 0, 5.2); _zid("x", 8.0, .12, 0, 5.2); _zid("z", 2.28, .12, 5.72, 8.0)
_zid("z", -.25, .25, 29.75, 42.25); _zid("z", 5.8, .25, 29.75, 42.25); _zid("x", 29.75, .25, -.25, 6.05); _zid("x", 42.0, .25, -.25, 6.05); _zid("x", 35.2, .12, 0, 3.5); _zid("x", 39.2, .12, 0, 3.5); _zid("z", 3.5, .12, 30, 42)
_zid("z", -.25, .25, 49.75, 58.25); _zid("z", 6.0, .25, 49.75, 58.25); _zid("x", 49.75, .25, -.25, 6.25); _zid("x", 58.0, .25, -.25, 6.25)
_zid("z", -.25, .25, 89.75, 95.05); _zid("z", 4.4, .25, 86.6, 95.05); _zid("x", 89.75, .25, -.25, 4.65); _zid("x", 94.8, .25, -.25, 4.65)
_zid("z", 8.5, .1, 15.5, 18.9); _zid("z", 11.6, .1, 15.5, 18.9); _zid("x", 15.5, .1, 8.5, 11.7); _zid("x", 18.8, .1, 8.5, 11.7)
_SV = {**VRATA, **ZP.LIFT, **{f'ulaz_{k}': {**VRATA[f'ulaz_{k}'], 'b': P['vrata'] + 1.0} for k, P in ZP.ULAZ.items()}, **{q['soba']: {**VRATA[q['soba']], 'b': q['v'] + q['pol']} for q in LP.LOKALI.values()}}          # ulazna vrata imaju dva krila
VRATA_M, VRATA = VRATA, _SV
for _q in ZP.ZID + LP.ZID: _zid(*_q)
VRATA = VRATA_M

if __name__ == "__main__":
    import json, os
    json.dump(dict(sobe={**SOBE, **ZP.KABINE}, vrata=_SV, prozori=PROZORI, mjesta=MJESTA, ormari={**ORMARI, **ZP.ORMARI, **LP.ORMARI}, prepreke=PREPREKE, zidovi=ZIDOVI, vis=VIS, paket=PAKET, vani=VANI, nivo=NIVO, auto=AUTO, ograda=GR.ograda() + ZP.OGRADA + LP.OGRADA, rampe=ZP.RAMPE, pogled={**ZP.POGLED, **LP.POGLED}, lokali={k: {**q, "lampe": {n: LP.LAMPE[n][0] for n in LP.SOBE if n.startswith(q["soba"])}, "dnevno": {n: LP.DNEVNO[n] for n in LP.SOBE if n.startswith(q["soba"])}} for k, q in LP.LOKALI.items()}, ulazi={k: dict(xm=P['xm'], zl=P['zl'], zb=P['zb'], dig=P['dig'], u=P['vrata'], sx=P['sx']) for k, P in ZP.ULAZ.items()}, spratovi={k: dict(xm=P['xm'], zl=P['zl'], zb=P['zb'], zs=P['zs'], sx=P['sx'], spratova=P['spratova'], prvi=P['prvi'], dig=P['dig'], stanova=len(P['vrata'])) for k, P in ZP.SPRAT.items()}, stanovi=SP.za_igru(), zgrade=GR.ZGRADE, lampe_ulice=[(x, GR.Z_LAMPA_S) for x in GR.LAMPE_S] + [(x, GR.Z_LAMPA_J) for x in GR.LAMPE_J]), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../svijet/mjesta.json"), "w"), ensure_ascii=False)
    print(len(MJESTA), "mjesta")
