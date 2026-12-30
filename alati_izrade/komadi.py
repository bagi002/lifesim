"""Namjestaj koji moze da se kupi, pomjeri i okrene: svaki komad je zaseban model (dio novo.py, poslije namjestaj.py i lokali.py).
KATALOG: oznaka -> ime, vrsta, klasa (1 jeftin, 2 srednji, 3 skup), cijena, i funkcija koja ga gradi oko (0,0), okrenut ka +z. zid=1: ledja su na z=0; zid=0: sredina je u (0,0).
  novo.py namjestaj    svi komadi u jednom fajlu, svaki kao kom_<oznaka> -> svijet/namjestaj.glb, a mjere i sjedista u svijet/namjestaj.json
"""
STRANA.update({"sofa_03": 9000, "Sofa_01": 7000, "ArmChair_01": 5000, "modern_arm_chair_01": 3500, "vintage_cabinet_01": 5000, "modern_wooden_cabinet": 4000, "drawer_cabinet": 1800, "wooden_display_shelves_01": 1500, "steel_frame_shelves_01": 1500, "WoodenTable_01": 1500, "metal_office_desk": 1800, "coffee_table_round_01": 1800, "ClassicNightstand_01": 2500, "painted_wooden_chair_01": 2500, "dining_chair_02": 2600, "ornate_mirror_01": 2500, "decorative_book_set_01": 1800, "brass_vase_01": 1200, "ceramic_vase_03": 700, "throw_pillows_01": 2500})
TKN = lambda n, c, j=.9: mat(n, rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/poly_wool_herringbone/normala.jpg", jac=j, tint=c)
SIVT, PETR, KREM_, SENF, TERK, ANTR = TKN("km_siva", (.52, .53, .55)), TKN("km_petrol", (.13, .33, .36)), TKN("km_krem", (.90, .84, .74)), TKN("km_senf", (.80, .55, .17)), TKN("km_terakota", (.66, .30, .20)), TKN("km_antracit", (.17, .18, .20))
ABAZ = mat("km_abazur", (.86, .78, .64), .95, emit=(.50, .36, .20)); OGLK = mat("km_ogledalo", (.80, .82, .82), .04, 1)


def noge(w, d, h, m, r=.022, r2=.013, ux=.10, uz=.10, z0=0.0):
    [tokar(s * (w / 2 - ux), 0, z0 + z, [(r2, 0), (r, h)], m, 12) for s in (-1, 1) for z in (uz, d - uz)]


def kauc_mek(w=2.10, d=.92, n=3, m=None, nog=None, ruka=.17, vis=.84, jas=(), hn=.13):          # tapaciran kauc ili fotelja, sjediste na .45
    m = m or PETR; nog = nog or ORA; noge(w, d, hn + .02, nog); iw = w - 2 * ruka; k = iw / n; jastuk(0, hn, d / 2, w - .03, .19, d - .05, m, naduv=.05); jastuk(0, hn + .02, .135, iw + .04, vis - hn - .04, .17, m, naduv=.10); kutija(0, hn + .02, .055, w - .05, vis - hn - .07, .09, m, bev=.028)          # zadnja strana je ravna i zatvorena, vidi se kad komad stoji nasred sobe
    [jastuk(s * (w / 2 - ruka / 2), hn, d / 2, ruka, .62 - hn, d - .02, m, naduv=.12) for s in (-1, 1)]; [jastuk(-iw / 2 + (i + .5) * k, hn + .165, d / 2 + .075, k - .006, .175, d - .24, m, naduv=.13) for i in range(n)]; [jastuk(-iw / 2 + (i + .5) * k, .435, .285, k - .02, vis - .43, .15, m, rx=.10, naduv=.20) for i in range(n)]
    [jastuk(x, .455, .415, .42, .40, .13, q, rx=.32, ry=r, naduv=.45) for x, q, r in jas]


def ugaona(w=2.45, l=1.65, d=.92, m=None):                 # ugaona garnitura: lezaj je desno
    m = m or SIVT; r = .16; h = .12; iw = w - 2 * r; k = iw / 3; noge(w, d, h + .02, CRP, .02, .016); [tokar(w / 2 - x, 0, l - .1, [(.016, 0), (.02, h + .02)], CRP, 12) for x in (.12, r + k - .1)]; jastuk(0, h, d / 2, w - .02, .19, d - .04, m, naduv=.05); jastuk(w / 2 - (r + k) / 2, h, l / 2, r + k - .01, .19, l - .03, m, naduv=.05); jastuk(0, h, .13, w - .04, .70, .16, m, naduv=.10); kutija(0, h + .02, .055, w - .05, .64, .09, m, bev=.028)
    jastuk(-w / 2 + r / 2, h, d / 2, r, .50, d - .02, m, naduv=.12); jastuk(w / 2 - r / 2, h, d / 2 + .02, r, .50, d + .06, m, naduv=.12); [jastuk(-iw / 2 + (i + .5) * k, h + .165, d / 2 + .07, k - .006, .17, d - .24, m, naduv=.12) for i in (0, 1)]; jastuk(iw / 2 - k / 2, h + .165, l / 2 + .08, k - .006, .17, l - .25, m, naduv=.08); [jastuk(-iw / 2 + (i + .5) * k, .43, .25, k - .02, .42, .17, m, rx=.17, naduv=.24) for i in range(3)]; jastuk(-.62, .45, .39, .42, .40, .13, SENF, rx=.32, ry=.15, naduv=.45); jastuk(.70, .45, .39, .42, .40, .13, ANTR, rx=.32, ry=-.12, naduv=.45)


def ledja_kanali(L, y0, y1, m, d=.09, korak=.14):          # tapacirana ploca sa uspravnim kanalima, uz zid
    k = round(L / korak); s = 6; V, F_ = [], []; Y = [(y0, .5), (y0 + .05, .9), (y1 - .06, .9), (y1 - .015, .6), (y1, .0)]
    for i in range(k * s + 1): q = abs(math.sin(PI * i / s)) ** .6; V += [(-L / 2 + L * i / (k * s), y, .02 + d * e * (.55 + .45 * q)) for y, e in Y]
    e = len(Y); F_ = [(i * e + j, (i + 1) * e + j, (i + 1) * e + j + 1, i * e + j + 1) for i in range(k * s) for j in range(e - 1)]; mreza(V, F_, m); kutija(0, y0 - .02, .02, L + .02, y1 - y0 + .02, .04, m, bev=.01)


def krevet_skup():
    krevet_(1.80, 2.08, .54, krpa("km_prek_tamni", (.24, .30, .36)), ORA, .50, JAS); [stavi(ledja_kanali, 0, -.02, 0, 2.0, .30, 1.32, PETR)]


def ormar_klizni(w=1.90, d=.64, h=2.20, m=None):           # dvoja klizna vrata, jedna sa ogledalom
    m = m or ORA; kutija(0, 0, d / 2, w, .08, d - .06, CRP, bev=0); kutija(0, .08, d / 2 - .03, w, h - .08, d - .07, m, bev=.005); [kutija(0, y, d - .035, w, .03, .07, CELI, bev=.003) for y in (.08, h - .03)]
    for s, z, q in ((-1, d - .048, BP), (1, d - .022, None)):
        x = s * w / 4; ww = w / 2 + .015; kutija(x, .11, z, ww, h - .15, .020, q or m, bev=.003); [kutija(x + e * (ww / 2 - .015), .11, z + .006, .03, h - .15, .026, CELI, bev=.003) for e in (-1, 1)]
        if q is None: rv([(x - ww / 2 + .03, .13, z + .0115), (x + ww / 2 - .03, .13, z + .0115), (x + ww / 2 - .03, h - .06, z + .0115), (x - ww / 2 + .03, h - .06, z + .0115)], (0, 0, 1), OGLK)
        else: [B(x, .11 + (h - .15) * k / 3, z + .0115, ww - .06, .008, .004, CELI) for k in (1, 2)]


def ormar_veliki(w=2.20, d=.62, h=2.30):                   # cetvorokrilni, puno drvo, sa vijencem
    m = ORA; kutija(0, 0, d / 2, w + .04, .12, d, m, bev=.008); kutija(0, .12, d / 2 - .01, w, h - .24, d - .04, m, bev=.004); [kutija(0, y, d / 2 + o / 2, w + 2 * o, t, d + o, m, bev=.008) for y, t, o in ((h - .12, .05, .02), (h - .07, .07, .05))]
    for i in range(4): x = -w / 2 + (i + .5) * w / 4; kutija(x, .14, d - .02, w / 4 - .012, h - .28, .022, m, bev=.004); [(kutija(x, y, d - .006, w / 4 - .15, q, .012, m, bev=.005), [B(x + s * (w / 8 - .065), y - .012, d - .004, .012, q + .024, .010, MES) for s in ()]) for y, q in ((.24, .62), (1.0, h - 1.28))]; valj(x + (w / 8 - .05) * (1 if i % 2 == 0 else -1), 1.02, d + .012, .011, .10, MES, seg=12)


def komoda_(w=.90, d=.45, h=.82, redova=3, kol=1, m=None, nog=None, rucka=None):
    m = m or SMR; nog = nog or m; noge(w, d, .15, nog, .022, .014, .07, .07); kutija(0, .14, d / 2, w, h - .16, d - .02, m, bev=.005); kutija(0, h - .025, d / 2, w + .02, .025, d + .01, m, bev=.005); v = (h - .20) / redova; k = w / kol
    for i in range(redova):
        for j in range(kol): x = -w / 2 + (j + .5) * k; kutija(x, .165 + i * v, d - .006, k - .02, v - .012, .018, m, bev=.004); valj(x, .165 + i * v + v * .55, d + .016, .007, min(.18, k * .4), rucka or CRM, rot=(0, PI / 2, 0), seg=10); [B(x + s * min(.075, k * .17), .165 + i * v + v * .55 - .005, d + .008, .008, .01, .016, rucka or CRM) for s in (-1, 1)]


def polica_prazna(w=.90, d=.32, h=1.85, redova=5, m=None): m = m or SMR; t = .024; [kutija(s * (w / 2 - t / 2), 0, d / 2, t, h, d, m, bev=.002) for s in (-1, 1)]; [kutija(0, .05 + i * (h - .075) / redova, d / 2, w - 2 * t, t, d - .01, m, bev=.002) for i in range(redova + 1)]; kutija(0, .05, .006, w - .02, h - .06, .008, m, bev=0)


def trp_sto(w=1.60, d=.90, h=.75, m=None):                 # trpezarijski, debela ploca i kose noge
    m = m or ORA; kutija(0, h - .042, 0, w, .042, d, m, bev=.012); [kutija(0, h - .10, s * (d / 2 - .14), w - .34, .058, .03, m, bev=.003) for s in (-1, 1)]; [kutija(s * (w / 2 - .17), h - .10, 0, .03, .058, d - .28, m, bev=.003) for s in (-1, 1)]; [sipka([(s * (w / 2 - .17), h - .05, e * (d / 2 - .14)), (s * (w / 2 - .06), 0, e * (d / 2 - .05))], .026, m, 12, 1) for s in (-1, 1) for e in (-1, 1)]


def niski_sto(w=.90, d=.50, h=.42, m=None): stocic(w, d, h, m or SMR); kutija(0, .14, 0, w - .12, .018, d - .12, m or SMR, bev=.003)
def sto_staklo(r=.42, h=.42): tokar(0, 0, 0, [(.0, h - .012), (r, h - .012), (r, h), (.0, h)], STB_, 44); [sipka([(r * .80 * math.cos(u), h - .012, r * .80 * math.sin(u)), (r * .55 * math.cos(u + .5), h * .5, r * .55 * math.sin(u + .5)), (r * .80 * math.cos(u + 1), .008, r * .80 * math.sin(u + 1))], .012, MES, 10, 5) for u in (0, 2 * PI / 3, 4 * PI / 3)]; sipka([(r * .80 * math.cos(k * PI / 6), .012, r * .80 * math.sin(k * PI / 6)) for k in range(12)], .010, MES, 8, 3, krug=True)
STB_ = mat("staklo_sto", (.62, .76, .76), .03, prozirno=.28)


def radni_skup(w=1.60, d=.76, h=.76):
    kutija(0, h - .04, d / 2, w, .04, d, ORA, bev=.010); kutija(0, h - .038, d / 2, w - .30, .040, d - .22, mat("km_koza_sto", (.05, .12, .10), .5), bev=.002)
    for s in (-1, 1): x = s * (w / 2 - .25); kutija(x, .10, d / 2, .42, h - .14, d - .08, ORA, bev=.006); noge_ = [tokar(x + e * .17, 0, z, [(.014, 0), (.022, .10)], MES, 12) for e in (-1, 1) for z in (.10, d - .10)]; [(kutija(x, .12 + i * .195, d - .035, .38, .18, .018, ORA, bev=.005), valj(x, .22 + i * .195, d - .010, .007, .12, MES, rot=(0, PI / 2, 0), seg=10)) for i in range(3)]
    kutija(0, h - .15, .10, w - .9, .11, .02, ORA)


def podna_lampa(stil=1):
    if stil == 1: tokar(0, 0, 0, [(.0, .025), (.13, .022), (.14, .0)], CRP, 28); valjak(0, .02, 0, .011, 1.42, CRP, seg=10); tokar(0, 1.36, 0, [(.20, 0), (.15, .26)], ABAZ, 32); tokar(0, 1.36, 0, [(.198, .002), (.148, .258)], ABAZ, 32)
    elif stil == 2: [sipka([(0, 1.18, 0), (.30 * math.cos(u), 0, .30 * math.sin(u))], .014, SMR, 10, 1) for u in (.5, .5 + 2 * PI / 3, .5 + 4 * PI / 3)]; tokar(0, 1.14, 0, [(.0, .05), (.035, .045), (.035, .0), (.0, .0)], MES, 16); tokar(0, 1.20, 0, [(.23, 0), (.23, .30)], ABAZ, 36); tokar(0, 1.20, 0, [(.228, .002), (.228, .298)], ABAZ, 36)
    else: tokar(0, 0, 0, [(.0, .05), (.15, .045), (.16, .0)], MRM_(), 32); sipka([(0, .04, 0), (0, 1.0, 0), (.06, 1.62, 0), (.42, 1.96, 0), (.86, 1.84, 0), (1.02, 1.62, 0)], .012, MES, 10, 8); tokar(1.03, 1.44, 0, [(.18, .0), (.172, .07), (.12, .15), (.03, .19)], MES, 32); lopta(1.03, 1.49, 0, .055, TOP)
def MRM_(): return mat("lk_mermer", tex=mermer(), rough=.16)


def tepih_(w, d, c1, c2, vrsta="rub"):                     # lezi na podu; svaki sloj malo visi
    n = "%02d%02d%02d" % tuple(int(q * 99) for q in c1); A, B2 = krpa("km_tp" + n, c1), krpa("km_tp" + n + "b", c2); P = lambda a, y, m: rv([(-w / 2 + a, y, -d / 2 + a), (w / 2 - a, y, -d / 2 + a), (w / 2 - a, y, d / 2 - a), (-w / 2 + a, y, d / 2 - a)], (0, 1, 0), m, .7); P(0, .006, A)
    if vrsta == "rub": P(.08, .0072, B2); P(.12, .0084, A)
    elif vrsta == "pruge": n = int(d / .22); [rv([(-w / 2 + .02, .0072, -d / 2 + (i + .2) * .22), (w / 2 - .02, .0072, -d / 2 + (i + .2) * .22), (w / 2 - .02, .0072, -d / 2 + (i + .62) * .22), (-w / 2 + .02, .0072, -d / 2 + (i + .62) * .22)], (0, 1, 0), B2, .7) for i in range(n)]
    else: P(.05, .0072, B2); P(.16, .0084, A); [rv([(x, .0096, z - .16), (x + .13, .0096, z), (x, .0096, z + .16), (x - .13, .0096, z)], (0, 1, 0), B2, .7) for x in np.arange(-w / 2 + .42, w / 2 - .38, .42) for z in np.arange(-d / 2 + .44, d / 2 - .40, .46)]
    [B(-w / 2 + .02 + i * .035, .001, s * (d / 2 + .018), .006, .004, .04, B2) for i in range(int((w - .04) / .035)) for s in (-1, 1)]


def ogledalo_stojece(w=.62, h=1.70, n=.10):                # ram nagnut unazad, dvije noge iza
    c, q = math.cos(n), math.sin(n); y0 = .02 + h / 2; T = lambda x, y, z: (x, y0 + y * c + z * q, -y * q + z * c); kutija(0, .02, 0, w, h, .035, ORA, bev=.008, rx=-n)
    rv([T(x, y, .0195) for x, y in ((-w / 2 + .05, -h / 2 + .05), (w / 2 - .05, -h / 2 + .05), (w / 2 - .05, h / 2 - .05), (-w / 2 + .05, h / 2 - .05))], (0, q, c), OGLK); [sipka([T(s * (w / 2 - .06), h * .22, -.02), (s * (w / 2 - .02), 0, -.40)], .012, ORA, 8, 1) for s in (-1, 1)]


def polica_zid(w=.90): kutija(0, 0, .11, w, .03, .22, SMR, bev=.004); [kutija(s * (w / 2 - .12), -.12, .02, .025, .12, .03, CRM) for s in (-1, 1)]
def cvijet(): uvezi("potted_plant_02", 0, 0, 0, .4, vis=1.15)


U = lambda ime, **k: (lambda: uvezi(ime, 0, 0, 0, **k))
def UZ(ime, d, ry=0, **k): return lambda: uvezi(ime, 0, 0, d, ry, **k)          # preuzet komad kome su ledja na z=0
# oznaka: (ime, vrsta, klasa, cijena, uz zid, gradnja, sjedista [(x, z, visina)], lezaj (x, z, visina) ili None)
KATALOG = {
    "kauc1": ("Dvosed", "kauc", 1, 18900, 1, lambda: kauc_mek(1.52, .84, 2, SIVT, CRP, .13, .80), [(-.32, .47, .44), (.32, .47, .44)], None), "kauc2": ("Trosed Lipa", "kauc", 2, 54900, 1, lambda: kauc_mek(2.10, .92, 3, PETR, SMR, .17, .85, ((-.62, SENF, .16), (.66, KREM_, -.14))), [(-.58, .50, .45), (0, .50, .45), (.58, .50, .45)], None),
    "kauc3": ("Kožni trosed", "kauc", 3, 139900, 1, UZ("sofa_02", .46, sir=2.02), [(-.45, .47, .44), (.45, .47, .44)], None), "ugaona": ("Ugaona garnitura", "kauc", 2, 79900, 1, lambda: ugaona(), [(-.70, .50, .45), (0, .50, .45), (.78, .55, .45)], (.70, .85, .45)),
    "fotelja1": ("Fotelja", "fotelja", 1, 12900, 1, lambda: kauc_mek(.82, .82, 1, SENF, SMR, .13, .82), [(0, .46, .44)], None), "fotelja2": ("Fotelja od kože", "fotelja", 2, 32900, 1, UZ("modern_arm_chair_01", .415, vis=.86), [(0, .42, .43)], None), "fotelja3": ("Okretna fotelja", "fotelja", 3, 68900, 1, UZ("mid_century_lounge_chair", .475, vis=.93), [(0, .44, .43)], None),
    "krevet1": ("Krevet 90", "krevet", 1, 16900, 1, lambda: krevet_(.92, 2.0, .42, KOZ, SMR, .72), [(.35, 1.2, .42)], (0, 1.0, .42)), "krevet2": ("Krevet 140", "krevet", 2, 38900, 1, lambda: krevet_(1.42, 2.02, .47, krpa("km_prek_krem", (.78, .66, .52)), ORA, .98, JAS), [(.60, 1.2, .47)], (-.32, 1.0, .47)), "krevet3": ("Krevet 180 sa uzglavljem", "krevet", 3, 98900, 1, krevet_skup, [(.80, 1.2, .54)], (-.42, 1.02, .54)),
    "nocni1": ("Noćni ormarić", "nocni", 1, 4900, 1, lambda: nocni(.40, .38, .50), [], None), "nocni2": ("Noćni ormarić, orah", "nocni", 2, 9900, 1, lambda: komoda_(.48, .40, .54, 2, 1, ORA, ORA, MES), [], None), "nocni3": ("Klasični ormarić", "nocni", 3, 21900, 1, UZ("ClassicNightstand_01", .22, vis=.62), [], None),
    "ormar1": ("Ormar sa dva krila", "ormar", 1, 19900, 1, lambda: ormar_(1.35, .60, 2.10, None, "kom_ormar1"), [], None), "ormar2": ("Klizni ormar", "ormar", 2, 57900, 1, lambda: ormar_klizni(), [], None), "ormar3": ("Ormar od oraha", "ormar", 3, 129900, 1, lambda: ormar_veliki(), [], None),
    "komoda1": ("Komoda", "komoda", 1, 11900, 1, lambda: komoda_(), [], None), "komoda2": ("Komoda sa policama", "komoda", 2, 26900, 1, UZ("drawer_cabinet", .22, vis=1.42), [], None), "komoda3": ("Niska komoda", "komoda", 3, 58900, 1, UZ("modern_wooden_cabinet", .24, sir=1.80), [], None),
    "polica1": ("Polica", "polica", 1, 7900, 1, lambda: polica_prazna(), [], None), "polica2": ("Metalna polica", "polica", 2, 18900, 1, UZ("steel_frame_shelves_01", .22, vis=1.85), [], None), "polica3": ("Kredenac", "polica", 3, 89900, 1, UZ("vintage_cabinet_01", .325, vis=2.15), [], None),
    "sto1": ("Kuhinjski sto", "sto", 1, 8900, 0, lambda: stocic(.80, .80, .75), [], None), "sto2": ("Trpezarijski sto", "sto", 2, 34900, 0, lambda: trp_sto(), [], None), "sto3": ("Okrugli sto", "sto", 3, 74900, 0, U("round_wooden_table_01", vis=.76), [], None),
    "stolica1": ("Drvena stolica", "stolica", 1, 3900, 0, U("painted_wooden_chair_01", vis=.90), [(0, 0, .46)], None), "stolica2": ("Bečka stolica", "stolica", 2, 9900, 0, lambda: stolica_tonet(), [(0, 0, .46)], None), "stolica3": ("Kožna stolica", "stolica", 3, 19900, 0, U("dining_chair_02", vis=.98), [(0, 0, .48)], None),
    "niski1": ("Niski sto", "niski", 1, 5900, 0, lambda: niski_sto(), [], None), "niski2": ("Niski sto, kamen", "niski", 2, 21900, 0, U("modern_coffee_table_01", sir=1.10), [], None), "niski3": ("Stakleni sto", "niski", 3, 39900, 0, lambda: sto_staklo(), [], None),
    "radni1": ("Radni sto", "radni", 1, 9900, 1, lambda: radni(1.20, .60, .75), [], None), "radni2": ("Radni sto, orah", "radni", 2, 24900, 1, lambda: radni(1.45, .68, .75, ORA), [], None), "radni3": ("Pisaći sto", "radni", 3, 82900, 1, lambda: radni_skup(), [], None),
    "rstolica1": ("Radna stolica", "rstolica", 1, 8900, 0, lambda: kanc_stolica(), [(0, 0, .47)], None), "rstolica2": ("Radna stolica, koža", "rstolica", 2, 23900, 0, lambda: kanc_stolica(KONJ), [(0, 0, .47)], None),
    "lampa1": ("Podna lampa", "lampa", 1, 4900, 0, lambda: podna_lampa(1), [], None), "lampa2": ("Lampa na tri noge", "lampa", 2, 12900, 0, lambda: podna_lampa(2), [], None), "lampa3": ("Lučna lampa", "lampa", 3, 34900, 0, lambda: podna_lampa(3), [], None), "stona1": ("Stona lampa", "lampa", 1, 2900, 0, lambda: stona_lampa(), [], None), "stona2": ("Noćna lampa", "lampa", 1, 2400, 0, lambda: lampica(), [], None),
    "tepih1": ("Tepih na pruge", "tepih", 1, 5900, 0, lambda: tepih_(1.60, 2.20, (.80, .74, .64), (.34, .42, .48), "pruge"), [], None), "tepih2": ("Tepih", "tepih", 2, 15900, 0, lambda: tepih_(1.80, 2.60, (.30, .38, .36), (.84, .78, .66)), [], None), "tepih3": ("Ručni tepih", "tepih", 3, 49900, 0, lambda: tepih_(2.20, 3.0, (.46, .15, .12), (.84, .70, .48), "sara"), [], None),
    "ogledalo": ("Ogledalo", "ogledalo", 2, 14900, 0, lambda: ogledalo_stojece(), [], None), "biljka": ("Sobna biljka", "biljka", 1, 3900, 0, cvijet, [], None)}


def komad(k, x, z, ry=0, y=0.0): stavi(KATALOG[k][5], x, z, ry, y=y)


def namjestaj():                                           # svi komadi, svaki u svojoj grupi oko (0,0); mjere idu u svijet/namjestaj.json
    K_ = {}
    for k, (ime, vr, kl, cij, uz, f, sj, le) in KATALOG.items():
        G[0] = f"kom_{k}"; f(); istresi(); bez_stakla(); bpy.context.view_layer.update(); P = np.array([(o.matrix_world @ Vector(q)) for g, L in GRUPE.items() if g == G[0] or g.startswith(f"krilo_kom_{k}") for o in L for q in o.bound_box]); lo, hi = P.min(0), P.max(0)
        K_[k] = dict(ime=ime, vrsta=vr, klasa=kl, cijena=cij, zid=uz, mjere=[round(float(v), 3) for v in (lo[0], -hi[1], hi[0], -lo[1], hi[2])], sjedi=sj, lezi=le)          # x0, z0, x1, z1, visina
    json.dump(K_, open("svijet/namjestaj.json", "w"), ensure_ascii=False, indent=0); print(len(K_), "komada"); return dict(PECE={})
