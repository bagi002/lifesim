"""Raspored unutrasnjosti u gradu: ulazi i spratovi tri stambene zgrade i stanovi. Koriste ga mjesta.py (kretanje) i zgrade.py (model).

Svaki prostor stoji za sebe, daleko od ulice (z vece od 40), i prednji zid mu uvijek gleda ka +z. Kad je lik unutra, model ulice se pomjeri
tako da kroz prozor i vrata stoji tacno ona ulica koja se odatle i vidi, sa tog sprata (POGLED).
"""
import grad_plan as GR
FZ1, FZ2, FZ3 = 60.0, 80.0, 100.0           # unutrasnja strana prednjeg zida: ulazi, spratovi, stanovi
GAZ = .28                                   # dubina gazista; isto pise i u pogon/poza.js
# ulaz: x0, x1, stepeniste x0, x1, z gdje pocinju stepenice, visina do prvog sprata, visina plafona, broj stepenika u kraku, sredina ulaznih vrata
ULAZ = {"a": dict(x=(134.0, 138.6), sx=(136.0, 138.6), zs=55.2, dig=3.70, H=3.2, n=11, vrata=136.3, odm=1.15),
        "b": dict(x=(142.0, 149.0), sx=(142.0, 144.6), zs=55.0, dig=3.55, H=2.9, n=11, vrata=146.6, odm=1.20),
        "c": dict(x=(153.0, 157.3), sx=(154.7, 157.3), zs=54.8, dig=3.55, H=2.9, n=11, vrata=155.1, odm=1.20)}
# sprat: hodnik x0, x1, dubina, stepeniste x0, x1, visina sprata, stepenika u kraku, spratova, vrata stanova (zid, sredina)
SPRAT = {"a": dict(x=(134.0, 141.0), d=2.10, vis=2.78, sx=(136.2, 138.8), dig=3.05, n=9, odm=1.15, spratova=3, prvi=3.70, vrata=[("l", 78.95), ("p", 137.5), ("d", 78.95)]),
         "b": dict(x=(146.0, 157.0), d=2.00, vis=2.68, sx=(147.0, 149.6), dig=3.00, n=9, odm=1.20, spratova=4, prvi=3.55, vrata=[("l", 79.0), ("p", 148.9), ("p", 154.3), ("d", 79.0), ("z", 154.6)]),
         "c": dict(x=(162.0, 168.6), d=2.00, vis=2.52, sx=(164.0, 166.6), dig=2.75, n=8, odm=1.20, spratova=4, prvi=3.55, vrata=[("l", 79.0), ("p", 163.7), ("p", 166.9), ("d", 79.0)])}
SV = .90                                    # sirina vrata stana
SOBE, PAKET, VRATA, RAMPE, PREPREKE, OGRADA, ZID, POGLED, PORTALI = {}, {}, {}, [], [], [], [], {}, {}
LIFT, KABINE = {}, {}                       # klizna vrata lifta (kao i ostala vrata) i kabine iza njih; model ih ne koristi, samo kretanje


def krak(P): return (P["n"] - 1) * GAZ


