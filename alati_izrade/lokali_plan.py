"""Raspored javnih prostora u koje se ulazi pravo sa trotoara (kafic, pa banka, prodavnice, fakulteti). Koriste ga mjesta.py (kretanje), lokali.py (model) i svjetlo.py.

Isto pravilo kao u zgrade_plan.py: svaki prostor stoji za sebe, daleko od ulice, i prednji zid mu gleda ka +z. Vrata i izlozi su na istim mjestima kao na fasadi,
pa se sa ulice kroz staklo vidi prava unutrasnjost, a iznutra prava ulica. Novi prostor se dodaje pozivom lokal(...), bez izmjena u igri.
"""
import json, math, os
import grad_plan as GR
FL, DEB = 120.0, .25                        # unutrasnja strana prednjeg zida i debljina zida
SOBE, PAKET, VRATA, PREPREKE, OGRADA, ZID, POGLED, PORTALI, ORMARI, LAMPE, LOKALI, VEL, IZLOZI, DNEVNO = {}, {}, {}, [], [], [], {}, {}, {}, {}, {}, {}, {}, {}


def lokal(ime, x0, dub, xs, izlozi=(), sir=1.0, krila=1, visina=3.15, jako=1.0, uvece=1.6):
    """ime: zgrada iz grad_plan.py. x0: gdje je u ovom prostoru lijevi kraj (gledano iznutra ka -x). dub: dubina glavne sobe. xs: sirina. izlozi: (od, do, dno, vrh) u koordinatama ulice."""
    st, a, b, h, _v, u, t = GR.ZGRADE[ime]; s = "lok_" + ime; na = GR.ZS if st == "s" else GR.ZJ
    lok = lambda x: x - a + x0 - .25 if st == "s" else b - x + x0 - .25                 # sa ulice u ovaj prostor
    v = lok(u); w = sir * krila / 2; SOBE[s] = (x0, FL - dub, x0 + xs, FL); PAKET[s] = s; VRATA[s] = dict(osa="z", na=FL, a=v - w, b=v + w if krila == 1 else v, deb=DEB, sarka="a", ka=-1, sobe=(s, s)); POGLED[s] = (ime, u, 0.0, v, FL + DEB)
    OGRADA.extend([(v - w - 1.2, FL + DEB, v - w, FL + 1), (v + w, FL + DEB, v + w + 1.2, FL + 1), (v - w, FL + .6, v + w, FL + 1)]);          # zadnja: iza praga nema puta, inace likovi obilaze zgradu spolja
    IZLOZI[ime] = [(*sorted((lok(c), lok(d))), y0, y1) for c, d, y0, y1 in izlozi]
    PORTALI[s] = [((c + d) / 2, (y0 + y1) / 2, FL + DEB + .02, d - c, y1 - y0, 1) for c, d, y0, y1 in IZLOZI[ime]] + [(v, 1.4, FL + DEB + .02, 2 * w, 2.6, 1)]; LOKALI[ime] = dict(u=u, v=v, pol=w, krila=krila, z=na, st=st, x=(a, b), dub=dub, vis=visina, soba=s, jako=jako, uvece=uvece)
    return s, v


def zidovi(*L): ZID.extend(L)


# ================= kafic =================
K, KV = lokal("kafic", 147.25, 7.0, 10.5, [(147.55, 151.65, .55, 2.75), (153.35, 157.45, .55, 2.75)], jako=1.22, uvece=1.2); K0, K1 = 147.25, 157.75
SOBE.update({K + "_kuh": (K0, 110.6, 152.60, 112.88), K + "_wc": (155.0, 110.6, K1, 112.88)}); PAKET.update({K + "_kuh": K, K + "_wc": K})
VRATA[K + "_kuh"] = dict(osa="z", na=112.88, a=147.62, b=148.47, deb=.12, sarka="a", ka=-1, sobe=(K + "_kuh", K)); VRATA[K + "_wc"] = dict(osa="z", na=112.88, a=155.75, b=156.55, deb=.12, sarka="b", ka=-1, sobe=(K + "_wc", K))
zidovi(("z", FL, DEB, K0 - .25, K1 + .25), ("z", 112.88, .12, K0 - .25, K1 + .25), ("x", K0 - .25, .25, 110.35, FL + .25), ("x", K1, .25, 110.35, FL + .25), ("z", 110.35, .25, K0 - .25, K1 + .25), ("x", 152.60, .12, 110.6, 112.88), ("x", 154.88, .12, 110.6, 112.88))
SANK = dict(x=(148.75, 153.15), z=(114.25, 114.90), vit=151.95, vis=1.08); K_BARSKE = [149.25, 149.98, 150.71, 151.44]; K_SEP = [115.05, 116.75, 118.45]; K_OKR = [(154.30, 116.05), (154.30, 118.70)]; K_PROZ = (150.75, 119.18)
PREPREKE += [(*SANK["x"][:1], SANK["z"][0], SANK["x"][1], SANK["z"][1], 1.3), (152.55, 113.0, 153.15, 114.25, 1.1), (148.75, 113.0, 152.55, 113.44, 2.3),          # sank, bocni dio, police sa picem
             *[(x - .17, 115.13, x + .17, 115.47, .76) for x in K_BARSKE], (157.13, 114.15, K1, 119.35, 1.0), *[(156.28, z - .33, 156.98, z + .33, .75) for z in K_SEP], *[(155.60, z - .22, 156.06, z + .22, .9) for z in K_SEP],          # separe uz desni zid
             *[(x - .36, z - .36, x + .36, z + .36, .75) for x, z in K_OKR], *[(x - .22, z + s * .74 - .22, x + .22, z + s * .74 + .22, .9) for x, z in K_OKR for s in (-1, 1)], (K_PROZ[0] - .34, K_PROZ[1] - .34, K_PROZ[0] + .34, K_PROZ[1] + .34, .75), *[(K_PROZ[0] + s * .72 - .22, K_PROZ[1] - .22, K_PROZ[0] + s * .72 + .22, K_PROZ[1] + .22, .9) for s in (-1, 1)],
             (K0, 116.45, 148.12, 118.55, .85), (148.52, 117.0, 149.12, 118.1, .45), (149.55, 116.58, 150.32, 117.32, .95), (149.55, 117.72, 150.32, 118.46, .95), (K0, 115.10, 147.60, 116.15, 1.9),          # kauc, niski sto, dvije fotelje, polica sa knjigama
             (K0, 119.35, 147.75, 119.95, 1.0), (157.2, 119.45, K1, 120.0, 1.0), (153.62, 113.0, 154.32, 113.45, 1.9),          # biljke, vjesalica
             (K0, 110.6, 149.45, 111.22, .92), (149.55, 110.6, 150.2, 111.25, 1.8), (151.9, 110.6, 152.6, 112.2, 1.9), (150.35, 110.6, 151.75, 111.2, .92),          # kuhinja: radna ploca, frizider, polica, sudopera
             (156.95, 110.6, K1, 111.3, .8), (155.0, 110.85, 155.5, 111.45, .87)]          # wc: solja u uglu, lavabo lijevo
