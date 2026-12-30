"""Namjestaj i oprema stanova (dio novo.py). Svaki komad je funkcija: ledja su uz zid z=0, gleda ka +z, sredina je x=0, stoji na podu.

  stavi(komad, x, z, ry, ...)     napravi komad i postavi ga; ry u radijanima, PI/2 gleda ka +x
Isti komadi idu u sve stanove, a kasnije i kao zasebni modeli za kupovinu.
"""
def rv(p, n, m, uv=1.0, g=None, uvs=None):   # ravna povrsina koja gleda ka n
    a = (C(*p[1]) - C(*p[0])).cross(C(*p[2]) - C(*p[0])); ok = a.dot(C(*n)) > 0; return ravan(p if ok else p[::-1], m, uvs if ok or not uvs else uvs[::-1], uv, g)


def valj(x, y, z, r, h, m, **k): return valjak(x, y - h / 2, z, r, h, m, **k)      # polozen valjak: y je sredina


def stavi(f, x, z, ry=0, *a, y=0.0, **k):
    """Napravi komad u (0,0) pa ga okreni i pomjeri. Sarke koje komad doda u POKRETNO pomjeraju se s njim."""
    istresi(); pre = {g: len(L) for g, L in GRUPE.items()}; pp = set(POKRETNO); r = f(*a, **k); istresi(); T = Matrix.Translation(C(x, y, z)) @ Matrix.Rotation(ry, 4, "Z")
    for g, L in GRUPE.items():
        for o in L[pre.get(g, 0):]: M_ = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); o.matrix_world = T @ M_
    for q in set(POKRETNO) - pp: POKRETNO[q] = T @ POKRETNO[q]
    return r


# ---- materijali
def parket(f, n=5, sj=3):                   # riblja kost: dascice 1 x n, bez vidljivog ponavljanja u sobi
    if os.path.exists(f"svijet/slike/{f}"): return f"svijet/slike/{f}"
    r = np.random.default_rng(sj); D = np.asarray(Image.open(f"{PH}/laminate_floor_02/boja.jpg").convert("RGB")).astype("f4"); p = 51; N = 4 * n; V = N * p; a = np.zeros((V, V, 3), "f4"); K = {}
    yy, xx = np.mgrid[0:V, 0:V]; I, J = xx // p, yy // p; fx, fy = xx % p, yy % p; k = (I - J) % (2 * n); vod = k < n
    id1 = np.where(vod, (I - k) % N, I % N); id2 = np.where(vod, J % N, (J - (2 * n - 1 - k)) % N); duz_ = np.where(vod, k * p + fx, (2 * n - 1 - k) * p + fy); pop = np.where(vod, fy, fx); idx = id1 * N + id2 + np.where(vod, 0, N * N)
    u, inv = np.unique(idx, return_inverse=True); inv = inv.reshape(idx.shape); ox = r.integers(0, 1024 - n * p, len(u)); red = r.integers(0, 7, len(u)) * 128 + 30; sv = r.normal(1, .085, len(u)); ton = r.normal(0, .02, (len(u), 3)); a = D[(red[inv] + pop) % 1024, ox[inv] + duz_] * (sv[inv][..., None] + ton[inv])
    fuga = (pop < 1) | (duz_ < 1); a[fuga] *= .55; iv = (pop == 1) | (pop == p - 1) | (duz_ == 1) | (duz_ == n * p - 1); a[iv] *= .86; a *= np.array((.96, .82, .66)); Image.fromarray(np.clip(a, 0, 255).astype("u1")).save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


def plakat(f, vrsta, sj=1):                 # crtezi za zid, napravljeni ovdje
    r = random.Random(sj); im = Image.new("RGB", (512, 700), (236, 230, 216)); d = ImageDraw.Draw(im)
    if vrsta == "brda":
        d.rectangle((0, 0, 512, 700), fill=(238, 214, 176)); d.ellipse((300, 120, 420, 240), fill=(226, 120, 72))
        for i, c in enumerate(((186, 150, 128), (136, 118, 118), (88, 92, 104), (46, 58, 70))):
            y = 300 + i * 90; P = [(0, 700)]; [P.append((x, y + 46 * math.sin(x * .011 * (1 + i * .4) + i * 2 + sj) + r.uniform(-7, 7))) for x in range(0, 540, 14)]; d.polygon(P + [(540, 700)], fill=c)
    elif vrsta == "oblici":
        for i in range(9): c = r.choice(((198, 92, 64), (232, 176, 84), (62, 96, 104), (130, 152, 132), (44, 48, 60))); x, y, s = r.randint(0, 400), r.randint(40, 560), r.randint(70, 190); (d.ellipse if i % 2 else d.rectangle)((x, y, x + s, y + s), fill=c)
    elif vrsta == "list":
        d.line((256, 640, 256, 120), fill=(62, 92, 70), width=7)
        for i in range(9):
            for s in (-1, 1): y = 570 - i * 52; L = 150 - i * 11; P = [(256 + s * L * t, y - 86 * t - 30 * math.sin(t * PI) * (1 if q else -.35)) for q, R_1 in ((1, range(11)), (0, range(10, -1, -1))) for t in [k / 10 for k in R_1]]; d.polygon(P, fill=(84 + i * 6, 122 + i * 4, 92 + i * 3))
    elif vrsta == "mapa":
        d.rectangle((0, 0, 512, 700), fill=(224, 226, 220)); d.line([(0, 520), (140, 470), (300, 500), (512, 420)], fill=(150, 184, 200), width=46)
        for i in range(34): x, y = r.randint(-40, 500), r.randint(-20, 690); d.rectangle((x, y, x + r.randint(24, 90), y + r.randint(20, 70)), fill=r.choice(((206, 204, 194), (198, 206, 186), (214, 208, 196))))
        for i in range(8): x = i * 70 + r.randint(-14, 14); d.line((x, 0, x + r.randint(-60, 60), 700), fill=(250, 249, 244), width=9); y = i * 92 + r.randint(-14, 14); d.line((0, y, 512, y + r.randint(-50, 50)), fill=(250, 249, 244), width=9)
        d.rectangle((60, 600, 452, 660), fill=(250, 249, 244)); F = fnt(34); b = d.textbbox((0, 0), "MOJ GRAD", font=F); d.text((256 - b[2] / 2, 612), "MOJ GRAD", font=F, fill=(60, 64, 70))
    im.save(f"svijet/slike/{f}", quality=90); return f"svijet/slike/{f}"


