"""Prodavnica odjece i prodavnica tehnike (dio novo.py, poslije lokali.py i komadi.py). Raspored je u lokali_plan.py.
Odjeca je sasivena ovdje, iz presjeka: gornji (majica, dzemper, kosulja, jakna), pantalone, cipele, lutka u punoj velicini.
"""
TKZ = {}                                                   # tkanine po boji


def tkn(c, vrsta="pamuk"):
    k = (c, vrsta)
    if k not in TKZ: n = "od_%s_%02d%02d%02d" % ((vrsta,) + tuple(int(q * 99) for q in c)); TKZ[k] = mat(n, rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/{'poly_wool_herringbone' if vrsta == 'vuna' else 'rough_linen'}/normala.jpg", jac=1.1 if vrsta == "vuna" else .5, tint=c)
    return TKZ[k]


CRNA_, BIJELA_, TEGET, MASL, BORDO, KAMEL, SIVA_, TEKSAS, TEKS2, ZELEN_, ROZE_, OKER_ = (.075, .075, .085), (.90, .89, .85), (.085, .13, .25), (.30, .32, .18), (.36, .07, .10), (.62, .44, .27), (.42, .43, .45), (.17, .27, .43), (.36, .48, .62), (.13, .29, .23), (.78, .52, .50), (.72, .48, .14)


def obim(S, m, n=22, nab=0.0, f0=0.0, uv=.5):               # tijelo kroz vodoravne presjeke (x, y, z, pola sirine, pola dubine), sa naborima ka dnu
    V, F_ = [], []; N = len(S)
    for j, (x, y, z, a, b) in enumerate(S):
        t = j / (N - 1)
        for i in range(n): u = 2 * PI * i / n; q = 1 + nab * t * math.sin(7 * u + f0) + nab * .5 * t * math.sin(12 * u + 3 * t); V.append((x + math.sin(u) * a * (1 + nab * .3 * t * math.sin(5 * u + f0)), y + .006 * math.sin(3 * u + f0) * (j == N - 1 and nab > 0), z + math.cos(u) * b * q))
    for j in range(N - 1): F_ += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    return mreza(V, F_ + [tuple(range(n)), tuple(range((N - 1) * n, N * n))], m, uv)


def vjesalica_(m=None): m = m or SMR; sipka([(0, .0, .022), (.018, .012, 0), (0, .022, -.004), (-.018, .006, 0), (0, -.035, 0), (0, -.09, 0)], .0026, CELI, 5, 2); [sipka([(0, -.085, 0), (s * .09, -.105, 0), (s * .185, -.150, .004)], .0095, m, 6, 2) for s in (-1, 1)]


def gornji(c, h=.66, rukav=.20, vr="pamuk", stil="majica", d=1.0, sj=0, uzak=1.0, kuka=True):          # visi na sipki: y=0 je sipka, lice ka +z
    m = tkn(c, vr); f0 = sj * 1.7; y = -.105; k = uzak
    if kuka: vjesalica_()
    obim([(0, y, 0, .058, .026), (0, y - .012, 0, .085, .034 * d), (0, y - .035, 0, .155 * k, .044 * d), (0, y - .070, 0, .200 * k, .052 * d), (0, y - .17, .002, .208 * k, .062 * d), (0, y - .38, .002, .200 * k, .064 * d), (0, y - h * .85, .002, .206 * k, .066 * d), (0, y - h, .002, .212 * k, .068 * d)], m, 22, .07, f0)
    x0 = .180 * k; L = rukav; kr = .055 if stil == "majica" else .048
    [obim([(s * (x0 - .02), y - .036, 0, .030, .030 * d), (s * (x0 + .010), y - .055, 0, .046, .040 * d), (s * (x0 + .035 + .02 * (L < .3)), y - .055 - L * .45, .002, .050, .042 * d), (s * (x0 + .045 + .045 * (L < .3)), y - .055 - L, .006, kr, .038 * d)], m, 12, .05, f0 + s) for s in (-1, 1)]
    sipka([(.056 * math.sin(u), y + .004 - .020 * max(0, math.cos(u)), .030 * math.cos(u) + .002) for u in np.linspace(0, 2 * PI, 9)[:-1]], .0085 if vr == "vuna" else .006, m, 6, 2, krug=True)
    zf = .064 * d
    if stil == "kosulja": [kutija(s * .040, y - .052, .040 * d, .062, .040, .010, m, bev=.003, rz=s * .55, rx=-.3) for s in (-1, 1)]; B(0, y - h + .02, zf + .002, .030, h - .09, .004, m); [B(0, y - .10 - i * .085, zf + .005, .009, .009, .003, STR_) for i in range(int((h - .16) / .085))]
    if stil == "jakna": [kutija(s * .045, y - .045, .038 * d, .075, .055, .016, m, bev=.006, rz=s * .5, rx=-.35) for s in (-1, 1)]; B(0, y - h + .012, zf + .003, .010, h - .07, .006, CELI); [B(s * .105 * k, y - h * .74, zf + .001, .012, .11, .008, tkn(tuple(q * .6 for q in c), vr), rz=s * .18) for s in (-1, 1)]
    if stil == "kaput": [kutija(s * .052, y - .125, .055 * d, .060, .16, .010, m, bev=.004, rz=s * .28) for s in (-1, 1)]; [lopta_(s * .035, y - .27 - i * .12, zf + .006, .012) for s in (-1, 1) for i in range(3)]; [B(s * .115 * k, y - h * .62, zf + .002, .10, .035, .008, m) for s in (-1, 1)]
    if vr == "vuna": obim([(0, y - h + .01, .002, .206 * k, .066 * d), (0, y - h - .045, .002, .194 * k, .060 * d)], m, 22, .02, f0)


def lopta_(x, y, z, r, m=None): kutija(x, y - r, z, 2 * r, 2 * r, r, m or CRP, bev=r * .45)
def pantalone(c, h=.80, vr="pamuk", sj=0): m = tkn(c, vr); vjesalica_(); obim([(0, -.150, 0, .172, .010), (0, -.158, 0, .182, .024), (0, -.19, 0, .180, .028), (0, -.45, 0, .172, .030), (0, -h, 0, .160, .034)], m, 20, .05, sj); [B(s * .05, -h * .6, .033, .004, h * .7, .004, m) for s in (-1, 1)]


def cipele(c, visoke=False, djon=None, razmak=.115):       # par, vrh ka +z
    m = c if hasattr(c, "name") else mat("cip_%02d%02d%02d" % tuple(int(q * 99) for q in c), c, .5); dj = djon or BP
    for s in (-1, 1):
        x = s * razmak / 2; obim([(x, 0, .0, .040, .136), (x, .022, .0, .043, .140)], dj, 18); obim([(x, .022, 0, .041, .136), (x, .048, -.002, .042, .132), (x, .070, -.022, .039, .106), (x, .090, -.048, .036, .076), (x, .108, -.062, .035, .060)] + ([(x, .16, -.066, .038, .058), (x, .205, -.068, .041, .060)] if visoke else []), m, 18); [B(x, .078 + i * .010, .030 - i * .022, .040, .005, .008, STR_ if not visoke else CRP, rx=-.5) for i in range(3)]


def torba(c, w=.32, h=.24, d=.12): m = mat("tor_%02d%02d%02d" % tuple(int(q * 99) for q in c), c, .45); kutija(0, 0, 0, w, h, d, m, bev=.022); kutija(0, h * .42, d / 2 - .004, w * .98, h * .55, .012, m, bev=.005); B(0, h * .42, d / 2 + .006, .035, .03, .006, MES); [sipka([(-w * .30, h - .01, z), (-w * .24, h + .12, z), (0, h + .17, z), (w * .24, h + .12, z), (w * .30, h - .01, z)], .006, m, 6, 4) for z in (-.03, .03)]


def lutka_(gore, dole, vr="pamuk", stil="jakna", ispod=None, cip=(.08, .07, .07), sal=None, sj=0, tijelo=None):          # izlozbena lutka u punoj velicini, lice ka +z
    b = tijelo or PORC; G_, D_ = tkn(gore, vr), tkn(dole); f0 = sj * 2.1; dug = .80 if stil == "kaput" else 0
    tokar(0, 0, 0, [(.0, .014), (.17, .012), (.18, .0)], CELI, 28); sipka([(0, .01, -.09), (0, .55, -.10), (0, .80, -.09)], .008, CELI, 6, 2)
    [obim([(s * .078, .93, 0, .080, .084), (s * .088, .84, .0, .086, .092), (s * .098, .52, .006 + .02 * (s > 0), .064, .070), (s * .106, .28, .004 + .03 * (s > 0), .056, .064), (s * .110, .085, .0 + .035 * (s > 0), .058, .072)], D_, 16, .05, f0 + s) for s in (-1, 1)]; obim([(0, 1.02, 0, .140, .080), (0, .94, 0, .152, .092), (0, .86, 0, .156, .092)], D_, 20)
    for s in (-1, 1): istresi(); stavi(cipele, s * .110, .03 + .035 * (s > 0), s * .10, cip, True, CRP, 0.0) if 0 else None
    [(obim([(s * .112, .014, .045 + .035 * (s > 0), .042, .130), (s * .112, .034, .045 + .035 * (s > 0), .044, .134)], BP if sum(cip) > .5 else CRP, 16), obim([(s * .112, .034, .045 + .035 * (s > 0), .042, .130), (s * .112, .062, .040 + .035 * (s > 0), .042, .122), (s * .112, .085, .015 + .035 * (s > 0), .040, .090), (s * .112, .120, .000 + .035 * (s > 0), .040, .062)], mat("cip_%02d%02d%02d" % tuple(int(q * 99) for q in cip), cip, .5), 16)) for s in (-1, 1)]
    T = [(0, 1.492, -.012, .056, .056), (0, 1.476, -.012, .088, .066), (0, 1.450, -.010, .148, .082), (0, 1.405, -.004, .188, .098), (0, 1.28, .008, .188, .120), (0, 1.12, .002, .166, .108), (0, 1.00, .0, .176, .118)]; T += [(0, .88, 0, .186, .126)] if not dug else [(0, .80, 0, .200, .135), (0, .60, 0, .212, .145)]
    obim(T, G_, 26, .05, f0); y0 = T[-1][1]
    [obim([(s * .165, 1.435, -.004, .036, .052), (s * .200, 1.400, -.004, .054, .064), (s * .222, 1.24, .0, .054, .062), (s * .236, 1.08, .012, .048, .054), (s * .238, .90, .045, .043, .048)], G_, 14, .06, f0 + s) for s in (-1, 1)]; [obim([(s * .238, .915, .043, .030, .034), (s * .240, .86, .055, .034, .040), (s * .238, .80, .066, .024, .036), (s * .236, .755, .072, .012, .022)], b, 12) for s in (-1, 1)]
    obim([(0, 1.47, -.012, .050, .052), (0, 1.56, -.004, .046, .050)], b, 16); o = obim([(0, 1.525, .024, .030, .034), (0, 1.55, .020, .052, .066), (0, 1.60, .010, .068, .088), (0, 1.67, .004, .076, .098), (0, 1.73, -.002, .070, .092), (0, 1.775, -.006, .046, .062), (0, 1.795, -.008, .016, .022)], b, 22)
    if stil in ("jakna", "kaput"): obim([(0, 1.44, .070, .040, .030), (0, 1.36, .092, .034, .030), (0, 1.26, .106, .020, .020), (0, 1.20, .108, .004, .009)], tkn(ispod or BIJELA_), 14); [kutija(s * .050, 1.30, .096, .050, .15, .016, G_, bev=.006, rz=-s * .30, rx=-.18) for s in (-1, 1)]; B(0, y0 + .02, .131 if not dug else .143, .008, 1.20 - y0 - .02, .010, CELI if stil == "jakna" else CRP); [kutija(s * .060, 1.448, .012, .07, .050, .11, G_, bev=.012, rz=s * .5) for s in (-1, 1)]
    if stil == "dzemper": sipka([(.062 * math.sin(u), 1.492, -.012 + .062 * math.cos(u)) for u in np.linspace(0, 2 * PI, 9)[:-1]], .013, G_, 7, 3, krug=True); obim([(0, .90, 0, .180, .121), (0, .845, 0, .170, .114)], G_, 24)
    if sal: M_ = tkn(sal, "vuna"); [sipka([((.075 + .006 * k) * math.sin(u), 1.500 + .026 * k - .015 * math.cos(u), -.008 + (.080 + .006 * k) * math.cos(u)) for u in np.linspace(0, 2 * PI, 9)[:-1]], .024, M_, 8, 3, krug=True) for k in (0, 1)]; [obim([(s * .035, 1.50, .085, .036, .016), (s * .042, 1.30, .125, .038, .013), (s * .046, 1.10 - .06 * (s > 0), .130, .040, .012)], M_, 12, .04) for s in (-1, 1)]


def sprat_police(x, z, y, w, d, m=None): kutija(x, y, z, w, .025, d, m or SMR, bev=.003)


def lok_moda():
    n = LP.M_; V = LP.LOKALI["moda"]["vis"]; x0, z0, x1, z1 = SOBE[n]; v = LP.MV; Z_ = lambda i, c: mat("lk_zid_" + i, tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.3, tint=c); BIJ_, PRAH, TAM_ = Z_("mbijeli", (1.0, .97, .92)), Z_("prah", (.70, .47, .42)), Z_("mtamni", (.17, .12, .13)); a, b, t = v - .57, v + .57, 2.89; TRC = mat("lk_teraco", tex="svijet/slike/teraco.jpg", nor=f"{PH}/terrazzo_tiles/normala.jpg", rough=.30, jac=.15, tint=(1.10, 1.02, .94)); P2 = PI / 2
    Rz = soba3(n, TRC, {"z0": TAM_, "z1": BIJ_, "x0": BIJ_, "x1": BIJ_}, V, {"z1": [(a, b, 0, t)] + LP.IZLOZI["moda"]}, 1.6); vrata_lokala("moda", OKT, 2.3, .85, .45); izlozi_iznutra("moda", OKT, BIJ_, BP, podjela=2); lajsne(list(Rz.values()), .10, BP, .016); R = random.Random(12); G[0] = n
    # izlog: platforma, tri lutke, kocke sa stvarima
    p, q = LP.M_POD; e = .30; kutija((p + q) / 2, 0, (118.55 + z1) / 2, q - p, e - .03, z1 - 118.55 - .02, PRAH, bev=0); kutija((p + q) / 2, e - .03, (118.53 + z1) / 2, q - p + .02, .03, z1 - 118.53 - .01, SMR, bev=.004); B((p + q) / 2, .02, 118.555, q - p - .04, .015, .012, TOP)
    stavi(lutka_, 192.35, 119.25, .15, CRNA_, TEKSAS, "pamuk", "jakna", BIJELA_, (.86, .85, .82), None, 1, y=e); stavi(lutka_, 193.55, 119.05, -.1, KAMEL, CRNA_, "vuna", "kaput", CRNA_, (.10, .06, .04), BORDO, 2, y=e); stavi(lutka_, 195.55, 119.20, -.25, OKER_, TEGET, "vuna", "dzemper", None, (.30, .15, .07), None, 3, y=e)
    for x, z, h in ((194.55, 119.30, .42), (196.30, 119.05, .62)): kutija(x, e, z, .42, h, .42, BIJ_, bev=.004)
    stavi(torba, 194.55, 119.30, .2, BORDO, y=e + .42); stavi(cipele, 196.30, 119.05, .3, (.42, .20, .09), True, CRP, y=e + .62); stavi(cipele, 194.95, 119.45, -.2, BP, y=e)
    # kabine: tri, sa vratima, ogledalom, klupicom i kukom
    zk = LP.M_KAB[0]; g0 = G[0]
    for i, xk in enumerate(LP.M_KX): kutija(xk + .03, 0, (z0 + zk) / 2, .06, 2.20, zk - z0, PRAH, bev=.003) if i else None
    for xa, xb in LP.M_FR: kutija((xa + xb) / 2, 0, zk + .03, xb - xa, 2.20, .06, PRAH, bev=.003)
    kutija((x0 + LP.M_KX[-1] + .06) / 2, 2.05, zk + .03, LP.M_KX[-1] + .06 - x0, .15, .06, PRAH, bev=.003); kutija((x0 + LP.M_KX[-1] + .06) / 2, 2.20, zk + .03, LP.M_KX[-1] + .08 - x0, .03, .09, ORA, bev=.004); slova(Lice(zk + .06, 1), "KABINE", (x0 + LP.M_KX[-1]) / 2, 2.295, .16, MES, .015, -.02, n)
    for i in range(3):
        k = f"mod_kab{i + 1}"; vr = VRATA[k]; xm = (vr["a"] + vr["b"]) / 2; vrata_(k, n, BIJ_ if 0 else ORA, ram=ORA); G[0] = n; kutija(xm, .28, z0 + .012, .62, 1.70, .022, ORA, bev=.004); rv([(xm - .28, .31, z0 + .0245), (xm + .28, .31, z0 + .0245), (xm + .28, 1.95, z0 + .0245), (xm - .28, 1.95, z0 + .0245)], (0, 0, 1), OGLK); xl = (x0 if i == 0 else LP.M_KX[i] + .06); jastuk(xl + .16, .42, 112.12, .30, .08, .62, TKN("km_senf", (.80, .55, .17)), naduv=.2); kutija(xl + .16, .38, 112.12, .30, .045, .64, ORA, bev=.004); [B(xl + .16, .0, z, .26, .38, .035, ORA) for z in (111.86, 112.38)]
        [(valj(xl + .030, 1.66, z, .008, .06, MES, rot=(0, P2, 0), seg=8), lopta_(xl + .066, 1.66, z, .013, MES)) for z in (111.95, 112.25)]; B(xm, 2.17, 112.15, .5, .02, .05, CELI) if 0 else None
    stavi(gornji, LP.M_KX[1] + .095, 112.25, P2, TEKS2, .62, .5, "pamuk", "kosulja", 1.0, 5, 1.0, True, y=1.66)
    # lijevi zid: sipka sa odjecom, polica iznad, u sredini slozeni dzemperi
    zs = [(113.95, 115.15), (116.35, 117.75)]
    for (za, zb), S in zip(zs, ([("kaput", KAMEL), ("kaput", SIVA_), ("kaput", CRNA_), ("kaput", TEGET), ("jakna", MASL), ("jakna", CRNA_), ("jakna", BORDO), ("jakna", TEKSAS), ("jakna", KAMEL)], [("kosulja", BIJELA_), ("kosulja", TEKS2), ("kosulja", TEGET), ("kosulja", BIJELA_), ("kosulja", ROZE_), ("kosulja", MASL), ("dzemper", OKER_), ("dzemper", ZELEN_), ("dzemper", SIVA_), ("dzemper", BORDO), ("dzemper", BIJELA_)])):
        valj(x0 + .27, 1.70, (za + zb) / 2, .0125, zb - za + .06, MES, rot=(P2, 0, 0), seg=12); [B(x0 + .14, 1.69, z, .28, .02, .02, MES) for z in (za - .03, zb + .03)]; sprat_police(x0 + .19, (za + zb) / 2, 2.02, .38, zb - za + .12); kutija(x0 + .19, .10, (za + zb) / 2, .38, .03, zb - za + .12, SMR, bev=.003); [B(x0 + .19, 0, z, .34, .10, .03, SMR) for z in (za, zb)]; k = len(S)
        for i, (st, c) in enumerate(S): z = za + .06 + (zb - za - .12) * i / (k - 1); stavi(gornji, x0 + .27, z, R.uniform(-.10, .10), c, *({"kaput": (.98, .56, "vuna", "kaput", 1.0), "jakna": (.66, .56, "pamuk", "jakna", 1.0), "kosulja": (.72, .54, "pamuk", "kosulja", .8), "dzemper": (.60, .54, "vuna", "dzemper", .95)}[st]), i, y=1.70)
        [slozena_odjeca(x0 + .19, 2.045, za + .15 + j * .36, .30, .26, 3 + j % 2, 20 + j + int(za)) for j in range(int((zb - za) / .36))]; [stavi(cipele, x0 + .20, za + .18 + j * .34, P2, ((.09, .08, .08), (.36, .18, .08), (.80, .78, .74), (.14, .18, .28))[(j + int(za)) % 4], j % 2 == 0, y=.13) for j in range(int((zb - za) / .34))]
    kutija(x0 + .015, .10, 115.75, .03, 2.0, .98, PRAH, bev=.003); [sprat_police(x0 + .19, 115.75, y, .36, .96) for y in (.40, .80, 1.20, 1.60, 2.02)]; [slozena_odjeca(x0 + .19, y + .025, 115.75 + dz, .30, .27, 4 + (i + j) % 3, 40 + i * 3 + j) for i, y in enumerate((.40, .80, 1.20, 1.60)) for j, dz in enumerate((-.31, 0, .31))]; stavi(torba, x0 + .19, 115.55, P2, KAMEL, y=2.045); stavi(torba, x0 + .19, 115.98, P2, CRNA_, .28, .22, y=2.045)
    zg = 113.32; kutija(x0 + .014, .18, zg, .026, 1.95, .74, MES, bev=.006); rv([(x0 + .0285, .21, zg + .34), (x0 + .0285, .21, zg - .34), (x0 + .0285, 2.10, zg - .34), (x0 + .0285, 2.10, zg + .34)], (1, 0, 0), OGLK)
    # desni zid: majice i pantalone u dva reda, pa obuca
    za, zb = 114.20, 116.10; MJ = [BIJELA_, CRNA_, SIVA_, TEGET, OKER_, ZELEN_, BORDO, TEKS2, ROZE_, MASL]; PN = [TEKSAS, TEKSAS, TEKS2, CRNA_, SIVA_, KAMEL, TEGET, MASL]
    for y, L in ((2.02, MJ), (1.02, PN)):
        valj(x1 - .27, y, (za + zb) / 2, .0125, zb - za + .06, MES, rot=(P2, 0, 0), seg=12); [B(x1 - .14, y - .01, z, .28, .02, .02, MES) for z in (za - .03, (za + zb) / 2, zb + .03)]; k = 17
        for i in range(k):
            z = za + .07 + (zb - za - .14) * i / (k - 1)
            if abs(z - (za + zb) / 2) > .03: c = L[(i // 2) % len(L)]; stavi(gornji, x1 - .27, z, PI + R.uniform(-.12, .12), c, .66, .19, "pamuk", "majica", .55, i, y=y) if y > 1.5 else stavi(pantalone, x1 - .27, z, PI + R.uniform(-.10, .10), c, .80, sj=i, y=y)
    kutija(x1 - .015, .10, 117.30, .03, 2.05, 1.86, PRAH, bev=.003); CP = [((.09, .08, .08), 1), ((.86, .85, .82), 0), ((.38, .19, .09), 1), ((.16, .22, .36), 0), ((.62, .16, .14), 0), ((.24, .26, .20), 1), ((.70, .60, .46), 0)]
    for r, y in enumerate((.18, .56, .94, 1.32, 1.70)): sprat_police(x1 - .17, 117.30, y, .32, 1.82); B(x1 - .33, y - .002, 117.30, .008, .006, 1.80, TOP); [stavi(cipele, x1 - .17, 116.62 + j * .34, -P2, CP[(r * 3 + j) % 7][0], CP[(r * 3 + j) % 7][1] == 1, y=y + .025) for j in range(5)]
    slova_x1 = lambda T, z, y, h: stavi(lambda: slova(Lice(0, 1), T, 0, y, h, TAM_ if 0 else CRP, .010, .004, n), x1, z, -P2); slova_x1("OBUĆA", 117.30, 2.28, .13); slova_x1("MAJICE I PANTALONE", 115.15, 2.32, .11)
    # sredina: sto sa slozenom odjecom, slobodan stalak, klupa za probanje obuce
    xs, zt = LP.M_STO; kutija(xs, .74, zt, 1.60, .04, .80, SMR, bev=.006); [B(xs + s * .74, 0, zt + r * .34, .035, .74, .035, CRP) for s in (-1, 1) for r in (-1, 1)]; kutija(xs, .20, zt, 1.50, .025, .70, SMR, bev=.003); [slozena_odjeca(xs - .58 + i * .385, .78, zt + r * .19, .30, .28, 3 + (i + r) % 3, 60 + i * 2 + r) for i in range(4) for r in (-1, 1) if (i, r) != (3, 1)]; stavi(torba, xs + .575, zt + .19, .3, (.20, .24, .16), .26, .20, .10, y=.78); [slozena_odjeca(xs - .5 + i * .5, .225, zt, .40, .36, 5, 80 + i) for i in range(3)]
    xs, zt = LP.M_STAL; w = 1.50; valj(xs, 1.48, zt, .015, w, MES, rot=(0, P2, 0), seg=14); [(valjak(xs + s * w / 2, .03, zt, .015, 1.46, MES, seg=12), kutija(xs + s * w / 2, .015, zt, .04, .025, .52, MES, bev=.005), [lopta_(xs + s * w / 2, .012, zt + r * .24, .014) for r in (-1, 1)]) for s in (-1, 1)]; k = 13; [stavi(gornji, xs - .66 + i * 1.32 / (k - 1), zt, P2 + R.uniform(-.12, .12), (TEGET, TEGET, BORDO, BORDO, SIVA_, SIVA_, OKER_, OKER_, ZELEN_, ZELEN_, KAMEL, CRNA_, CRNA_)[i], .62, .54, "vuna", "dzemper", .92, i, y=1.48) for i in range(k)]
    uvezi("Ottoman_01", *(lambda q: (q[0], 0, q[1]))(LP.M_KLU), P2, vis=.45); stavi(cipele, 194.95, 117.55, 2.6, (.38, .19, .09), True, y=0); uvezi("potted_plant_02", x1 - .42, 0, 113.70, .8, vis=1.35)
    # pult i zid iza njega
    (xa, za, xb, zb), xm = LP.M_KASA, (LP.M_KASA[0] + LP.M_KASA[2]) / 2; kutija(xm, 0, (za + zb) / 2 - .01, xb - xa - .04, 1.0, zb - za - .05, PRAH, bev=.004); k = int((xb - xa) / .066); [B(xa + (i + .5) * (xb - xa) / k, .06, zb - .016, .036, .92, .030, ORA) for i in range(k)]; kutija(xm, 1.0, (za + zb) / 2, xb - xa + .03, .045, zb - za + .04, mat("lk_mermer", tex=mermer(), rough=.16), bev=.008)
    uvezi("CashRegister_01", xb - .42, 1.045, 113.36, PI, vis=.34) if 0 else (stavi(monitor, xb - .40, 113.32, PI - .25, y=1.045)); [slozena_odjeca(xa + .30, 1.05, 113.36, .28, .30, 2, 91)]; stavi(torba, xm - .10, 113.36, .1, (.86, .80, .70), .30, .30, .11, y=1.045); k = int((x1 - 192.75) / .075); [B(192.75 + (i + .5) * .075, .10, z0 + .02, .045, V - .16, .036, ORA, bez=("z-",)) for i in range(k)]; slova(Lice(z0, 1), "MODA", xm, 2.25, .42, MES, .03, .045, n); kutija(xm, 1.55, z0 + .16, 2.3, .03, .26, SMR, bev=.003); [stavi(torba, xm - .85 + i * .56, z0 + .18, .1 * (i - 1.5), c, .30, .23, .11, y=1.58) for i, c in enumerate((KAMEL, CRNA_, BORDO, (.20, .24, .16)))]; kutija(xm, .0, z0 + .24, 2.3, .85, .40, BIJ_, bev=.004); [B(xm - 1.15 + (i + .5) * .575, .05, z0 + .444, .555, .77, .010, SMR) for i in range(4)]
    # plafon
    for x, s in ((191.35, -1), (194.85, 1)): reflektori(x, 113.6, 118.0, V, 5, s)
    reflektori(196.05, 112.0, 113.4, V, 2, -1) if 0 else None; B((p + q) / 2, V - .030, 118.65, q - p - .6, .030, .035, CRP); [(B(p + .5 + i * (q - p - 1) / 3, V - .085, 118.65, .05, .06, .03, CRP), valj(p + .5 + i * (q - p - 1) / 3, V - .155, 118.67, .042, .15, CRP, rot=(.45, 0, 0), seg=16), lopta(p + .5 + i * (q - p - 1) / 3, V - .222, 118.705, .030, TOP)) for i in range(4)]; [stavi(visilica, x, 113.4, 0, V, 2.05, .13, MES, "zvono") for x in (xm - .5, xm + .5)]
    uvezi("security_camera_01", x1 - .30, V - .42, z0 + .30, -PI / 4, vis=.24); B(v, .002, 119.35, 1.3, .014, .85, mat("z_otirac2", (.10, .10, .11), 1)); istresi(); bez_stakla(); return dict(PECE={n: 2048})


# ================= prodavnica tehnike =================
def prizor(i, w=512, h=288):                                # slike na ekranima, napravljene ovdje: planine, more, grad nocu, suma, balon, talasi
    f = f"svijet/slike/ekran_prizor{i}.jpg"; r = np.random.default_rng(i + 3); yy, xx = np.mgrid[0:h, 0:w].astype("f4"); u, t = xx / w, yy / h; C_ = lambda a, b, k: np.array(a, "f4") * (1 - k[..., None]) + np.array(b, "f4") * k[..., None]
    gr = lambda y0, amp, sj: y0 + amp * sum(np.sin(u * 2 * np.pi * q + sj * q * 1.7) / q ** 1.1 for q in (1, 2, 3, 5, 9, 17))
    if i == 0:
        im = C_((255, 150, 90), (90, 60, 130), 1 - t); s = np.hypot((u - .66) * 1.78, t - .42); im = np.where((s < .085)[..., None], (255, 236, 190), im + (np.exp(-s * 5) * 70)[..., None])
        for k, (y, c) in enumerate(((.55, (150, 84, 120)), (.68, (92, 54, 98)), (.82, (40, 28, 60)))): im = np.where((t > gr(y, .045 + .01 * k, k + 2))[..., None], c, im)
    elif i == 1:
        im = np.where((t < .46)[..., None], C_((70, 150, 220), (200, 230, 245), t / .46), C_((40, 150, 180), (10, 60, 110), (t - .46) / .54)); im = im + ((t > .46) * (np.sin(xx * .09 + np.sin(yy * .35) * 3) * np.sin(yy * (1.6 - t)) > .82) * 60)[..., None]; im = np.where((t > .86 + .05 * np.sin(u * 5))[..., None], (232, 208, 160), im)
    elif i == 2:
        im = C_((12, 14, 40), (70, 40, 90), t); x = 0
        while x < w:
            b = int(r.integers(22, 60)); y0 = int(h * r.uniform(.25, .7)); im[y0:, x:x + b] = np.array((14, 16, 30)) + r.integers(0, 12)
            for a in range(y0 + 6, h - 6, 11):
                for c in range(x + 5, x + b - 6, 10):
                    if r.random() < .45: im[a:a + 5, c:c + 5] = ((255, 214, 130), (180, 220, 255))[int(r.random() < .25)]
            x += b + int(r.integers(0, 6))
    elif i == 3:
        im = C_((210, 232, 214), (120, 170, 140), t)
        for k in range(4):
            c = np.array(((128, 168, 142), (82, 130, 104), (44, 92, 70), (18, 52, 40))[k]); x = xx / w * (9 - k * 1.6) + k * .37; im = np.where((t > .34 + .13 * k + np.abs((x % 1) - .5) * (.40 + .06 * k) - .10 * np.sin(np.floor(x) * 2.3))[..., None], c, im)
    elif i == 4:
        im = C_((96, 180, 236), (232, 244, 250), t)
        for bx, by, br, c1, c2 in ((.30, .38, .17, (230, 70, 60), (250, 210, 90)), (.68, .28, .11, (60, 110, 200), (240, 240, 240)), (.86, .55, .07, (240, 150, 50), (120, 50, 120))):
            dx, dy = (u - bx) * 1.78, t - by; s = np.hypot(dx, dy * np.where(dy > 0, .85, 1)); im = np.where((s < br)[..., None], np.where((np.floor(np.arcsin(np.clip(dx / np.sqrt(np.maximum(br * br - dy * dy, 1e-5)), -1, 1)) * 3.2) % 2 == 0)[..., None], c1, c2), im); im = np.where(((np.abs(dx) < br * .16) & (dy > br * 1.35) & (dy < br * 1.65))[..., None], (120, 80, 50), im)
        im = np.where((t > gr(.88, .02, 4))[..., None], (92, 150, 90), im)
    else:
        q = np.sin(u * 5 + np.sin(t * 6 + u * 3) * 1.6) * .5 + .5; im = C_((20, 30, 90), (240, 80, 130), q); im = im + (np.exp(-np.abs(np.sin(u * 5 + t * 7)) * 9) * 90)[..., None]
    Image.fromarray(np.clip(im, 0, 255).astype("u1")).save(f, quality=90); return f


def ekrani_mali(f="ekran_mali.jpg", kol=4, red=2, w=150, h=300):                 # ekrani telefona i tableta na jednoj slici
    im = Image.new("RGB", (w * kol, h * red)); r = random.Random(4)
    for i in range(kol * red):
        x, y = (i % kol) * w, (i // kol) * h; p = Image.open(f"svijet/slike/ekran_prizor{i % 6}.jpg"); k = r.randint(0, p.width - 146); im.paste(p.crop((k, 0, k + 144, 288)).resize((w, h)), (x, y)); d = ImageDraw.Draw(im); t = "0%d:%02d" % (r.randint(7, 9), r.randint(0, 59)); d.text((x + w / 2, y + 48), t, font=slovo(38, "Bold"), fill=(255, 255, 255), anchor="mm")
        for a in range(4):
            for b in range(2 if i % 2 else 1): d.rounded_rectangle([x + 14 + a * 32, y + h - 48 - b * 38, x + 40 + a * 32, y + h - 22 - b * 38], 7, fill=((236, 92, 80), (88, 170, 240), (110, 200, 120), (250, 196, 80), (180, 120, 220))[(a + b + i) % 5])
    im.save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


KUT = ["LAPTOP", "TELEFON", "SLUŠALICE", "ZVUČNIK", "KONZOLA", "KAMERA", "TABLET", "MIŠ"]


def kutije_slika(f="kutije_tehnika.jpg", w=256):            # prednje strane kutija: crtez i naziv
    im = Image.new("RGB", (w * 4, w * 2)); d = ImageDraw.Draw(im)
    for i, n in enumerate(KUT):
        x, y = (i % 4) * w, (i // 4) * w; p, c = (((244, 244, 242), (40, 44, 52)), ((28, 34, 48), (236, 240, 246)), ((236, 120, 62), (255, 255, 255)), ((30, 110, 150), (255, 255, 255)))[(i + i // 4) % 4]; d.rectangle([x, y, x + w, y + w], fill=p); m = (x + w / 2, y + 112); R_ = lambda a, b, e, g, q=8, **k: d.rounded_rectangle([m[0] + a, m[1] + b, m[0] + e, m[1] + g], q, **k); O_ = lambda a, b, r, **k: d.ellipse([m[0] + a - r, m[1] + b - r, m[0] + a + r, m[1] + b + r], **k)
        if i == 0: R_(-66, -48, 66, 36, fill=c); R_(-58, -40, 58, 28, 3, fill=(90, 150, 200)); R_(-84, 38, 84, 48, 5, fill=c)
        elif i in (1, 6): a = 34 if i == 1 else 60; R_(-a, -62, a, 62, 12, fill=c); R_(-a + 7, -52, a - 7, 52, 4, fill=(90, 150, 200))
        elif i == 2: d.arc([m[0] - 54, m[1] - 60, m[0] + 54, m[1] + 48], 180, 360, fill=c, width=11); R_(-66, -8, -38, 50, 12, fill=c); R_(38, -8, 66, 50, 12, fill=c)
        elif i == 3: R_(-42, -62, 42, 62, 10, fill=c); O_(0, 22, 28, fill=p); O_(0, 22, 13, fill=c); O_(0, -32, 14, fill=p)
        elif i == 4: R_(-80, -20, 10, 26, 6, fill=c); R_(22, -12, 86, 26, 18, fill=c); O_(40, 6, 6, fill=p); O_(68, 6, 6, fill=p)
        elif i == 5: R_(-66, -32, 66, 46, 12, fill=c); R_(-28, -50, 28, -28, 6, fill=c); O_(0, 8, 28, fill=p); O_(0, 8, 17, fill=(90, 150, 200))
        else: R_(-34, -56, 34, 56, 34, fill=c); d.line([m[0], m[1] - 56, m[0], m[1] - 14], fill=p, width=4)
        d.text((x + w / 2, y + w - 42), n, font=slovo(30, "Black"), fill=c, anchor="mm")
    im.save(f"svijet/slike/{f}", quality=92); return mat("lk_kutije_teh", rough=.45, tex=f"svijet/slike/{f}")


def kutija_t(i, x, y, z, s=.24, d=.12, ry=0.0):             # kutija proizvoda, prednja strana ka ry
    m = kutije_slika() if "lk_kutije_teh" not in bpy.data.materials else bpy.data.materials["lk_kutije_teh"]; i %= 8; a, b = (i % 4) / 4, 1 - (i // 4) / 2; c, q = math.cos(ry), math.sin(ry); T = lambda u, v, w: (x + u * c + w * q, y + v, z + w * c - u * q); h = s
    strane = [((-1, 0), (1, 0), d / 2, (q, 0, c)), ((1, 0), (-1, 0), -d / 2, (-q, 0, -c))]
    for (u0, _), (u1, _), w, n in strane: rv([T(u0 * s / 2, 0, w), T(u1 * s / 2, 0, w), T(u1 * s / 2, h, w), T(u0 * s / 2, h, w)], n, m, uvs=[(a, b - .5), (a + .25, b - .5), (a + .25, b), (a, b)])
    e = .008
    for u in (-1, 1): rv([T(u * s / 2, 0, d / 2), T(u * s / 2, 0, -d / 2), T(u * s / 2, h, -d / 2), T(u * s / 2, h, d / 2)], (u * c, 0, -u * q), m, uvs=[(a + e, b - .5 + e), (a + .03, b - .5 + e), (a + .03, b - e), (a + e, b - e)])
    rv([T(-s / 2, h, d / 2), T(s / 2, h, d / 2), T(s / 2, h, -d / 2), T(-s / 2, h, -d / 2)], (0, 1, 0), m, uvs=[(a + e, b - .04), (a + .25 - e, b - .04), (a + .25 - e, b - e), (a + e, b - e)])


def tv(i, w=1.30, stalak=None):                             # ekran ka +z, donja ivica na y=0, ledja na z=0; stalak: koliko je pod ispod
    h = w * .5625 + .03; m = mat(f"ekran_prizor{i % 6}", rough=.22, tex=f"svijet/slike/ekran_prizor{i % 6}.jpg"); kutija(0, 0, .030, w, h, .028, CRP, bev=.006); kutija(0, h * .18, .010, w * .55, h * .5, .030, CRP, bev=.008); rv([(-w / 2 + .012, .018, .0446), (w / 2 - .012, .018, .0446), (w / 2 - .012, h - .012, .0446), (-w / 2 + .012, h - .012, .0446)], (0, 0, 1), m, uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])
    if stalak: valjak(0, -stalak, .0, .022, stalak + .2, CELI, seg=14); kutija(0, -stalak, .02, .52, .014, .30, CELI, bev=.005)


def mali_ekran(i, w=.074, h=.156, nagib=1.12, polozen=False):          # telefon ili tablet na staklenom stalku, ka +z
    if polozen: w, h = h, w
    n = PI / 2 - nagib; c, s = math.cos(n), math.sin(n); T = lambda u, v, d: (u, .035 + v * c + d * s, .02 - v * s + d * c); o = novo("k", C(*T(0, h / 2, 0)), (-n, 0, 0), (w, .009, h)); zavrsi(o, CRP, 1, .004); a, b = (i % 4) / 4, 1 - (i % 8 // 4) / 2; U_ = [(a, b - .5), (a + .25, b - .5), (a + .25, b), (a, b)]
    rv([T(-w / 2 + .004, .004, .0052), T(w / 2 - .004, .004, .0052), T(w / 2 - .004, h - .004, .0052), T(-w / 2 + .004, h - .004, .0052)], (0, s, c), mat("ekran_mali", rough=.2, tex="svijet/slike/ekran_mali.jpg"), uvs=U_ if not polozen else [U_[1], U_[2], U_[3], U_[0]]); kutija(0, 0, -.01, w * .7, .008, .10, BP, bev=.003); kutija(0, .004, -.028, w * .4, .09, .010, BP, bev=.003, rx=-n)


def slusalice(m=None):                                      # na stalku, gledaju ka +z
    m = m or CRP; kutija(0, 0, 0, .10, .010, .10, BP, bev=.004); valjak(0, .01, 0, .007, .20, CELI, seg=10); sipka([(.078 * math.cos(u), .135 + .085 * math.sin(u), 0) for u in np.linspace(-.25, PI + .25, 9)], .0085, m, 8, 2); [(valj(s * .078, .105, 0, .034, .026, m, rot=(0, PI / 2, 0), seg=18), valj(s * .062, .105, 0, .031, .014, ANTR, rot=(0, PI / 2, 0), seg=18)) for s in (-1, 1)]


def zvucnik(w=.20, h=.34, d=.22, m=None): kutija(0, 0, 0, w, h, d, m or CRP, bev=.010); [(tokar_z(0, y, d / 2, [(r, .0), (r, .008), (r * .88, .010), (r * .80, -.004), (r * .28, -.018), (.0, -.008)], m2, 24)) for y, r, m2 in ((h * .34, w * .38, SIVP), (h * .78, w * .17, SIVP))]
def mikrotalasna(m=None): m = m or BP; kutija(0, 0, .18, .48, .28, .34, m, bev=.008); kutija(-.06, .025, .352, .33, .23, .010, CRP, bev=.004); kutija(.175, .025, .352, .10, .23, .008, SIVP, bev=.003); B(.175, .19, .358, .07, .035, .004, mat("ekran_sat", (.05, .22, .20), .3)); [valj(.175, .12 - i * .055, .360, .016, .014, CELI, rot=(PI / 2, 0, 0), seg=14) for i in range(2)]; B(.09, .05, .366, .014, .18, .020, CELI)


CIJENE_ = {"t_tv1": ("Televizor 55", 0, 0, 64900), "t_tv2": ("Televizor 43", 0, 0, 39900), "t_lap1": ("Laptop za školu", 0, 0, 49900), "t_lap2": ("Laptop", 0, 0, 89900), "t_tel1": ("Telefon", 0, 0, 21900), "t_tel2": ("Telefon, veći", 0, 0, 57900), "t_tab": ("Tablet", 0, 0, 32900), "t_slu": ("Slušalice", 0, 0, 8900), "t_zvu": ("Zvučnik", 0, 0, 12900), "t_kon": ("Konzola", 0, 0, 58900), "t_fri": ("Frižider", 0, 0, 52900), "t_ves": ("Veš mašina", 0, 0, 38900), "t_mik": ("Mikrotalasna", 0, 0, 10900), "t_mon": ("Monitor", 0, 0, 24900)}


def lok_tehnika():
    n = LP.T_; V = LP.LOKALI["tehnika"]["vis"]; x0, z0, x1, z1 = SOBE[n]; v = LP.TV_; Z_ = lambda i, c: mat("lk_zid_" + i, tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.3, tint=c); BIJ_, PLV = Z_("tbijeli", (.98, 1.0, 1.02)), Z_("tplavi", (.09, .17, .30)); a, b, t = v - .57, v + .57, 2.89; POD = mat("lk_pod_teh", tex="svijet/slike/plocice_prod.jpg", nor=f"{PH}/large_floor_tiles_02/normala.jpg", rough=.30, jac=.2, tint=(1.0, 1.02, 1.06)); EP = lambda i: mat(f"ekran_prizor{i % 6}", rough=.22, tex=f"svijet/slike/ekran_prizor{i % 6}.jpg"); LAP = lambda i: laptop(1.9, EP(i)); P2 = PI / 2; G[0] = n
    [prizor(i) for i in range(6)]; ekrani_mali(); kutije_slika()
    Rz = soba3(n, POD, {"z0": PLV, "z1": BIJ_, "x0": PLV, "x1": BIJ_}, V, {"z1": [(a, b, 0, t)] + LP.IZLOZI["tehnika"]}, 2.2); vrata_lokala("tehnika", OKB, 2.3, .85, .45); izlozi_iznutra("tehnika", OKB, BIJ_, BP, podjela=2); lajsne(list(Rz.values()), .10, CELI, .014); R = random.Random(21)
    CJ = cjenovnici(list(CIJENE_), "cijene_tehnika.jpg")
    # izlog: tri televizora na stalcima i niska bijela klupa sa laptopovima, sve ka ulici
    p, q = LP.T_POD; e = .30; kutija((p + q) / 2, 0, (118.60 + z1) / 2, q - p, e - .03, z1 - 118.60 - .02, BIJ_, bev=0); kutija((p + q) / 2, e - .03, (118.58 + z1) / 2, q - p + .02, .03, z1 - 118.58 - .01, BP, bev=.004); B((p + q) / 2, .02, 118.605, q - p - .04, .015, .012, TOP)
    [stavi(tv, x, 118.86, 0, i, w, y - e, y=y) for i, (x, w, y) in enumerate(((200.35, 1.35, 1.12), (201.95, 1.35, 1.12), (203.45, 1.12, 1.20)))]; kutija((p + q) / 2, e, 119.42, q - p - .5, .40, .46, BP, bev=.010); [(stavi(LAP, 199.95 + i * .92, 119.40, .12 * (1 - i % 3), i + 3, y=e + .40), CJ("t_lap2" if i % 2 else "t_lap1", 199.95 + i * .92 + .33, 119.52, e + .401, 0, .12)) for i in range(5)]
    # lijevi zid: televizori u dva reda, ispod polica sa zvucnicima
    za, zb = 113.95, 118.05; zm = (za + zb) / 2; k = 1.30
    for r, y in enumerate((.92, 1.78)): [stavi(tv, x0, zm + (j - 1) * 1.37, P2, (r * 3 + j + r) % 6, k, y=y) for j in range(3)]
    [B(x0 + .012, y, zm, .02, .012, zb - za, TOP) for y in (.86, 2.60)]; kutija(x0 + .20, .10, zm, .38, .36, zb - za, BP, bev=.008); [B(x0 + .392, .13, zm + (j - 1.5) * 1.025, .006, .30, 1.0, SIVP) for j in range(4)]; [stavi(zvucnik, x0 + .19, zm + z, P2, .16, .28, .18, m, y=.46) for z, m in ((-1.86, CRP), (-.70, BP), (.70, BP), (1.86, CRP))]; [(kutija(x0 + .20, .46, zm + z, .09, .065, .92, CRP, bev=.015)) for z in (-1.30,)]; uvezi("gaming_console", x0 + .20, .46, zm + .02, P2, sir=.30); uvezi("gamepad", x0 + .27, .46, zm + .36, P2 + .3, sir=.16); uvezi("boombox", x0 + .19, .46, zm + 1.30, P2, vis=.24)
    [CJ(*q_) for q_ in (("t_tv1", x0 + .30, zm - 1.60, .461, P2, .13), ("t_zvu", x0 + .30, zm - .50, .461, P2, .13), ("t_kon", x0 + .32, zm + .20, .461, P2, .13), ("t_tv2", x0 + .30, zm + 1.62, .461, P2, .13))]
    # kutak za probanje igre
    [komad(q_[0], q_[1], q_[2], math.radians(q_[3])) for q_ in LP.T_KOM]; uvezi("gamepad", 200.82, .42, 115.80, P2 + PI, sir=.16); uvezi("gamepad", 200.80, .42, 116.20, P2 + PI - .4, sir=.16)
    # sto sa telefonima, tabletima i laptopovima
    xs, zs, w, d = LP.T_STO; kutija(xs, .88, zs, w, .05, d, BP, bev=.012); [kutija(xs + s * (w / 2 - .10), 0, zs + r * (d / 2 - .16), .07, .88, .07, ORA, bev=.006) for s in (-1, 1) for r in (-1, 1)]; kutija(xs, .72, zs, w - .24, .16, d - .36, ORA, bev=.006); B(xs, .932, zs, .03, .16, d - .3, BP); B(xs, 1.092, zs, .05, .012, d - .28, CELI)
    for i in range(6): z = zs - d / 2 + .22 + i * (d - .44) / 5; stavi(mali_ekran, xs + .27, z, P2, i, *((.074, .156) if i < 4 else (.17, .25)), y=.93)
    CJ("t_tel1", xs + .40, zs - .55, .931, P2, .10); CJ("t_tel2", xs + .40, zs + .08, .931, P2, .10); CJ("t_tab", xs + .40, zs + .62, .931, P2, .10); [stavi(LAP, xs - .27, zs - .62 + i * .62, -P2, i * 2 + 1, y=.93) for i in range(3)]; CJ("t_lap1", xs - .38, zs - .31, .931, -P2, .10); CJ("t_lap2", xs - .38, zs + .31, .931, -P2, .10)
    # desni zid: police sa slusalicama, zvucnicima, kutijama
    za, zb = 114.05, 118.20; zm = (za + zb) / 2; kutija(x1 - .012, .10, zm, .024, 2.30, zb - za, PLV, bev=.003); [kutija(x1 - .19, .05, z, .37, 2.36, .03, BP, bev=.003) for z in (za, zm, zb)]; kutija(x1 - .19, 2.40, zm, .38, .20, zb - za + .03, BP, bev=.004)
    for r, y in enumerate((.12, .56, 1.00, 1.42, 1.84)):
        kutija(x1 - .19, y, zm, .36, .025, zb - za, BP, bev=.003); B(x1 - .36, y - .010, zm, .012, .008, zb - za - .06, TOP)
        for h in (0, 1):
            zz = za + .06 + h * (zb - za) / 2; L = (zb - za) / 2 - .12
            if (r, h) == (2, 0): [stavi(slusalice, x1 - .17, zz + .14 + j * .30, -P2 + .1, (CRP, BP, CRVN, PLVT, CRP, SIVP)[j], y=y + .025) for j in range(6)]; CJ("t_slu", x1 - .33, zz + .86, y + .025, -P2, .10)
            elif (r, h) == (2, 1): [stavi(zvucnik, x1 - .17, zz + .15 + j * .36, -P2, (.16, .20, .14, .22, .16)[j], (.24, .30, .20, .32, .26)[j], .18, (CRP, BP, ORA, CRP, CRVN)[j], y=y + .025) for j in range(5)]; CJ("t_zvu", x1 - .33, zz + .33, y + .025, -P2, .10)
            elif (r, h) == (3, 1): [stavi(mali_ekran, x1 - .17, zz + .15 + j * .30, -P2, j + 2, .17, .25, y=y + .025) for j in range(6)]; CJ("t_tab", x1 - .33, zz + 1.5, y + .025, -P2, .10)
            elif (r, h) == (3, 0): [stavi(monitor, x1 - .14, zz + .30 + j * .64, -P2, mat("ekran_prizor%d" % (j + 3), rough=.22, tex=f"svijet/slike/ekran_prizor{j + 3}.jpg") if 0 else None, .50, False, y=y + .025) if 0 else stavi(tv, x1 - .10, zz + .32 + j * .62, -P2, j + 3, .56, y=y + .032) for j in range(3)]; CJ("t_mon", x1 - .33, zz + .64, y + .025, -P2, .10)
            else:
                z = zz + .13; j = 0
                while z < zz + L - .06: s = (.24, .30, .20, .26)[(j + r) % 4]; kutija_t(r * 3 + h * 2 + j, x1 - .19, y + .025, z + s / 2 - .10, s, .20, -P2 + R.uniform(-.06, .06)); z += s + .03; j += 1
    stavi(lambda: slova(Lice(0, 1), "ZVUK I SLIKA", 0, 2.44, .11, PLVT, .010, .004, n), x1 - .38, zm, -P2)
    # bijela tehnika uz zadnji zid
    stavi(frizider, 199.62, z0, 0, 1.78, .60); stavi(frizider, 200.28, z0, 0, 1.60, .60); [stavi(ves, 200.94 + i * .64, z0, 0) for i in range(2)]; [stavi(ves, 201.58, z0, 0, y=.86)]; stavi(mikrotalasna, 200.94, z0 + .08, 0, y=.862); stavi(mikrotalasna, 200.94, z0 + .08, 0, CELI, y=1.30); kutija(200.94, 1.26, z0 + .22, .58, .03, .40, BP, bev=.004); [B(200.94 + s * .27, .862, z0 + .22, .02, .40, .36, BP) for s in (-1, 1)]
    slova(Lice(z0, 1), "BELA TEHNIKA", 200.58, 2.20, .20, SVJ, .02, .02, n); CJ("t_fri", 199.62, z0 + .30, 1.782, 0, .15); CJ("t_ves", 201.58, z0 + .45, 1.722, 0, .13); CJ("t_mik", 200.94, z0 + .30, 1.581, 0, .13)
    slika_na_zidu(202.62, 1.62, z0, .78, 1.08, reklama("teh_servis.jpg", "Servis\ntelefona", "gotovo za jedan dan", (236, 120, 62), (30, 60, 96), znak="krug", u="1"), 0, CELI, .018)
    # pult, police sa kutijama iza njega, naziv
    (xa, za, xb, zb), xm = LP.T_KASA, (LP.T_KASA[0] + LP.T_KASA[2]) / 2; kutija(xm, 0, (za + zb) / 2 - .01, xb - xa - .04, 1.0, zb - za - .05, BP, bev=.006); B(xm, .30, zb - .030, xb - xa - .04, .40, .012, PLVT); slova(Lice(zb - .024, 1), "KASA I SERVIS", xm, .43, .13, SVJ, .008, .0, n); B(xm, .96, zb - .02, xb - xa - .1, .014, .02, TOP); kutija(xm, 1.0, (za + zb) / 2, xb - xa + .03, .045, zb - za + .04, ORA, bev=.008); stavi(monitor, xb - .42, 113.52, PI - .25, y=1.045); papiri(xm - .15, 1.046, 113.60, 3, 7); stavi(LAP, xa + .32, 113.55, .15, 0, y=1.045); kutija(xm + .15, 1.045, 113.62, .09, .055, .16, CRP, bev=.010, rx=-.2)
    kutija(xm, .0, z0 + .17, 2.6, 2.0, .02, BP, bev=.002) if 0 else None
    for r, y in enumerate((.10, .52, .94, 1.36)):
        kutija(xm, y, z0 + .17, 2.6, .025, .32, BP, bev=.003); x = xm - 1.24; j = 0
        while x < xm + 1.10: s = (.30, .24, .27, .33)[(j * 3 + r) % 4]; kutija_t(j + r * 2, x + s / 2, y + .025, z0 + .17, s, .22, R.uniform(-.05, .05)); x += s + .025; j += 1
    [kutija(xm + s * 1.315, .04, z0 + .17, .03, 1.75, .34, BP, bev=.003) for s in (-1, 1)]; kutija(xm, 1.76, z0 + .17, 2.66, .03, .34, BP, bev=.003); slova(Lice(z0, 1), "TEHNIKA", xm, 2.16, .40, SVJ, .03, .045, n)
    # plafon: duga svijetla linija u pravougaoniku
    for z in (113.6, 117.4): B((x0 + x1) / 2, V - .035, z, 5.6, .035, .07, CRP); B((x0 + x1) / 2, V - .040, z, 5.56, .008, .05, SJAJ)
    for x in (200.2, 205.8): B(x, V - .035, 115.5, .07, .035, 3.8, CRP); B(x, V - .040, 115.5, .05, .008, 3.76, SJAJ)
    [stavi(visilica, xs, zs + s * .5, 0, V, 2.0, .15, PLVT, "tanjir") for s in (-1, 1)]; uvezi("security_camera_01", x1 - .30, V - .42, z0 + .30, -PI / 4, vis=.24); uvezi("potted_plant_02", 202.62, 0, 118.10, .8, vis=1.15); B(v, .002, 119.35, 1.3, .014, .85, mat("z_otirac2", (.10, .10, .11), 1)); istresi(); bez_stakla(); return dict(PECE={n: 2048})