LAMPE.update({K: [(152.3, 2.55, 117.2, 42)] + [(x, 1.98, 114.62, 17) for x in (149.4, 150.6, 151.8)] + [(156.62, 1.72, z, 15) for z in K_SEP] + [(x, 1.82, z, 17) for x, z in K_OKR] + [(148.85, 1.90, 117.55, 22), (150.75, 1.90, 119.10, 13), (150.6, 2.48, 113.62, 11), (154.6, 2.4, 113.9, 14)], K + "_kuh": [(149.9, 2.5, 111.8, 38), (151.3, 1.4, 110.95, 5)], K + "_wc": [(156.4, 2.24, 111.8, 30), (155.12, 1.95, 111.15, 5)]})
VEL.update({K: 2048, K + "_kuh": 1024, K + "_wc": 1024}); DNEVNO.update({K: 3.6, K + "_kuh": 5, K + "_wc": 5})
ORMARI["kaf_frizider"] = dict(soba=K + "_kuh", mjesto="kaf_frizider", krila=[("krilo_kaf_frizider", 0, 0, -1.75)])


def _kafic(_s, M):
    M.update({"kaf_ulaz": _s(K, KV, 119.1, 0, 180, "ulaz u kafić", tip="stoji"), "kaf_sank": _s(K, 151.95, 115.45, 0, 180, "šank", tip="stoji", ruke=1.10), "kaf_kolaci": _s(K, 152.75, 115.45, 0, 180, "kolači", tip="stoji", ruke=1.10), "kaf_iza": _s(K, 151.2, 113.85, 0, 0, "iza šanka", tip="stoji", ruke=1.10),
              "kaf_masina": _s(K, 150.35, 113.90, 0, 180, "mašina za kafu", tip="stoji", ruke=1.05), "kaf_kasa": _s(K, 151.75, 113.85, 0, 0, "kasa", tip="stoji", ruke=1.10), "kaf_knjige": _s(K, 148.12, 115.62, 0, -90, "polica sa knjigama", tip="stoji", ruke=1.3),
              "kaf_kauc1": _s(K, 147.72, 117.05, .44, 90, "kauč u kafiću", naslon=1, prilaz=.5), "kaf_kauc2": _s(K, 147.72, 117.95, .44, 90, "kauč u kafiću, drugi kraj", naslon=1, prilaz=.5), "kaf_fotelja1": _s(K, 149.95, 116.95, .43, -90, "fotelja", naslon=1, prilaz=.6, sa=90), "kaf_fotelja2": _s(K, 149.95, 118.09, .43, -90, "druga fotelja", naslon=1, prilaz=.6, sa=-90),
              "kaf_prozor1": _s(K, K_PROZ[0] - .72, K_PROZ[1], .46, 90, "sto kod izloga", naslon=1, prilaz=.5, sa=90), "kaf_prozor2": _s(K, K_PROZ[0] + .72, K_PROZ[1], .46, -90, "sto kod izloga, preko puta", naslon=1, prilaz=.5, sa=-90)})
    for i, z in enumerate(K_SEP, 1): M[f"kaf_separe{i}a"] = _s(K, 157.36, z, .46, -90, "separe", naslon=1, prilaz=.5, sa=90); M[f"kaf_separe{i}b"] = _s(K, 155.83, z, .46, 90, "separe, preko puta", naslon=1, prilaz=.5, sa=180)
    for i, (x, z) in enumerate(K_OKR, 1): M[f"kaf_sto{i}a"] = _s(K, x, z - .74, .46, 0, "sto u kafiću", naslon=1, prilaz=.5, sa=-90); M[f"kaf_sto{i}b"] = _s(K, x, z + .74, .46, 180, "sto u kafiću, preko puta", naslon=1, prilaz=.5, sa=90)
    M.update({"kaf_sudopera": _s(K + "_kuh", 151.05, 111.65, 0, 180, "sudopera u kuhinji", tip="stoji", ruke=.92), "kaf_radna": _s(K + "_kuh", 148.6, 111.65, 0, 180, "radna ploča", tip="stoji", ruke=.92), "kaf_frizider": _s(K + "_kuh", 149.88, 111.95, 0, 180, "frižider u kafiću", tip="stoji", ruke=1.1),
              "kaf_wc": _s(K + "_wc", 157.32, 111.05, .42, 0, "wc u kafiću", prilaz=.5), "kaf_lavabo": _s(K + "_wc", 155.98, 111.15, 0, -90, "lavabo u kafiću", tip="stoji", ruke=.92)})