for k, P in ULAZ.items():                   # ---- ulazi
    s = f"ulaz_{k}"; (x0, x1), (a, b), zs = P["x"], P["sx"], P["zs"]; zl = zs - krak(P); zb = zl - P["odm"]; P.update(zl=zl, zb=zb, xm=(a + b) / 2); m = P["xm"]; u = P["vrata"]
    SOBE[s] = (x0, zb, x1, FZ1); PAKET[s] = f"zgrada_{k}"; VRATA[s] = dict(osa="z", na=FZ1, a=u - 1.0, b=u, deb=.25, sarka="a", ka=-1, sobe=(s, s)); OGRADA += [(u - 2.2, FZ1 + .25, u - 1.0, FZ1 + 1), (u + 1.0, FZ1 + .25, u + 2.2, FZ1 + 1), (u - 1.0, FZ1 + .6, u + 1.0, FZ1 + 1)]
    ZID += [("z", FZ1, .25, x0 - .25, x1 + .25), ("z", zb - .25, .25, x0 - .25, x1 + .25), ("x", x0 - .25, .25, zb, FZ1), ("x", x1, .25, zb, FZ1)]
    y = P["dig"] / 2; RAMPE += [(m + .1, zl, b, zs, y, 0), (m, zb, b, zl, y, y)]                    # x0, z0, x1, z1, visina na z0, na z1
    PREPREKE.append((m - .06, zl + .02, m + .06, zs - .10, 1.0))
    st, za, zb_, h, v, vr, t = GR.ZGRADE[f"zgrada_{k}"]; POGLED[s] = (f"zgrada_{k}", vr, 0.0, u, FZ1 + .25); PORTALI.setdefault(PAKET[s], []).append((u, 1.35, FZ1 + .2, 1.9, 2.3, 1)); PORTALI[PAKET[s]].append((m, y + 1.6, zb - .12, 1.1, 1.3, -1))
B_, C_ = ULAZ["b"], ULAZ["c"]
OGRADA += [(142.0, B_["zl"] + .02, B_["xm"] - .02, 55.0), (C_["sx"][0], C_["zl"] + .02, C_["xm"] - .02, 54.8)]          # ostava ispod stepenica


def lift(s, x, z, osa, ime, deb=.12):
    """Kabina 1.2 x 1.3 iza otvora sirokog .98. osa z: gleda ka +z, osa x: gleda ka +x."""
    k = lambda a, c, b, d: (x + a, z + c, x + b, z + d) if osa == "z" else (x + c, z - b, x + d, z - a)
    LIFT[ime] = dict(osa=osa, na=(z if osa == "z" else x) - deb, a=(x if osa == "z" else z) - .49, b=(x if osa == "z" else z) + .49, deb=deb, sarka="a", ka=0, sobe=(s, s)); KABINE[s + "_kab"] = k(-.60, -1.55, .60, -.23); PAKET[s + "_kab"] = PAKET[s]
    PREPREKE.extend((*k(*q), 2.9) for q in ((-.75, -1.70, .75, -1.55), (-.75, -1.55, -.60, 0), (.60, -1.55, .75, 0), (-.60, -.24, -.49, 0), (.49, -.24, .60, 0)))


lift("ulaz_b", 147.0, 55.0, "z", "ulaz_b_lift"); lift("ulaz_c", 153.0, 56.4, "x", "ulaz_c_lift", .25)
ZID += [("z", 54.88, .12, 144.6, 149.25)]
PREPREKE += [(134.0, 56.6, 134.22, 58.3, 1.75), (136.05, 52.9, 137.1, 54.75, 1.05), (148.45, 56.0, 149.0, 57.9, .47), (142.0, 57.2, 142.45, 57.65, 1.2), (153.0, 57.9, 153.24, 59.3, 1.75), (156.9, 58.7, 157.3, 59.1, .9)]      # sanducici, bicikl, klupa, saksije

