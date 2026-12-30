"""Unutrasnjost javnih prostora na ulici (dio novo.py). Raspored je u lokali_plan.py. Svaki komad namjestaja je svoja funkcija oko (0,0), okrenut ka +z, i stavlja se sa stavi().
Grupe: lok_<ime>, lok_<ime>_kuh, lok_<ime>_wc (ispeceno), lok_<ime>_sitno, vrata_*, krilo_*.
"""
import lokali_plan as LP
from lokali_plan import FL, DEB
STRANA.update({"metal_stool_01": 2600, "round_wooden_table_01": 3000, "sofa_02": 9000, "fancy_picture_frame_01": 900, "hanging_picture_frame_02": 700, "hanging_picture_frame_03": 900, "wine_bottles_01": 1500, "carrot_cake": 1500, "strawberry_chocolate_cake": 2200, "croissant": 420, "tea_set_01": 2600, "side_table_tall_01": 1800, "mid_century_lounge_chair": 6500, "modern_coffee_table_01": 900, "industrial_wall_sconce": 1400, "CashRegister_01": 5000, "potted_plant_02": 7000, "potted_plant_01": 5000, "potted_plant_04": 4000})
KONJ = mat("lk_konjak", (.27, .105, .045), .42); TUFT = mat("lk_dugme", (.16, .06, .025), .5); LAMP_ = mat("lk_lamperija", (.052, .118, .098), .42); KREZ = mat("lk_zid", tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.94, jac=.35, tint=(1.06, .99, .86)); CIGU = mat("lk_cigla", tex=f"{PH}/red_brick/boja.jpg", nor=f"{PH}/red_brick/normala.jpg", hrap=f"{PH}/red_brick/hrapavost.jpg", jac=.9, tint=(1.12, .98, .90))
EMZ = mat("lk_emajl_zeleni", (.035, .10, .075), .28); UNB = mat("lk_sjenilo_unutra", (.80, .74, .60), .7); TOP = mat("lk_sijalica_topla", (1, .90, .70), .4, emit=(1, .78, .46)); PORC = mat("lk_porcelan", (.84, .83, .80), .14); KAFA = mat("lk_kafa", (.055, .022, .010), .25); PJENA = mat("lk_pjena", (.62, .42, .24), .6); CELI = mat("lk_celik", (.60, .60, .60), .25, .9)
TAB = mat("lk_tabla", (.030, .034, .032), .85)


def mreza(V, F_, m, uv=1.0, glatko=True, g=None):          # nasa mreza -> predmet, strane gledaju napolje
    me = bpy.data.meshes.new("m"); me.from_pydata([C(*v) for v in V], [], F_); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("m", me); bpy.context.collection.objects.link(o); return zavrsi(o, m, uv, 0, glatko, g=g)


def tokar(x, y, z, P, m, seg=20, g=None, uv=1.0):          # okrugao komad iz profila [(poluprecnik, visina)]; ista tacka dvaput je ostra ivica
    V, F_ = [], []; pre = None
    for i, (r, h) in enumerate(P):
        red = [len(V) + k for k in range(seg)]; V += [(x + r * math.cos(2 * PI * k / seg), y + h, z + r * math.sin(2 * PI * k / seg)) for k in range(seg)]
        if pre is not None and P[i - 1] != P[i]: F_ += [(pre[k], pre[(k + 1) % seg], red[(k + 1) % seg], red[k]) for k in range(seg)]
        pre = red
    return mreza(V, F_, m, uv, True, g)


def sipka(P, r, m, seg=8, n=5, g=None, krug=False):        # savijena sipka kroz tacke, glatka
    P = [Vector(p) for p in P]; Q = []; N = len(P)
    for i in range(N if krug else N - 1):
        a, b, c, d = (P[(i + k) % N] if krug else P[min(max(i + k, 0), N - 1)] for k in (-1, 0, 1, 2))
        for j in range(n): t = j / n; Q.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not krug: Q.append(P[-1])
    M_ = len(Q); V, F_ = [], []; nn = None
    for i, q in enumerate(Q):
        t = (Q[(i + 1) % M_] - Q[i - 1] if krug else Q[min(i + 1, M_ - 1)] - Q[max(i - 1, 0)]).normalized(); nn = (nn - t * nn.dot(t)).normalized() if nn else t.orthogonal().normalized(); bb = t.cross(nn)
        V += [q + (nn * math.cos(2 * PI * k / seg) + bb * math.sin(2 * PI * k / seg)) * r for k in range(seg)]
    for i in range(M_ if krug else M_ - 1): j = (i + 1) % M_; F_ += [(i * seg + k, i * seg + (k + 1) % seg, j * seg + (k + 1) % seg, j * seg + k) for k in range(seg)]
    if not krug: F_ += [tuple(range(seg)), tuple((M_ - 1) * seg + k for k in range(seg))]
    return mreza(V, F_, m, 1.0, True, g)


# ================= zidovi, vrata, izlozi =================
def lamperija(osa, na, a, b, gl, rupe=(), vis=1.08, m=None, g=None, korak=.62):          # drvena obloga do pola zida, sa poljima
    m = m or LAMP_; K = lambda u, y, w, su, sy, sw, mm=m, **q: B(*((u, y, na + gl * w, su, sy, sw) if osa == "z" else (na + gl * w, y, u, sw, sy, su)), mm, g, **q); t = a
    for c, d in sorted((r[0], r[1]) for r in rupe if r[2] < vis) + [(b, b)]:
        if c - t > .12:
            L = c - t; s = (t + c) / 2; n = max(1, round(L / korak)); w = L / n; K(s, 0, .006, L, vis, .012); K(s, 0, .020, L, .13, .040); K(s, vis - .10, .014, L, .10, .028); K(s, vis, .024, L, .035, .056, ORA)
            [K(t + i * w, .13, .014, .085 if 0 < i < n else .05, vis - .23, .028) for i in range(n + 1)]; [K(t + (i + .5) * w, .13 + .045, .012, w - .20, vis - .23 - .09, .012) for i in range(n)]
        t = max(t, d)


def vrata_lokala(ime, okv, vis=2.25, staklo=.78, svj=.45, m=None):          # krilo kao na ulici, spale i prag; stok i prozorce iznad su u modelu ulice, ovdje samo njihova unutrasnja strana
    L = LP.LOKALI[ime]; q = Lice(FL + DEB, 1); w = L["pol"]; v = L["v"]; krila_(q, L["soba"], v, 2 * w / L["krila"], vis, L["krila"], staklo, m or okv); a, b = v - w - .07, v + w + .07; t = vis + .14 + svj; otvor("z", FL + DEB - .16, FL, a, b, 0, t, okv); z = FL + DEB - .165
    for x in (a + .035, b - .035): B(x, 0, z, .07, t, .03, okv)
    for y in (vis, t - .07): B(v, y, z, 2 * w + .14, .07, .03, okv)
    B(v, 0, FL + DEB / 2, 2 * w, .010, DEB, CELI); [B(u, 0, FL - .011, .10, t + .10, .022, okv) for u in (a - .05, b + .05)]; B(v, t, FL - .011, b - a + .20, .10, .022, okv); return a, b, 0, t


def izlozi_iznutra_(ime, i, podjela, okv=None): izlozi_iznutra(ime, okv or OKT, KREZ, BP, podjela, (i,))


def izlozi_iznutra(ime, okv, spale, daska=None, podjela=3, koji=None):          # spale, daska i unutrasnja strana okvira
    for a, b, y0, y1 in [q for i, q in enumerate(LP.IZLOZI[ime]) if koji is None or i in koji]:
        otvor("z", FL + DEB - .12, FL, a, b, y0, y1, spale); z = FL + DEB - .118; f = .06
        for x in [a + f / 2, b - f / 2] + [a + (b - a) * k / podjela for k in range(1, podjela)]: B(x, y0, z, f, y1 - y0, .026, okv)
        for y in (y0, y1 - f): B((a + b) / 2, y, z, b - a, f, .026, okv)
        kutija((a + b) / 2, y0 - .02, FL + .02, b - a + .10, .045, .26, daska or ORA, bev=.008); [B(u, y0 + .025, FL - .009, .07, y1 - y0 + .045, .018, okv) for u in (a - .035, b + .035)]; B((a + b) / 2, y1, FL - .009, b - a + .14, .07, .018, okv)


def soba3(ime, pod, zidovi, vis, rupe=None, uvp=1.2, plaf=None, uvz=1.8):          # kao soba2, ali svaki zid ima svoj materijal: zidovi = {'z0','z1','x0','x1'}
    G[0] = ime; x0, z0, x1, z1 = SOBE[ime]; pod_(x0, z0, x1, z1, 0, pod, uvp); pod_(x0, z0, x1, z1, vis, plaf or PLAFON, 1, gore=False); R = {}
    for w, osa, na, a, b, gl in (("z0", "z", z0, x0, x1, 1), ("z1", "z", z1, x0, x1, -1), ("x0", "x", x0, z0, z1, 1), ("x1", "x", x1, z0, z1, -1)):
        r = [(v["a"], v["b"], 0, 2.05) for v in rupe_(osa, na, a, b)[0]] + list((rupe or {}).get(w, ())); R[w] = (osa, na, a, b, gl, r); m = zidovi[w] if isinstance(zidovi, dict) else zidovi; zid(osa, na, a, b, gl, m, r, 0, vis, uvz)
    return R


def lajsne(R, h=.08, m=None, d=.014):
    for osa, na, a, b, gl, r in R:
        t = a
        for c, e in sorted((q[0] - .06, q[1] + .06) for q in r if q[2] < .05) + [(b, b)]:
            if c - t > .03: s = (t + c) / 2; B(*((s, 0, na + gl * d / 2, c - t, h, d) if osa == "z" else (na + gl * d / 2, 0, s, d, h, c - t)), m or ORA)
            t = max(t, e)


def vijenac(ime, vis, m=None):                             # stepenasta lajsna pod plafonom
    x0, z0, x1, z1 = SOBE[ime]; m = m or BP
    for y, h, d in ((vis - .12, .12, .03), (vis - .07, .07, .065), (vis - .03, .03, .10)): [B((x0 + x1) / 2, y, z, x1 - x0, h, d, m) for z in (z0 + d / 2, z1 - d / 2)]; [B(x, y, (z0 + z1) / 2, d, h, z1 - z0, m) for x in (x0 + d / 2, x1 - d / 2)]


# ================= namjestaj =================
def stolica_tonet(m=None):                                 # savijeno drvo, okruglo sjediste
    m = m or ORA; tokar(0, .435, 0, [(.0, .0), (.185, .0), (.205, .010), (.205, .026), (.190, .034), (.190, .034), (.165, .030), (.0, .024)], m, 28); r = .0125
    for s in (-1, 1): sipka([(s * .135, .44, .135), (s * .150, .22, .155), (s * .178, 0, .185)], r, m)
    sipka([(-.190, 0, -.235), (-.165, .22, -.190), (-.150, .46, -.165), (-.168, .66, -.205), (-.150, .82, -.245), (-.080, .905, -.262), (.0, .925, -.266), (.080, .905, -.262), (.150, .82, -.245), (.168, .66, -.205), (.150, .46, -.165), (.165, .22, -.190), (.190, 0, -.235)], .0135, m, n=4)
    sipka([(-.070, .455, -.172), (-.098, .62, -.203), (-.075, .75, -.235), (0, .80, -.246), (.075, .75, -.235), (.098, .62, -.203), (.070, .455, -.172)], .0095, m, n=4); sipka([(.155 * math.cos(k * PI / 4), .235, -.012 + .165 * math.sin(k * PI / 4)) for k in range(8)], .008, m, n=3, krug=True)


