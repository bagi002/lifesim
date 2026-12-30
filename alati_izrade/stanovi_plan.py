"""Raspored stanova. Prvi stan (g1) je u zgrade_plan.py, a svaki sljedeci je ovdje. Koriste ga mjesta.py (kretanje), stanovi.py (model), svjetlo.py i igra (js/prostor.js, preko mjesta.json).

Svaki stan stoji za sebe na slobodnom mjestu, prednji zid mu je na z=100 i gleda ka ulici. stan(...) kaze u kojoj je zgradi, na kom spratu, koja su mu vrata u hodniku
i koji je to prozor na fasadi, pa igra sama spoji hodnik, stan i pogled na pravu ulicu. Namjestaj je iz kataloga (komadi.py): isti spisak postavlja modele, prepreke i mjesta za sjedenje.
"""
import zgrade_plan as ZP, grad_plan as GR
from lokali_plan import SOBE, PAKET, VRATA, PREPREKE, OGRADA, ZID, POGLED, PORTALI, ORMARI, LAMPE, VEL, DNEVNO, SLIKE, rasporedi, sjedista
GOTOVI = ("g2",)                           # stanovi koji imaju model
VANI = {}                                   # balkoni i lodje na koje se izlazi
FP, NAP = 100.0, 92.70                      # unutrasnja strana prednjeg zida, i strana ulaznog zida koja gleda u hodnik
STANOVI = {"g1": dict(k="a", sprat=2, vrata=2, hod=(137.5, 80.0), st=(138.75, NAP), lazni=(133.70, 7.45, 4.2, 137.8, 9.30, 6.247))}


def stan(ime, k, sprat, vrata, x, ulica, model, prozori, sobe, lazni, jako=1.0, uvece=1.25):
    """k, sprat, vrata: zgrada, sprat i redni broj vrata u hodniku. x: sredina ulaznih vrata u stanu. ulica, model: ista tacka na fasadi i u stanu. prozori: (od, do, dno, vrh) u stanu. lazni: dio ulice (x od, y od, x do, y do) iza kog je do sada bila lazna soba."""
    P = ZP.SPRAT[k]; y = P["prvi"] + (sprat - 1) * P["dig"]; p = "stan_" + ime; SOBE.update({f"{ime}_{n}": b for n, b in sobe.items()}); PAKET.update({f"{ime}_{n}": p for n in sobe}); strana, c = P["vrata"][vrata - 1]; assert strana == "p", "za sada samo vrata u prednjem zidu hodnika"
    POGLED.update({f"{ime}_{n}": ("zgrada_" + k, ulica, y, model, FP + .25) for n in sobe}); PORTALI[p] = [((a + b) / 2, (c_ + d) / 2, FP + .2, b - a, d - c_, 1) for a, b, c_, d in prozori]
    VRATA[f"{ime}_ulaz"] = dict(osa="z", na=NAP, a=x - .45, b=x + .45, deb=.20, sarka="a", ka=1, sobe=(f"{ime}_kuh", f"{ime}_kuh")); OGRADA.extend([(x - 1.15, NAP - .7, x - .45, NAP), (x + .45, NAP - .7, x + 1.15, NAP)])
    o = (c - .65, 80.12, c + .65, 80.7); ZP.OGRADA.remove(next(q for q in ZP.OGRADA if all(abs(u - v) < .01 for u, v in zip(q, o)))); ZP.OGRADA.extend([(c - 1.3, 80.12, c - .45, 80.7), (c + .45, 80.12, c + 1.3, 80.7)])          # kroz ova vrata se sada ulazi
    STANOVI[ime] = dict(k=k, sprat=sprat, vrata=vrata, hod=(c, 80.0), st=(x, NAP), lazni=(lazni[0], lazni[1], 4.2, lazni[2], lazni[3], 6.247), y=y, jako=jako, uvece=uvece)