for k, P in SPRAT.items():                  # ---- spratovi
    s = f"sprat_{k}"; (x0, x1), (a, b) = P["x"], P["sx"]; zs = FZ2 - P["d"]; zl = zs - krak(P); zb = zl - P["odm"]; m = (a + b) / 2; P.update(zs=zs, zl=zl, zb=zb, xm=m); y = P["dig"] / 2
    SOBE[s] = (x0, zs, x1, FZ2); SOBE[s + "_st"] = (a, zb, b, zs - .13); PAKET[s] = PAKET[s + "_st"] = f"zgrada_{k}"
    RAMPE += [(a, zl, m - .1, zs, -y, 0), (a, zb, m, zl, -y, -y), (m + .1, zl, b, zs, y, 0), (m, zb, b, zl, y, y)]; PREPREKE.append((m - .06, zl + .02, m + .06, zs - .10, 2.9))
    for i, (w, c) in enumerate(P["vrata"], 1):
        q = dict(osa="z" if w in "pz" else "x", na={"p": FZ2, "z": zs - .12, "l": x0 - .12, "d": x1}[w], a=c - SV / 2, b=c + SV / 2, deb=.12, sarka="a", ka={"p": 1, "z": -1, "l": -1, "d": 1}[w], sobe=(s, s)); VRATA[f"{s}_{i}"] = q
        o = (q["a"] - .2, q["na"] + .12, q["b"] + .2, q["na"] + .7) if w == "p" else (q["a"] - .2, q["na"] - .6, q["b"] + .2, q["na"]) if w == "z" else (q["na"] - .6, q["a"] - .2, q["na"], q["b"] + .2) if w == "l" else (q["na"] + .12, q["a"] - .2, q["na"] + .7, q["b"] + .2); OGRADA.append(o)
    ZID += [("z", FZ2, .12, x0 - .12, x1 + .12), ("z", zs - .12, .12, x0 - .12, a), ("z", zs - .12, .12, b, x1 + .12), ("x", x0 - .12, .12, zs, FZ2), ("x", x1, .12, zs, FZ2), ("x", a - .12, .12, zb, zs), ("x", b, .12, zb, zs), ("z", zb - .25, .25, a - .12, b + .12)]
    [PORTALI.setdefault(f"zgrada_{k}", []).append((m, q_ + 1.6, zb - .12, 1.1, 1.2, -1)) for q_ in (y, -y)]

lift("sprat_b", 151.3, SPRAT["b"]["zs"], "z", "sprat_b_lift"); lift("sprat_c", 167.6, SPRAT["c"]["zs"], "z", "sprat_c_lift")
OGRADA = [o for o in OGRADA if o != (VRATA["sprat_a_2"]["a"] - .2, 80.12, VRATA["sprat_a_2"]["b"] + .2, 80.7)] + [(136.2, 80.12, 137.05, 80.7), (137.95, 80.12, 138.8, 80.7)]          # stan 5 je napravljen, pa se kroz ta vrata ulazi

# ---- stan_g1: garsonjera u staroj zgradi (A), drugi sprat, vrata do ulice
S1 = "stan_g1"; SOBE.update({"g1_soba": (134.0, 95.6, 139.4, 100.0), "g1_kuh": (136.22, 92.9, 139.4, 95.48), "g1_kup": (134.0, 92.9, 136.1, 95.48)}); PAKET.update({n: S1 for n in ("g1_soba", "g1_kuh", "g1_kup")})
VRATA["g1_ulaz"] = dict(osa="z", na=92.70, a=138.30, b=139.20, deb=.20, sarka="b", ka=1, sobe=("g1_kuh", "g1_kuh")); VRATA["g1_kup"] = dict(osa="x", na=136.10, a=93.95, b=94.75, deb=.12, sarka="a", ka=-1, sobe=("g1_kup", "g1_kuh"))
G1_PROZORI = [(134.75, 135.85, .82, 2.42), (137.55, 138.65, .82, 2.42)]; G1_OTVOR = (136.75, 138.95, 2.22)          # prolaz iz kuhinje u sobu
ZID += [("z", 100.0, .25, 133.75, 139.65), ("z", 92.70, .20, 133.75, 139.65), ("x", 133.75, .25, 92.7, 100.25), ("x", 139.4, .25, 92.7, 100.25), ("x", 136.10, .12, 92.9, 95.48), ("z", 95.48, .12, 133.75, G1_OTVOR[0]), ("z", 95.48, .12, G1_OTVOR[1], 139.65)]
OGRADA += [(137.6, 92.0, 138.30, 92.7), (139.20, 92.0, 139.9, 92.7)]; POGLED.update({n: ("zgrada_a", 134.33, 6.75, 135.31, 100.25) for n in ("g1_soba", "g1_kuh", "g1_kup")}); PORTALI[S1] = [((a + b) / 2, (c + d) / 2, 100.2, b - a, d - c, 1) for a, b, c, d in G1_PROZORI]
PREPREKE += [(134.0, 97.55, 134.98, 99.62, .55), (134.0, 97.08, 134.42, 97.50, .55), (134.0, 95.6, 134.62, 96.95, 2.12),          # krevet, nocni ormaric, ormar
             (138.75, 97.75, 139.4, 99.05, .76), (138.13, 98.15, 138.58, 98.62, .9),                       # radni sto uz desni zid, stolica
             (136.62, 97.12, 137.42, 97.92, .76), (136.80, 96.62, 137.24, 97.04, .9), (136.80, 98.0, 137.24, 98.42, .9), (139.08, 95.75, 139.4, 97.15, 1.9),      # stocic sa dvije stolice, polica za knjige
             (136.22, 92.9, 138.05, 93.52, .92), (136.22, 94.85, 136.86, 95.48, 1.72), (139.12, 94.45, 139.4, 95.35, 1.1),                         # kuhinja uz zadnji zid, frizider, cipelarnik
             (134.0, 92.9, 134.92, 93.80, 2.05), (134.0, 93.98, 134.52, 94.52, .85), (134.0, 94.78, 134.66, 95.22, .8), (135.35, 94.90, 135.95, 95.48, .87)]      # tus, lavabo, solja, ves masina