# ================= banka =================
B_, BV = lokal("banka", 160.25, 8.0, 12.5, [(159.425, 160.775, .95, 3.40), (161.675, 163.025, .95, 3.40), (165.975, 167.325, .95, 3.40)], krila=2, visina=3.75, jako=.56); B0, B1 = 160.25, 172.75
zidovi(("z", FL, DEB, B0 - .25, B1 + .25), ("z", 111.75, .25, B0 - .25, B1 + .25), ("x", B0 - .25, .25, 111.75, FL + .25), ("x", B1, .25, 111.75, FL + .25))
B_SALT = [164.35, 166.60, 168.85]; B_SAV = [115.95, 118.15]; B_CEK = [116.05, 116.65, 117.25, 117.85]          # sredine saltera, stolova za savjete i sjedista za cekanje
PREPREKE += [(163.20, 114.30, 170.00, 115.02, 1.5), (163.20, 113.72, 170.00, 114.30, .78), (170.00, 114.60, B1, 114.68, 2.6), *[(x - .27, 113.02, x + .27, 113.52, 1.0) for x in B_SALT], (165.45, 111.95, 167.75, 112.42, 1.1), (170.55, 112.0, 172.45, 112.45, 2.1),          # salteri, staklena pregrada, stolice radnika, ormar, sef
             *[(161.42, z - .78, 162.10, z + .78, .76) for z in B_SAV], *[(160.68, z - .26, 161.18, z + .26, 1.0) for z in B_SAV], *[(162.42, z + s * .38 - .24, 162.88, z + s * .38 + .24, .9) for z in B_SAV for s in (-1, 1)], (160.25, 117.02, 162.10, 117.08, 1.5),
             *[(x - .12, 115.25, x + .12, 116.40, .95) for x in ((B_SALT[0] + B_SALT[1]) / 2, (B_SALT[1] + B_SALT[2]) / 2)], (172.12, 115.72, B1, 118.18, .9), (172.15, 118.45, B1, 119.05, 1.4), (172.2, 115.0, B1, 115.55, 1.5),
             (168.95, 118.05, 169.55, 118.65, 1.12), (170.78, 119.45, 171.62, FL, 1.9), (169.55, 119.62, 169.95, FL, 1.3), (160.25, 119.35, 160.95, FL, 1.5), (160.25, 112.0, 160.85, 114.2, 1.3)]
LAMPE[B_] = [(166.5, 3.30, 117.3, 46)] + [(x, 3.55, z, 20) for x in (162.1, 165.0, 168.0, 170.9) for z in (113.3, 116.3, 118.7)]; VEL[B_] = 2048; DNEVNO[B_] = 3.4


def _banka(_s, M):
    M.update({"ban_ulaz": _s(B_, BV, 119.0, 0, 180, "ulaz u banku", tip="stoji"), "ban_pult": _s(B_, 169.25, 117.65, 0, 0, "pult za popunjavanje", tip="stoji", ruke=1.12), "ban_bankomat": _s(B_, 171.2, 119.05, 0, 0, "bankomat u banci", tip="stoji", ruke=1.15), "ban_brojevi": _s(B_, 169.75, 119.15, 0, 0, "aparat za brojeve", tip="stoji", ruke=1.1)})
    for i, x in enumerate(B_SALT, 1): M[f"ban_salter{i}"] = _s(B_, x, 115.42, 0, 180, f"šalter {i}", tip="stoji", ruke=1.12); M[f"ban_radnik{i}"] = _s(B_, x, 113.27, .47, 0, f"iza šaltera {i}", naslon=1, prilaz=.5, sa=90)
    for i, z in enumerate(B_SAV, 1):
        M[f"ban_savjetnik{i}"] = _s(B_, 160.93, z, .47, 90, f"sto za kredit {i}, radnik", naslon=1, prilaz=.5, sa=180 if i == 1 else 0)
        for k, s in (("a", -.38), ("b", .38)): M[f"ban_klijent{i}{k}"] = _s(B_, 162.65, z + s, .46, -90, f"sto za kredit {i}", naslon=1, prilaz=.5, sa=90)
    for i, z in enumerate(B_CEK, 1): M[f"ban_cekanje{i}"] = _s(B_, 172.40, z, .45, -90, "čekaonica u banci", naslon=1, prilaz=.55)