def krpa(n, c, jac=.9): return mat(n, rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", jac=jac, tint=c)
def drvo_slika(f, ime, sr, k, tez):          # drvo blage sare: iz fotografije se smanji razlika svijetlog i tamnog
    a = np.asarray(Image.open(f"{PH}/{ime}/boja.jpg").convert("RGB")).astype("f4"); g = a.mean(2, keepdims=True); from PIL import ImageFilter
    nis = np.asarray(Image.fromarray(np.clip(g[..., 0], 0, 255).astype("u1")).filter(ImageFilter.GaussianBlur(40))).astype("f4")[..., None]; g = (g - nis * tez) - (g - nis * tez).mean(); o = np.array(sr, "f4") * (1 + g / 128 * k); Image.fromarray(np.clip(o, 0, 255).astype("u1")).save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"
_D = drvo_slika("drvo_mirno.jpg", "kitchen_wood", (205, 168, 124), .55, .75); SMR = mat("smreka", tex=_D, nor=f"{PH}/kitchen_wood/normala.jpg", rough=.5, jac=.15); ORA = mat("orah", tex=_D, nor=f"{PH}/kitchen_wood/normala.jpg", rough=.42, jac=.15, tint=(.40, .27, .20))
KOZ = krpa("n_prekrivac", (.36, .46, .50)); JAS = krpa("n_jastuk", (.86, .60, .32)); ZAVB = krpa("n_zavjesa", (1.02, .97, .86), .5); CRP = mat("crna_plastika", (.03, .03, .032), .4); SIVP = mat("siva_plastika", (.46, .47, .48), .4); FRI = mat("n_frizider", (.80, .81, .80), .22); UNU = mat("n_unutra", (.86, .87, .87), .35)
KNJ = [mat(f"n_knjiga{i}", c, .75) for i, c in enumerate(((.42, .10, .08), (.09, .18, .30), (.62, .52, .34), (.10, .24, .17), (.74, .70, .62), (.16, .14, .15), (.56, .30, .10)))]; STR_ = mat("n_stranice", (.84, .80, .70), .9)


# ---- spavanje
def krevet_(w=.92, l=2.0, h=.46, prek=None, okv=None, glava=.86, ukras=None):       # uzglavlje uz zid
    okv = okv or SMR; prek = prek or KOZ; q = lambda d: d; x = 0
    kutija(x, .12, l / 2, w, .17, l, okv, bev=.01); kutija(x, 0, .022, w + .04, glava, .044, okv, bev=.012); [kutija(x + a * (w / 2 - .05), 0, l - .07, .06, .13, .06, okv) for a in (-1, 1)]; jastuk(x, .27, l / 2 + .02, w - .04, h - .29, l - .06, POS, naduv=.05)
    for a in ((-.38, .38) if w > 1.2 else (0,)): jastuk(x + a, h - .03, .32, .62, .15, .42, POS, ry=.05 * a + .02, naduv=.30)
    nx, nz = 56, 64; v, f = [], []; od, do = .64, l + .02; W = w / 2 + .03
    for j in range(nz + 1):
        for i in range(nx + 1):
            u = (i / nx * 2 - 1) * (W + .22); d = od + (do + .18 - od) * j / nz; pad = max(0, abs(u) - W); pad2 = max(0, d - do); xx = math.copysign(min(abs(u), W), u); dd = min(d, do); y = h + .035 - pad - pad2 + .010 * math.sin(u * 9 + d * 4) * math.sin(d * 7 + u * 3) + .006 * math.sin(d * 23 + u * 11)
            iz = .012 * math.sin(d * 19 + 2 * u) * (pad > .02); xx += math.copysign(iz + .02 * min(1, pad * 8), u) * (pad > 0); dd += (.012 * math.sin(u * 17) + .015) * (pad2 > .02)
            if pad == 0 and pad2 == 0: y -= .03 * max(0, 1 - (W - abs(u)) / .05) ** 2 + .03 * max(0, 1 - (do - d) / .05) ** 2
            v.append(C(xx, y, dd))
    for j in range(nz):
        for i in range(nx): a = j * (nx + 1) + i; f.append((a, a + nx + 1, a + nx + 2, a + 1))
    me = bpy.data.meshes.new("pok"); me.from_pydata(v, [], f); o = bpy.data.objects.new("pok", me); bpy.context.collection.objects.link(o)
    def deb(o): m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .02; m.offset = -1; bpy.ops.object.modifier_apply(modifier="s")
    zavrsi(o, prek, .5, 0, True, mod=deb); jastuk(x, h + .02, .68, w + .04, .045, .20, POS, naduv=.12)
    if ukras: jastuk(x + .06, h + .10, .24, .40, .12, .36, ukras, ry=.12, rx=.75, naduv=.4)


def nocni(w=.40, d=.38, h=.50, m=None, gore=None):
    m = m or SMR; [kutija(a * (w / 2 - .02), 0, b, .035, .14, .035, m) for a in (-1, 1) for b in (.04, d - .04)]; kutija(0, .13, d / 2, w, h - .15, d, m, bev=.006); kutija(0, h - .02, d / 2 + .005, w + .02, .02, d + .015, gore or m, bev=.004); kutija(0, .17, d + .006, w - .04, h - .24, .012, m, bev=.004); valj(0, h - .16, d + .022, .011, .022, CRM, rot=(PI / 2, 0, 0))


def lampica(ab=(.84, .76, .62), noga=None):  # nocna lampa; stoji na y=0 pa se podigne sa y=
    noga = noga or KER; lopta(0, .06, 0, .058, noga, .95); valjak(0, .10, 0, .009, .10, MES); valjak(0, .17, 0, .105, .15, mat("n_abazur", ab, .95, emit=(1, .74, .46)), r2=.075)


def stona_lampa(boja=(.62, .20, .08)):       # radna lampa sa dvije ruke, svijetli ka +z
    m = mat("n_lampa%d" % int(sum(boja) * 100), boja, .35, .2); valjak(0, 0, 0, .075, .018, m, bev=.005); cijev([(0, .018, 0), (0, .05, 0), (0, .25, -.09), (0, .42, .06)], .0065, m); [lopta(0, y, z, .013, CRM) for y, z in ((.05, 0), (.25, -.09), (.42, .06))]; a, b = Vector(C(0, .44, .05)), Vector(C(0, .36, .16)); d = b - a
    zavrsi(novo("c", (a + b) / 2, Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), kind="kupa", seg=28, r1=.028, r2=.075, h=d.length), m, 1, 0, True); lopta(0, .368, .149, .030, mat("n_sij", (.95, .92, .84), .4, emit=(1, .86, .62)))


