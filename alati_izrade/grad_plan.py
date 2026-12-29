"""Raspored grada: jedna ulica, zgrade sa obje strane, i sve sto na njoj stoji. Koriste ga mjesta.py (kretanje) i grad.py (model).

Metri; x je duz ulice, z popreko. Strana "s" (sjever) gleda ka +z, strana "j" (jug) ka -z.
Unutrasnjost svake zgrade ima mjesto iza svoje fasade: sjeverne za z manje od 6, juzne za z vece od 22.5.
"""
X0, X1 = 130.0, 246.0                       # dokle se hoda
ZS, IS, IJ, ZJ = 6.25, 10.25, 17.25, 22.25  # sjeverna fasada, sjeverni ivicnjak, juzni ivicnjak, juzna fasada
# ime: (strana, x od, x do, visina, vrsta, vrata: sredina ili None, natpis)
ZGRADE = {
    "zgrada_a": ("s", 130, 147, 12.9, "stara", 138.5, None),
    "kafic": ("s", 147, 158, 7.0, "kafic", 152.5, "KAFE"),
    "banka": ("s", 158, 171, 10.6, "kamen", 164.5, "BANKA"),
    "fakultet1": ("s", 177, 199, 11.8, "klasik", 188.0, None),
    "dom": ("s", 203, 217, 14.9, "blok", 210.0, "STUDENTSKI DOM"),
    "market": ("s", 217, 229, 5.4, "market", 225.4, "MARKET"),
    "zgrada_b": ("s", 229, 246, 15.4, "nova", 237.5, None),
    "poslovna": ("j", 130, 144, 14.2, "staklo", 137.0, "POSLOVNI CENTAR"),
    "namestaj": ("j", 144, 156, 9.9, "radnja", 150.0, "NAMEŠTAJ"),
    "moda": ("j", 156, 164, 10.6, "uska", 162.4, "MODA"),
    "tehnika": ("j", 164, 172, 10.0, "uska2", 165.6, "TEHNIKA"),
    "ambulanta": ("j", 190, 202, 7.2, "bijela", 196.0, "DOM ZDRAVLJA"),
    "fakultet2": ("j", 202, 218, 11.6, "cigla", 210.0, None),
    "zgrada_c": ("j", 218, 232, 14.6, "loge", 225.0, None),
}
PROLAZ = (171.0, 177.0); ZELENILO = (199.0, 203.0); PARK = (172.0, 190.0); GRADILISTE = (232.0, 246.0)
SIRINA_VRATA = 1.0                          # krilo koje se otvara
PRELAZI = [(172.6, 175.6), (211.0, 214.0)]  # pjesacki prelazi
DRVECE_S = [142.6, 155.9, 161.0, 168.2, 180.2, 184.2, 191.8, 195.8, 207.0, 219.2, 233.2, 241.8]; DRVECE_J = [133.6, 140.6, 152.8, 159.6, 193.0, 199.2, 205.6, 220.6, 229.4]
Z_DRVO_S, Z_DRVO_J = 9.55, 18.0
LAMPE_S = [139.8, 158.6, 177.6, 188.0, 201.0, 216.2, 236.8]; LAMPE_J = [130.9, 147.6, 165.8, 181.4, 209.0, 225.0, 241.0]; Z_LAMPA_S, Z_LAMPA_J = 9.8, 17.7
KLUPE = [(163.2, 9.35, 180), (186.1, 9.35, 180), (189.9, 9.35, 180), (145.4, 18.3, 0), (156.4, 18.3, 0), (203.0, 18.3, 0), (222.8, 18.3, 0)]      # x, z sredine sjedista, kuda gleda
KANTE = [(164.5, 9.5), (191.2, 9.5), (146.7, 18.1), (204.3, 18.1), (232.0, 9.6), (137.2, 9.4)]
STAJALISTE = (131.8, 7.9, 136.2, 9.5)       # nadstresnica: otvorena ka putu
OGLASI = (201.0, 6.75)                      # tabla sa oglasima za posao i stan
BANKOMAT = 169.2                            # na fasadi banke
STOLOVI = [(148.6, 7.55), (150.9, 7.55), (154.6, 7.55), (156.9, 7.55)]          # basta kafica
AUTA = [(138.0, 0, "siva"), (150.2, 1, "bijela"), (162.6, 0, "crvena"), (184.6, 0, "plava"), (196.4, 1, "zelena"), (219.6, 0, "bijela"), (235.4, 1, "siva")]      # x, kuda gleda, boja
Z_AUTA = 16.1