# ================= namjestaj iz kataloga (komadi.py): isti spisak postavlja modele, prepreke i mjesta za sjedenje =================
KOM = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../svijet/namjestaj.json"))); OSNOVA = {"lampa3": (-.16, -.16, .16, .16), "biljka": (-.28, -.28, .28, .28)}


def tacka(x, z, ry, u, v): r = math.radians(ry); return x + u * math.cos(r) + v * math.sin(r), z + v * math.cos(r) - u * math.sin(r)


def _okvir(x, z, ry, a, b, c, d, vis): X, Z = zip(*[tacka(x, z, ry, u, v) for u in (a, c) for v in (b, d)]); return round(min(X), 3), round(min(Z), 3), round(max(X), 3), round(max(Z), 3), vis


def rasporedi(L):                                    # L: (oznaka, x, z, ry u stepenima, visina na kojoj stoji); sto stoji na necemu i tepisi nisu prepreka
    for k, x, z, ry, *y in L:
        if y and y[0] > 0 or KOM[k]["vrsta"] == "tepih": continue
        a, b, c, d = OSNOVA.get(k, KOM[k]["mjere"][:4]); vis = KOM[k]["mjere"][4]
        if k == "ugaona": [PREPREKE.append(_okvir(x, z, ry, *r, vis)) for r in ((-1.225, 0, 1.225, .92), (.52, .92, 1.225, 1.64))]; continue
        PREPREKE.append(_okvir(x, z, ry, a, b, c, d, vis))


def sjedista(_s, M, soba, pref, L, gdje, bez=(), sa={}):   # za svaki komad na kome se sjedi ili lezi: pref_oznaka1, pref_oznaka2 ...; sa: sa koje strane se prilazi
    br = {}
    for k, x, z, ry, *y in L:
        br[k] = br.get(k, 0) + 1; K_ = KOM[k]
        if y and y[0] > 0 or k in bez: continue
        t = pref + k + ("abcdefgh"[br[k] - 1] if sum(q[0] == k for q in L) > 1 else "")
        for i, (u, v, h) in enumerate(K_["sjedi"], 1):
            X, Z = tacka(x, z, ry, u, v); kr = K_["vrsta"] == "krevet"; M[f"{t}{i if len(K_['sjedi']) > 1 else ''}"] = _s(soba, round(X, 3), round(Z, 3), h, (ry + (90 if kr else 0) + 180) % 360 - 180, f"{K_['ime'].lower()} {gdje}" + (f", {i}. mesto" if i > 1 else ""), prilaz=.5 if kr or not K_["zid"] else .62, **({} if kr else dict(naslon=1)), **({"sa": sa[k]} if k in sa else {}))
        if K_["lezi"] and K_["vrsta"] == "krevet": u, v, h = K_["lezi"]; X, Z = tacka(x, z, ry, u, v); M[f"{t}_lezi"] = _s(soba, round(X, 3), round(Z, 3), h, ry, f"{K_['ime'].lower()} {gdje}, ležanje", tip="lezi", prilaz=.55, sa=t)


# ================= salon namestaja =================
N_, NV = lokal("namestaj", 175.25, 9.5, 11.5, [(144.45, 149.15, .32, 2.80), (150.85, 155.55, .32, 2.80)], visina=3.2, jako=.84); N0, N1, NZ_ = 175.25, 186.75, 110.5
zidovi(("z", FL, DEB, N0 - .25, N1 + .25), ("z", NZ_ - .25, .25, N0 - .25, N1 + .25), ("x", N0 - .25, .25, NZ_ - .25, FL + .25), ("x", N1, .25, NZ_ - .25, FL + .25))
N_POD = [(175.27, 180.13), (181.87, 186.73)]; N_PV = .30; N_PAN = [(114.20, N0, 178.50), (114.35, 183.70, N1)]; N_KASA = (184.60, 116.60, 185.20, 118.00)          # izlozbene platforme, pregrade, pult
N_KOM = [("ugaona", N0 + .02, 116.30, 90), ("tepih2", 177.25, 116.70, 90), ("niski2", 177.15, 116.75, 90), ("fotelja2", 179.05, 116.75, -90), ("lampa3", 175.60, 117.86, 35), ("biljka", 175.80, 114.68, 20),
         ("krevet3", N0 + .02, 112.25, 90), ("nocni2", N0 + .02, 110.93, 90), ("nocni2", N0 + .02, 113.57, 90), ("tepih1", 177.10, 112.25, 90), ("ormar2", 179.02, NZ_, 0), ("ogledalo", 178.0, 113.70, 180), ("ormar3", 181.45, NZ_, 0),
         ("polica3", 184.70, NZ_, 0), ("tepih3", 184.70, 112.75, 90), ("sto2", 184.70, 112.75, 0), ("stolica2", 184.30, 112.05, 0), ("stolica2", 185.10, 112.05, 0), ("stolica2", 184.30, 113.45, 180), ("stolica2", 185.10, 113.45, 180), ("komoda3", N1, 112.75, -90),
         ("radni2", 184.75, 114.41, 0), ("rstolica2", 184.75, 115.45, 180), ("polica2", 186.22, 114.41, 0), ("fotelja3", 180.00, 115.30, 90), ("niski3", 181.55, 115.30, 0), ("fotelja1", 183.05, 115.30, -90)]