def slozena_odjeca(x, y, z, sx, sz, k, sj=0):
    O = [krpa(f"n_odj{i}", c) for i, c in enumerate(((.26, .32, .44), (.62, .34, .28), (.80, .76, .66), (.34, .42, .34), (.30, .29, .30)))]; r = random.Random(sj + 7); return slozeno(x, y, z, sx, sz, [(r.uniform(.038, .055), O[r.randrange(5)]) for _ in range(k)])


def ormar_(w=1.35, d=.60, h=2.10, m=None, ime=None, unutra=True):        # dva krila koja se otvaraju; lijevo police, desno sipka
    m = m or SMR; t = .02; kutija(0, 0, d / 2 - .02, w - .06, .07, d - .10, CRP, bev=0)
    for x in (-w / 2 + t / 2, 0, w / 2 - t / 2): kutija(x, .07, d / 2 - .01, t, h - .07, d - .02, m, bev=.002)
    for y in (.07, h - t): kutija(0, y, d / 2 - .01, w, t, d - .02, m, bev=.002)
    kutija(0, .07, .008, w - .01, h - .08, .012, UNU, bev=0); X = -w / 4; [kutija(X, y, d / 2 - .02, w / 2 - t * 1.5, .018, d - .07, UNU, bev=0) for y in (.48, .88, 1.28, 1.68)]; kutija(-X, 1.76, d / 2 - .02, w / 2 - t * 1.5, .018, d - .07, UNU, bev=0); valj(-X, 1.66, d / 2, .012, w / 2 - .05, HR, rot=(0, PI / 2, 0))
    if unutra:
        for i, y in enumerate((.09, .50, .90, 1.30, 1.70)): slozena_odjeca(X - .13, y, d / 2 - .01, .25, .36, 3 + i % 2, i); (slozena_odjeca(X + .14, y, d / 2 - .01, .24, .36, 2 + (i + 1) % 3, i + 9) if i != 3 else None)
        r = random.Random(4); O = [krpa(f"n_odj{i}", (1, 1, 1)) for i in range(5)]
        for i in range(9):                  # odjeca na vjesalicama
            x = -X - w / 4 + .07 + i * (w / 2 - .12) / 9; L = r.uniform(.72, .98); cijev([(x, 1.665, d / 2), (x, 1.60, d / 2)], .003, HR); jastuk(x, 1.60 - L, d / 2, .035, L, .42, O[i * 3 % 5], naduv=.16, uv=.5)
        kutija(-X, 1.78, d / 2 - .02, .42, .20, .34, mat("n_kutija", (.62, .52, .40), .9), bev=.004); kutija(-X - .1, .09, d / 2, .12, .10, .28, CRP, bev=.02); kutija(-X + .05, .09, d / 2, .12, .10, .28, KNJ[0], bev=.02)
    for s, k in ((-1, 1), (1, 2)):
        g = f"krilo_{ime}_{k}" if ime else None; kutija(s * w / 4, .075, d - .008, w / 2 - .004, h - .08, .018, m, bev=.003, g=g); kutija(s * .035, 1.0, d + .014, .014, .20, .016, CRM, bev=.004, g=g)
        if ime: POKRETNO[g] = C(s * w / 2, 0, d - .012)