def sto_okrugli(r=.35, h=.74, plo=None):                   # ploca sa mesinganim obrucem, noga od liva
    tokar(0, 0, 0, [(.0, .030), (.055, .030), (.10, .022), (.205, .012), (.215, .0)], GVO, 24); tokar(0, 0, 0, [(.045, .028), (.026, .06), (.022, .30), (.034, .34), (.034, .37), (.022, .41), (.022, h - .09), (.05, h - .05), (.12, h - .032)], GVO, 14)
    tokar(0, 0, 0, [(.0, h - .030), (r - .004, h - .030), (r - .004, h - .030), (r - .004, h), (r - .004, h), (0, h)], plo or ORA, 40); tokar(0, 0, 0, [(r - .004, h - .031), (r + .003, h - .029), (r + .003, h - .002), (r - .004, h + .001)], MES, 40)


def sto_cetvrtasti(w=.66, h=.74, plo=None):
    kutija(0, h - .035, 0, w, .035, w, plo or ORA, bev=.008); B(0, 0, 0, .44, .016, .44, GVO); B(0, .016, 0, .05, h - .06, .05, GVO); [B(0, h - .055, 0, *q, GVO) for q in ((w - .16, .02, .04), (.04, .02, w - .16))]


def separe(L, m=None, vis=.98):                            # duga klupa uz zid, ledja sa kanalima; ledja klupe su na z=0
    m = m or KONJ; kutija(0, 0, .27, L, .12, .46, CRP, bev=0); kutija(0, .12, .285, L, .17, .55, ORA, bev=.006); n = round(L / .86); w = L / n; [jastuk(-L / 2 + (i + .5) * w, .285, .315, w - .008, .185, .56, m, naduv=.16) for i in range(n)]
    k = round(L / .125); s = 6; V, F_ = [], []; Y = [(.40, .165), (.44, .185), (.60, .160), (.78, .135), (.90, .120), (.955, .085), (.965, .03)]
    for i in range(k * s + 1):
        q = abs(math.sin(PI * i / s)) ** .6
        for y, d in Y: V.append((-L / 2 + L * i / (k * s), y, d * .62 + .052 * q * (1 if y < .95 else .3)))
    e = len(Y); F_ = [(i * e + j, (i + 1) * e + j, (i + 1) * e + j + 1, i * e + j + 1) for i in range(k * s) for j in range(e - 1)]; mreza(V, F_, m); B(0, .38, .03, L, .56, .06, ORA); kutija(0, .955, .055, L + .02, .045, .12, ORA, bev=.012); [kutija(x, 0, .27, .04, .99, .54, ORA, bev=.010) for x in (-L / 2 - .02, L / 2 + .02)]


def visilica(vis, dno, r=.15, m=None, vrsta="zvono"):      # lampa na kablu: vis je plafon, dno ivica sjenila
    m = m or EMZ; tokar(0, 0, 0, [(.0, vis - .001), (.05, vis - .001), (.05, vis - .02), (.012, vis - .035)], MES, 16); h = {"zvono": .17, "tanjir": .11, "kugla": .24}[vrsta]; B(0, dno + h, 0, .007, vis - dno - h - .02, .007, CRP)
    if vrsta == "kugla": tokar(0, dno, 0, [(.0, 0), (.045, .004), (.09, .035), (.118, .09), (.118, .14), (.09, .19), (.045, .222), (.03, .226)], TOP, 24); tokar(0, dno, 0, [(.034, .222), (.034, .26), (.015, .27)], MES, 14); return
    P = [(r, 0), (r * .97, h * .18), (r * .74, h * .52), (r * .36, h * .80), (.030, h * .86), (.030, h * 1.0), (.016, h * 1.06)] if vrsta == "zvono" else [(r, 0), (r * .98, h * .10), (r * .55, h * .42), (.040, h * .62), (.034, h * .98), (.014, h * 1.06)]
    tokar(0, dno, 0, P, m, 28); tokar(0, dno, 0, [(q * .97 - .001, y - .003) for q, y in P[:4]], UNB, 28); tokar(0, dno, 0, [(r, -.002), (r + .004, .001), (r + .004, .008), (r, .011)], MES, 28); lopta(0, dno + h * .40, 0, .032, TOP)


def soljica(x, y, z, k=1, puna=True, tac=True, okr=0, m=None):
    m = m or PORC
    if tac: tokar(x, y, z, [(.0, .004), (.026, .004), (.060 * k, .012), (.062 * k, .013), (.040, .003), (.0, .001)], m, 18)
    y += .006 if tac else 0; tokar(x, y, z, [(.0, 0), (.020 * k, 0), (.033 * k, .022 * k), (.038 * k, .054 * k), (.035 * k, .054 * k), (.030 * k, .022 * k), (.0, .010)], m, 16); (tokar(x, y, z, [(.0, .047 * k), (.034 * k, .047 * k)], PJENA if puna == 1 else KAFA, 16) if puna else None)
    si, co = math.sin(okr), math.cos(okr); q = lambda u, v: (x + co * u, y + v * k, z + si * u); sipka([q(.035 * k, .044), q(.054 * k, .042), q(.056 * k, .024), q(.031 * k, .015)], .0035, m, 6, 3)


def casa(x, y, z, r=.032, h=.13): tokar(x, y, z, [(.0, .004), (r * .8, .002), (r, h), (r * .94, h), (r * .76, .012), (.0, .012)], STA, 14)
def flasa(x, y, z, m, r=.036, h=.30, cep=None, etk=None):
    tokar(x, y, z, [(.0, 0), (r, .002), (r, h * .60), (r * .82, h * .68), (r * .36, h * .78), (r * .34, h * .95)], m, 14); tokar(x, y, z, [(r * .42, h * .93), (r * .42, h), (.0, h)], cep or MES, 10)
    if etk: tokar(x, y, z, [(r + .0008, h * .20), (r + .0008, h * .50)], etk, 14)


def espreso():                                             # aparat za kafu sa dvije ruke; prednja strana (ka baristi) je +z
    kutija(0, .06, -.02, .74, .10, .46, CELI, bev=.012); kutija(0, .16, -.14, .72, .22, .22, CELI, bev=.010); kutija(0, .36, -.03, .76, .09, .48, EMZ, bev=.022); [kutija(s * .375, .07, -.03, .03, .36, .47, EMZ, bev=.012) for s in (-1, 1)]; [valjak(x, 0, z, .022, .06, CRP) for x in (-.32, .32) for z in (-.20, .16)]
    B(0, .155, .10, .62, .012, .20, CRP); [B(-.29 + i * .0415, .166, .10, .012, .006, .19, CELI) for i in range(15)]
    for s in (-1, 1):
        x = s * .165; tokar(x, .285, .09, [(.0, .0), (.034, .0), (.040, .012), (.040, .05), (.046, .055), (.046, .080)], CELI, 20); kutija(x, .345, .02, .10, .05, .16, CELI, bev=.010); sipka([(x, .298, .13), (x, .292, .19), (x, .272, .27)], .013, CRP, 10); tokar(x, .245, .09, [(.008, .0), (.010, .025), (.028, .042)], CELI, 12)
        sipka([(s * .335, .36, .15), (s * .345, .33, .20), (s * .338, .20, .205), (s * .325, .13, .20)], .0055, CELI); valj(s * .30, .405, .215, .022, .035, CRP, rot=(PI / 2, 0, 0))
    valj(0, .405, .212, .030, .014, CELI, rot=(PI / 2, 0, 0)); valj(0, .405, .220, .025, .004, BP, rot=(PI / 2, 0, 0)); soljica(-.165, .166, .10, .9, 2, False, .5); soljica(.165, .166, .10, .9, 2, False, 2.4)
    sipka([(-.34, .452, .18), (-.34, .505, .18), (.34, .505, .18), (.34, .452, .18)], .005, MES, 6, 2); R = random.Random(3); [soljica(-.29 + i * .083, .452 + .052 * k, -.16 + j * .085, .92, False, False, R.uniform(0, 6)) for i in range(8) for j in range(4) for k in (0, 1) if k == 0 or R.random() < .55]


def mlin():                                                # mlin za kafu
    kutija(0, 0, .02, .17, .05, .30, CRP, bev=.01); kutija(0, .05, -.05, .15, .28, .17, EMZ, bev=.03); tokar(0, .33, -.05, [(.045, 0), (.085, .10), (.092, .22), (.092, .22), (.0, .225)], STA, 18); tokar(0, .335, -.05, [(.0, .13), (.082, .125), (.044, .0)], KAFA, 16); tokar(0, .55, -.05, [(.094, 0), (.094, .018), (.0, .022)], CRP, 18); kutija(0, .235, .06, .055, .05, .07, CELI, bev=.008); sipka([(-.05, .17, .05), (-.05, .165, .11), (.05, .165, .11), (.05, .17, .05)], .005, CELI, 6, 3)


def mermer(f="mermer.jpg", sj=4):                          # svijetli kamen sa zilama, napravljen ovdje
    p = f"svijet/slike/{f}"
    if os.path.exists(p): return p
    from PIL import ImageFilter
    r = np.random.default_rng(sj); N = 1024; yy, xx = np.mgrid[0:N, 0:N] / N; s = np.zeros((N, N)); [s.__iadd__(sum(np.sin(2 * PI * (r.integers(-k, k + 1) * xx + r.integers(-k, k + 1) * yy) + r.uniform(0, 6.3)) for _ in range(7)) / k ** .9) for k in (1, 2, 3, 5, 8, 13, 21)]; s /= s.std()
    z = np.zeros((N, N))
    for f1, f2, j in ((1, 2, 1.0), (2, -1, .7), (3, 2, .35)): q = np.abs(np.sin(PI * (f1 * xx + f2 * yy) + s * .55 * j)); z += j * np.exp(-(q / .035) ** 1.1)
    a = np.stack([232 - 62 * z - 5 * s, 229 - 64 * z - 5 * s, 222 - 60 * z - 5 * s], -1) + r.normal(0, 1.2, (N, N, 1)); Image.fromarray(np.clip(a, 0, 255).astype("u1")).filter(ImageFilter.GaussianBlur(.8)).save(p, quality=92); return p


def bez_stakla(uz=r"(picture_frame.*|wall_clock)_glass"):      # staklo na slikama i satu u igri postane crno; skine se
    for o in {o for L in GRUPE.values() for o in L if o.type == "MESH"}:
        k = [i for i, s in enumerate(o.material_slots) if s.material and re.match(".*" + uz, s.material.name)]
        if not k: continue
        bm = bmesh.new(); bm.from_mesh(o.data); f = [q for q in bm.faces if q.material_index in k]; bmesh.ops.delete(bm, geom=f, context="FACES"); bm.to_mesh(o.data); bm.free()
    for L in GRUPE.values(): L[:] = [o for o in L if o.type != "MESH" or len(o.data.polygons)]