N_IZL = [("lampa1", 175.75, 118.95, 0), ("fotelja1", 176.75, 118.62, 12), ("niski1", 177.78, 119.30, 0), ("fotelja1", 178.80, 118.62, -12), ("biljka", 179.62, 119.15, 70), ("tepih1", 184.20, 119.10, 90), ("kauc2", 184.20, 118.55, 0), ("lampa2", 182.50, 118.85, 20), ("komoda1", 186.05, 118.45, 0)]          # na platformama, gledaju ka ulici
rasporedi(N_KOM); PREPREKE += [(a, 118.25, b, FL, 2.0) for a, b in N_POD] + [(a, z - .05, b, z + .05, 2.3) for z, a, b in N_PAN] + [(*N_KASA, 1.05)]
LAMPE[N_] = [(181.2, 2.90, 113.9, 44), (176.9, 2.70, 116.6, 24), (177.4, 2.70, 112.4, 20), (180.4, 2.70, 112.1, 16), (184.70, 1.62, 112.75, 20), (184.6, 2.6, 115.7, 17), (185.2, 2.6, 117.4, 14), (177.8, 2.75, 119.0, 24), (184.2, 2.75, 119.0, 24), (175.47, 1.0, 110.93, 3), (175.47, 1.0, 113.57, 3)]; VEL[N_] = 2048; DNEVNO[N_] = 4.2


def _namestaj(_s, M):
    sjedista(_s, M, N_, "nam_", N_KOM, "u salonu", sa={"fotelja3": 90, "fotelja1": 90, "stolica2": 90, "rstolica2": 90})
    M.update({"nam_ulaz": _s(N_, NV, 119.0, 0, 180, "ulaz u salon nameštaja", tip="stoji"), "nam_kasa": _s(N_, 184.18, 117.3, 0, 90, "pult u salonu nameštaja", tip="stoji", ruke=1.08), "nam_iza": _s(N_, 185.62, 117.3, 0, -90, "iza pulta u salonu nameštaja", tip="stoji", ruke=1.08), "nam_ormar": _s(N_, 181.45, 111.75, 0, 180, "ormar u salonu", tip="stoji", ruke=1.1), "nam_ogledalo": _s(N_, 178.0, 113.0, 0, 0, "ogledalo u salonu", tip="stoji")})


# ================= prodavnica odjece =================
M_, MV = lokal("moda", 189.25, 8.5, 7.5, [(156.45, 161.55, .32, 2.80)], visina=3.3, jako=.74); M0, M1, MZ = 189.25, 196.75, 111.5
zidovi(("z", FL, DEB, M0 - .25, M1 + .25), ("z", MZ - .25, .25, M0 - .25, M1 + .25), ("x", M0 - .25, .25, MZ - .25, FL + .25), ("x", M1, .25, MZ - .25, FL + .25))
M_POD = (191.50, 196.73); M_KAB = (112.85,); M_KX = [M0, 190.35, 191.51, 192.67]; M_KASA = (193.60, 113.10, 195.60, 113.65); M_STO = (193.15, 116.90); M_STAL = (193.15, 115.10); M_KLU = (195.10, 117.05)          # izlog, prednji zid kabina, pregrade medju kabinama, pult, sto, stalak, klupa
for _i, (_a, _b) in enumerate(((M0, 190.35), (190.41, 191.51), (191.57, 192.67)), 1): VRATA[f"mod_kab{_i}"] = dict(osa="z", na=112.85, a=round((_a + _b) / 2 - .39, 3), b=round((_a + _b) / 2 + .39, 3), deb=.06, sarka="a", ka=1, sobe=(M_, M_))
_k = [M0] + [w for i in (1, 2, 3) for w in (VRATA[f"mod_kab{i}"]["a"], VRATA[f"mod_kab{i}"]["b"])] + [192.73]; M_FR = list(zip(_k[::2], _k[1::2]))          # puni dijelovi prednjeg zida kabina
zidovi(("z", 112.85, .06, M0, 192.73), *[("x", x, .06, MZ, 112.85) for x in M_KX[1:]])
PREPREKE += [(M_POD[0], 118.55, M_POD[1], FL, 2.1), (*M_KASA, 1.05), (194.6 - 1.17, MZ, 194.6 + 1.17, MZ + .46, .9), (M_STO[0] - .80, M_STO[1] - .40, M_STO[0] + .80, M_STO[1] + .40, .8), (M_STAL[0] - .78, M_STAL[1] - .26, M_STAL[0] + .78, M_STAL[1] + .26, 1.5), (M_KLU[0] - .24, M_KLU[1] - .33, M_KLU[0] + .24, M_KLU[1] + .33, .45),
             (M0, 113.88, 189.72, 117.85, 2.0), (196.28, 114.12, M1, 116.18, 2.0), (196.42, 116.36, M1, 118.24, 1.8), (196.05, 113.40, M1, 114.0, 1.3), *[(x, 111.80, x + .32, 112.44, .48) for x in (M0, 190.41, 191.57)]]
LAMPE[M_] = [(193.2, 2.95, 115.9, 34), (190.4, 2.7, 116.0, 17), (195.6, 2.7, 115.2, 15), (195.6, 2.7, 117.3, 13), (194.6, 2.6, 112.9, 15), (191.2, 2.75, 114.0, 12), (192.9, 2.85, 119.2, 17), (195.3, 2.85, 119.2, 17), *[(x, 2.05, 112.3, 13) for x in (189.9, 191.05, 192.2)]]; VEL[M_] = 2048; DNEVNO[M_] = 4.0