# ---- rad i jelo
def radni(w=1.30, d=.62, h=.75, m=None, noge=None):
    m = m or SMR; noge = noge or CRM; kutija(0, h - .028, d / 2, w, .028, d, m, bev=.005)
    for a in (-1, 1): [kutija(a * (w / 2 - .05), 0, b, .035, h - .028, .035, noge, bev=.003) for b in (.05, d - .05)]; kutija(a * (w / 2 - .05), .10, d / 2, .025, .025, d - .1, noge, bev=.002)
    kutija(0, h - .10, .06, w - .12, .07, .02, noge, bev=.002); kutija(w / 2 - .27, h - .175, d / 2, .38, .145, d - .08, m, bev=.004); kutija(w / 2 - .27, h - .165, d - .035, .36, .125, .012, m, bev=.003); kutija(w / 2 - .27, h - .11, d - .022, .12, .012, .014, CRM, bev=.003)


def knjige(x0, x1, y, z, sj=0, vis=(.17, .26), dub=.17, legla=False):     # red knjiga izmedju x0 i x1, ledja ka +z
    r = random.Random(sj); x = x0
    while x < x1 - .03:
        t = r.uniform(.016, .042); h = r.uniform(*vis); d = r.uniform(dub * .8, dub); m = r.choice(KNJ); nag = 0
        if x + t > x1: break
        B(x + t / 2, y, z - dub / 2 + d / 2, t - .001, h, d, m); B(x + t / 2, y + h - .003, z - dub / 2 + d / 2 - .004, t - .006, .004, d - .012, STR_); (B(x + t / 2, y + h * .72, z - dub / 2 + d + .0005, t * .75, .012, .001, STR_) if t > .024 else None); x += t + .001
    if legla: [B(x1 - .02 - .12, y + i * .03, z, .24 - i * .02, .028, dub * .9, r.choice(KNJ), ry=r.uniform(-.1, .1)) for i in range(3)]


def polica_(w=1.35, d=.30, h=1.85, m=None, redova=5, sj=2):
    m = m or SMR; t = .022; [kutija(x, 0, d / 2, t, h, d, m, bev=.002) for x in (-w / 2 + t / 2, w / 2 - t / 2, .12)]; kutija(0, .02, .006, w - .02, h - .03, .010, m, bev=0); r = random.Random(sj)
    H = [.05 + i * (h - .07) / redova for i in range(redova + 1)]
    for y in H: kutija(0, y - .02 if y > .06 else .03, d / 2, w - .02, .02, d - .01, m, bev=.002)
    a, b, c = -w / 2 + .03, .10, w / 2 - .03; zz = d / 2 + .02
    knjige(a, b - .22, H[3], zz, sj + 1); knjige(a, b - .02, H[2], zz, sj + 2, legla=True) if 0 else knjige(a, b - .06, H[2], zz, sj + 2); knjige(.15, c - .10, H[4], zz, sj + 3); knjige(.15, c - .26, H[1], zz, sj + 4); knjige(a + .20, b - .04, H[4], zz, sj + 5)
    istresi(); uvezi("cardboard_box_01", (a + b) / 2, H[0], zz, 0, sir=.40); uvezi("wicker_basket_01", (.12 + c) / 2, H[0], zz, .2, sir=.32); valjak(b - .10, H[3], zz, .05, .12, KER, r2=.035, bev=.004); uvezi("potted_plant_04", c - .13, H[3], zz, .4, vis=.26); uvezi("standing_picture_frame_01", .30, H[3], zz, .15, vis=.20); kutija((a + b) / 2 - .1, H[1], zz, .38, .17, .22, mat("n_kutija2", (.24, .32, .36), .85), bev=.006); kutija(c - .16, H[2], zz, .24, .10, .20, KNJ[2], bev=.004); kutija(c - .15, H[2] + .10, zz, .20, .06, .16, KNJ[4], bev=.004)


def stocic(w=.80, d=.80, h=.75, m=None, noge=None):       # sredina stola je u (0,0)
    m = m or SMR; noge = noge or m; kutija(0, h - .028, 0, w, .028, d, m, bev=.006); kutija(0, h - .095, 0, w - .12, .068, d - .12, noge, bev=.003); [valjak(a * (w / 2 - .06), 0, b * (d / 2 - .06), .018, h - .03, noge, r2=.026, seg=16) for a in (-1, 1) for b in (-1, 1)]


def laptop(otvoren=1.9, sl=None):                    # stoji na y=0, ekran ka +z
    kutija(0, 0, .11, .33, .016, .22, SIVP, bev=.004); kutija(0, .0162, .085, .29, .001, .10, CRP, bev=0); kutija(0, .0162, .175, .10, .001, .06, mat("n_ploca", (.36, .37, .38), .5), bev=0); a = otvoren - PI / 2; q = lambda u, v, w=0: (u, .014 + v * math.cos(a) + w * math.sin(a), 0 - v * math.sin(a) + w * math.cos(a))
    p = q(0, .11); o = novo("k", C(*p), (-a, 0, 0), (.33, .010, .22)); zavrsi(o, SIVP, 1, .003); rv([q(-.152, .014, .0056), q(.152, .014, .0056), q(.152, .208, .0056), q(-.152, .208, .0056)], (0, .2, 1), sl or EKR, uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])