# sve sto se u zgradama i stanu otvara: soba, mjesto gdje lik stoji, krila i ugao (minus: sarka je lijevo kad se gleda spreda)
ORMARI = {"g1_ormar": dict(soba="g1_soba", mjesto="g1_ormar", krila=[("krilo_g1_ormar_1", 0, 0, -1.75), ("krilo_g1_ormar_2", 0, 0, 1.75)]), "g1_kuhinja": dict(soba="g1_kuh", mjesto="g1_sudopera", krila=[("krilo_g1_kuhinja_dole", 0, 0, -1.65)]),
          "g1_frizider": dict(soba="g1_kuh", mjesto="g1_frizider", krila=[("krilo_g1_frizider", 0, 0, -1.75)]), "g1_tus": dict(soba="g1_kup", mjesto="g1_tus", krila=[("krilo_g1_tus", 0, 0, -1.35)]), "g1_ves": dict(soba="g1_kup", mjesto="g1_ves", krila=[("krilo_g1_ves", 0, 0, -2.0)])}
ORMARI.update({f"san_{k}_{i}": dict(soba=f"ulaz_{k}", mjesto=f"ulaz_{k}_sanducici", krila=[(f"krilo_san_{k}_{i}", 0, 0, -1.9)]) for k, n in (("a", 9), ("b", 20), ("c", 16)) for i in range(1, n + 1)})