def _moda(_s, M):
    M.update({"mod_ulaz": _s(M_, MV, 119.0, 0, 180, "ulaz u prodavnicu odeće", tip="stoji"), "mod_kasa": _s(M_, 194.6, 114.05, 0, 180, "kasa u prodavnici odeće", tip="stoji", ruke=1.06), "mod_iza": _s(M_, 194.6, 112.70, 0, 0, "iza pulta u prodavnici odeće", tip="stoji", ruke=1.06), "mod_ogledalo": _s(M_, 190.15, 113.32, 0, -90, "veliko ogledalo", tip="stoji"),
              "mod_kaputi": _s(M_, 190.05, 114.55, 0, -90, "kaputi i jakne", tip="stoji", ruke=1.40), "mod_dzemperi": _s(M_, 190.05, 115.75, 0, -90, "složeni džemperi", tip="stoji", ruke=1.20), "mod_kosulje": _s(M_, 190.05, 117.05, 0, -90, "košulje", tip="stoji", ruke=1.40), "mod_majice": _s(M_, 195.95, 115.15, 0, 90, "majice i pantalone", tip="stoji", ruke=1.55), "mod_obuca": _s(M_, 196.08, 117.65, 0, 90, "obuća", tip="stoji", ruke=1.10),
              "mod_sto": _s(M_, 193.15, 116.20, 0, 0, "sto sa odećom", tip="stoji", ruke=.90), "mod_stalak": _s(M_, 193.15, 114.52, 0, 0, "stalak sa džemperima", tip="stoji", ruke=1.30), "mod_klupa": _s(M_, M_KLU[0] - .02, M_KLU[1], .44, 90, "tabure za probanje obuće", prilaz=.55)})
    for i, x in enumerate((189.80, 190.96, 192.12), 1): M[f"mod_kabina{i}"] = _s(M_, x + .10, 112.15, 0, 180, f"kabina {i}", tip="stoji"); M[f"mod_kabina{i}_klupa"] = _s(M_, x - .39, 112.12, .47, 90, f"klupica u kabini {i}", prilaz=.45)


# ================= prodavnica tehnike =================
T_, TV_ = lokal("tehnika", 199.25, 8.0, 7.5, [(166.45, 171.55, .32, 2.80)], visina=3.3, jako=.66); T0, T1, TZ = 199.25, 206.75, 112.0
zidovi(("z", FL, DEB, T0 - .25, T1 + .25), ("z", TZ - .25, .25, T0 - .25, T1 + .25), ("x", T0 - .25, .25, TZ - .25, FL + .25), ("x", T1, .25, TZ - .25, FL + .25))
T_POD = (199.27, 204.50); T_STO = (203.80, 116.20, 1.0, 1.90); T_KASA = (203.70, 113.30, 205.60, 113.85); T_KOM = [("kauc1", 202.35, 116.0, -90), ("niski1", 200.80, 116.0, 90)]
rasporedi(T_KOM); PREPREKE += [(T_POD[0], 118.60, T_POD[1], FL, 2.0), (T_STO[0] - .5, T_STO[1] - .95, T_STO[0] + .5, T_STO[1] + .95, .93), (*T_KASA, 1.05), (T0, 113.95, 199.66, 118.05, .8), (206.37, 114.0, T1, 118.25, 2.4), (199.30, TZ, 201.92, 112.66, 1.7), (203.30, TZ, 206.0, 112.35, 1.8), (202.35, 117.85, 202.9, 118.4, 1.1)]
LAMPE[T_] = [(203.0, 3.0, 115.3, 38), (200.6, 2.8, 113.3, 14), (204.7, 2.8, 113.2, 15), (205.7, 2.8, 116.4, 13), (201.0, 2.8, 116.6, 14), (203.8, 1.92, 116.2, 8), (201.9, 2.85, 119.3, 26)]; VEL[T_] = 2048; DNEVNO[T_] = 4.0


def _tehnika(_s, M):
    sjedista(_s, M, T_, "teh_", T_KOM, "u prodavnici tehnike"); M.update({"teh_ulaz": _s(T_, TV_, 119.0, 0, 180, "ulaz u prodavnicu tehnike", tip="stoji"), "teh_kasa": _s(T_, 204.65, 114.25, 0, 180, "kasa u prodavnici tehnike", tip="stoji", ruke=1.06), "teh_iza": _s(T_, 204.65, 112.85, 0, 0, "iza pulta u prodavnici tehnike", tip="stoji", ruke=1.06), "teh_tv": _s(T_, 200.40, 114.75, 0, -90, "televizori", tip="stoji", ruke=1.1),
              "teh_telefoni": _s(T_, 204.68, 115.75, 0, -90, "telefoni", tip="stoji", ruke=1.0), "teh_tableti": _s(T_, 204.68, 116.75, 0, -90, "tableti", tip="stoji", ruke=1.0), "teh_laptopi": _s(T_, 202.94, 116.20, 0, 90, "laptopovi", tip="stoji", ruke=1.0), "teh_slusalice": _s(T_, 206.0, 115.0, 0, 90, "slušalice i zvučnici", tip="stoji", ruke=1.15), "teh_bijela": _s(T_, 200.6, 113.05, 0, 180, "bela tehnika", tip="stoji", ruke=1.0)})