# ---- kuhinja
def kuhinja_(w=1.83, m=None, ploca=None, visece=True, ime=None):        # sudopera lijevo, sporet desno
    m = m or BP; ploca = ploca or HRA; d = .58; kutija(0, 0, d / 2 - .03, w, .09, d - .08, CRP, bev=0); a0 = -w / 2; sp = w / 2 - .30; kutija((a0 + sp - .30) / 2, .09, d / 2, sp - .30 - a0, .77, d - .02, m, bev=.003); L = sp - .30 - a0
    kutija((a0 + sp - .30) / 2, .86, d / 2 + .01, L, .036, d + .02, ploca, bev=.005); n = max(2, round(L / .5))
    for i in range(n): x = a0 + L * (i + .5) / n; g = f"krilo_{ime}_dole" if ime and i == 0 else None; kutija(x, .11, d + .001, L / n - .006, .73, .018, m, bev=.004, g=g); kutija(x + (L / n / 2 - .05) * (1 if i % 2 == 0 else -1), .64, d + .02, .012, .14, .016, CRM, bev=.004, g=g); (POKRETNO.__setitem__(g, C(x - L / n / 2, 0, d)) if g else None)
    sx = a0 + .50; kutija(sx, .894, d / 2 + .01, .50, .008, .42, INO, bev=.004); kutija(sx - .04, .78, d / 2 + .02, .36, .118, .34, INO, bev=.02) if 0 else None; rv([(sx - .19, .9035, .15), (sx + .15, .9035, .15), (sx + .15, .9035, .47), (sx - .19, .9035, .47)], (0, 1, 0), mat("n_sudo", (.20, .205, .21), .35, .8)); valjak(sx - .02, .904, .31, .022, .003, HR); cijev([(sx - .02, .90, .10), (sx - .02, 1.13, .10), (sx - .02, 1.17, .15), (sx - .02, 1.16, .25), (sx - .02, 1.13, .27)], .011, HR); valjak(sx - .02, .90, .10, .022, .035, HR); kutija(sx + .035, .955, .10, .06, .010, .012, HR, bev=.003)
    # sporet sa rernom
    kutija(sp, .03, d / 2, .592, .84, d, EM, bev=.006); kutija(sp, .868, d / 2 + .005, .60, .030, d + .02, CRM, bev=.004); [(valjak(sp + x, .898, z, r, .008, CRP, bev=.002), valjak(sp + x, .906, z, r * .6, .001, SIV)) for x, z, r in ((-.14, .17, .075), (.14, .17, .09), (-.14, .43, .09), (.14, .43, .075))]; kutija(sp, .17, d + .010, .56, .50, .022, EM, bev=.004); kutija(sp, .24, d + .0225, .40, .30, .004, EKR, bev=.001); valj(sp, .62, d + .055, .009, .46, HR, rot=(0, PI / 2, 0)); [kutija(sp + a * .20, .612, d + .035, .014, .016, .045, HR, bev=.002) for a in (-1, 1)]; [valj(sp - .20 + i * .10, .775, d + .010, .019, .024, CRP, rot=(PI / 2, 0, 0), bev=.003) for i in range(5)]
    if visece:
        kutija((a0 + sp - .30) / 2, 1.45, .165, L, .68, .32, m, bev=.003); [(kutija(a0 + L * (i + .5) / n, 1.455, .334, L / n - .006, .67, .018, m, bev=.004), kutija(a0 + L * (i + .5) / n + (L / n / 2 - .05) * (1 if i % 2 == 0 else -1), 1.49, .352, .012, .12, .016, CRM, bev=.004)) for i in range(n)]; kutija(sp, 1.62, .22, .60, .055, .44, INO, bev=.004); kutija(sp, 1.675, .15, .26, .50, .26, INO, bev=.004); kutija(sp, 1.612, .22, .30, .010, .05, SJAJ, bev=0); kutija((a0 + sp - .30) / 2, 1.442, .24, L - .2, .010, .035, SJAJ, bev=0)
    x = a0 + .86; uvezi("pot_enamel_01", sp + .14, .907, .17, .5, sir=.25); kutija(x + .02, .896, .30, .26, .016, .36, SMR, bev=.004) if x + .15 < sp - .3 else None; kutija(a0 + .07, .896, .14, .09, .19, .09, KNJ[4], bev=.01); valjak(a0 + .17, .896, .10, .032, .20, mat("n_flasa", (.72, .56, .16), .2), r2=.024)
    for i, mm in enumerate((KER, CRV, KER)): valjak(sp - .36 - i * .09, .896, .10, .036, .10 + .02 * (i % 2), mm, bev=.004)