def ekran_kase(f="ekran_kase.jpg", S=(("Kapućino", "160"), ("Kroasan", "130"), ("Limunada", "150"))):      # ekran kase: racun lijevo, dugmad desno
    im = Image.new("RGB", (640, 400), (236, 238, 240)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 640, 46), fill=(24, 66, 56)); d.text((16, 8), "KASA 1", font=slovo(24), fill=(240, 240, 236)); F = slovo(20, "Regular")
    for i, (n, c) in enumerate(S): y = 66 + i * 34; d.text((18, y), n, font=F, fill=(40, 44, 48)); d.text((214, y), c, font=F, fill=(40, 44, 48)); d.line((14, y + 29, 262, y + 29), fill=(204, 208, 212))
    d.rectangle((10, 326, 268, 386), fill=(24, 66, 56)); d.text((24, 338), "UKUPNO  " + str(sum(int(c) for _, c in S)), font=slovo(26), fill=(250, 250, 246))
    [d.rounded_rectangle((284 + (i % 4) * 88, 62 + (i // 4) * 82, 364 + (i % 4) * 88, 134 + (i // 4) * 82), 8, fill=((196, 120, 60), (88, 140, 120), (84, 116, 160), (190, 90, 84))[(i * 7 + i // 4) % 4]) for i in range(16)]; im.save(f"svijet/slike/{f}", quality=90); return f"svijet/slike/{f}"


def tabla_kredom(f, w, h, naslov, stupci, sj=2):           # crna tabla sa ispisanim jelovnikom
    from PIL import ImageFilter
    NAS = next(q for q in ("/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf", LATO % "Bold") if os.path.exists(q)); r = np.random.default_rng(sj); im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im); F = ImageFont.truetype(NAS, 92); b = d.textbbox((0, 0), naslov, font=F); d.text(((w - b[2]) / 2, 14), naslov, font=F, fill=245); y0 = 142; d.line((w * .30, 126, w * .70, 126), fill=200, width=4)
    k = len(stupci); W = (w - 60) / k
    for i, (t, L) in enumerate(stupci):
        x = 30 + i * W; F1 = ImageFont.truetype(NAS, 58); F2 = slovo(33, "Regular"); d.text((x + 24, y0), t, font=F1, fill=230)
        for j, (n, c) in enumerate(L): y = y0 + 76 + j * 46; d.text((x + 24, y), n, font=F2, fill=215); b = d.textbbox((0, 0), c, font=F2); d.text((x + W - 30 - b[2], y), c, font=F2, fill=225); a = d.textbbox((0, 0), n, font=F2)[2]; [d.ellipse((q, y + 26, q + 3, y + 29), fill=120) for q in range(int(x + 34 + a), int(x + W - 42 - b[2]), 13)]
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(.9))).astype("f4") / 255; zr = np.asarray(Image.fromarray((r.random((h // 2, w // 2)) * 255).astype("u1")).resize((w, h))).astype("f4") / 255; a *= .62 + .38 * zr; mrlja = np.asarray(Image.fromarray((r.random((6, 12)) * 255).astype("u1")).resize((w, h), Image.BICUBIC)).astype("f4") / 255
    o = np.stack([30 + 22 * mrlja, 34 + 22 * mrlja, 33 + 22 * mrlja], -1) * (1 - a[..., None]) + np.array((240, 236, 222)) * a[..., None]; Image.fromarray(np.clip(o, 0, 255).astype("u1")).save(f"svijet/slike/{f}", quality=93); return f"svijet/slike/{f}"


def tanjir_kolaca(x, y, z, vrsta, r=.15, noga=.06):        # torta na stalku
    tokar(x, y, z, [(.0, 0), (r * .5, .002), (.018, .014), (.016, noga - .012), (r * .4, noga - .004), (r, noga), (r, noga + .012), (.0, noga + .006)], PORC, 26); y += noga + .010
    if vrsta in ("carrot_cake", "strawberry_chocolate_cake"): uvezi(vrsta, x, y, z, .4, sir=r * 1.7)
    elif vrsta == "krem":                                  # cokoladna torta sa slojevima, isjeceno jedno parce
        V, F_ = [], []; n = 26; R1 = r * .82; Y = [(0, KAFA), (.030, PJENA), (.040, KAFA), (.070, PJENA), (.082, None)]
        for (ya, m), (yb, _) in zip(Y, Y[1:]):
            V = [(x, y + ya, z), (x, y + yb, z)] + [(x + R1 * math.cos(.9 + 5.5 * i / n), y + q, z + R1 * math.sin(.9 + 5.5 * i / n)) for i in range(n + 1) for q in (ya, yb)]; mreza(V, [(2 + 2 * i, 4 + 2 * i, 5 + 2 * i, 3 + 2 * i) for i in range(n)] + [(0, 2, 3, 1), (0, 2 + 2 * n, 3 + 2 * n, 1)] + [(1, 3 + 2 * i, 5 + 2 * i) for i in range(n)], m, glatko=False)
        [lopta(x + R1 * .78 * math.cos(1.1 + i * .58), y + .090, z + R1 * .78 * math.sin(1.1 + i * .58), .013, CRVN) for i in range(9)]


def biljka_viseca(x, y, z, sj=1, g=None): uvezi("potted_plant_04", x, y, z, sj, vis=.26, g=g)


# ================= kafic =================
def lok_kafic():
    n = LP.K; V = LP.LOKALI["kafic"]["vis"]; x0, z0, x1, z1 = SOBE[n]; PAR = mat("lk_parket", tex=parket("parket.jpg"), rough=.40, nor=f"{PH}/laminate_floor_02/normala.jpg", jac=.12, tint=(.86, .78, .70)); MRM = mat("lk_mermer", tex=mermer(), rough=.16); a, b, _, t = LP.KV - .57, LP.KV + .57, 0, 2.84; SITNO_ = n + "_sitno"
    Rz = soba3(n, PAR, {"z0": KREZ, "z1": KREZ, "x0": CIGU, "x1": KREZ}, V, {"z1": [(a, b, 0, t)] + LP.IZLOZI["kafic"]}, 1.45, plaf=mat("lk_plafon", (.80, .76, .68), .95)); vrata_lokala("kafic", OKT, 2.25, .78, .45); izlozi_iznutra("kafic", OKT, KREZ, podjela=3)
    for w in ("z0", "x1"): osa, na, p, q, gl, r = Rz[w]; lamperija(osa, na, p, q, gl, [(c - .07, d + .07, e, f) for c, d, e, f in r] + ([(LP.SANK["x"][0], 152.6, 0, 2)] if w == "z0" else []))
    lamperija("z", z1, x0, x1, -1, [(a - .10, b + .10, 0, 3)], vis=.51); lajsne([Rz["x0"]], .14); vijenac(n, V, mat("lk_vijenac", (.80, .76, .68), .8)); [kutija(x, V - .17, (z0 + z1) / 2, .15, .17, z1 - z0, ORA, bev=.012) for x in (149.05, 150.95, 154.05, 155.95)]
    # sank: letvice, ploca, mesingana sipka za noge
    S = LP.SANK; (xa, xb), (za, zb), xv, h = S["x"], S["z"], S["vit"], S["vis"]; kutija((xa + xv) / 2, 0, (za + zb) / 2 - .02, xv - xa, h - .05, zb - za - .10, LAMP_, bev=0); k = int((xv - xa) / .066); [B(xa + (i + .5) * (xv - xa) / k, .12, zb - .055, .036, h - .20, .030, ORA) for i in range(k)]; B((xa + xv) / 2, 0, zb - .045, xv - xa, .12, .05, CRP); B((xa + xv) / 2, h - .10, zb - .045, xv - xa, .05, .045, MES)
    kutija((xa + xv) / 2 - .02, h - .05, (za + zb) / 2 + .02, xv - xa + .06, .05, zb - za + .10, MRM, uv=1.3, bev=.010); B(xa + .02, .12, (za + zb) / 2 - .02, .03, h - .20, zb - za - .12, ORA); sipka([(xa + .06, .20, zb + .115), (xv - .06, .20, zb + .115)], .019, MES, 10, 1); [(sipka([(x, .20, zb + .115), (x, .20, zb - .05)], .010, MES, 8, 1), lopta(x, .20, zb + .115, .026, MES)) for x in (xa + .10, (xa + xv) / 2, xv - .10)]
    B((xa + xv) / 2, .30, za + .06, xv - xa - .1, .02, .30, SMR); [kutija(xa + .32 + i * .62, .70, za + .012, .56, .25, .02, SMR, bev=.004) for i in range(5)]; [valj(xa + .32 + i * .62, .83, za - .008, .010, .10, MES, rot=(0, PI / 2, 0)) for i in range(5)]          # strana ka konobaru
    # vitrina sa kolacima
    m = (xv + xb) / 2; w = xb - xv; zs = (za + zb) / 2; kutija(m, 0, zs, w, .50, zb - za, LAMP_, bev=.004); k = int(w / .066); [B(xv + (i + .5) * w / k, .12, zb + .006, .036, .34, .024, ORA) for i in range(k)]; B(m, 0, zb + .004, w, .12, .02, CRP); kutija(m, .50, zs, w + .02, .035, zb - za + .03, ORA, bev=.006)
    for y in (.535, .90): B(m, y, zs, w - .05, .012, zb - za - .06, MRM if y < .6 else STA, uv=1.0)
    [B(m + s * (w / 2 - .012), .535, z, .022, .78, .022, MES) for s in (-1, 1) for z in (za + .012, zb - .012)]; kutija(m, 1.31, zs, w + .02, .03, zb - za + .03, MRM, bev=.006); rv([(xv, .535, zb - .010), (xb, .535, zb - .010), (xb, 1.31, zb - .010), (xv, 1.31, zb - .010)], (0, 0, 1), STP); [rv([(x, .535, za), (x, .535, zb), (x, 1.31, zb), (x, 1.31, za)], (s, 0, 0), STP) for x, s in ((xv + .004, -1), (xb - .004, 1))]; B(m, 1.285, zb - .05, w - .08, .014, .03, TOP)
    for x, v, r in ((xv + .23, "carrot_cake", .145), (m, "krem", .15), (xb - .23, "strawberry_chocolate_cake", .145)): tanjir_kolaca(x, .547, zs, v, r)
    for i in range(4): uvezi("croissant", xv + .15 + (i % 2) * .16, .925, zs - .10 + (i // 2) * .19, .5 + i * .3, sir=.15)
    B(xv + .23, .912, zs, .36, .012, .42, ORA); B(m, .912, zs, .26, .010, .44, PORC); B(xb - .22, .912, zs, .34, .010, .44, PORC); [[kutija(m - .06 + c * .12, .922, zs - .15 + q * .10, .085, .045, .055, (PJENA, KAFA)[(c + q) % 2], bev=.006), B(m - .06 + c * .12, .967, zs - .15 + q * .10, .085, .010, .055, (KAFA, PORC)[(c + q) % 2])] for c in range(2) for q in range(4)]
    for c in range(3):
        for q in range(4): tokar(xb - .33 + c * .11, .922, zs - .15 + q * .10, [(.0, 0), (.028, 0), (.036, .024), (.036, .024), (.032, .040), (.0, .052)], PJENA if (c + q) % 3 else CRVN, 12)
    [B(x, .925 if y > .7 else .56, zb - .035, .09, .05, .004, TAB, rx=-.25) for x in (xv + .23, m, xb - .22) for y in (.5, .9)]
    # bocni dio i pult iza sanka
    kutija(152.85, 0, 113.625, .60, 1.03, 1.25, LAMP_, bev=0); kutija(152.85, 1.03, 113.625, .64, .05, 1.25, MRM, bev=.008); [B(152.55 + .604, .13, 113.0 + (i + .5) * .0625, .012, .85, .036, ORA) for i in range(20)]
    xm = (148.75 + 152.55) / 2; L = 152.55 - 148.75; kutija(xm, 0, 113.21, L, .10, .36, CRP, bev=0); kutija(xm, .10, 113.21, L, .78, .42, LAMP_, bev=0); kutija(xm, .88, 113.225, L, .04, .47, MRM, bev=.008, uv=1.3); nn = 6; [(kutija(148.75 + (i + .5) * L / nn, .13, 113.43, L / nn - .025, .72, .02, LAMP_, bev=.004), B(148.75 + (i + .5) * L / nn, .17, 113.441, L / nn - .13, .64, .008, LAMP_), valj(148.75 + (i + .5) * L / nn + (.22 if i % 2 == 0 else -.22), .72, 113.455, .008, .11, MES)) for i in range(nn)]
    rv([(148.75, .92, 113.004), (152.55, .92, 113.004), (152.55, 1.36, 113.004), (148.75, 1.36, 113.004)], (0, 0, 1), mat("lk_plocice", rough=.18, tex=plocice("svijet/slike/plocice_kafic.jpg", 4, (.86, .85, .80), .60, 9)), .62)
    for y in (1.36, 1.74, 2.12): kutija(xm, y, 113.12, L, .032, .24, ORA, bev=.005); B(xm, y - .012, 113.225, L - .1, .010, .012, TOP)
    kutija(xm, 2.44, 113.13, L + .04, .06, .26, ORA, bev=.008); [kutija(x, 1.36, 113.12, .035, 1.09, .24, ORA, bev=.004) for x in (148.768, 150.02, 151.28, 152.532)]; rv([(148.75, 1.39, 113.006), (152.55, 1.39, 113.006), (152.55, 2.44, 113.006), (148.75, 2.44, 113.006)], (0, 0, 1), LAMP_)
    R = random.Random(8); BOJ = [mat("lk_fl_zel", (.02, .075, .035), .12), mat("lk_fl_smedja", (.095, .035, .010), .12), mat("lk_fl_cilibar", (.42, .17, .03), .12), mat("lk_fl_bistra", (.55, .60, .60), .08), mat("lk_fl_crna", (.012, .012, .014), .15)]; ET = [PORC, mat("lk_etk1", (.70, .58, .32), .7), mat("lk_etk2", (.45, .08, .06), .7), TAB]
    for y, (p, q), sta in ((1.392, (148.82, 149.97), "c"), (1.392, (150.07, 151.23), "s"), (1.392, (151.33, 152.48), "f"), (1.772, (148.82, 149.97), "f"), (1.772, (150.07, 151.23), "c"), (1.772, (151.33, 152.48), "s"), (2.152, (148.82, 149.97), "s"), (2.152, (150.07, 151.23), "f"), (2.152, (151.33, 152.48), "t")):
        if sta == "f": x = p + .05; [(flasa(x + i * .094, y, 113.10 + (.045 if i % 2 else 0), R.choice(BOJ), R.uniform(.031, .038), R.uniform(.235, .29), R.choice((MES, CRP, CRVN)), R.choice(ET))) for i in range(12)]
        elif sta == "c": [[casa(p + .06 + i * .088, y, 113.06 + j * .09, .031, .12) for i in range(12)] for j in (0, 1)]
        elif sta == "s": [[soljica(p + .08 + i * .125, y + .056 * k, 113.07 + j * .085, .95, False, False, R.uniform(.4, 2.6)) for k in range(2)] for i in range(9) for j in (0, 1)]
        else: [(tokar(p + .10 + i * .19, y, 113.12, [(.0, 0), (.060, 0), (.066, .02), (.066, .15), (.050, .165), (.050, .165)], q2, 18), tokar(p + .10 + i * .19, y, 113.12, [(.054, .163), (.054, .185), (.0, .190)], MES, 18)) for i, q2 in enumerate((EMZ, PORC, CRVN, EMZ, PORC, mat("lk_zuta", (.72, .48, .10), .4)))]
    stavi(espreso, 150.35, 113.24, 0, y=.92); stavi(mlin, 151.10, 113.22, 0, y=.92); stavi(mlin, 151.32, 113.22, 0, y=.92); [soljica(149.15 + i * .13, .92 + .012 * j, 113.30, 1, False, True, 1.2) for i in range(4) for j in (0, 1, 2)]; kutija(151.95, .92, 113.22, .46, .30, .34, CELI, bev=.02); kutija(151.95, .95, 113.395, .36, .22, .012, EKR, bev=.004); valj(151.95, 1.19, 113.41, .010, .34, CELI, rot=(0, PI / 2, 0)); tokar(149.75, .92, 113.26, [(.0, 0), (.045, 0), (.050, .09), (.034, .12), (.046, .135), (.042, .135), (.030, .12), (.0, .11)], CELI, 18)
    kutija(151.62, h, 114.50, .34, .03, .26, CRP, bev=.006); kutija(151.62, h + .03, 114.55, .045, .15, .045, CRP, bev=.006); kutija(151.62, h + .13, 114.52, .36, .24, .022, CRP, bev=.008, rx=-.30); rv([(151.46, h + .15, 114.493), (151.78, h + .15, 114.493), (151.78, h + .345, 114.430), (151.46, h + .345, 114.430)], (0, .3, -1), mat("ekran_kase", rough=.25, tex=ekran_kase()), uvs=[(1, 0), (0, 0), (0, 1), (1, 1)])
    tokar(151.20, h, 114.72, [(.0, 0), (.055, 0), (.066, .13), (.066, .13), (.060, .13), (.050, .01)], STA, 18); [B(151.20 + R.uniform(-.03, .03), h + .012 + k * .010, 114.72 + R.uniform(-.03, .03), .022, .008, .022, MES, ry=R.uniform(0, 3)) for k in range(7)]; kutija(149.05, h, 114.62, .16, .10, .12, ORA, bev=.006); B(149.05, h + .10, 114.62, .13, .035, .10, PORC); soljica(150.35, h, 114.74, 1, 1, True, .6); casa(150.50, h, 114.68, .030, .11)
    for x in LP.K_BARSKE: uvezi("metal_stool_01", x, 0, 115.30, x * 3, vis=.76)
    f = tabla_kredom("kafic_jelovnik.jpg", 1500, 420, "Dobro došli", [("Kafa", [("espreso", "120"), ("kapućino", "160"), ("domaća kafa", "110"), ("bela kafa", "170")]), ("Toplo", [("čaj od nane", "120"), ("topla čokolada", "190"), ("kakao", "170"), ("limunada s medom", "180")]), ("Slatko", [("kroasan", "130"), ("torta od šargarepe", "240"), ("čokoladna torta", "250"), ("voćni kup", "260")])]); tabla(150.65, 2.79, 113.0, 2.30, .56, f, 0, .025, ORA); [kutija(150.65, y, 113.018, 2.38, .035, .036, ORA, bev=.004) for y in (2.485, 3.055)]; [kutija(x, 2.485, 113.018, .035, .605, .036, ORA, bev=.004) for x in (149.48, 151.82)]
    # separe uz desni zid
    stavi(separe, x1, (114.15 + 119.35) / 2, -PI / 2, 5.12)
    for i, z in enumerate(LP.K_SEP):
        stavi(sto_cetvrtasti, 156.63, z, 0, .66); stavi(stolica_tonet, 155.83, z, PI / 2 + (.05, -.09, .03)[i]); stavi(visilica, 156.62, z, 0, V, 1.78, .16); tokar(156.80, .74, z + .22, [(.0, 0), (.030, 0), (.034, .06), (.030, .075), (.0, .080)], STA, 14); tokar(156.80, .742, z + .22, [(.0, .045), (.029, .045), (.027, .004)], PORC, 12)
    soljica(156.50, .74, 115.02, 1.05, 1, True, 1.0); casa(156.62, .74, 115.16, .029, .11); B(156.75, .74, 116.60, .20, .004, .28, STR_, ry=.4); soljica(156.52, .74, 116.90, 1.05, 2, True, 2.2)
    for x, z in LP.K_OKR: stavi(sto_okrugli, x, z, 0, .35, .74, MRM); [stavi(stolica_tonet, x, z + s * .74, (0 if s < 0 else PI) + s * .06) for s in (-1, 1)]; stavi(visilica, x, z, 0, V, 1.88, .19, None, "tanjir"); tokar(x + .02, .74, z + .02, [(.0, 0), (.024, 0), (.030, .05), (.017, .09), (.020, .115), (.017, .115), (.014, .09)], EMZ, 14); [sipka([(x + .02, .83, z + .02), (x + .02 + u, .92, z + .02 + v), (x + .02 + 2.1 * u, .985, z + .02 + 2.1 * v)], .0022, ZELT, 5, 3) for u, v in ((.012, .004), (-.010, .008), (.002, -.013))]; [lopta(x + .02 + 2.1 * u, .99, z + .02 + 2.1 * v, .017, q2) for (u, v), q2 in zip(((.012, .004), (-.010, .008), (.002, -.013)), (CRVN, PORC, mat("lk_zuta", (.72, .48, .10), .4)))]
    x, z = LP.K_PROZ; stavi(sto_okrugli, x, z, 0, .33, .74, MRM); [stavi(stolica_tonet, x + s * .72, z, -s * PI / 2) for s in (-1, 1)]; stavi(visilica, x, z - .05, 0, V, 1.96, .19, None, "tanjir"); soljica(x - .14, .74, z + .06, 1.05, 1, True, 3.6)
    # kutak sa kaucem
    uvezi("sofa_02", 147.68, 0, 117.5, PI / 2, sir=2.02); uvezi("modern_coffee_table_01", 148.82, 0, 117.55, PI / 2, sir=1.08); [uvezi("mid_century_lounge_chair", 149.93, 0, q, -PI / 2 + r, vis=.93) for q, r in ((116.95, -.16), (118.09, .14))]; TK = krpa("lk_tepih", (.40, .13, .10)); T2 = krpa("lk_tepih2", (.82, .72, .54))
    for d, mm, y in ((0, TK, .005), (.09, T2, .0062), (.13, TK, .0074), (.30, T2, .0086), (.325, TK, .0098)): rv([(147.95 + d, y, 116.20 + d), (150.45 - d, y, 116.20 + d), (150.45 - d, y, 118.85 - d), (147.95 + d, y, 118.85 - d)], (0, 1, 0), mm, .8)
    [jastuk(147.72, .47, q, .14, .34, .36, krpa(f"lk_jastuk{i}", c), rx=0, ry=.10 * (1 - 2 * i), naduv=.55) for i, (q, c) in enumerate(((116.86, (.86, .62, .30)), (118.14, (.20, .34, .30))))]; stavi(visilica, 148.95, 117.55, 0, V, 2.02, .27, MES, "tanjir"); [B(148.80 + d, .40 + i * .012, 117.80 + d, .21, .010, .28, c, ry=.3 * i) for i, (d, c) in enumerate(((0, KNJ[1]), (.01, KNJ[4]), (-.01, KNJ[0])))]; soljica(148.86, .40, 117.32, 1.05, 1, True, 1.4)
    stavi(polica_, x0, 115.62, PI / 2, 1.04, .32, 1.88, ORA); uvezi("potted_plant_04", 147.42, 1.88, 115.35, .5, vis=.27); uvezi("potted_plant_02", 147.62, 0, 119.62, .4, vis=1.25); uvezi("potted_plant_01", 157.42, 0, 119.70, 1.2, vis=.95)
    # zidovi: slike, lampe, vjesalica, tabla dana
    [uvezi("industrial_wall_sconce", x0 + .10, 1.72, q, PI / 2, vis=.44) for q in (116.55, 118.45)]; slika_na_zidu(x0, 1.72, 117.5, .52, .70, plakat("plakat_kafic.jpg", "kafa") if 0 else plakat("plakat_brda2.jpg", "brda", 7), PI / 2, ORA); slika_na_zidu(x0, 1.78, 119.15, .36, .49, plakat("plakat_oblici2.jpg", "oblici", 9), PI / 2, ORA, .018)
    uvezi("fancy_picture_frame_01", x1 - .035, 1.38, 116.0, -PI / 2, vis=.56); uvezi("hanging_picture_frame_02", x1 - .02, 1.42, 117.62, -PI / 2, vis=.44); uvezi("hanging_picture_frame_03", x1 - .02, 1.40, 118.62, -PI / 2, vis=.48); slika_na_zidu(x1, 1.64, 114.65, .34, .465, plakat("plakat_list2.jpg", "list", 3), -PI / 2, ORA, .016)
    stavi(vjesalica, 153.97, 113.0, 0, .62, ((-.18, (.10, .16, .20), .86), (.14, (.40, .24, .13), .78)), y=1.72); f = tabla_kredom("kafic_danas.jpg", 520, 640, "Danas", [("Kolač dana", [("pita od jabuka", "150"), ("uz kafu", "230"), ("", ""), ("studenti", "-10%")])], 5); tabla(154.92, 1.62, 113.0, .52, .64, f, 0, .025, ORA); uvezi("wall_clock", 153.95, 2.42, 113.03, 0, vis=.32)
    uvezi("potted_plant_04", 148.3, .58, 119.95, .2, vis=.28); uvezi("potted_plant_04", 149.15, .58, 119.97, 1.9, vis=.24); uvezi("potted_plant_04", 156.5, .58, 119.95, 2.6, vis=.28); [stavi(radijator_, x, z1 - .02, PI, 1.1, .36, .08) for x in (149.6, 155.4)]
    B(LP.KV, .002, 119.45, .95, .014, .62, mat("z_otirac2", (.10, .10, .11), 1)); [stavi(visilica, x, 114.62, 0, V, 2.02, .12, MES) for x in (149.4, 150.6, 151.8)]
    # kuhinja
    n2 = n + "_kuh"; PLK = mat("lk_plocice", rough=.18, tex="svijet/slike/plocice_kafic.jpg"); soba2(n2, SAH, PLK, 2.75, {}, 1.25, laj=None, gore=KREZ, visu=1.8, uvd=.62); unutrasnja_vrata(n2, n, ORA, ORA); G[0] = n2; stavi(kuhinja_, 151.05, 110.6, 0, 1.40, CELI, CELI, False); stavi(frizider, 149.88, 110.6, 0, 1.78, .60, "kaf_frizider"); kutija(148.35, .86, 110.90, 2.18, .04, .60, CELI, bev=.006); kutija(148.35, .30, 110.90, 2.12, .02, .54, CELI, bev=.004); [B(x, 0, z, .04, .86, .04, CELI) for x in (147.32, 148.35, 149.40) for z in (110.64, 111.16)]
    kutija(148.35, 1.55, 110.76, 2.10, .03, .30, CELI, bev=.004); [tokar(147.5 + i * .19, 1.58, 110.76, [(.0, 0), (.055, 0), (.060, .13), (.050, .15), (.0, .155)], (PORC, CELI, STA)[i % 3], 16) for i in range(10)]; uvezi("plastic_crate_01", 147.75, .32, 110.90, 0, sir=.46); uvezi("cardboard_box_01", 148.7, .32, 110.90, .1, sir=.44); B(147.9, .90, 110.95, .40, .025, .28, SMR); [uvezi("lemon", 147.82 + i * .08, .925, 110.95, i, sir=.07) for i in range(3)]; tokar(148.6, .90, 110.95, [(.0, 0), (.11, 0), (.125, .11), (.120, .11), (.105, .006)], CELI, 24)
    for y in (.12, .62, 1.12, 1.62): kutija(152.34, y, 111.40, .48, .025, 1.52, CELI, bev=.004); [B(152.34, y + .025, 110.86 + i * .27, .40, R.uniform(.16, .32), .24, mat(f"lk_kesa{(i + int(y * 9)) % 3}", ((.30, .17, .09), (.62, .50, .34), (.12, .20, .17))[(i + int(y * 9)) % 3], .85)) for i in range(5)]
    [B(x, 0, z, .035, 1.85, .035, CELI) for x in (152.12, 152.56) for z in (110.66, 112.14)]; stavi(lampa_ploca, 149.9, 111.75, 0, 2.75, .18); uvezi("metal_trash_can", 151.72, 0, 112.62, .2, vis=.42)
    # wc
    n3 = n + "_wc"; PLZ = mat("lk_plocice_zelene", rough=.18, tex=plocice("svijet/slike/plocice_kafic_z.jpg", 4, (.34, .47, .41), .74, 11)); soba2(n3, SAH, PLZ, 2.65, {}, 1.25, laj=None, gore=KREZ, visu=1.35, uvd=.62); unutrasnja_vrata(n3, n, ORA, ORA); G[0] = n3; stavi(solja_, 157.32, 110.6, 0); stavi(lavabo_, 155.0, 111.15, PI / 2, .52, .44); stavi(lampa_kugla, 156.4, 111.8, 0, 2.65, .11); valj(157.68, .70, 111.45, .052, .10, POS, rot=(PI / 2, 0, 0)); uvezi("metal_trash_can", 155.2, 0, 111.75, .2, vis=.32); uvezi("potted_plant_04", 156.4, 0, 110.80, .2, vis=.42)
    natpis("wc_kafic.jpg", "WC", 200, 120, 78, (40, 36, 30), (206, 176, 112)); G[0] = n; tabla(156.15, 1.62, 113.0 - .04, .17, .10, "svijet/slike/wc_kafic.jpg", 0, .008, MES) if 0 else None; istresi(); na_plocu(156.95, 1.75, 113.0, .20, .12, "z", mat("t_wc_kafic", rough=.4, tex="svijet/slike/wc_kafic.jpg"), [(0, 0), (1, 0), (1, 1), (0, 1)], n, .006)
    istresi(); bez_stakla(); return dict(PECE={n: 2048, n2: 1024, n3: 1024})


# ================= zajednicko za banku, radnje i kancelarije =================
def prozori_iznutra(ime, okv, spale, daska=None, f=.045):  # unutrasnja strana prozora koje pravi prozor(..., "novi") u grad.py
    for a, b, y0, y1 in LP.IZLOZI[ime]:
        otvor("z", FL + DEB - .17, FL, a, b, y0, y1, spale); z = FL + DEB - .170
        for x, w in ((a + f / 2, f), (b - f / 2, f), ((a + b) / 2, f * 1.1)): B(x, y0, z, w, y1 - y0, .02, okv)
        for y in (y0, y1 - f): B((a + b) / 2, y, z, b - a, f, .02, okv)
        kutija((a + b) / 2, y0 - .035, FL + .03, b - a + .12, .04, .22, daska or BP, bev=.006)


def kanc_stolica(m=None):                                  # stolica na tockovima, sjediste na .47, gleda ka +z
    m = m or mat("lk_kanc_platno", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.10, .13, .18))
    for i in range(5): u = PI / 2 + i * 2 * PI / 5; sipka([(0, .075, 0), (.15 * math.cos(u), .070, .15 * math.sin(u)), (.27 * math.cos(u), .055, .27 * math.sin(u))], .014, CRP, 8, 2); valj(.27 * math.cos(u), .025, .27 * math.sin(u), .025, .035, CRP, rot=(0, u, 0))
    valjak(0, .06, 0, .024, .34, CELI, seg=12); kutija(0, .385, 0, .20, .03, .20, CRP, bev=.006); jastuk(0, .400, .01, .48, .085, .47, m, naduv=.22); sipka([(0, .40, -.16), (0, .42, -.26), (0, .58, -.285), (0, .72, -.275)], .016, CRP, 8, 4); jastuk(0, .53, -.255, .44, .46, .075, m, naduv=.25, rx=.06)
    for s in (-1, 1): sipka([(s * .20, .41, .02), (s * .275, .43, .02), (s * .275, .62, .0), (s * .275, .655, .04)], .012, CRP, 8, 4); kutija(s * .275, .655, .03, .06, .025, .24, CRP, bev=.01)


def monitor(sl=None, w=.50, tast=True):                    # ekran gleda ka +z; stoji na y=0
    kutija(0, 0, 0, .22, .012, .17, CRP, bev=.004); kutija(0, .012, -.03, .05, .13, .03, CRP, bev=.006); kutija(0, .11, 0, w, w * .60, .024, CRP, bev=.006); rv([(-w / 2 + .012, .125, .0135), (w / 2 - .012, .125, .0135), (w / 2 - .012, .11 + w * .60 - .012, .0135), (-w / 2 + .012, .11 + w * .60 - .012, .0135)], (0, 0, 1), mat("ekran_posao", rough=.2, tex=sl or ekran_posla()), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])
    if tast: kutija(0, 0, .24, .40, .014, .13, CRP, bev=.004); [B(0, .014, .20 + k * .028, .37, .004, .020, SIVP) for k in range(4)]; jastuk(.27, 0, .25, .058, .032, .10, CRP, naduv=.5)


def ekran_posla(f="ekran_posao.jpg"):
    im = Image.new("RGB", (512, 300), (238, 241, 244)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 512, 34), fill=(28, 74, 130)); d.rectangle((0, 34, 104, 300), fill=(52, 62, 76)); [d.rectangle((12, 50 + i * 28, 88 - (i * 13) % 26, 60 + i * 28), fill=(150, 162, 178)) for i in range(8)]
    for i in range(9): y = 52 + i * 26; d.line((116, y + 18, 500, y + 18), fill=(208, 214, 220)); [d.rectangle((x, y, x + w - (i * 17 + x) % 30, y + 9), fill=(110, 122, 136) if x < 380 else (60, 130, 96)) for x, w in ((122, 96), (246, 70), (392, 84))]
    im.save(f"svijet/slike/{f}", quality=90); return f"svijet/slike/{f}"


def telefon(m=None): m = m or CRP; kutija(0, 0, 0, .19, .045, .20, m, bev=.012, rx=0); kutija(.03, .045, .02, .10, .006, .11, SIVP, bev=.002); jastuk(-.065, .045, 0, .048, .042, .20, m, naduv=.3); rv([(-.0, .046, -.09), (.08, .046, -.09), (.08, .06, -.05), (-.0, .06, -.05)], (0, 1, .3), EKR)
def papiri(x, y, z, n=3, sj=1):
    R = random.Random(sj); [B(x + R.uniform(-.02, .02), y + i * .003, z + R.uniform(-.02, .02), .21, .0025, .297, STR_, ry=R.uniform(-.25, .25)) for i in range(n)]


def reklama(f, naslov, pod, boja, boja2, w=560, h=800, znak="krug", sj=1, u="%"):          # plakat napravljen ovdje: naslov, krupan znak i red teksta
    im = Image.new("RGB", (w, h), boja); d = ImageDraw.Draw(im); r = random.Random(sj)
    if znak == "krug": [d.ellipse((w * .5 - q, h * .56 - q, w * .5 + q, h * .56 + q), fill=c) for q, c in ((w * .40, boja2), (w * .27, tuple(min(255, int(v * 1.25) + 12) for v in boja2)))]; F = slovo(int(w * .36), "Black"); b = d.textbbox((0, 0), u, font=F); d.text((w * .5 - (b[2] + b[0]) / 2, h * .56 - (b[3] + b[1]) / 2), u, font=F, fill=boja)
    elif znak == "kuca": d.polygon([(w * .16, h * .56), (w * .5, h * .36), (w * .84, h * .56)], fill=boja2); d.rectangle((w * .24, h * .56, w * .76, h * .80), fill=tuple(min(255, int(v * 1.2) + 20) for v in boja2)); d.rectangle((w * .44, h * .64, w * .56, h * .80), fill=boja); [d.rectangle((w * x, h * .61, w * (x + .09), h * .68), fill=boja) for x in (.29, .62)]
    elif znak == "stub": [d.rectangle((w * (.16 + i * .18), h * (.78 - .09 * i), w * (.29 + i * .18), h * .80), fill=boja2) for i in range(4)]; d.line([(w * .16, h * .66), (w * .46, h * .52), (w * .62, h * .54), (w * .88, h * .36)], fill=(250, 250, 246), width=9)
    elif znak == "valovi": [d.arc((-w * .3 + i * 26, h * .34 + i * 30, w * 1.3 - i * 26, h * 1.1), 180, 360, fill=boja2, width=10) for i in range(9)]
    y = h * .07
    for L_ in naslov.split("\n"): F = slovo(int(w * .125), "Black"); b = d.textbbox((0, 0), L_, font=F); d.text(((w - b[2] - b[0]) / 2, y), L_, font=F, fill=(252, 252, 248)); y += w * .145
    F = slovo(int(w * .062)); b = d.textbbox((0, 0), pod, font=F); d.text(((w - b[2] - b[0]) / 2, h * .88), pod, font=F, fill=(252, 252, 248)); im.save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


def lista(f, naslov, redovi, w=900, h=560, boja=(16, 30, 52), sl=(236, 240, 244), ist=(250, 200, 90)):          # tabla sa kolonama, za kurs i raspored
    im = Image.new("RGB", (w, h), boja); d = ImageDraw.Draw(im); d.text((36, 24), naslov, font=slovo(52, "Black"), fill=sl); d.line((36, 100, w - 36, 100), fill=ist, width=5); v = (h - 130) / len(redovi)
    for i, L_ in enumerate(redovi):
        k = len(L_); y = 116 + i * v
        for j, t in enumerate(L_): F = slovo(int(v * .52), "Bold" if i else "Regular"); b = d.textbbox((0, 0), t, font=F); x = 40 if j == 0 else 40 + (w - 80) * (j + 1) / k - b[2]; d.text((x, y), t, font=F, fill=ist if i == 0 else sl)
    im.save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


def plafonjera(vis, w=.60, d=.60): B(0, vis - .012, 0, w + .05, .012, d + .05, CELI); B(0, vis - .020, 0, w, .012, d, SJAJ)
def klupa_cek(n=4, m=None, w=.60):                         # sjedista na zajednickoj gredi, ledja na z=0
    m = m or mat("lk_plavo_sj", (.05, .14, .30), .42); L = n * w; kutija(0, .33, .30, L - .1, .05, .06, CELI, bev=.006); [(kutija(s * (L / 2 - .25), 0, .30, .05, .34, .05, CELI, bev=.004), kutija(s * (L / 2 - .25), 0, .30, .06, .025, .50, CELI, bev=.006)) for s in (-1, 1)]
    for i in range(n): x = -L / 2 + (i + .5) * w; jastuk(x, .38, .32, w - .07, .075, .46, m, naduv=.18); jastuk(x, .50, .10, w - .07, .40, .065, m, naduv=.2, rx=.10); sipka([(x, .36, .30), (x, .38, .10), (x, .60, .06)], .014, CELI, 8, 3)


def aparat_brojevi():                                      # uzmi broj: stub sa ekranom, gleda ka +z
    kutija(0, 0, 0, .34, .03, .30, CELI, bev=.005); kutija(0, .03, 0, .26, .92, .16, PLVT, bev=.012); kutija(0, .92, .02, .32, .34, .10, BP, bev=.014, rx=-.35); rv([(-.12, .985, .100), (.12, .985, .100), (.12, 1.185, .030), (-.12, 1.185, .030)], (0, .3, 1), mat("ekran_broj", rough=.25, tex=natpis_tabla("ekran_broj.jpg", ["Uzmite broj"], 420, 340, 58, (240, 246, 252), (18, 74, 138))), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)]); B(0, .80, .083, .12, .015, .01, CRP); B(0, .74, .10, .08, .065, .003, STR_, rx=.3)


def stubic_traka(L, n=2):                                  # stubici sa trakom duz z, od 0 do L
    for i in range(n): z = L * i / (n - 1); tokar(0, 0, z, [(.0, .035), (.10, .030), (.115, .0)], CELI, 20); valjak(0, .03, z, .019, .88, CELI, seg=14); tokar(0, .90, z, [(.019, 0), (.030, .004), (.030, .045), (.0, .052)], CELI, 14)
    [B(0, .84, L * (i + .5) / (n - 1), .004, .055, L / (n - 1) - .04, PLVT) for i in range(n - 1)]


def sef():                                                 # okrugla vrata trezora u zidu
    B(0, 0, .02, 2.05, 2.10, .04, CELI); tokar_z(0, 1.05, .04, [(.96, 0), (.96, .06), (.90, .08), (.86, .08), (.84, .03), (.0, .03)], CELI, 48); tokar_z(0, 1.05, .07, [(.80, 0), (.80, .10), (.74, .13), (.40, .13), (.36, .16), (.0, .16)], mat("lk_sef", (.34, .36, .38), .28, .85), 48)
    for i in range(16): u = i * PI / 8; valj(.68 * math.cos(u), 1.05 + .68 * math.sin(u), .205, .026, .03, MES, rot=(PI / 2, 0, 0), seg=12)
    tokar_z(0, 1.05, .23, [(.07, 0), (.07, .10), (.05, .13), (.0, .13)], MES, 20); sipka([(.24 * math.cos(k * PI / 6), 1.05 + .24 * math.sin(k * PI / 6), .33) for k in range(12)], .014, CELI, 8, 3, krug=True); [sipka([(0, 1.05, .33), (.24 * math.cos(k * 2 * PI / 5), 1.05 + .24 * math.sin(k * 2 * PI / 5), .33)], .010, CELI, 8, 1) for k in range(5)]
    [kutija(-.93, y, .13, .12, .26, .16, CELI, bev=.015) for y in (.52, 1.32)]; tokar_z(.50, 1.05, .20, [(.055, 0), (.055, .035), (.045, .045), (.0, .045)], CRP, 20)


def tokar_z(x, y, z, P, m, seg=20, g=None):                # kao tokar, ali osa ide ka +z
    V, F_ = [], []; pre = None
    for i, (r, h) in enumerate(P):
        red = [len(V) + k for k in range(seg)]; V += [(x + r * math.cos(2 * PI * k / seg), y + r * math.sin(2 * PI * k / seg), z + h) for k in range(seg)]
        if pre is not None and P[i - 1] != P[i]: F_ += [(pre[k], pre[(k + 1) % seg], red[(k + 1) % seg], red[k]) for k in range(seg)]
        pre = red
    me = bpy.data.meshes.new("m"); me.from_pydata([C(*v) for v in V], [], F_); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.split_edges(bm, edges=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .7]); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("m", me); bpy.context.collection.objects.link(o); return zavrsi(o, m, 1.0, 0, True, g=g)


# ================= banka =================
def lok_banka():
    n = LP.B_; V = LP.LOKALI["banka"]["vis"]; x0, z0, x1, z1 = SOBE[n]; v = LP.BV; KAMB = mat("lk_pod_banka", tex=mermer(), rough=.16, tint=(.94, .92, .88)); ZIB = mat("lk_zid_banka", tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.3, tint=(1.04, 1.03, 1.0)); PLT = mat("lk_plavi_zid", tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.9, jac=.3, tint=(.16, .30, .48)); STB = mat("staklo_banka", (.72, .84, .88), .03, prozirno=.16); a, b, t = v - 1.07, v + 1.07, 3.39
    Rz = soba3(n, KAMB, {"z0": ZIB, "z1": ZIB, "x0": PLT, "x1": ZIB}, V, {"z1": [(a, b, 0, t)] + LP.IZLOZI["banka"]}, 1.7); vrata_lokala("banka", OKT, 2.5, .85, .75); prozori_iznutra("banka", OKT, ZIB); lajsne(list(Rz.values()), .12, ORA, .018)
    # pod: tamna traka uz zidove i mrlja od vrata do saltera; plafon spusten sa svijetlim plocama
    TP = mat("lk_traka_banka", (.10, .13, .17), .22); [B(*q, TP, bez=("y-",)) for q in (((x0 + x1) / 2, 0, z0 + .30, x1 - x0, .002, .14), ((x0 + x1) / 2, 0, z1 - .30, x1 - x0, .002, .14), (x0 + .30, 0, (z0 + z1) / 2, .14, .002, z1 - z0 - .46), (x1 - .30, 0, (z0 + z1) / 2, .14, .002, z1 - z0 - .46))]
    [kutija((x0 + x1) / 2, V - .10, z, x1 - x0, .10, .22, BP, bev=.004) for z in (z0 + .11, z1 - .11)]; [kutija(x, V - .10, (z0 + z1) / 2, .22, .10, z1 - z0 - .44, BP, bev=.004) for x in (x0 + .11, x1 - .11)]; [kutija((x0 + x1) / 2, V - .06, z, x1 - x0 - .44, .06, .06, BP, bev=.003) for z in (114.8, 117.5)]; [kutija(x, V - .06, (z0 + z1) / 2, .06, .06, z1 - z0 - .44, BP, bev=.003) for x in (163.55, 166.5, 169.45)]
    for x in (162.1, 165.0, 168.0, 170.9):
        for z in (113.3, 116.3, 118.7): stavi(plafonjera, x, z, 0, V - .002, .80, .80)
    # zid iza saltera: letvice od oraha i naziv
    xa, xb = 163.2, 170.0; xm = (xa + xb) / 2; rv([(xa, .12, z0 + .010), (xb, .12, z0 + .010), (xb, V - .1, z0 + .010), (xa, V - .1, z0 + .010)], (0, 0, 1), mat("lk_iza_letvica", (.030, .022, .016), .9)); k = int((xb - xa) / .075); [B(xa + (i + .5) * .075, .12, z0 + .028, .045, V - .22, .036, ORA, bez=("z-",)) for i in range(k + 1)]
    kutija(xm, 2.74, z0 + .075, 2.9, .74, .04, PLT, bev=.006); slova(Lice(z0, 1), "BANKA", xm, 2.92, .40, SVJ, .03, .097, n); B(xm, 2.71, z0 + .085, 2.94, .014, .03, TOP); B(xm, 3.49, z0 + .085, 2.94, .014, .03, TOP)
    # salteri
    kutija(xm, 0, 114.66, xb - xa, 1.08, .56, ORA, bev=.004); B(xm, 0, 114.945, xb - xa, .10, .03, CRP); [B(xm, y, 114.945, xb - xa, .012, .012, MES) for y in (.36, .72)]; kutija(xm, 1.08, 114.70, xb - xa + .06, .045, .70, KAMB, bev=.008); kutija(xm, .72, 114.02, xb - xa, .035, .60, SMR, bev=.005); [kutija(x, 0, 114.02, .04, .72, .56, BP, bev=.003) for x in (xa + .02, 165.475, 167.725, xb - .02)]
    R = random.Random(5)
    for i, x in enumerate(LP.B_SALT):
        kutija(x, 1.125, 114.78, 1.62, .90, .012, STB, bev=0); [B(x + s * .81, 1.125, 114.78, .03, .92, .05, CELI) for s in (-1, 1)]; B(x, 2.035, 114.78, 1.65, .03, .05, CELI); kutija(x, 1.125, 114.80, .52, .09, .09, CELI, bev=.006); B(x, 1.135, 114.80, .42, .055, .10, CRP); B(x, 1.127, 114.98, .30, .006, .20, CELI)
        kutija(x, 2.065, 114.78, .46, .24, .06, CRP, bev=.006); rv([(x - .20, 2.085, 114.812), (x + .20, 2.085, 114.812), (x + .20, 2.285, 114.812), (x - .20, 2.285, 114.812)], (0, 0, 1), mat(f"ekran_salter{i}", rough=.25, tex=natpis_tabla(f"salter{i}.jpg", [f"ŠALTER {i + 1}", ("A 042", "A 043", "B 017")[i]], 440, 220, 74, (255, 214, 120), (16, 22, 34))), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])
        stavi(kanc_stolica, x, 113.27, .12 * (i - 1)); stavi(monitor, x - .46, 114.10, PI + .35, y=.755); stavi(telefon, x + .52, 113.98, PI - .3, y=.755); papiri(x + .12, .756, 113.95, 4, i); kutija(x + .50, .755, 114.20, .30, .12, .20, SIVP, bev=.008); B(x + .50, .875, 114.20, .22, .004, .10, STR_); tokar(x + .28, .755, 114.22, [(.0, 0), (.032, 0), (.036, .10), (.036, .10), (.030, .10), (.028, .01)], PLVT, 14); [sipka([(x + .28, .77, 114.22), (x + .28 + e, .91, 114.22 + .01 * k)], .004, c, 6, 1) for k, (e, c) in enumerate(((.018, CRVN), (-.012, PLVT), (.004, CRP)))]
        B(x + .55, 1.127, 114.90, .16, .005, .22, STR_, ry=.2); [B(x - .55 + q * .012, 1.127, 114.92, .10, .11, .006, (PLVT, ZELT, CRVN)[q], rx=-.2) for q in range(3)]
    kutija(xb + .012, 0, 114.66, .03, 1.125, .60, ORA, bev=.003); kutija(xa - .012, 0, 114.66, .03, 1.125, .60, ORA, bev=.003)
    # ormar sa fasciklama iza saltera, staklena pregrada i sef
    kutija(xm, 0, z0 + .26, 2.3, 1.05, .40, BP, bev=.004); [B(xm - 1.15 + (i + .5) * .575, .04, z0 + .464, .555, .97, .010, SMR) for i in range(4)]; [B(xm - 1.15 + (i + .5) * .575 + (.22 if i % 2 == 0 else -.22), .55, z0 + .474, .012, .14, .012, CELI) for i in range(4)]; [B(xm - 1.02 + i * .066, 1.05, z0 + .25, .055, .31, .27, (PLVT, SIVP, PLVT, CRVN, ZELT, SIVP)[i % 6]) for i in range(16)]; uvezi("potted_plant_04", xm + .85, 1.05, z0 + .25, .4, vis=.42)
    xs = (xb + x1) / 2; ws = x1 - xb; kutija(xs, .06, 114.64, ws, 2.54, .012, STB, bev=0); [B(xs, y, 114.64, ws, .06, .06, CELI) for y in (0, 2.60)]; [B(x, 0, 114.64, .05, 2.66, .06, CELI) for x in (xb + .055, xs, x1 - .025)]; B(xs, 1.02, 114.64, ws, .05, .02, PLVT); stavi(sef, 171.5, z0, 0); kutija(xs, 0, 113.2, .5, .5, .5, CRP) if 0 else None
    # stolovi za savjete
    for i, z in enumerate(LP.B_SAV):
        kutija(161.76, .715, z, .72, .035, 1.56, SMR, bev=.006); [kutija(161.76, 0, z + s * .75, .66, .715, .035, SMR, bev=.004) for s in (-1, 1)]; kutija(162.05, .25, z, .02, .46, 1.44, PLT, bev=.003); kutija(161.66, .12, z - .50, .44, .58, .40, BP, bev=.004); [B(161.435, .15 + q * .19, z - .50, .012, .17, .37, SMR) for q in range(3)]
        stavi(kanc_stolica, 160.93, z, PI / 2 + .1); stavi(monitor, 161.70, z + .46, -PI / 2 - .45, y=.75); stavi(telefon, 161.62, z - .55, -PI / 2, y=.75); papiri(161.80, .751, z - .08, 3, 20 + i); B(162.0, .751, z - .55, .09, .10, .16, TAB, rz=.25); uvezi("potted_plant_04", 161.96, .75, z + .68, i, vis=.24); [uvezi("dining_chair_02", 162.65, 0, z + s * .38, -PI / 2 + s * .08, vis=.96) for s in (-1, 1)]
    kutija(161.18, .12, 117.05, 1.84, 1.30, .012, STB, bev=0); [B(x, 0, 117.05, .04, 1.45, .05, CELI) for x in (160.27, 162.08)]; [B(161.18, y, 117.05, 1.82, .04, .05, CELI) for y in (.08, 1.42)]
    for z, f in ((115.95, reklama("ban_kredit.jpg", "Kredit\nza studente", "pitajte savetnika", (24, 74, 124), (240, 176, 66))), (118.15, reklama("ban_stan.jpg", "Prvi\nstan", "korak po korak", (36, 108, 92), (236, 206, 140), znak="kuca"))): slika_na_zidu(x0, 1.78, z, .66, .94, f, PI / 2, CELI, .018)
    # cekaonica, tabla sa kursom, letci
    stavi(klupa_cek, x1, 116.95, -PI / 2, 4); f = lista("ban_kurs.jpg", "Kursna lista", [("valuta", "kupovni", "prodajni"), ("evro", "116,80", "117,55"), ("dolar", "107,10", "108,40"), ("franak", "123,90", "125,20"), ("funta", "137,60", "139,30")]); kutija(x1 - .04, 1.70, 116.95, .05, .98, 1.52, CRP, bev=.008); rv([(x1 - .067, 1.73, 117.68), (x1 - .067, 1.73, 116.22), (x1 - .067, 2.65, 116.22), (x1 - .067, 2.65, 117.68)], (-1, 0, 0), mat("ekran_kurs", rough=.25, tex=f), uvs=[(1, 0), (0, 0), (0, 1), (1, 1)] if 0 else [(0, 0), (1, 0), (1, 1), (0, 1)] if 0 else [(1, 0), (0, 0), (0, 1), (1, 1)])
    uvezi("potted_plant_02", x1 - .38, 0, 118.75, .4, vis=1.35); uvezi("potted_plant_01", x1 - .33, 0, 115.25, 1.4, vis=1.10); uvezi("potted_plant_02", x0 + .38, 0, 119.64, 2.0, vis=1.30)
    def letci(): kutija(0, 0, .16, .52, .06, .30, CELI, bev=.005); B(0, .06, .05, .50, 1.16, .02, PLVT); [(B(0, .30 + r * .30, .10 + .02, .48, .02, .10, CELI), [B(-.165 + c * .165, .32 + r * .30, .10, .14, .22, .02, (PLVT, ZELT, NARZ, CRVN, BP)[(r * 3 + c) % 5], rx=-.12) for c in range(3)]) for r in range(3)]
    stavi(letci, x0, 113.1, PI / 2); kutija(x0 + .28, 0, 113.75, .5, .72, .55, BP, bev=.005) if 0 else None
    # sredina: visoki pult za popunjavanje, stubici, aparat za brojeve, bankomat
    tokar(169.25, 0, 118.35, [(.0, .03), (.20, .024), (.22, .0)], CELI, 28); valjak(169.25, .02, 118.35, .035, 1.05, CELI, seg=16); tokar(169.25, 1.06, 118.35, [(.0, 0), (.30, 0), (.31, .008), (.31, .035), (.30, .043), (.0, .043)], KAMB, 40); papiri(169.18, 1.104, 118.30, 2, 9); papiri(169.36, 1.104, 118.40, 2, 12); tokar(169.25, 1.104, 118.52, [(.0, 0), (.03, 0), (.022, .03), (.0, .034)], CRP, 12); sipka([(169.25, 1.13, 118.52), (169.29, 1.115, 118.44), (169.33, 1.112, 118.32)], .0028, CELI, 6, 4); sipka([(169.33, 1.112, 118.32), (169.40, 1.112, 118.24)], .005, PLVT, 6, 1)
    for x in ((LP.B_SALT[0] + LP.B_SALT[1]) / 2, (LP.B_SALT[1] + LP.B_SALT[2]) / 2): stavi(stubic_traka, x, 115.37, 0, .92, 2)
    stavi(aparat_brojevi, 169.75, 119.82, PI)
    def atm():
        kutija(0, 0, .25, .84, 1.90, .50, PLVT, bev=.012); kutija(0, 1.02, .52, .62, .04, .14, CELI, bev=.006); kutija(0, 1.12, .49, .56, .56, .03, CRP, bev=.008); rv([(-.17, 1.34, .507), (.17, 1.34, .507), (.17, 1.60, .507), (-.17, 1.60, .507)], (0, 0, 1), mat("ekran_bankomat", rough=.3, tex=natpis_tabla("bankomat.jpg", ["DOBAR DAN", "Ubacite karticu"], 480, 360, 48, (240, 246, 252), (18, 74, 138))), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)]); [B(-.12 + i * .055, 1.066, .49 + j * .032, .044, .012, .026, BP) for i in range(4) for j in range(3)]; B(.20, 1.24, .51, .14, .03, .03, SVJ); B(0, 1.19, .51, .30, .03, .03, CELI); slova(Lice(0, 1), "BANKOMAT", 0, 1.74, .085, SVJ, .01, .50, G[0])
    stavi(atm, 171.2, z1, PI); [uvezi("security_camera_01", x, V - .42, z, r, vis=.24) for x, z, r in ((x0 + .30, z1 - .30, PI * .75), (x1 - .30, z0 + .30, -PI / 4))]; uvezi("korean_fire_extinguisher_01", x0 + .20, 0, 114.45, PI / 2, vis=.52); uvezi("wall_clock", xb + 1.35 - 5.2, 3.28, z1 - .03, PI, vis=.34) if 0 else None; slika_na_zidu(168.95, 1.80, z1, .60, .86, reklama("ban_stednja.jpg", "Štednja\nza početak", "od 1.000 dinara", (126, 44, 60), (240, 190, 120), znak="stub"), PI, CELI, .018) if 0 else None; slika_na_zidu(x1, 1.75, 119.35, .62, .88, reklama("ban_stednja.jpg", "Štednja\nza početak", "od 1.000 dinara", (126, 44, 60), (240, 190, 120), znak="stub"), -PI / 2, CELI, .018)
    B(v, .002, 119.35, 1.9, .014, .85, mat("z_otirac2", (.10, .10, .11), 1)); istresi(); bez_stakla(); return dict(PECE={n: 2048})