def za_igru():                              # ide u mjesta.json
    return {i: {**{a: b for a, b in q.items() if a != "vrata"}, "vrata": f"sprat_{q['k']}_{q['vrata']}", "ulaz": f"{i}_ulaz", "soba": f"{i}_soba", "kuh": f"{i}_kuh", "paket": "stan_" + i, "lampe": {n: LAMPE[n][0] for n in SOBE if n.startswith(i + "_")}, "dnevno": {n: DNEVNO[n] for n in SOBE if n.startswith(i + "_")}} for i, q in STANOVI.items()}


# ================= g2: savremena garsonjera u novoj zgradi, drugi sprat, prozor iznad ulaza =================
G2_PROZORI = [(162.0, 163.5, .55, 2.45)]; G2_OTVOR = (162.34, 164.50, 2.36); G2_V = 2.62
stan("g2", "b", 2, 2, 162.85, 237.5, 162.75, G2_PROZORI, dict(soba=(160.0, 95.60, 165.2, FP), kuh=(162.22, 92.9, 165.2, 95.48), kup=(160.0, 92.9, 162.10, 95.48)), (236.30, 6.95, 238.70, 9.20))
VRATA["g2_kup"] = dict(osa="x", na=162.10, a=93.95, b=94.75, deb=.12, sarka="a", ka=-1, sobe=("g2_kup", "g2_kuh"))
ZID.extend([("z", FP, .25, 159.75, 165.45), ("z", NAP, .20, 159.75, 165.45), ("x", 159.75, .25, NAP, FP + .25), ("x", 165.2, .25, NAP, FP + .25), ("x", 162.10, .12, 92.9, 95.48), ("z", 95.48, .12, 159.75, G2_OTVOR[0]), ("z", 95.48, .12, G2_OTVOR[1], 165.45)])
G2_KOM = [("krevet2", 160.98, 95.60, 0), ("nocni2", 162.00, 95.60, 0), ("ormar2", 160.0, 98.75, 90), ("kauc2", 165.2, 98.87, -90), ("tepih2", 163.32, 98.87, 90), ("niski3", 163.20, 98.87, 0), ("sto1", 164.78, 96.62, 0), ("stolica3", 164.78, 96.04, 0), ("stolica3", 164.78, 97.20, 180), ("biljka", 163.93, 99.66, 30)]
G2_LET = (162.0, 98.32, 99.88); G2_TV = (162.02, 98.40, 162.34, 99.80)          # pregrada od letvica (x, od, do) i polica ispod televizora
rasporedi(G2_KOM); PREPREKE.extend([(G2_LET[0] - .05, G2_LET[1], G2_LET[0] + .03, G2_LET[2], 2.3), (*G2_TV, .56), (164.62, 92.9, 165.2, 94.72, .92), (164.60, 94.72, 165.2, 95.36, 1.86), (163.50, 92.9, 164.40, 93.20, 1.1),
                                      (160.0, 92.9, 160.92, 93.80, 2.05), (160.0, 93.98, 160.52, 94.52, .85), (160.0, 94.78, 160.66, 95.22, .8), (161.35, 94.90, 161.95, 95.48, .87)])
ORMARI.update({"g2_kuhinja": dict(soba="g2_kuh", mjesto="g2_sudopera", krila=[("krilo_g2_kuhinja_dole", 0, 0, -1.65)]), "g2_frizider": dict(soba="g2_kuh", mjesto="g2_frizider", krila=[("krilo_g2_frizider", 0, 0, -1.75)]), "g2_tus": dict(soba="g2_kup", mjesto="g2_tus", krila=[("krilo_g2_tus", 0, 0, -1.35)]), "g2_ves": dict(soba="g2_kup", mjesto="g2_ves", krila=[("krilo_g2_ves", 0, 0, -2.0)])})
LAMPE.update({"g2_soba": [(163.32, 2.28, 98.30, 46), (164.70, 1.62, 96.62, 9), (162.00, .98, 95.80, 4)], "g2_kuh": [(163.30, 2.42, 94.20, 30), (164.90, 1.40, 93.50, 7)], "g2_kup": [(161.05, 2.42, 94.2, 24), (160.10, 1.92, 94.25, 5)]}); VEL.update(g2_soba=2048, g2_kuh=1024, g2_kup=1024); DNEVNO.update(g2_soba=4.2, g2_kuh=6.5, g2_kup=6)
SLIKE["stan_g2"] = {"g1": ((164.9, 1.65, 95.9), (160.9, .8, 99.0), 86), "g2": ((160.9, 1.65, 99.6), (164.6, .7, 96.2), 86), "g3": ((163.0, 1.6, 99.6), (163.3, 1.0, 94.5), 84), "g4": ((162.6, 1.6, 95.9), (164.9, .8, 99.6), 84), "g5": ((164.4, 1.5, 98.3), (161.3, 1.1, 99.2), 80), "k1": ((162.5, 1.65, 95.2), (164.9, 1.0, 93.4), 84), "k2": ((164.3, 1.65, 94.9), (162.6, 1.1, 93.0), 84), "b1": ((161.85, 1.75, 95.2), (160.3, .7, 93.4), 88), "b2": ((160.6, 1.75, 93.1), (161.4, .7, 95.4), 88)}