def frizider(h=1.70, w=.58, ime=None):
    d = .60; t = .035; [kutija(a * (w / 2 - t / 2), .04, d / 2 - .02, t, h - .04, d - .05, FRI, bev=.004) for a in (-1, 1)]; kutija(0, .04, .02, w, h - .04, .035, FRI, bev=.003); kutija(0, h - t, d / 2 - .02, w, t, d - .05, FRI, bev=.004); kutija(0, .04, d / 2 - .02, w, .05, d - .05, FRI, bev=.003); kutija(0, 0, d / 2 - .04, w - .06, .05, d - .12, CRP, bev=0)
    hz = h * .30; kutija(0, .09, d / 2 - .02, w - .04, hz - .07, d - .06, UNU, bev=0); kutija(0, hz + .02, d / 2 - .02, w - .02, .03, d - .05, FRI, bev=0); kutija(0, hz + .05, .045, w - .06, h - hz - .09, .012, UNU, bev=0)
    for i, y in enumerate((hz + .24, hz + .50, hz + .76)): kutija(0, y, d / 2 - .04, w - .07, .010, d - .14, mat("n_stak_polica", (.72, .80, .80), .1, prozirno=.35), bev=0, g="staklo")
    kutija(0, hz + .052, d / 2 - .03, w - .09, .15, d - .16, mat("n_ladica", (.80, .84, .86), .2), bev=.01); valjak(-.15, hz + .25, .24, .045, .19, KNJ[4]); valjak(-.05, hz + .25, .20, .036, .22, mat("n_mlijeko", (.86, .87, .88), .5)); kutija(.12, hz + .25, .28, .18, .07, .14, KNJ[2], bev=.01); [valjak(.02 + i * .075, hz + .51, .24, .033, .085, m) for i, m in enumerate((CRV, KNJ[3], KNJ[6]))]; kutija(-.14, hz + .51, .26, .16, .06, .20, KNJ[1], bev=.01); uvezi("yellow_onion", .1, hz + .77, .26, 0, sir=.08); uvezi("food_apple_01", -.05, hz + .77, .26, 0, sir=.08); uvezi("food_apple_01", -.14, hz + .77, .24, 1, sir=.075); kutija(0, h - .06, .12, .30, .008, .05, SJAJ, bev=0)
    g = f"krilo_{ime}" if ime else None; kutija(0, .06, d - .012, w - .004, hz - .045, .05, FRI, bev=.010); kutija(w / 2 - .05, hz - .16, d + .022, .018, .12, .02, SIVP, bev=.005); kutija(0, hz + .022, d - .012, w - .004, h - hz - .026, .05, FRI, bev=.010, g=g); kutija(w / 2 - .05, hz + .10, d + .022, .018, .30, .02, SIVP, bev=.005, g=g); [kutija(0, y, d - .065, w - .10, .06, .06, UNU, bev=.004, g=g) for y in (hz + .16, hz + .55)]
    if ime: POKRETNO[g] = C(-w / 2, 0, d - .012)
    for x, y, m in ((-.12, h - .32, KNJ[6]), (-.02, h - .27, KNJ[3]), (.05, h - .40, KNJ[1])): kutija(x, y, d + .016, .05, .05, .006, m, bev=.002, g=g)


# ---- kupatilo
def solja_():
    kutija(0, .40, .10, .37, .38, .17, KER, bev=.03, segm=4); kutija(0, .78, .10, .39, .025, .19, KER, bev=.01); valjak(0, .805, .10, .02, .012, HR); o = novo("s", C(0, .24, .42), sc=(.185, .25, .24), kind="lopta", u=36, v=20, r=1)
    def obl(o):
        for v in o.data.vertices:
            if v.co.z > .155: v.co.z = .155
            if v.co.z < 0: k = 1 - .45 * min(1, -v.co.z / .2); v.co.x *= k; v.co.y = (v.co.y - .06) * (.75 + .25 * k) + .06; v.co.z = max(v.co.z, -.24)
    zavrsi(o, KER, 1, 0, True, mod=obl); kutija(0, 0, .32, .22, .34, .34, KER, bev=.05, segm=4); bpy.ops.mesh.primitive_torus_add(major_radius=.155, minor_radius=.022, major_segments=36, minor_segments=8, location=C(0, .405, .43)); o = bpy.context.object; o.scale = (1, 1.28, .6); zavrsi(o, BP, 1, 0, True); kutija(0, .42, .215, .35, .40, .025, BP, bev=.02, rx=-.12, segm=3)


def lavabo_(w=.54, d=.44, m=None):
    m = m or BD; kutija(0, .22, d / 2 - .02, w - .06, .54, d - .06, m, bev=.005); [kutija(a * (w - .06) / 4, .25, d - .045, (w - .06) / 2 - .008, .48, .014, m, bev=.003) for a in (-1, 1)]; [kutija(a * .03, .56, d - .030, .010, .11, .012, HR, bev=.003) for a in (-1, 1)]; kutija(0, .76, d / 2, w, .10, d, KER, bev=.025, segm=4); o = novo("s", C(0, .865, d / 2 + .02), sc=(w * .37, d * .33, .010), kind="lopta", u=32, v=16, r=1); zavrsi(o, SIV, 1, 0, True)
    valjak(0, .86, .07, .018, .14, HR); valj(0, .99, .135, .011, .14, HR, rot=(PI / 2, 0, 0)); kutija(0, 1.17, .014, w, .72, .022, HR, bev=.003); rv([(-w / 2 + .02, 1.19, .0262), (w / 2 - .02, 1.19, .0262), (w / 2 - .02, 1.87, .0262), (-w / 2 + .02, 1.87, .0262)], (0, 0, 1), OGL); kutija(0, 1.94, .05, w * .75, .05, .05, SJAJ, bev=.01)
    valjak(.19, .86, .09, .030, .10, KER); valjak(-.20, .86, .09, .026, .15, PLA, bev=.006); [valj(.185 + a, .90, .09, .005, .13, m_, rot=(0, a * 6, 0)) for a, m_ in ((-.01, CRV), (.012, PLA))]