# ================= market =================
R_, RV = lokal("market", 209.25, 11.0, 11.5, [(217.5, 220.7, .35, 2.85), (220.9, 224.05, .35, 2.85), (226.75, 228.6, .35, 2.85)], krila=2, visina=3.4, jako=.46, uvece=2.3); R0, R1, RZ = 209.25, 220.75, 109.0
zidovi(("z", FL, DEB, R0 - .25, R1 + .25), ("z", RZ - .25, .25, R0 - .25, R1 + .25), ("x", R0 - .25, .25, RZ - .25, FL + .25), ("x", R1, .25, RZ - .25, FL + .25))
R_GX, R_GZ, R_GL = (212.0, 214.35, 216.70), 113.0, 4.2; R_KX, R_KZ = (212.65, 215.0), 117.35; R_HLJ = (219.0, 110.0, 219.55, 112.85); R_VOC = (116.0, 4.1)          # gondole, kase, pult za hljeb, voce
PREPREKE += [*[(x - .47, R_GZ - R_GL / 2 - .02, x + .47, R_GZ + R_GL / 2 + .02, 1.7) for x in R_GX], *[(x - .33, R_KZ - 1.07, x + .33, R_KZ + 1.07, .9) for x in R_KX], *[(x - .86, R_KZ + .02, x - .33, R_KZ + .58, 1.0) for x in R_KX], (210.55, RZ, 214.95, RZ + .74, 2.0), (215.25, RZ, 218.25, RZ + .74, 2.0), (R0, 110.80, R0 + .74, 115.0, 2.0),
             (*R_HLJ, 1.3), (220.40, 109.9, R1, 112.9, 2.0), (219.82, R_VOC[0] - R_VOC[1] / 2, R1, R_VOC[0] + R_VOC[1] / 2, 1.8), (219.30, 119.25, 219.80, 119.65, .8), (R0, 116.5, 209.66, 117.5, 1.3), (209.65, 118.50, 210.35, 119.60, 1.0)]
LAMPE[R_] = [(214.4, 3.1, 115.9, 44)] + [(x, 3.1, z, 22) for x in (210.9, 213.2, 215.5, 218.2) for z in (110.6, 113.4)] + [(219.6, 3.0, 116.0, 24), (217.6, 3.0, 118.2, 20), (211.6, 3.0, 117.6, 20)]; VEL[R_] = 2048; DNEVNO[R_] = 4.0


def _market(_s, M):
    M.update({"mar_ulaz": _s(R_, RV, 119.0, 0, 180, "ulaz u market", tip="stoji"), "mar_hleb": _s(R_, 218.55, 111.4, 0, 90, "hleb i pecivo", tip="stoji", ruke=1.0), "mar_hleb_iza": _s(R_, 219.95, 111.4, 0, -90, "iza pulta za hleb", tip="stoji", ruke=.95), "mar_voce": _s(R_, 219.40, 115.2, 0, 90, "voće", tip="stoji", ruke=.75), "mar_povrce": _s(R_, 219.40, 116.9, 0, 90, "povrće", tip="stoji", ruke=.75), "mar_mleko": _s(R_, 212.4, 110.15, 0, 180, "mleko i jogurt", tip="stoji", ruke=1.1),
              "mar_osvezenje": _s(R_, 216.7, 110.15, 0, 180, "frižider sa pićem", tip="stoji", ruke=1.1), "mar_smrznuto": _s(R_, 210.40, 112.9, 0, -90, "smrznuta hrana", tip="stoji", ruke=1.1), "mar_brasno": _s(R_, 211.15, 113.6, 0, 90, "brašno i testenina", tip="stoji", ruke=1.0), "mar_konzerve": _s(R_, 212.85, 113.6, 0, -90, "konzerve", tip="stoji", ruke=1.0), "mar_pice": _s(R_, 213.50, 112.4, 0, 90, "sokovi i voda", tip="stoji", ruke=1.0), "mar_slatko": _s(R_, 215.20, 113.6, 0, -90, "slatkiši", tip="stoji", ruke=1.0),
              "mar_hemija": _s(R_, 215.85, 112.4, 0, 90, "kućna hemija", tip="stoji", ruke=1.0), "mar_kafa": _s(R_, 217.55, 113.6, 0, -90, "kafa i čaj", tip="stoji", ruke=1.0), "mar_korpe": _s(R_, 219.0, 119.35, 0, 90, "korpe", tip="stoji", ruke=.8)})
    for i, x in enumerate(R_KX, 1): M[f"mar_kasa{i}"] = _s(R_, x + .62, R_KZ + .30, 0, -90, f"kasa {i} u marketu", tip="stoji", ruke=.95); M[f"mar_kasirka{i}"] = _s(R_, x - .58, R_KZ + .30, .47, 90, f"za kasom {i}", naslon=1, prilaz=.55, sa=90)


def mjesta(_s):
    M = {}; [f(_s, M) for f in (_kafic, _banka, _namestaj, _moda, _tehnika, _market)]; return M