def _g2(_s, M):
    s, k, b = "g2_soba", "g2_kuh", "g2_kup"; sjedista(_s, M, s, "g2_", G2_KOM, "u garsonjeri", sa={"stolica3": -90})
    M.update({"g2_ulaz": _s(k, 162.85, 93.65, 0, 0, "ulazna vrata", tip="stoji"), "g2_prozor": _s(s, 162.75, 99.45, 0, 0, "prozor", tip="stoji"), "g2_ormar": _s(s, 161.30, 98.75, 0, -90, "klizni ormar", tip="stoji", ruke=1.2), "g2_sredina": _s(s, 163.10, 97.10, 0, 0, "sredina sobe", tip="stoji"), "g2_tv": _s(s, 162.72, 98.10, 0, -90, "televizor", tip="stoji"),
              "g2_sudopera": _s(k, 164.20, 93.42, 0, 90, "sudopera", tip="stoji", ruke=.92), "g2_sporet": _s(k, 164.20, 94.42, 0, 90, "šporet", tip="stoji", ruke=.92), "g2_frizider": _s(k, 164.02, 95.04, 0, 90, "frižider", tip="stoji", ruke=1.1), "g2_cipele": _s(k, 163.90, 93.62, 0, 180, "vješalica", tip="stoji", ruke=1.5),
              "g2_wc": _s(b, 160.42, 95.0, .42, 90, "wc šolja", prilaz=.5), "g2_lavabo": _s(b, 161.0, 94.25, 0, -90, "lavabo", tip="stoji", ruke=.92), "g2_tus": _s(b, 160.5, 93.35, 0, 0, "tuš", tip="stoji", unutra=1), "g2_ves": _s(b, 161.55, 94.40, 0, 0, "veš mašina", tip="stoji", ruke=.9)})