def tus_(w=.92, d=.90, ime=None):           # ugao: zidovi su z=0 i x=-w/2; vrata na strani +z
    kutija(0, 0, d / 2, w, .10, d, KER, bev=.02); valjak(0, .102, d / 2, .035, .006, HR); x0 = -w / 2 + .05; valjak(x0, .95, d / 2, .012, 1.12, HR); valj(x0 + .13, 2.055, d / 2, .011, .26, HR, rot=(0, PI / 2, 0)); valjak(x0 + .25, 2.02, d / 2, .095, .018, HR); kutija(x0 - .01, 1.02, d / 2, .05, .05, .24, HR, bev=.01); [valj(x0 + .03, 1.03, d / 2 + a, .022, .03, HR, rot=(0, PI / 2, 0)) for a in (-.10, .10)]; kutija(x0 + .01, 1.26, .16, .10, .012, .24, HR, bev=.003); [valjak(x0 + .01, 1.272, .09 + i * .075, .028, .17 - .03 * (i % 2), m, bev=.006) for i, m in enumerate((PLA, KNJ[3], KNJ[4]))]
    rv([(w / 2 - .01, .1, .01), (w / 2 - .01, .1, d - .01), (w / 2 - .01, 2.0, d - .01), (w / 2 - .01, 2.0, .01)], (1, 0, 0), STA, g="staklo"); [kutija(w / 2 - .012, .1, z, .024, 1.92, .024, HR, bev=.003) for z in (.013, d - .013)]; kutija(w / 2 - .012, 2.0, d / 2, .024, .024, d, HR, bev=.003); g = f"krilo_{ime}" if ime else "staklo"
    kutija(0, .115, d - .012, w - .05, 1.87, .008, STA, bev=0, g=g); kutija(w / 2 - .09, .98, d + .012, .018, .20, .03, HR, bev=.004, g=g); [kutija(a * (w / 2 - .035), .115, d - .012, .018, 1.87, .016, HR, bev=.002, g=g) for a in (-1, 1)]; kutija(-w / 2 + .012, .1, d - .013, .024, 1.92, .024, HR, bev=.003)
    if ime: POKRETNO[g] = C(-w / 2 + .03, 0, d - .012)


def ves(ime=None):
    d = .56; kutija(0, .015, d / 2, .60, .84, d - .02, BP, bev=.012); g = f"krilo_{ime}" if ime else None; valj(0, .425, d - .005, .185, .02, SIVP, rot=(PI / 2, 0, 0), bev=.004); valj(0, .425, d + .004, .15, .012, EKR, rot=(PI / 2, 0, 0)); bpy.ops.mesh.primitive_torus_add(major_radius=.165, minor_radius=.020, major_segments=36, minor_segments=8, location=C(0, .425, d + .012), rotation=(PI / 2, 0, 0)); zavrsi(bpy.context.object, HR, 1, 0, True, g=g); valj(0, .42, d + .008, .148, .012, mat("n_okno", (.10, .12, .13), .06), rot=(PI / 2, 0, 0), g=g) if 0 else None
    kutija(0, .735, d - .006, .56, .09, .01, SIVP, bev=.002); valj(.10, .765, d + .008, .026, .025, HR, rot=(PI / 2, 0, 0)); kutija(-.17, .75, d + .001, .17, .06, .008, BP, bev=.002); [kutija(.18 + i * .032, .772, d + .002, .016, .012, .006, CRP, bev=0) for i in range(3)]
    if ime: POKRETNO[g] = C(-.175, 0, d + .01)