def prepreke():
    """Sve oko cega lik mora da obidje: x0, z0, x1, z1, visina."""
    L = [(x - .16, z - .16, x + .16, z + .16, 2.4) for x, z in [(x, Z_DRVO_S) for x in DRVECE_S] + [(x, Z_DRVO_J) for x in DRVECE_J]]
    L += [(x - .13, z - .13, x + .13, z + .13, 2.4) for x, z in [(x, Z_LAMPA_S) for x in LAMPE_S] + [(x, Z_LAMPA_J) for x in LAMPE_J]]
    L += [(x - .92, z - .30, x + .92, z + .32, .82) for x, z, _ in KLUPE] + [(x - .22, z - .22, x + .22, z + .22, .95) for x, z in KANTE]
    a, b, c, d = STAJALISTE; L += [(a, b, c, b + .10, 2.4), (a, b, a + .10, d - .25, 2.4), (c - .10, b, c, d - .25, 2.4), (a + .5, b + .12, c - .9, b + .55, .5)]
    L += [(OGLASI[0] - 1.15, OGLASI[1] - .12, OGLASI[0] + 1.15, OGLASI[1] + .12, 2.2), (BANKOMAT - .42, ZS, BANKOMAT + .42, ZS + .30, 1.9)]
    for x, z in STOLOVI: L += [(x - .36, z - .36, x + .36, z + .36, .76)] + [(x + s * .72 - .22, z - .24, x + s * .72 + .22, z + .24, .85) for s in (-1, 1)]
    L += [(x - 2.15, Z_AUTA - .88, x + 2.15, Z_AUTA + .88, 1.45) for x, _, _ in AUTA]
    L += [(x - .30, 5.35, x + .30, 5.95, 7) for x in (183.2, 185.1, 190.9, 192.8)]          # stubovi pred fakultetom
    L += [(147.1, 8.45, 149.9, 8.75, .7), (155.2, 8.45, 157.9, 8.75, .7)]                     # zardinjere uz bastu
    return L


def ograda():
    """Dokle se moze: fasade, krajevi ulice i ono iza cega nema svijeta."""
    L = [(X0 - 3, -14, X0 + .35, 50), (X1 - .35, -14, X1 + 3, 50)]
    for n, (st, a, b, *_r) in ZGRADE.items():
        if n == "fakultet1": L += [(a, -14, b, 4.25)]
        else: L += [(a, -14, b, ZS) if st == "s" else (a, ZJ, b, 50)]
    L += [(PROLAZ[0], -14, PROLAZ[1], -7.0), (ZELENILO[0], -14, ZELENILO[1], 6.2), (PARK[0], ZJ + .15, PARK[1], 50), (GRADILISTE[0], ZJ - .2, GRADILISTE[1], 50)]
    return L


def mjesta(_s):
    """Mjesta gdje se stoji i sjedi na ulici. Pred svakim ulazom stoji ul_<zgrada>."""
    M = {}
    for n, (st, a, b, h, v, u, t) in ZGRADE.items():
        z = ZS + 1.0 if st == "s" else ZJ - 1.0
        M["ul_" + n] = _s("ulica", u, z if n != "fakultet1" else 6.9, 0, 0 if st == "s" else 180, f"ispred: {t or n}", tip="stoji")
    for i, (x, z, ry) in enumerate(KLUPE):
        for k, s in (("a", -.42), ("b", .42)): M[f"ul_klupa{i + 1}{k}"] = _s("ulica", x + s, z + (.02 if ry == 0 else -.02), .45, ry, "klupa na ulici", naslon=1, prilaz=.55)
    a, b, c, d = STAJALISTE; M["ul_stajaliste"] = _s("ulica", (a + c) / 2 + .3, d + .15, 0, 0, "autobusko stajalište", tip="stoji"); M["ul_stajaliste_klupa"] = _s("ulica", a + 1.4, b + .36, .46, 0, "klupa na stajalištu", naslon=1, prilaz=.6); M["ul_stajaliste_klupa2"] = _s("ulica", a + 2.2, b + .36, .46, 0, "klupa na stajalištu, drugi kraj", naslon=1, prilaz=.6)
    M["ul_oglasi"] = _s("ulica", OGLASI[0], OGLASI[1] + .85, 0, 180, "tabla sa oglasima", tip="stoji"); M["ul_bankomat"] = _s("ulica", BANKOMAT, ZS + .85, 0, 180, "bankomat", tip="stoji", ruke=1.15)
    for i, (x, z) in enumerate(STOLOVI): M[f"ul_kafic{i + 1}a"] = _s("ulica", x - .72, z, .45, 90, "sto ispred kafića", naslon=1, prilaz=.5, sa=0); M[f"ul_kafic{i + 1}b"] = _s("ulica", x + .72, z, .45, -90, "sto ispred kafića, preko puta", naslon=1, prilaz=.5, sa=0)
    M["ul_prelaz1"] = _s("ulica", 174.1, 9.6, 0, 0, "pješački prelaz", tip="stoji"); M["ul_prelaz2"] = _s("ulica", 212.5, 9.6, 0, 0, "drugi pješački prelaz", tip="stoji")
    M["ul_park"] = _s("ulica", 181.0, 21.4, 0, 0, "ulaz u park", tip="stoji"); M["ul_gradiliste"] = _s("ulica", 239.0, 21.3, 0, 0, "gradilište", tip="stoji")
    M["ul_servis"] = _s("ulica", 175.2, -5.6, 0, 180, "servis i magacin", tip="stoji"); M["ul_sredina"] = _s("ulica", 178.4, 7.8, 0, 90, "ulica", tip="stoji")
    return M