# ================= j2: jednosoban sa balkonom u novoj zgradi, treci sprat, desno od ulaza =================
# NACRT: raspored je smisljen, a model stan_j2() u stanovi.py jos nije napravljen. Kad bude, dodaj "j2" u GOTOVI (inace bi igra trazila model kog nema).
if "j2" in GOTOVI:
    J2_VRB = (171.05, 172.95, .0, 2.27); J2_PROZORI = [(173.6, 175.2, .75, 2.25)]; J2_OTVOR = (170.34, 172.95, 2.36); J2_V = 2.62
    stan("j2", "b", 3, 3, 173.50, 241.5, 172.0, J2_PROZORI + [J2_VRB], dict(soba=(170.0, 95.60, 173.25, FP), spav=(173.37, 95.60, 176.4, FP), kuh=(170.0, 92.9, 174.20, 95.48), kup=(174.32, 92.9, 176.4, 95.48), balkon=(170.90, FP + .25, 175.40, 101.50)), (240.45, 9.53, 244.80, 11.95))
    VANI["j2_balkon"] = SOBE["j2_balkon"]; OGRADA.extend([(170.70, 101.50, 175.60, 101.70), (170.70, FP + .25, 170.90, 101.70), (175.40, FP + .25, 175.60, 101.70)])
    VRATA.update({"j2_balkon": dict(osa="z", na=FP, a=172.03, b=172.93, deb=.25, sarka="b", ka=-1, sobe=("j2_soba", "j2_balkon")), "j2_kup": dict(osa="x", na=174.20, a=94.20, b=94.95, deb=.12, sarka="a", ka=1, sobe=("j2_kup", "j2_kuh")), "j2_spav": dict(osa="z", na=95.48, a=173.42, b=174.14, deb=.12, sarka="a", ka=1, sobe=("j2_spav", "j2_kuh"))})
    ZID.extend([("z", FP, .25, 169.75, 176.65), ("z", NAP, .20, 169.75, 176.65), ("x", 169.75, .25, NAP, FP + .25), ("x", 176.4, .25, NAP, FP + .25), ("x", 174.20, .12, 92.9, 95.48), ("x", 173.25, .12, 95.48, FP), ("z", 95.48, .12, 169.75, J2_OTVOR[0]), ("z", 95.48, .12, J2_OTVOR[1], 176.65)])
    J2_KOM = [("kauc3", 170.0, 97.20, 90), ("tepih1", 171.70, 97.20, 0), ("niski2", 171.78, 97.20, 90), ("komoda3", 173.25, 97.20, -90), ("sto1", 170.42, 99.20, 0), ("stolica2", 170.42, 98.57, 0), ("stolica2", 171.10, 99.20, -90)]
    J2_SPAV = [("krevet3", 176.4, 98.20, -90), ("nocni3", 176.4, 96.93, -90), ("nocni3", 176.4, 99.47, -90), ("tepih2", 174.85, 98.20, 90), ("ormar1", 175.42, 95.60, 0)]
    J2_BALK = (174.20, 100.90)                  # stocic na balkonu, sa dvije stolice
    rasporedi(J2_KOM + J2_SPAV); PREPREKE.extend([(170.0, 92.9, 172.26, 93.50, .92), (172.27, 92.9, 172.90, 93.54, 1.86), (173.96, 93.12, 174.20, 93.98, 1.1), (173.08, 98.38, 173.25, 98.86, 1.7),
                                                  (174.32, 92.9, 175.24, 93.80, 2.05), (175.84, 92.94, 176.4, 93.56, .87), (175.74, 93.88, 176.4, 94.32, .8), (175.88, 94.69, 176.4, 95.21, .85),
                                                  (173.92, 100.62, 174.48, 101.18, .74), (173.42, 100.70, 173.82, 101.10, .85), (174.58, 100.70, 174.98, 101.10, .85), (170.92, 101.08, 171.32, 101.48, .8)])
    ORMARI.update({"j2_ormar": dict(soba="j2_spav", mjesto="j2_ormar", krila=[("krilo_j2_ormar_1", 0, 0, -1.75), ("krilo_j2_ormar_2", 0, 0, 1.75)]), "j2_kuhinja": dict(soba="j2_kuh", mjesto="j2_sudopera", krila=[("krilo_j2_kuhinja_dole", 0, 0, -1.65)]), "j2_frizider": dict(soba="j2_kuh", mjesto="j2_frizider", krila=[("krilo_j2_frizider", 0, 0, -1.75)]), "j2_tus": dict(soba="j2_kup", mjesto="j2_tus", krila=[("krilo_j2_tus", 0, 0, -1.35)]), "j2_ves": dict(soba="j2_kup", mjesto="j2_ves", krila=[("krilo_j2_ves", 0, 0, -2.0)])})
    LAMPE.update({"j2_soba": [(171.70, 2.28, 97.60, 38), (170.50, 1.62, 99.15, 8)], "j2_spav": [(174.70, 2.28, 97.90, 36), (176.12, .95, 96.93, 4), (176.12, .95, 99.47, 4)], "j2_kuh": [(172.40, 2.42, 94.50, 32), (171.10, 1.40, 93.20, 7)], "j2_kup": [(175.36, 2.42, 94.2, 24), (176.30, 1.92, 94.95, 5)], "j2_balkon": [(173.27, 2.05, 100.42, 8)]})
    VEL.update(j2_soba=1024, j2_spav=1024, j2_kuh=1024, j2_kup=1024, j2_balkon=512); DNEVNO.update(j2_soba=4.0, j2_spav=4.2, j2_kuh=6.5, j2_kup=6)
    SLIKE["stan_j2"] = {"s1": ((172.9, 1.65, 95.8), (170.3, .8, 98.6), 86), "s2": ((170.4, 1.65, 99.7), (172.9, .8, 96.6), 86), "s3": ((171.0, 1.6, 95.8), (172.3, 1.1, 99.9), 84), "s4": ((172.4, 1.6, 99.7), (171.6, 1.0, 94.0), 84), "p1": ((173.6, 1.65, 95.9), (176.0, .7, 99.0), 88), "p2": ((173.7, 1.65, 99.7), (176.2, .9, 96.0), 86), "k1": ((173.9, 1.65, 95.3), (170.6, 1.0, 93.2), 84), "k2": ((170.3, 1.65, 95.2), (174.0, 1.1, 93.6), 84), "b1": ((174.6, 1.75, 95.2), (176.1, .7, 93.4), 88), "b2": ((175.9, 1.75, 93.1), (174.9, .7, 95.2), 88), "balkon": ((171.1, 1.6, 101.3), (174.6, .7, 100.6), 80)}