def peskir_na_sipki(w=.42, m=None, h=.55):   # y je visina sipke, kaci se sa y=
    m = m or krpa("n_peskir", (.50, .66, .70)); valj(0, 0, .055, .009, w + .10, HR, rot=(0, PI / 2, 0)); [kutija(a * (w / 2 + .045), -.012, .028, .012, .024, .056, HR, bev=.002) for a in (-1, 1)]; vs, fs, n = [], [], 26
    for i in range(n + 1):
        u = (i / n - .5) * w; t = .006 * math.sin(i * 1.1)
        for y, z in ((-h * .85, .035 + t * .5), (-.01, .043), (.012, .055), (-.01, .067), (-h, .075 + t)): vs.append(C(u, y, z))
    for i in range(n): fs += [(i * 5 + k, i * 5 + 5 + k, i * 5 + 6 + k, i * 5 + 1 + k) for k in range(4)]
    me = bpy.data.meshes.new("pe"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("pe", me); bpy.context.collection.objects.link(o)
    def deb(o): s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .008; bpy.ops.object.modifier_apply(modifier="s")
    zavrsi(o, m, .5, 0, True, mod=deb)


# ---- predsoblje, prozor, svjetlo
def cipelarnik(w=.90, d=.28, h=1.05, m=None):
    m = m or SMR; kutija(0, 0, d / 2, w, h - .02, d, m, bev=.005); kutija(0, h - .02, d / 2 + .005, w + .02, .022, d + .015, m, bev=.004); [(kutija(a * w / 4, .06 + j * (h - .10) / 2, d + .006, w / 2 - .012, (h - .10) / 2 - .012, .014, m, bev=.004), kutija(a * w / 4, .06 + (j + 1) * (h - .10) / 2 - .07, d + .020, .10, .012, .014, CRM, bev=.003)) for a in (-1, 1) for j in (0, 1)]


def vjesalica(w=.90, kaputi=((-.26, (.13, .17, .24), .92), (.06, (.46, .30, .20), .74))):      # y= visina daske
    kutija(0, -.05, .010, w, .10, .020, SMR, bev=.004); [(cijev([(x, .0, .02), (x, -.005, .075), (x, .03, .085)], .006, CRM), lopta(x, .035, .085, .009, CRM)) for x in [(-.5 + (i + .5) / 5) * w for i in range(5)]]
    for x, c, h in kaputi: stavi(jakna, x, .035, 0, c, h, y=.02)


def jakna(c, h=.80):                         # visi na kuki u (0,0), ledja uz zid
    m = mat("n_kaput%d%d%d" % tuple(int(q * 100) for q in c), c, .9, nor=f"{PH}/rough_linen/normala.jpg", jac=.7); n, k = 44, 26; r = random.Random(int(h * 100)); f0 = r.uniform(0, 6)
    def tijelo(prof, dx, nag, dno, z0):      # prof(t) -> polusirina, poludubina; t od vrha do dna
        vs, fs = [], []
        for j in range(k + 1):
            t = j / k; a, b = prof(t)
            for i in range(n): u = i / n * 2 * PI; q = 1 + .10 * t * math.sin(u * 6 + f0) + .05 * t * math.sin(u * 11 + t * 3); X, Z = math.sin(u) * a * (1 + .03 * t * math.sin(u * 6 + f0)), math.cos(u) * b * q; vs.append(C(dx + nag * t + X, -dno * t + .012 * math.sin(u * 3 + f0) * (t > .97), max(-.030, z0 + Z)))
        for j in range(k):
            for i in range(n): p, q = j * n + i, j * n + (i + 1) % n; fs.append((p, p + n, q + n, q))
        fs += [tuple(range(n))[::-1], tuple(range(k * n, (k + 1) * n))]; me = bpy.data.meshes.new("j"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("j", me); bpy.context.collection.objects.link(o)
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); zavrsi(o, m, .5, 0, True)
    L = lambda t, T: float(np.interp(t, [q[0] for q in T], [q[1] for q in T]))
    tijelo(lambda t: (L(t, ((0, .045), (.05, .07), (.12, .165), (.20, .185), (.6, .185), (1, .205))), L(t, ((0, .035), (.08, .045), (.2, .068), (1, .075)))), 0, 0, h, .045)
    for s in (-1, 1): tijelo(lambda t: (L(t, ((0, .035), (.1, .052), (.6, .046), (1, .040))), L(t, ((0, .035), (.1, .050), (1, .042)))), s * .165, s * .055, h * .80, .045) if 0 else [stavi_rukav(tijelo, L, s, h)]
    [kutija(s * .016, -.13 - (h - .16), .118, .010, h - .18, .004, m, bev=.001) for s in (0,)]; [lopta(.022, -.20 - i * (h - .30) / 4, .121, .008, CRP) for i in range(5)]


def stavi_rukav(tijelo, L, s, h): tijelo(lambda t: (L(t, ((0, .030), (.12, .050), (.6, .046), (1, .042))), L(t, ((0, .030), (.12, .048), (1, .042)))), s * .160, s * .070, h * .78, .050)


def zavjese(w, h, m=None, skupljeno=.24, siroko=.12, sipka=None):         # y= visina sipke; prozor sirok w, spusta se h
    m = m or ZAVB; valj(0, 0, .10, .012, w + 2 * siroko + .16, sipka or CRM, rot=(0, PI / 2, 0)); [lopta(a * (w / 2 + siroko + .09), 0, .10, .022, sipka or CRM) for a in (-1, 1)]; [kutija(a * (w / 2 + siroko + .02), -.02, .05, .014, .03, .10, sipka or CRM, bev=.002) for a in (-1, 1)]
    for s in (-1, 1):
        s0, s1 = sorted((s * (w / 2 + siroko), s * (w / 2 - w * skupljeno))); nn, vs, fs = 56, [], []
        for i in range(nn + 1):
            u = i / nn; uu = s0 + (s1 - s0) * u; v = .036 * math.sin(u * 2 * PI * 5.5) + .008 * math.sin(u * 31)
            for y, k in ((-h, 1.15), (-.01, .7)): vs.append(C(uu, y, .10 + v * k))
        fs = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(nn)]; me = bpy.data.meshes.new("zav"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("zav", me); bpy.context.collection.objects.link(o)
        def deb(o): q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .005; bpy.ops.object.modifier_apply(modifier="s")
        zavrsi(o, m, .5, 0, True, mod=deb)


def radijator_(w=.80, h=.60, dno=.12):       # rebrasti, uz zid
    n = int(w / .06); [kutija((i - (n - 1) / 2) * .06, dno, .075, .048, h, .085, BP, bev=.014) for i in range(n)]; [kutija(0, y, .075, w, .035, .035, BP, bev=.01) for y in (dno + .05, dno + h - .09)]; valj(w / 2 + .03, dno + .05, .075, .010, .05, HR, rot=(0, PI / 2, 0)); valjak(w / 2 + .055, 0, .075, .009, dno + .07, BP); valjak(w / 2 + .055, dno + .07, .075, .020, .05, BP, bev=.006)


def lampa_vis(vis, r=.17, duz_=.45, m=None):   # visi sa plafona visine vis
    valjak(0, vis - .02, 0, .045, .02, CRP); valjak(0, vis - duz_, 0, .004, duz_, CRP); valjak(0, vis - duz_ - .16, 0, r, .17, m or mat("n_sesir", (.82, .80, .74), .8, emit=(1, .82, .58)), r2=.05); lopta(0, vis - duz_ - .13, 0, .05, SJAJ)


def lampa_kugla(vis, r=.12): valjak(0, vis - .035, 0, .07, .035, MES, bev=.004); valjak(0, vis - .06, 0, .045, .03, MES); lopta(0, vis - .06 - r * .92, 0, r, mat("n_kugla", (.93, .90, .84), .25, emit=(1, .88, .68)))
def lampa_ploca(vis, r=.17): valjak(0, vis - .02, 0, r * .9, .02, BP); valjak(0, vis - .085, 0, r, .066, SJAJ, r2=r * .97, bev=.016)