def mjesta(_s):
    M = {}
    for k, P in ULAZ.items():
        s = f"ulaz_{k}"; b = P["sx"][1]; m = P["xm"]; M[f"{s}_vrata"] = _s(s, P["vrata"] - .5, FZ1 - .75, 0, 180, "ulaz u zgradu", tip="stoji"); M[f"{s}_step"] = _s(s, (m + b) / 2 + .05, P["zs"] + .55, 0, 180, "ispod stepenica", tip="stoji")
        M[f"{s}_odm"] = _s(s, (m + b) / 2 + .05, P["zl"] - .45, 0, 180, "odmorište", tip="stoji")
    M["ulaz_a_sanducici"] = _s("ulaz_a", 134.85, 57.45, 0, -90, "sandučići", tip="stoji", ruke=1.35); M["ulaz_b_sanducici"] = _s("ulaz_b", 142.75, 58.75, 0, -90, "sandučići", tip="stoji", ruke=1.35); M["ulaz_c_sanducici"] = _s("ulaz_c", 153.85, 58.6, 0, -90, "sandučići", tip="stoji", ruke=1.35)
    M["ulaz_b_klupa"] = _s("ulaz_b", 148.72, 56.55, .45, -90, "klupa u ulazu", prilaz=.55); M["ulaz_b_klupa2"] = _s("ulaz_b", 148.72, 57.35, .45, -90, "drugi kraj klupe", prilaz=.55); M["ulaz_b_lift"] = _s("ulaz_b", 147.0, 55.7, 0, 180, "lift", tip="stoji"); M["ulaz_c_lift"] = _s("ulaz_c", 153.75, 56.4, 0, -90, "lift", tip="stoji")
    for k, P in SPRAT.items():
        s = f"sprat_{k}"; (a, b), m = P["sx"], P["xm"]; M[f"{s}_dolje"] = _s(s + "_st", (a + m) / 2 - .05, P["zl"] - .45, 0, 0, "odmorište", tip="stoji"); M[f"{s}_gore"] = _s(s + "_st", (m + b) / 2 + .05, P["zl"] - .45, 0, 0, "odmorište iznad", tip="stoji")
        M[f"{s}_sredina"] = _s(s, (a + m) / 2, P["zs"] + .75, 0, 0, "hodnik", tip="stoji")
        for i, (w, c) in enumerate(P["vrata"], 1): M[f"{s}_v{i}"] = _s(s, *{"p": (c, FZ2 - .72), "z": (c, P["zs"] + .72), "l": (P["x"][0] + .72, c), "d": (P["x"][1] - .72, c)}[w], 0, {"p": 0, "z": 180, "l": -90, "d": 90}[w], f"stan {i}", tip="stoji")
    M["sprat_b_lift"] = _s("sprat_b", 151.3, 78.7, 0, 180, "lift", tip="stoji"); M["sprat_c_lift"] = _s("sprat_c", 167.6, 78.7, 0, 180, "lift", tip="stoji")
    g = "g1_soba"
    M.update({"g1_ulaz": _s("g1_kuh", 138.75, 93.55, 0, 0, "ulazna vrata", tip="stoji"), "g1_krevet": _s(g, 134.83, 98.75, .46, 90, "krevet", prilaz=.55), "g1_krevet_lezi": _s(g, 134.50, 98.57, .46, 0, "leži na krevetu", tip="lezi", sa="g1_krevet"),
              "g1_stolica": _s(g, 138.36, 98.40, .46, 90, "radni sto", naslon=1, prilaz=.5, sa=0), "g1_sto1": _s(g, 137.02, 96.86, .46, 0, "sto", naslon=1, prilaz=.5, sa=-90), "g1_sto2": _s(g, 137.02, 98.18, .46, 180, "drugo mjesto za stolom", naslon=1, prilaz=.5, sa=-90),
              "g1_prozor": _s(g, 135.75, 99.35, 0, 0, "prozor", tip="stoji"), "g1_prozor2": _s(g, 137.95, 99.35, 0, 0, "drugi prozor", tip="stoji"), "g1_ormar": _s(g, 135.10, 96.28, 0, -90, "ormar", tip="stoji", ruke=1.2), "g1_polica": _s(g, 138.62, 96.45, 0, 90, "polica sa knjigama", tip="stoji", ruke=1.2), "g1_sredina": _s(g, 135.75, 97.6, 0, 0, "sredina sobe", tip="stoji"),
              "g1_sudopera": _s("g1_kuh", 136.72, 93.95, 0, 180, "sudopera", tip="stoji", ruke=.92), "g1_sporet": _s("g1_kuh", 137.72, 93.95, 0, 180, "šporet", tip="stoji", ruke=.92), "g1_frizider": _s("g1_kuh", 137.35, 95.12, 0, -90, "frižider", tip="stoji", ruke=1.1), "g1_cipele": _s("g1_kuh", 138.65, 94.9, 0, 90, "vješalica", tip="stoji", ruke=1.5),
              "g1_wc": _s("g1_kup", 134.42, 95.0, .42, 90, "wc šolja", prilaz=.5), "g1_lavabo": _s("g1_kup", 135.0, 94.25, 0, -90, "lavabo", tip="stoji", ruke=.92), "g1_tus": _s("g1_kup", 134.5, 93.35, 0, 0, "tuš", tip="stoji", unutra=1), "g1_ves": _s("g1_kup", 135.55, 94.40, 0, 0, "veš mašina", tip="stoji", ruke=.9)})
    return M