def _j2(_s, M):
    s, p, k, b, v = "j2_soba", "j2_spav", "j2_kuh", "j2_kup", "j2_balkon"; g = "u jednosobnom stanu"; sjedista(_s, M, s, "j2_", J2_KOM, g, sa={"stolica2": 90}); sjedista(_s, M, p, "j2_", J2_SPAV, g); x, z = J2_BALK; M["j2_stolica2b"]["sa"] = 180
    M.update({"j2_ulaz": _s(k, 173.50, 93.70, 0, 0, "ulazna vrata", tip="stoji"), "j2_sredina": _s(s, 172.30, 96.10, 0, 0, "sredina sobe", tip="stoji"), "j2_tv": _s(s, 172.42, 97.20, 0, 90, "televizor", tip="stoji"), "j2_prozor": _s(p, 174.0, 99.55, 0, 0, "prozor spavaće sobe", tip="stoji"), "j2_ormar": _s(p, 175.42, 96.72, 0, 180, "ormar", tip="stoji", ruke=1.2),
              "j2_sudopera": _s(k, 170.66, 93.92, 0, 180, "sudopera", tip="stoji", ruke=.92), "j2_sporet": _s(k, 171.96, 93.92, 0, 180, "šporet", tip="stoji", ruke=.92), "j2_frizider": _s(k, 172.56, 94.12, 0, 180, "frižider", tip="stoji", ruke=1.1), "j2_cipele": _s(k, 173.52, 93.95, 0, 90, "vješalica", tip="stoji", ruke=1.5),
              "j2_wc": _s(b, 175.98, 94.10, .42, -90, "wc šolja", prilaz=.5), "j2_lavabo": _s(b, 175.40, 94.95, 0, 90, "lavabo", tip="stoji", ruke=.92), "j2_tus": _s(b, 174.82, 93.35, 0, 0, "tuš", tip="stoji", unutra=1), "j2_ves": _s(b, 175.50, 93.62, 0, 90, "veš mašina", tip="stoji", ruke=.9),
              "j2_balkon": _s(v, 172.45, 101.10, 0, 0, "ograda na balkonu", tip="stoji", ruke=1.0), "j2_balkon1": _s(v, x - .58, z, .46, 90, "stočić na balkonu", naslon=1, prilaz=.5, sa=180 if 0 else -90), "j2_balkon2": _s(v, x + .58, z, .46, -90, "drugo mjesto na balkonu", naslon=1, prilaz=.5, sa=0)})


def mjesta(_s): M = {}; [f(_s, M) for i, f in (("g2", _g2), ("j2", _j2)) if i in GOTOVI]; return M