# ================= salon namestaja =================
def cjenovnici(L, f="cijene_namestaj.jpg", kol=6):         # sve cedulje sa cijenama na jednoj slici; vraca funkciju koja stavi cedulju
    w, h = 256, 160; red = (len(L) + kol - 1) // kol; im = Image.new("RGB", (w * kol, h * red), (246, 243, 236)); d = ImageDraw.Draw(im); F1, F2, F3 = slovo(25, "Regular"), slovo(52, "Black"), slovo(20, "Regular")
    for i, k in enumerate(L):
        q = KATALOG.get(k) or CIJENE_[k]; x, y = (i % kol) * w, (i // kol) * h; d.rectangle([x + 6, y + 6, x + w - 7, y + h - 7], outline=(196, 188, 172), width=2); d.rectangle([x + 6, y + 6, x + 20, y + h - 7], fill=(28, 82, 88)); t = q[0]
        while d.textlength(t, font=F1) > w - 44: t = t[:-1]
        d.text((x + 32, y + 16), t, font=F1, fill=(52, 50, 46)); d.text((x + 32, y + 50), f"{q[3]:,}".replace(",", "."), font=F2, fill=(24, 24, 24)); d.text((x + 32, y + 118), "dinara", font=F3, fill=(110, 104, 94))
    im.save(f"svijet/slike/{f}", quality=92); m = mat("lk_cedulje", rough=.7, tex=f"svijet/slike/{f}")

    def stavi_(k, x, z, y, ry=0.0, v=.15):                 # savijena cedulja koja stoji na komadu
        i = L.index(k); a, b = (i % kol) / kol, 1 - (i // kol) / red; e = v * h / w; c, s = math.cos(ry), math.sin(ry); T = lambda u, yy, t: (x + u * c + t * s, y + yy, z + t * c - u * s)
        rv([T(-v / 2, 0, .035), T(v / 2, 0, .035), T(v / 2, e, 0), T(-v / 2, e, 0)], (s, .4, c), m, uvs=[(a, b - 1 / red), (a + 1 / kol, b - 1 / red), (a + 1 / kol, b), (a, b)]); rv([T(-v / 2, 0, -.035), T(v / 2, 0, -.035), T(v / 2, e, 0), T(-v / 2, e, 0)], (-s, .4, -c), STR_)
    return stavi_


def reflektori(x, za, zb, V, n=4, smjer=1):                # crna sina na plafonu sa malim reflektorima
    B(x, V - .030, (za + zb) / 2, .035, .030, zb - za, CRP)
    for i in range(n): z = za + (i + .5) * (zb - za) / n; B(x, V - .085, z, .03, .06, .05, CRP); valj(x + smjer * .02, V - .155, z, .042, .15, CRP, rot=(0, smjer * .45, 0), seg=16); lopta(x - smjer * .012, V - .222, z, .030, TOP)


def lok_namestaj():
    n = LP.N_; V = LP.LOKALI["namestaj"]["vis"]; x0, z0, x1, z1 = SOBE[n]; v = LP.NV; PAR = mat("lk_parket_n", tex=parket("parket.jpg"), rough=.42, nor=f"{PH}/laminate_floor_02/normala.jpg", jac=.12, tint=(1.0, .96, .90)); Z_ = lambda i, c: mat("lk_zid_" + i, tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.3, tint=c); BIJ_, GLINA, TAMN = Z_("bijeli", (1.02, 1.0, .96)), Z_("glina", (.66, .40, .29)), Z_("tamni", (.13, .20, .19)); a, b, t = v - .57, v + .57, 2.89
    Rz = soba3(n, PAR, {"z0": BIJ_, "z1": BIJ_, "x0": GLINA, "x1": BIJ_}, V, {"z1": [(a, b, 0, t)] + LP.IZLOZI["namestaj"]}, 1.45); vrata_lokala("namestaj", OKT, 2.3, .85, .45); izlozi_iznutra("namestaj", OKT, BIJ_, BP, podjela=2); lajsne(list(Rz.values()), .10, BP, .016)
    # izlozbene platforme i pregrade
    for p, q in LP.N_POD: kutija((p + q) / 2, 0, (118.25 + z1) / 2, q - p, LP.N_PV - .03, z1 - 118.25 - .02, BIJ_, bev=0); kutija((p + q) / 2, LP.N_PV - .03, (118.23 + z1) / 2, q - p + .02, .03, z1 - 118.23 - .01, SMR, bev=.004); B((p + q) / 2, .02, 118.262, q - p - .04, .015, .012, TOP)
    for (z, p, q), L in zip(LP.N_PAN, (("DNEVNA SOBA", "SPAVAĆA SOBA"), ("RADNA SOBA", "TRPEZARIJA"))):
        kutija((p + q) / 2, 0, z, q - p, 2.30, .10, TAMN, bev=.004); kutija((p + q) / 2, 2.30, z, q - p + .01, .03, .12, ORA, bev=.004); B(q if q < x1 else p, 0, z, .025, 2.30, .115, ORA); [slova(Lice(z, s), T, (p + q) / 2 + (0 if s > 0 else 0), 2.02, .15, SVJ, .012, .056, n) for s, T in zip((1, -1), L)]
    KM = lambda q, y=0.0: komad(q[0], q[1], q[2], math.radians(q[3]), y + (q[4] if len(q) > 4 else 0)); [KM(q) for q in LP.N_KOM]; [KM(q, LP.N_PV) for q in LP.N_IZL]
    # sitnice na komadima
    [stavi(lampica, x0 + .22, z, 0, y=.54) for z in (110.93, 113.57)]; stavi(stona_lampa, 184.25, 114.68, .5, y=.75); stavi(stona_lampa, 186.50, 113.40, -PI / 2, y=.502); uvezi("ceramic_vase_03", 186.52, .502, 112.35, .4, vis=.34); uvezi("brass_vase_01", 184.70, .75, 112.75, 0, vis=.24); uvezi("book_encyclopedia_set_01", 177.12, .36, 117.0, PI / 2 + .3, sir=.26); uvezi("ceramic_vase_01", 177.18, .36, 116.45, 0, vis=.17) if "ceramic_vase_01" in os.listdir(PH) else None
    [uvezi("potted_plant_04", x, y, z, s, vis=w) for x, y, z, s, w in ((186.10, .75, 114.60, 1, .22), (177.95, .42 + LP.N_PV, 119.25, 2, .24), (186.05, .82 + LP.N_PV, 118.68, 3, .28), (181.55, .42, 115.30, 5, .20))][:0]; uvezi("potted_plant_04", 177.92, .42 + LP.N_PV, 119.25, 2, vis=.24); uvezi("potted_plant_04", 186.22, .82 + LP.N_PV, 118.70, 3, vis=.28); uvezi("ceramic_vase_03", 181.52, .42, 115.32, 0, vis=.24)
    R = random.Random(8); BO = [PLVT, CRVN, ZELT, SIVP, BP, NARZ]
    for r, y in enumerate((.42, .84, 1.27)): x = 185.86 + .03 * r; [(B(x + sum(W[:i]) + W[i] / 2, y + .055, 114.62, W[i] - .003, R.uniform(.19, .27), .17, BO[(i * 5 + r) % 6])) for W in [[R.uniform(.024, .042) for _ in range(9 + r)]] for i in range(len(W))]
    # cedulje sa cijenama
    CJ = cjenovnici(["ugaona", "niski2", "fotelja2", "lampa3", "krevet3", "nocni2", "ormar2", "ormar3", "polica3", "sto2", "stolica2", "komoda3", "radni2", "rstolica2", "polica2", "fotelja3", "niski3", "fotelja1", "kauc2", "komoda1", "niski1", "tepih2", "tepih1", "ogledalo"])
    P2 = PI / 2; e = LP.N_PV; [CJ(*q) for q in (("ugaona", 176.05, 117.30, .625, P2), ("niski2", 177.18, 116.72, .358, P2), ("fotelja2", 178.45, 116.75, .455, -P2), ("krevet3", 177.25, 112.25, .60, P2), ("nocni2", 175.58, 113.40, .541, P2), ("polica3", 184.70, 110.98, .98, 0), ("sto2", 185.15, 112.98, .751, 0), ("komoda3", 186.45, 112.85, .503, -P2), ("radni2", 185.2, 114.95, .751, 0), ("polica2", 186.45, 114.68, .87, 0), ("fotelja3", 180.62, 115.30, .47, P2), ("niski3", 181.62, 115.12, .421, 0), ("fotelja1", 182.45, 115.30, .47, -P2),
                                               ("kauc2", 184.20, 119.05, e + .47, 0), ("komoda1", 185.85, 118.80, e + .821, 0), ("niski1", 177.62, 119.40, e + .421, 0), ("fotelja1", 176.80, 119.05, e + .47, .2), ("fotelja1", 178.75, 119.05, e + .47, -.2))]
    for k, x, z, y in (("ormar2", 179.5, 111.17, 1.35), ("ormar3", 181.45, 111.185, 1.45)): i = 6 if k == "ormar2" else 7; c, r = i % 6, i // 6; rv([(x - .09, y, z), (x + .09, y, z), (x + .09, y + .1125, z), (x - .09, y + .1125, z)], (0, 0, 1), mat("lk_cedulje", rough=.7, tex="svijet/slike/cijene_namestaj.jpg"), uvs=[(c / 6, 1 - (r + 1) / 4), ((c + 1) / 6, 1 - (r + 1) / 4), ((c + 1) / 6, 1 - r / 4), (c / 6, 1 - r / 4)])
    # pult sa kasom, uzorci tkanina i slike
    xa, za, xb, zb = LP.N_KASA; xm, zm = (xa + xb) / 2, (za + zb) / 2; kutija(xm + .02, 0, zm, xb - xa - .06, 1.0, zb - za - .06, TAMN, bev=.004); k = int((zb - za) / .066); [B(xa + .018, .06, za + (i + .5) * (zb - za) / k, .034, .92, .036, ORA) for i in range(k)]; kutija(xm, 1.0, zm, xb - xa + .04, .045, zb - za + .04, ORA, bev=.008); stavi(monitor, xm + .12, 117.62, P2 + .25, y=1.045); stavi(telefon, xm + .10, 116.86, P2, y=1.045); papiri(xm - .08, 1.046, 117.15, 4, 3); [B(xm - .10, 1.046 + i * .022, 116.86, .21, .020, .29, (PLVT, CRVN, ZELT)[i], ry=.1 * i) for i in range(3)]
    kutija(x1 - .012, 1.02, 116.95, .024, 1.02, 1.86, ORA, bev=.004); TK = [SIVT, PETR, KREM_, SENF, TERK, ANTR]; [kutija(x1 - .034, 1.10 + r * .23, 116.95 - .75 + c * .30, .020, .195, .255, TK[(r * 2 + c) % 6] if (r + c) % 4 else (ORA, SMR, KONJ)[(r + c) // 4 % 3], bev=.006) for r in range(4) for c in range(6)]; stavi(lambda: slova(Lice(0, 1), "TKANINE I BOJE", 0, 2.14, .10, CRP, .01, .004, n), x1, 116.95, -P2)
    slika_na_zidu(x0, 1.78, 116.75, .62, .86, "svijet/slike/plakat_oblici2.jpg", P2, ORA, .022); slika_na_zidu(x0, 1.78, 115.95, .62, .86, "svijet/slike/plakat_brda2.jpg", P2, ORA, .022); slika_na_zidu(x1, 1.55, 112.75, .86, 1.16, "svijet/slike/plakat_list2.jpg", -P2, ORA, .022)
    # plafon: sine sa reflektorima, lampe iznad trpezarijskog stola i pulta
    for x, p, q, k, s in ((178.6, 111.2, 117.8, 6, 1), (182.9, 111.2, 117.8, 6, -1)): reflektori(x, p, q, V, k, s)
    [(B((p + q) / 2, V - .030, 118.35, q - p - .6, .030, .035, CRP), [(B(p + .5 + i * (q - p - 1) / 3, V - .085, 118.35, .05, .06, .03, CRP), valj(p + .5 + i * (q - p - 1) / 3, V - .155, 118.37, .042, .15, CRP, rot=(.45, 0, 0), seg=16), lopta(p + .5 + i * (q - p - 1) / 3, V - .222, 118.405, .030, TOP)) for i in range(4)]) for p, q in LP.N_POD]
    [stavi(visilica, x, 112.75, 0, V, 1.70, .19, CRP, "zvono") for x in (184.25, 185.15)]; [stavi(visilica, 184.9, z, 0, V, 1.95, .13, MES, "zvono") for z in (117.0, 117.6)]
    B(v, .002, 119.35, 1.5, .014, .85, mat("z_otirac2", (.10, .10, .11), 1)); uvezi("korean_fire_extinguisher_01", x1 - .18, 0, 115.9, -PI / 2, vis=.52); istresi(); bez_stakla(); return dict(PECE={n: 2048})