# odakle se gleda na probnim slikama iz Blendera: (oko, kuda, ugao)
SLIKE = {R_: {"r1": ((217.6, 1.65, 119.7), (214.2, 1.1, 112.0), 88), "r2": ((213.2, 1.6, 115.3), (212.9, 1.1, 109.4), 82), "r3": ((217.7, 1.65, 114.4), (220.4, .8, 116.6), 84), "r4": ((217.9, 1.65, 113.6), (220.6, 1.0, 110.9), 80), "r5": ((217.4, 1.65, 116.2), (213.2, .9, 117.5), 82), "r6": ((213.17, 1.5, 113.2), (212.3, .95, 112.6), 80), "r7": ((214.0, 1.5, 122.8), (214.0, 1.2, 117.0), 84), "r8": ((210.9, 1.65, 115.6), (209.6, 1.1, 112.2), 84), "r9": ((215.55, 1.45, 113.0), (214.6, .9, 113.4), 70)}, T_: {"t1": ((205.3, 1.65, 119.7), (201.8, 1.1, 113.6), 88), "t2": ((203.0, 1.65, 114.2), (199.6, 1.3, 116.8), 82), "t3": ((203.0, 1.65, 117.9), (206.4, 1.1, 115.0), 84), "t4": ((203.4, 1.65, 114.9), (201.0, 1.0, 112.2), 82), "t5": ((205.6, 1.65, 115.0), (204.4, 1.1, 112.2), 84), "t6": ((202.0, 1.5, 122.6), (202.0, 1.1, 118.0), 80), "t7": ((205.0, 1.5, 116.9), (203.8, .95, 116.1), 62), "t8": ((200.2, 1.7, 113.4), (204.4, .9, 118.6), 86), "t9": ((205.4, 1.5, 116.2), (206.7, 1.1, 116.6), 75)}, M_: {"m1": ((190.7, 1.65, 119.7), (193.6, 1.05, 113.0), 88), "m2": ((192.0, 1.65, 114.2), (189.5, 1.2, 116.6), 82), "m3": ((194.3, 1.65, 114.4), (196.6, 1.1, 117.0), 82), "m4": ((192.0, 1.65, 118.2), (194.8, 1.1, 112.0), 80), "m5": ((191.4, 1.65, 115.6), (190.7, 1.0, 112.0), 84), "m6": ((194.0, 1.5, 122.6), (194.0, 1.15, 118.0), 80), "m7": ((191.05, 1.7, 112.75), (191.0, .9, 111.6), 88), "m8": ((195.6, 1.7, 114.2), (191.6, .9, 118.6), 86), "m9": ((193.4, 1.45, 121.3), (193.2, 1.35, 119.0), 55)}, N_: {"n1": ((181.0, 1.65, 119.7), (181.0, 1.15, 112.0), 88), "n2": ((180.0, 1.65, 114.4), (176.0, .7, 117.0), 80), "n3": ((180.2, 1.65, 113.9), (175.6, .7, 111.8), 80), "n4": ((182.6, 1.65, 114.4), (185.6, .7, 111.6), 80), "n5": ((182.9, 1.65, 117.9), (185.6, .8, 115.0), 82), "n6": ((181.2, 1.7, 112.2), (181.0, 1.0, 119.6), 95), "n7": ((184.2, 1.5, 122.6), (184.2, 1.0, 118.0), 80), "n8": ((177.8, 1.5, 122.6), (177.8, 1.0, 118.0), 80), "n9": ((182.2, 1.7, 114.0), (180.0, 1.0, 110.6), 85), "na": ((177.6, 1.45, 117.2), (178.8, .65, 118.9), 60), "nb": ((184.4, 1.45, 116.9), (183.1, .55, 115.2), 60)}, B_: {"b1": ((166.5, 1.65, 119.6), (166.5, 1.4, 113.0), 82), "b2": ((171.9, 1.7, 115.1), (162.0, 1.1, 118.4), 84), "b3": ((163.4, 1.65, 119.5), (171.5, 1.1, 115.4), 82), "b4": ((165.5, 1.6, 116.9), (164.3, 1.15, 114.4), 66), "b5": ((163.2, 1.6, 113.4), (170.6, 1.2, 113.6), 80), "b6": ((164.2, 1.6, 117.0), (161.2, .8, 117.0), 78), "b7": ((168.6, 1.6, 117.2), (172.4, .9, 118.4), 78), "b8": ((169.4, 1.7, 113.3), (171.7, 1.2, 112.1), 75), "b9": ((164.0, 1.7, 116.4), (170.6, 1.3, 119.8), 82)}, K: {"k1": ((152.4, 1.65, 119.7), (150.8, 1.05, 114.0), 82), "k2": ((153.4, 1.65, 114.0 + 1.4), (150.0, .9, 119.6), 85), "k3": ((148.0, 1.65, 119.6), (156.8, .9, 115.6), 80), "k4": ((157.2, 1.7, 113.5), (150.0, .9, 118.6), 82), "k5": ((151.9, 1.6, 115.9), (150.2, 1.3, 113.0), 72), "k6": ((149.0, 1.6, 119.3), (147.6, .8, 116.6), 78),
             "k7": ((152.9, 1.55, 116.6), (152.6, .9, 114.6), 62), "k8": ((154.9, 1.45, 117.4), (157.4, .75, 116.2), 72), "k9": ((151.6, 1.65, 112.6), (148.6, 1.0, 110.9), 85), "ka": ((155.3, 1.7, 112.6), (157.2, .7, 110.9), 85)}}
