"""Market (dio novo.py, poslije prodavnice.py): gondole sa robom, rashladne vitrine, hljeb, voce i povrce, dvije kase.
Roba je napravljena ovdje: ista pakovanja stoje jedno do drugog kao u pravoj prodavnici, a sve slike pakovanja su na jednoj slici. Raspored je u lokali_plan.py.
"""
PAK = [("BRAŠNO", "kesa", (236, 226, 200), (178, 40, 36)), ("ŠEĆER", "kesa", (242, 242, 240), (40, 96, 170)), ("SO", "kesa", (60, 120, 186), (255, 255, 255)), ("PIRINAČ", "kesa", (240, 236, 216), (52, 128, 72)), ("TESTENINA", "kesa", (250, 206, 70), (30, 60, 130)), ("PAHULJICE", "kutija", (250, 168, 40), (120, 40, 20)), ("KAFA", "kesa", (70, 36, 24), (240, 200, 120)), ("ČAJ", "kutija", (70, 140, 80), (250, 244, 220)),
       ("GRAŠAK", "konzerva", (76, 150, 70), (250, 250, 236)), ("KUKURUZ", "konzerva", (246, 200, 50), (40, 90, 50)), ("PASULJ", "konzerva", (150, 58, 40), (250, 230, 190)), ("TUNA", "konzerva", (36, 110, 160), (250, 250, 250)), ("PAŠTETA", "konzerva", (210, 160, 90), (110, 30, 24)), ("PARADAJZ", "tegla", (200, 46, 34), (250, 240, 220)), ("DŽEM", "tegla", (130, 26, 60), (250, 230, 230)), ("MED", "tegla", (224, 146, 30), (90, 46, 10)),
       ("ULJE", "flasa", (246, 210, 70), (50, 110, 50)), ("SIRĆE", "flasa", (226, 230, 214), (120, 60, 110)), ("VODA", "flasa", (120, 184, 226), (250, 252, 255)), ("KOLA", "flasa", (60, 24, 20), (230, 60, 50)), ("SOK", "tetra", (248, 150, 40), (255, 255, 255)), ("LIMUNADA", "flasa", (236, 226, 90), (70, 130, 60)), ("MLEKO", "tetra", (238, 244, 250), (30, 90, 170)), ("JOGURT", "casa", (244, 246, 250), (220, 80, 120)),
       ("KEKS", "kutija", (120, 70, 40), (250, 220, 150)), ("ČOKOLADA", "kutija", (96, 36, 110), (246, 220, 160)), ("ČIPS", "kesa", (220, 50, 40), (252, 226, 90)), ("GRISINE", "kesa", (232, 190, 110), (120, 60, 20)), ("SAPUN", "kutija", (240, 170, 190), (255, 255, 255)), ("ŠAMPON", "flasa", (60, 160, 160), (250, 252, 250)), ("PRAŠAK", "kutija", (40, 90, 180), (252, 230, 80)), ("PAPIR", "rolne", (246, 246, 244), (90, 150, 200)),
       ("SIR", "kutija", (250, 220, 110), (60, 100, 160)), ("PAVLAKA", "casa", (250, 250, 250), (60, 140, 90)), ("MASLAC", "kutija", (250, 236, 170), (180, 50, 40)), ("ŠUNKA", "kutija", (240, 180, 170), (150, 40, 50)), ("PICA", "kutija", (190, 40, 36), (250, 240, 200)), ("SLADOLED", "casa", (250, 214, 220), (110, 60, 130)), ("POVRĆE", "kesa", (90, 170, 90), (255, 255, 255)), ("RIBA", "kutija", (60, 130, 180), (250, 250, 250))]
PI_ = {n: i for i, (n, *_) in enumerate(PAK)}; PKOL, PRED = 8, 5


def pakovanja(f="pakovanja.jpg", w=192, h=256):
    im = Image.new("RGB", (w * PKOL, h * PRED)); d = ImageDraw.Draw(im); r = random.Random(3)
    for i, (n, vr, a, b) in enumerate(PAK):
        x, y = (i % PKOL) * w, (i // PKOL) * h; d.rectangle([x, y, x + w, y + h], fill=a); tam = tuple(int(v * .82) for v in a); d.rectangle([x, y + h - 34, x + w, y + h], fill=b); st = i % 4
        if st == 0: d.ellipse([x + 26, y + 104, x + w - 26, y + 244], fill=tam); d.rectangle([x, y + 34, x + w, y + 92], fill=b)
        elif st == 1: d.polygon([(x, y + 30), (x + w, y + 14), (x + w, y + 84), (x, y + 100)], fill=b); d.ellipse([x + 44, y + 118, x + w - 44, y + 222], fill=tam)
        elif st == 2: d.rounded_rectangle([x + 10, y + 30, x + w - 10, y + 94], 22, fill=b); [d.ellipse([x + 20 + k * 40, y + 128 + (k % 2) * 30, x + 56 + k * 40, y + 164 + (k % 2) * 30], fill=tam) for k in range(4)]
        else: d.rectangle([x, y, x + w, y + 98], fill=b); d.polygon([(x + 20, y + 214), (x + w / 2, y + 114), (x + w - 20, y + 214)], fill=tam)
        k = 40
        while ImageDraw.Draw(im).textlength(n, font=slovo(k, "Black")) > w - 26: k -= 2
        d.text((x + w / 2, y + 63), n, font=slovo(k, "Black"), fill=a if sum(abs(p - q) for p, q in zip(a, b)) > 120 else (255, 255, 255), anchor="mm"); d.text((x + w / 2, y + h - 17), ("500 g", "1 kg", "250 g", "1 l", "400 g")[i % 5], font=slovo(20, "Bold"), fill=a, anchor="mm")
        cx, cy = x + w / 2, y + 170; R = lambda q, c, dx=0, dy=0: d.ellipse([cx - q + dx, cy - q + dy, cx + q + dx, cy + q + dy], fill=c)          # mali crtez proizvoda
        if n in ("GRAŠAK",): [R(15, (120, 190, 80), dx, dy) for dx, dy in ((-26, 0), (4, -14), (26, 8), (-6, 18))]
        elif n in ("PARADAJZ", "PICA"): R(38, (222, 60, 44)); R(8, (70, 130, 60), 0, -32)
        elif n in ("SOK",): R(38, (252, 180, 60)); R(28, (255, 214, 120))
        elif n in ("LIMUNADA", "ULJE"): R(34, (250, 232, 90)); R(24, (255, 246, 170))
        elif n in ("KEKS", "PAHULJICE"): R(36, (214, 160, 90)); [R(5, (96, 50, 26), dx, dy) for dx, dy in ((-14, -8), (10, -14), (14, 10), (-8, 14))]
        elif n in ("MLEKO", "JOGURT", "PAVLAKA"): d.polygon([(cx - 22, cy - 30), (cx + 22, cy - 30), (cx + 16, cy + 34), (cx - 16, cy + 34)], fill=(255, 255, 255)); d.rectangle([cx - 20, cy - 12, cx + 20, cy - 6], fill=b)
        elif n in ("RIBA", "TUNA"): d.ellipse([cx - 44, cy - 18, cx + 28, cy + 18], fill=(210, 224, 232)); d.polygon([(cx + 20, cy), (cx + 50, cy - 20), (cx + 50, cy + 20)], fill=(210, 224, 232)); R(4, (20, 30, 40), -28, -4)
        else: R(30, tuple(min(255, int(v * 1.12) + 14) for v in b)); R(18, a)
    im.save(f"svijet/slike/{f}", quality=93); return f"svijet/slike/{f}"


class Hrpa:                                                # mnogo sitnih stvari u jednoj mrezi: brzo se pravi i malo trosi
    def __init__(q): q.L = {}
    def strana(q, m, P, U=None, meko=False):               # P: tacke gledane spolja, suprotno od kazaljke
        V, F_, W, S = q.L.setdefault(m.name, ([], [], [], [])); k = len(V); V += P; F_.append(tuple(range(k, k + len(P)))); W += U or [(p[0] * .8 + p[2] * .3, p[1]) for p in P]; S.append(meko)
    def kutija(q, m, T, w, h, d, U, bok=None, gore=True):  # T(u, v, w) -> tacka u prostoru, prednja strana na +w; U: (u0, v0, u1, v1) slike
        a, b, c, e = U; x, z = w / 2, d / 2; bm = bok or m; ub = [(a + .004, b + .004), (a + .012, b + .004), (a + .012, e - .02), (a + .004, e - .02)]
        q.strana(m, [T(-x, 0, z), T(x, 0, z), T(x, h, z), T(-x, h, z)], [(a, b), (c, b), (c, e), (a, e)]); q.strana(bm, [T(x, 0, z), T(x, 0, -z), T(x, h, -z), T(x, h, z)], ub); q.strana(bm, [T(-x, 0, -z), T(-x, 0, z), T(-x, h, z), T(-x, h, -z)], ub)
        if gore: q.strana(bm, [T(-x, h, z), T(x, h, z), T(x, h, -z), T(-x, h, -z)], ub)
    def oblo(q, m, T, P, U=None, n=10, luk=1.0):           # oko uspravne ose; P: (r, y); U: slika se omota jednom sprijeda
        for (r0, y0), (r1, y1) in zip(P, P[1:]):
            if (r0, y0) == (r1, y1): continue
            for i in range(n):
                a0, a1 = 2 * PI * (i / n - .5), 2 * PI * ((i + 1) / n - .5); X = [T(r0 * math.sin(a0), y0, r0 * math.cos(a0)), T(r0 * math.sin(a1), y0, r0 * math.cos(a1)), T(r1 * math.sin(a1), y1, r1 * math.cos(a1)), T(r1 * math.sin(a0), y1, r1 * math.cos(a0))]
                if U: a, b, c, e = U; h0, h1 = P[0][1], P[-1][1]; f = lambda s: min(max((s - .5) * luk + .5, 0), 1); s0, s1 = f(i / n), f((i + 1) / n); v0, v1 = (b + (e - b) * (y - h0) / max(h1 - h0, 1e-5) for y in (y0, y1)); u0, u1 = a + (c - a) * s0, a + (c - a) * s1; W = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
                else: W = None
                if r0 < 1e-5: X, W = [X[0], X[2], X[3]], W and [W[0], W[2], W[3]]
                elif r1 < 1e-5: X, W = X[:3], W and W[:3]
                q.strana(m, X, W, True)
    def lopta(q, m, x, y, z, r, sy=1.0, n=8, k=5, sx=1.0, ug=0.0):
        c, s = math.cos(ug), math.sin(ug); T = lambda a, b, e: (x + a * sx * c + e * s, y + b, z + e * c - a * sx * s); q.oblo(m, T, [(max(r * math.sin(PI * j / k), 0 if j in (0, k) else 1e-3) if 0 < j < k else 0.0, -r * sy * math.cos(PI * j / k)) for j in range(k + 1)], None, n)
    def izlij(q, g=None):
        for ime, (V, F_, W, S) in q.L.items():
            me = bpy.data.meshes.new("h"); me.from_pydata([C(*p) for p in V], [], F_); u = me.uv_layers.new(name="UVMap"); u.data.foreach_set("uv", [c for w in W for c in w]); me.polygons.foreach_set("use_smooth", S); me.materials.append(bpy.data.materials[ime]); o = bpy.data.objects.new("h", me); bpy.context.collection.objects.link(o); u_grupu(o, g)
        q.L = {}


def okvir_T(x, y, z, ry): c, s = math.cos(ry), math.sin(ry); return lambda u, v, w: (x + u * c + w * s, y + v, z + w * c - u * s)


def proizvod(H, n, T, sj=0):                               # jedno pakovanje; vraca nista, mjere su u MJ_
    i = PI_[n]; vr = PAK[i][1]; w, h, d = MJ_(n); e = .003; U = ((i % PKOL) / PKOL + e, 1 - (i // PKOL + 1) / PRED + e, (i % PKOL + 1) / PKOL - e, 1 - (i // PKOL) / PRED - e); m = MPAK
    if vr == "kutija": H.kutija(m, T, w, h, d, U)
    elif vr == "kesa":                                     # punija u sredini, savijen vrh
        x, z = w / 2, d / 2; a, b, c, g = U; P = [(.0, .92, .80), (.12, 1.0, 1.0), (.62, .99, .92), (.86, .95, .42), (.92, .93, .10), (1.0, .92, .09)]
        for (t0, a0, b0), (t1, a1, b1) in zip(P, P[1:]):
            v0, v1 = b + (g - b) * t0, b + (g - b) * t1
            for s in (1, -1): H.strana(m, [T(-s * x * a0, h * t0, s * z * b0), T(s * x * a0, h * t0, s * z * b0), T(s * x * a1, h * t1, s * z * b1), T(-s * x * a1, h * t1, s * z * b1)], [(a, v0), (c, v0), (c, v1), (a, v1)], True); H.strana(m, [T(s * x * a0, h * t0, s * z * b0), T(s * x * a0, h * t0, -s * z * b0), T(s * x * a1, h * t1, -s * z * b1), T(s * x * a1, h * t1, s * z * b1)], [(a, v0), (a + .012, v0), (a + .012, v1), (a, v1)], True)
    elif vr == "konzerva": r = w / 2; H.oblo(MLIM, T, [(r, 0), (r, h * .05)]); H.oblo(m, T, [(r * .98, h * .05), (r * .98, h * .94)], U, 12, 1.7); H.oblo(MLIM, T, [(r, h * .94), (r, h), (r * .9, h), (r * .88, h * .97), (0.0, h * .97)], None, 12)
    elif vr == "tegla": r = w / 2; H.oblo(MTEG[n], T, [(r, 0), (r, h * .12)]); H.oblo(m, T, [(r * 1.005, h * .12), (r * 1.005, h * .70)], U, 12, 1.7); H.oblo(MTEG[n], T, [(r, h * .70), (r * .84, h * .82)]); H.oblo(MPOK, T, [(r * .90, h * .82), (r * .90, h), (0.0, h)])
    elif vr == "flasa": r = w / 2; H.oblo(MFLA[n], T, [(r, 0), (r, h * .22)]); H.oblo(m, T, [(r * 1.005, h * .20), (r * 1.005, h * .56)], U, 10, 1.6); H.oblo(MFLA[n], T, [(r, h * .56), (r * .92, h * .66), (r * .36, h * .86), (r * .34, h * .92)]); H.oblo(MPOK if n != "VODA" else MCEP, T, [(r * .42, h * .92), (r * .42, h), (0.0, h)])
    elif vr == "tetra": x, z = w / 2, d / 2; a, b, c, g = U; H.kutija(m, T, w, h * .84, d, (a, b, c, b + (g - b) * .84), gore=False); y0, y1 = h * .84, h * .97; v0 = b + (g - b) * .84; [H.strana(m, [T(-s * x, y0, s * z), T(s * x, y0, s * z), T(s * x, y1, 0), T(-s * x, y1, 0)], [(a, v0), (c, v0), (c, g), (a, g)]) for s in (1, -1)]; [H.strana(m, [T(s * x, y0, s * z), T(s * x, y0, -s * z), T(s * x, y1, 0)], [(a, v0), (a + .01, v0), (a + .01, g)]) for s in (1, -1)]; [H.strana(m, [T(-s * x, y1, 0), T(s * x, y1, 0), T(s * x, h, 0), T(-s * x, h, 0)], [(a, g - .01), (c, g - .01), (c, g), (a, g)]) for s in (1, -1)]
    elif vr == "casa": r = w / 2; H.oblo(m, T, [(r * .78, 0), (r, h * .94)], U, 12, 1.7); H.oblo(MLIM, T, [(r * 1.05, h * .94), (r * 1.05, h), (0.0, h)], None, 12)
    else:                                                  # rolne papira u foliji, dvije po dvije
        for a in (-1, 1):
            for b in range(2): H.oblo(MPAP, lambda u, v, q, a=a, b=b: T(u + a * w / 4, v + b * h / 2, q), [(w / 4.05, .002), (w / 4.05, h / 2 - .002), (.02, h / 2 - .002), (.02, h / 2 - .03), (0.0, h / 2 - .03)], None, 12)


def MJ_(n): return {"BRAŠNO": (.11, .19, .075), "ŠEĆER": (.10, .17, .07), "SO": (.09, .15, .06), "PIRINAČ": (.12, .19, .06), "TESTENINA": (.13, .22, .06), "PAHULJICE": (.19, .27, .07), "KAFA": (.09, .16, .06), "ČAJ": (.13, .09, .07), "TUNA": (.085, .042, .085), "PAŠTETA": (.072, .038, .072), "ULJE": (.082, .27, .082), "SIRĆE": (.078, .26, .078), "VODA": (.088, .31, .088), "KOLA": (.088, .31, .088), "LIMUNADA": (.082, .28, .082), "KEKS": (.20, .10, .06), "ČOKOLADA": (.16, .075, .02), "ČIPS": (.18, .26, .09), "GRISINE": (.12, .24, .06), "SAPUN": (.095, .06, .06), "ŠAMPON": (.07, .21, .07),
                       "PRAŠAK": (.19, .26, .09), "PAPIR": (.22, .20, .11), "SIR": (.14, .10, .04), "MASLAC": (.11, .055, .065), "ŠUNKA": (.15, .12, .02), "PICA": (.26, .26, .04), "POVRĆE": (.17, .22, .06), "RIBA": (.20, .14, .04), "SLADOLED": (.13, .11, .13), "JOGURT": (.066, .085, .066), "PAVLAKA": (.085, .10, .085), "MLEKO": (.072, .23, .072), "SOK": (.075, .23, .075), "DŽEM": (.075, .11, .075), "MED": (.080, .12, .080), "PARADAJZ": (.085, .16, .085)}.get(n, (.076, .11, .076))


def red_robe(H, x, y, z, w, d, ry, S, visi, sj=0, redova=2):          # S: nazivi; svaki dobije jednak dio police, isto pakovanje jedno do drugog i u vis ako stane
    r = random.Random(sj); K = w / len(S); T0 = okvir_T(x, y, z, ry)
    for i, n in enumerate(S):
        a, h, b = MJ_(n); u0 = -w / 2 + i * K + .012; k = max(1, int((K - .024) / (a + .008))); vv = min(3 if PAK[PI_[n]][1] in ("kutija", "konzerva", "casa") else 1, max(1, int(visi / (h + .002)))); raz = (K - .024 - k * a) / max(k, 1)
        for j in range(k):
            for q in range(redova):
                if q and b * (q + 1) > d - .02: break
                if q == 0 and r.random() < .05: continue   # neko je uzeo jedan komad
                for v in range(vv if q or r.random() > .25 else max(1, vv - 1)):
                    u, e = u0 + a / 2 + raz / 2 + j * (a + raz), d / 2 - .012 - b / 2 - q * (b + .008); du, s = r.uniform(-.002, .002), r.uniform(-.05, .05); c_, s_ = math.cos(s), math.sin(s); proizvod(H, n, lambda p, y_, w_, u=u + du, e=e, v=v * (h + .001), c_=c_, s_=s_: T0(u + p * c_ + w_ * s_, v + y_, e + w_ * c_ - p * s_))


def cijene_traka(H, x, y, z, w, d, ry, k, sj):             # traka na ivici police sa cedljama
    T = okvir_T(x, y, z, ry); H.strana(MTRA, [T(-w / 2, -.042, d / 2 + .006), T(w / 2, -.042, d / 2 + .006), T(w / 2, .002, d / 2 + .003), T(-w / 2, .002, d / 2 + .003)]); r = random.Random(sj)
    for i in range(k): u = -w / 2 + (i + .5) * w / k + r.uniform(-.03, .03); a = r.randrange(6); H.strana(MCIJ, [T(u - .032, -.038, d / 2 + .008), T(u + .032, -.038, d / 2 + .008), T(u + .032, -.002, d / 2 + .006), T(u - .032, -.002, d / 2 + .006)], [(a / 6, 0), ((a + 1) / 6, 0), ((a + 1) / 6, 1), (a / 6, 1)])


def gondola(H, x, z, L, S1, S2, sj, h=1.68):               # dvostrana polica duz z; S1 lijeva strana (ka -x), S2 desna; S: spisak redova odozdo
    kutija(x, 0, z, .90, .12, L, SIVP, bev=.004); kutija(x, .12, z, .03, h - .12, L - .02, POLM, bev=0); [(kutija(x, .12, z + s * (L / 2 - .012), .86, h - .16, .022, POLM, bev=.004), B(x, .12, z + s * (L / 2 + .002), .86, h - .22, .008, CRVN)) for s in (-1, 1)]
    for s, S in ((-1, S1), (1, S2)):
        for i, (y, N) in enumerate(zip((.125, .50, .85, 1.18, 1.46), S)): d = .42 if i < 2 else .36; c = x + s * (.015 + d / 2); kutija(c, y - .02, z, d, .02, L - .05, POLM, bev=0) if i else None; red_robe(H, c, y + .001, z, L - .08, d, s * PI / 2, N, (.34, .31, .29, .24, .26)[i], sj + i + 10 * (s > 0)); cijene_traka(H, c, y, z, L - .05, d, s * PI / 2, len(N) * 2, sj + i)


def rashladna(H, x, z, L, ry, S, sj, vrata=0, h=2.05, naziv=None):          # vitrina ledjima na zidu: otvorena sa zavjesom hladnog vazduha, ili sa staklenim vratima
    def f():
        d = .72; kutija(0, 0, d / 2, L, .14, d, CRP, bev=.004); kutija(0, .14, .03, L, h - .14, .06, BP, bev=0); [kutija(s * (L / 2 - .02), .14, d / 2, .04, h - .14, d, BP, bev=.006) for s in (-1, 1)]; kutija(0, h - .24, d / 2 + .01, L, .24, d + .02, PLVT if vrata else BP, bev=.008); B(0, h - .252, d / 2 + .05, L - .10, .012, .20, SJAJ); kutija(0, .14, d / 2 + .01, L - .08, .20, d - .02, BP, bev=.004)
        [kutija(0, y - .014, .06 + q / 2, L - .10, .012, q, POLM, bev=0) for y, q in ((.66, .46), (.98, .42), (1.28, .38), (1.54, .36))]
        if vrata:
            k = round(L / .75); w = (L - .06) / k; [kutija(-L / 2 + .03 + (i + .5) * w, .36, d + .005, w - .06, h - .66, .010, STA, bev=0, g=G[0] + "_staklo") for i in range(k)]; [[B(-L / 2 + .03 + (i + .5) * w + s * (w / 2 - .02), .34, d + .005, .035, h - .60, .035, CELI) for s in (-1, 1)] for i in range(k)]; [B(0, y, d + .005, L - .06, .035, .035, CELI) for y in (.34, h - .29)]; [valjak(-L / 2 + .03 + (i + .5) * w + (w / 2 - .06), .95, d + .045, .010, .34, CELI, seg=10) for i in range(k)]
        else: kutija(0, .34, d - .01, L - .08, .14, .03, STA, bev=0, g=G[0] + "_staklo"); [B(s * (L / 2 - .02), .34, d - .0, .02, h - .60, .02, CELI) for s in (-1, 1)]
    stavi(f, x, z, ry); c, s = math.cos(ry), math.sin(ry)
    for i, (y, q, N) in enumerate(zip((.345, .66, .98, 1.28, 1.54), (.56, .46, .42, .38, .36), S)): o = .06 + q / 2; a, b = x + o * s, z + o * c; red_robe(H, a, y + .002, b, L - .12, q, ry, N, (.28, .29, .27, .23, .22)[i], sj + i, 3 if q > .4 else 2); cijene_traka(H, a, y, b, L - .10, q, ry, len(N) * 2, sj + i) if not vrata else None
    if naziv: stavi(lambda: slova(Lice(0, 1), naziv, 0, h - .17, .11, SVJ if vrata else PLVT, .008, .748, G[0]), x, z, ry)


VOCE = {"jabuke": ((.62, .06, .06), .038, 1.0), "zelene": ((.38, .56, .14), .038, 1.0), "pomorandže": ((.86, .38, .05), .040, .96), "limun": ((.90, .74, .10), .032, 1.0), "paradajz": ((.74, .09, .05), .036, .84), "krompir": ((.52, .37, .20), .040, .8), "luk": ((.60, .34, .14), .036, .95), "paprika": ((.70, .07, .05), .040, 1.1), "krastavac": ((.13, .30, .09), .022, 1.0), "banane": ((.88, .68, .10), .020, 1.0), "kupus": ((.52, .66, .34), .085, .86), "šljive": ((.20, .08, .24), .026, 1.1), "kruške": ((.66, .64, .20), .036, 1.2), "šargarepa": ((.86, .34, .06), .018, 1.0)}


def gajba(H, vrsta, x, y, z, ry, sj, w=.46, d=.36, nagib=.20):          # plasticna ili drvena gajba, nagnuta ka kupcu
    r = random.Random(sj); c, R, sy = VOCE[vrsta]; m = mat("voce_" + vrsta, c, .42); T0 = okvir_T(x, y, z, ry); cn, sn = math.cos(nagib), math.sin(nagib); T = lambda u, v, q: T0(u, v * cn - q * sn, q * cn + v * sn); m2 = DAP if sj % 2 else MGAJ
    for (a, b, e, f) in ((-w / 2, d / 2, w / 2, d / 2), (w / 2, d / 2, w / 2, -d / 2), (w / 2, -d / 2, -w / 2, -d / 2), (-w / 2, -d / 2, -w / 2, d / 2)):
        for v0, v1 in ((0, .055), (.070, .115)): H.strana(m2, [T(a, v0, b), T(e, v0, f), T(e, v1, f), T(a, v1, b)]); H.strana(m2, [T(e * .97, v0, f * .97), T(a * .97, v0, b * .97), T(a * .97, v1, b * .97), T(e * .97, v1, f * .97)]); H.strana(m2, [T(a, v1, b), T(e, v1, f), T(e * .97, v1, f * .97), T(a * .97, v1, b * .97)])
    H.strana(CRP, [T(-w / 2, .05, d / 2), T(w / 2, .05, d / 2), T(w / 2, .05, -d / 2), T(-w / 2, .05, -d / 2)])
    if vrsta in ("krastavac", "banane", "šargarepa"):
        n = int(w / (R * 2.1))
        for sl in range(2):
            for i in range(n - sl):
                u = -w / 2 + R * 1.1 + (i + sl * .5) * (w - 2.2 * R) / max(n - 1, 1); v = .07 + R + sl * R * 1.6; L = d * r.uniform(.40, .46); k = 6; P = []
                for j in range(k + 1): t = j / k * 2 - 1; q = R * (1 - abs(t) ** 4) ** .5 * (1 if vrsta != "šargarepa" else (.62 + .38 * t) if t > -1 else 0); P.append((t * L, max(q, .002), (.045 * (1 - t * t) if vrsta == "banane" else 0)))
                for (q0, r0, b0), (q1, r1, b1) in zip(P, P[1:]):
                    for a in range(7): a0, a1 = 2 * PI * a / 7, 2 * PI * (a + 1) / 7; H.strana(m, [T(u + r1 * math.cos(a0), v + b1 + r1 * math.sin(a0), q1), T(u + r0 * math.cos(a0), v + b0 + r0 * math.sin(a0), q0), T(u + r0 * math.cos(a1), v + b0 + r0 * math.sin(a1), q0), T(u + r1 * math.cos(a1), v + b1 + r1 * math.sin(a1), q1)][::-1], None, True)
        return
    s = R * 2.04; nx, nz = int((w - .02) / s), int((d - .02) / s)
    for sl in range(3 if R < .05 else 2):
        for i in range(nx - sl):
            for j in range(max(nz - sl, 1)): u, q = (i - (nx - sl - 1) / 2) * s + r.uniform(-.004, .004), (j - (nz - sl - 1) / 2) * s + r.uniform(-.004, .004); p = T(u, .05 + R * sy + sl * R * 1.45, q); H.lopta(m, *p, R * r.uniform(.92, 1.04), sy, 8 if R < .06 else 14, 5 if R < .06 else 8, ug=r.uniform(0, 6))


def hljeb_(H, x, y, z, ry, L=.26, r=.055, sj=0): H.lopta(MHLJ, x, y + r * .8, z, r, .85, 10, 7, L / (2 * r), ry)


def kasa_traka(broj):                                      # kasa sa trakom: kupac je sa strane +x, kasirka sjedi na -x; duzina ide duz z, izlaz ka +z
    kutija(0, 0, 0, .62, .82, 2.10, BP, bev=.010); B(.312, .30, 0, .006, .34, 2.06, CRVN); B(0, 0, 0, .56, .08, 2.04, CRP); kutija(0, .82, 0, .66, .035, 2.14, CELI, bev=.006); B(.02, .856, -.45, .46, .010, 1.10, mat("km_traka", (.045, .045, .05), .55)); kutija(.02, .855, .24, .40, .014, .24, STA, bev=.003); B(.02, .857, .24, .30, .015, .14, CRP); kutija(.02, .853, .74, .50, .012, .60, CELI, bev=.003); [B(s * .26 + .02, .855, .74, .02, .10, .60, CELI) for s in (-1, 1)]
    B(-.0, .87, -.40, .42, .022, .03, CRVN); valjak(-.20, .855, .46, .018, .34, CELI, seg=10); kutija(-.20, 1.17, .46, .30, .22, .03, CRP, bev=.006, ry=-PI / 2 + .5, rx=.0); stavi(lambda: rv([(-.13, 1.19, .018), (.13, 1.19, .018), (.13, 1.37, .018), (-.13, 1.37, .018)], (0, 0, 1), mat("ekran_kase", rough=.25, tex=ekran_kase()), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)]), -.20, .46, -PI / 2 + .5); kutija(.20, .87, .46, .09, .035, .16, CRP, bev=.008, rx=.25)
    valjak(-.24, .82, -.92, .018, 1.34, CELI, seg=10); kutija(-.24, 2.12, -.92, .30, .26, .09, CRVN, bev=.010); [slova(Lice(-.92, s), str(broj), -.24, 2.17, .17, SVJ, .006, .045, G[0]) for s in (-1, 1)]
def korpe(n=6): m = mat("km_korpa", (.62, .07, .08), .45); [(kutija(0, .02 + i * .07, 0, .44 - .0, .012, .30, m, bev=.003), [kutija(s * .22, .02 + i * .07, 0, .014, .16, .31, m, bev=.003) for s in (-1, 1)], [kutija(0, .02 + i * .07, s * .155, .44, .16, .014, m, bev=.003) for s in (-1, 1)]) for i in range(n)]; sipka([(-.22, .14 + n * .07, 0), (-.18, .30 + n * .07, 0), (.18, .30 + n * .07, 0), (.22, .14 + n * .07, 0)], .008, CRP, 7, 4)


def kolica():                                              # zicana kolica
    z = lambda t: -.42 + .84 * t; Ž = [((-.26, .52, z(0)), (-.29, .98, z(0) - .06)), ((.26, .52, z(0)), (.29, .98, z(0) - .06)), ((-.20, .58, z(1)), (-.23, .92, z(1) + .05)), ((.20, .58, z(1)), (.23, .92, z(1) + .05))]
    [sipka([a, b], .007, CELI, 6, 1) for a, b in Ž]
    for t in (0, .5, 1): P = [tuple(np.array(a) * (1 - t) + np.array(b) * t) for a, b in Ž]; sipka([P[0], P[1], P[3], P[2]], .007 if t < 1 else .010, CELI, 6, 1, krug=True)
    for k in range(1, 9): t = k / 9; a, b = (tuple(np.array(Ž[i][0]) * (1 - t) + np.array(Ž[i + 2][0]) * t) for i in (0, 1)); sipka([a, b], .003, CELI, 4, 1); [sipka([tuple(np.array(Ž[i][0]) * (1 - t) + np.array(Ž[i + 2][0]) * t), tuple(np.array(Ž[i][1]) * (1 - t) + np.array(Ž[i + 2][1]) * t)], .003, CELI, 4, 1) for i in (0, 1)]
    for k in range(1, 6): t = k / 6; [sipka([tuple(np.array(Ž[i][j]) * (1 - t) + np.array(Ž[i + 1][j]) * t) for j in (0, 1)], .003, CELI, 4, 1) for i in (0, 2)]
    [sipka([(s * .24, .52, z(0)), (s * .25, .16, z(.05)), (s * .19, .12, z(.95))], .010, CELI, 6, 2) for s in (-1, 1)]; [valj(s * q, .055, zz, .050, .024, CRP, rot=(0, PI / 2, 0), seg=14) for s in (-1, 1) for q, zz in ((.25, z(.05)), (.19, z(.95)))]; [B(s * q, .10, zz, .016, .06, .03, CELI) for s in (-1, 1) for q, zz in ((.25, z(.05)), (.19, z(.95)))]; valj(0, 1.02, z(0) - .11, .014, .60, CRVN, rot=(0, PI / 2, 0), seg=10); [sipka([(s * .29, .98, z(0) - .06), (s * .29, 1.02, z(0) - .11)], .008, CELI, 6, 1) for s in (-1, 1)]


def lok_market():
    global MPAK, MLIM, MPOK, MCEP, MPAP, MTRA, MCIJ, MTEG, MFLA, MGAJ, MHLJ, POLM
    MPAK = mat("lk_pakovanja", rough=.45, tex=pakovanja()); MLIM = mat("lk_lim", (.72, .73, .74), .30, .9); MPOK = mat("lk_poklopac", (.62, .10, .08), .4); MCEP = mat("lk_cep", (.12, .36, .70), .4); MPAP = mat("lk_papir_rolna", (.92, .92, .90), .9); MTRA = mat("lk_traka_cijena", (.88, .88, .86), .5); POLM = mat("lk_polica_m", (.80, .81, .81), .45); MGAJ = mat("lk_gajba", (.10, .26, .16), .6); MHLJ = mat("lk_hljeb", (.52, .29, .12), .85)
    MTEG = {k: mat("lk_tegla_" + k[:3].lower(), c, .12) for k, c in (("PARADAJZ", (.56, .06, .04)), ("DŽEM", (.30, .02, .07)), ("MED", (.72, .36, .04)))}; MFLA = {k: mat("lk_flasa_" + k[:4].lower(), c, .12) for k, c in (("ULJE", (.80, .62, .10)), ("SIRĆE", (.80, .80, .70)), ("VODA", (.55, .74, .84)), ("KOLA", (.10, .03, .02)), ("LIMUNADA", (.80, .76, .24)), ("ŠAMPON", (.12, .46, .46)))}
    im = Image.new("RGB", (6 * 96, 54), (252, 250, 236)); d = ImageDraw.Draw(im); [(d.rectangle([i * 96, 0, i * 96 + 95, 10], fill=(186, 36, 34)), d.text((i * 96 + 48, 32), t, font=slovo(32, "Black"), fill=(20, 20, 20), anchor="mm")) for i, t in enumerate(("89", "129", "64", "215", "149", "340"))]; im.save("svijet/slike/cijene_market.jpg", quality=92); MCIJ = mat("lk_cijene_market", rough=.6, tex="svijet/slike/cijene_market.jpg")
    n = LP.R_; V = LP.LOKALI["market"]["vis"]; x0, z0, x1, z1 = SOBE[n]; v = LP.RV; P2 = PI / 2; G[0] = n; H = Hrpa(); a, b, t = v - 1.07, v + 1.07, 2.89; Z_ = lambda i, c: mat("lk_zid_" + i, tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.3, tint=c); BIJ_ = Z_("rbijeli", (1.02, 1.01, .97)); POD = mat("lk_pod_market", tex="svijet/slike/plocice_prod.jpg", nor=f"{PH}/large_floor_tiles_02/normala.jpg", rough=.28, jac=.2, tint=(1.26, 1.24, 1.18))
    Rz = soba3(n, POD, BIJ_, V, {"z1": [(a, b, 0, t)] + LP.IZLOZI["market"]}, 1.6); vrata_lokala("market", OKT, 2.35, .88, .40); [izlozi_iznutra_("market", i, k) for i, k in ((0, 2), (1, 2), (2, 1))]; lajsne(list(Rz.values()), .12, SIVP, .012)
    for osa, na, p, q, s in (("z", z0, x0, x1, 1), ("x", x0, z0, z1, 1), ("x", x1, z0, z1, -1)): m_ = (p + q) / 2; (B(m_, V - .62, na + s * .006, q - p, .30, .012, CRVN) if osa == "z" else B(na + s * .006, V - .62, m_, .012, .30, q - p, CRVN))
    slova(Lice(z0, 1), "MLEČNI PROIZVODI  ·  PIĆE", (x0 + x1) / 2 - 1.2, V - .555, .16, SVJ, .008, .012, n); stavi(lambda: slova(Lice(0, 1), "VOĆE I POVRĆE", 0, V - .555, .16, SVJ, .008, .012, n), x1, 116.1, -P2); stavi(lambda: slova(Lice(0, 1), "HLEB I PECIVO", 0, V - .555, .16, SVJ, .008, .012, n), x1, 111.4, -P2); stavi(lambda: slova(Lice(0, 1), "SMRZNUTO", 0, V - .555, .16, SVJ, .008, .012, n), x0, 112.9, P2)
    # gondole
    S = [([["BRAŠNO", "ŠEĆER", "BRAŠNO", "SO"], ["PIRINAČ", "TESTENINA", "TESTENINA", "PIRINAČ"], ["TESTENINA", "PARADAJZ", "PARADAJZ", "SO"], ["ULJE", "SIRĆE", "ULJE"], ["KAFA", "ČAJ", "KAFA", "ČAJ"]], [["PASULJ", "GRAŠAK", "KUKURUZ", "PASULJ", "GRAŠAK"], ["GRAŠAK", "KUKURUZ", "PARADAJZ", "PARADAJZ"], ["TUNA", "PAŠTETA", "TUNA", "PAŠTETA"], ["DŽEM", "MED", "DŽEM", "MED"], ["PAHULJICE", "PAHULJICE", "ČAJ"]]),
         ([["VODA", "VODA", "KOLA", "KOLA"], ["KOLA", "LIMUNADA", "VODA"], ["SOK", "SOK", "SOK"], ["SOK", "LIMUNADA"], ["ČIPS", "ČIPS", "GRISINE"]], [["ČIPS", "ČIPS", "ČIPS"], ["KEKS", "KEKS", "GRISINE", "KEKS"], ["ČOKOLADA", "KEKS", "ČOKOLADA"], ["ČOKOLADA", "ČOKOLADA", "KEKS"], ["PAHULJICE", "PAHULJICE", "PAHULJICE"]]),
         ([["PRAŠAK", "PRAŠAK", "PRAŠAK"], ["PAPIR", "PAPIR", "PRAŠAK"], ["ŠAMPON", "SAPUN", "ŠAMPON"], ["SAPUN", "ŠAMPON", "SAPUN"], ["PAPIR", "PAPIR", "PAPIR"]], [["KAFA", "KAFA", "ŠEĆER", "ŠEĆER"], ["ČAJ", "KAFA", "KAFA", "ČAJ"], ["MED", "DŽEM", "KEKS"], ["KEKS", "ČOKOLADA", "ČAJ"], ["PAHULJICE", "GRISINE", "ČIPS"]])]
    for i, (x, (S1, S2)) in enumerate(zip(LP.R_GX, S)): gondola(H, x, LP.R_GZ, LP.R_GL, S1, S2, 100 + i * 40)
    for i, (x, T) in enumerate(zip(LP.R_GX, (("BRAŠNO · ULJE · KAFA", "KONZERVE · DŽEM"), ("PIĆE · SOKOVI", "SLATKIŠI · KEKS"), ("KUĆNA HEMIJA", "KAFA · ČAJ")))):
        for zz in (LP.R_GZ + LP.R_GL / 2 - .4,): kutija(x, 2.28, zz, 1.30, .30, .035, BP, bev=.005); [B(x + s * .55, 2.58, zz, .008, V - 2.58, .008, CELI) for s in (-1, 1)]; [slova(Lice(zz, s), T[0 if s < 0 else 1], x, 2.385, .085, CRVN, .006, .018, n) for s in (-1, 1)]
    for x, q in zip(LP.R_GX, (("mar_akcija1.jpg", "Akcija\nnedelje", "svaki dan do 22 h", (186, 36, 34), (250, 206, 70), "%"), ("mar_akcija2.jpg", "Domaće\nje bolje", "voće iz okoline", (44, 110, 66), (236, 206, 120), "1"), ("mar_akcija3.jpg", "Uzmi 3\nplati 2", "kafa i čaj", (110, 64, 36), (240, 190, 110), "3"))): slika_na_zidu(x, 1.02, LP.R_GZ + LP.R_GL / 2 + .008, .66, .94, reklama(*q[:5], znak="krug", u=q[5]), 0, CELI, .014)
    # rashladne vitrine
    ML = [["MLEKO", "MLEKO", "JOGURT", "MLEKO", "JOGURT", "MLEKO"], ["JOGURT", "PAVLAKA", "JOGURT", "PAVLAKA"], ["PAVLAKA", "SIR", "MASLAC", "PAVLAKA"], ["MASLAC", "SIR", "ŠUNKA", "SIR"], ["ŠUNKA", "SIR", "ŠUNKA", "MASLAC"]]; PC = [["VODA", "KOLA", "VODA", "LIMUNADA"], ["KOLA", "SOK", "LIMUNADA"], ["SOK", "VODA", "KOLA"], ["LIMUNADA", "SOK", "SOK"], ["SOK", "SOK", "LIMUNADA"]]; SM = [["PICA", "PICA", "POVRĆE", "PICA"], ["POVRĆE", "RIBA", "POVRĆE", "RIBA"], ["RIBA", "SLADOLED", "SLADOLED"], ["SLADOLED", "POVRĆE", "SLADOLED"], ["RIBA", "SLADOLED", "RIBA"]]
    rashladna(H, 212.75, z0, 4.4, 0, ML, 300); rashladna(H, 216.75, z0, 3.0, 0, PC, 330, 1, naziv="OSVEŽENJE"); rashladna(H, x0, 112.9, 4.2, P2, SM, 360, 1, naziv="SMRZNUTO")
    # hljeb i pecivo: pult sa staklom, iza police
    xa, za, xb, zb = LP.R_HLJ; xm, zm = (xa + xb) / 2, (za + zb) / 2; kutija(xm, 0, zm, xb - xa, .86, zb - za, HRA, bev=.006); [B(xa - .006, .06, za + (i + .5) * .10, .014, .74, .070, ORA) for i in range(int((zb - za) / .10))]; kutija(xm, .86, zm, xb - xa + .03, .035, zb - za + .03, mat("lk_mermer", tex=mermer(), rough=.16), bev=.006); kutija(xa + .02, .895, zm, .012, .42, zb - za - .04, STA, bev=0, g=n + "_staklo"); kutija(xm - .03, 1.31, zm, .46, .014, zb - za - .02, STA, bev=0, g=n + "_staklo"); [B(xm - .02 + s * .24, .895, z, .016, .42, .016, CELI) for s in (-1, 1) for z in (za + .03, zm, zb - .03)]
    R = random.Random(5); [kutija(xm - .02, .90, za + .35 + i * .68, .40, .014, .56, (SMR, CELI)[i % 2], bev=.003) for i in range(4)]
    for i in range(4):
        z = za + .35 + i * .68
        if i % 2 == 0: [uvezi("croissant", xm - .12 + (j % 2) * .18, .915, z - .18 + (j // 2) * .18, R.uniform(1.2, 1.8), sir=.14) for j in range(6)]
        else: [H.lopta(MHLJ, xm - .13 + (j % 3) * .12, .95, z - .18 + (j // 3) * .12, .050, .72, 10, 6) for j in range(12)]
    for r, y in enumerate((.35, .80, 1.22, 1.62)):
        kutija(x1 - .17, y, zm, .34, .022, zb - za, HRA, bev=.003); B(x1 - .335, y, zm, .012, .06, zb - za, ORA)
        for j in range(int((zb - za - .1) / (.13 if r % 2 else .16))): z = za + .12 + j * (.13 if r % 2 else .16); hljeb_(H, x1 - .18, y + .022, z, .0 + R.uniform(-.06, .06), .28 if r % 2 else .24, .050 if r % 2 else .066)
    kutija(x1 - .012, .0, zm, .024, 2.05, zb - za + .04, HRA, bev=0); kutija(xm, .895, zb - .20, .24, .10, .26, CELI, bev=.008); rv([(xm - .08, .955, zb - .068), (xm + .08, .955, zb - .068), (xm + .08, .985, zb - .068), (xm - .08, .985, zb - .068)], (0, 0, 1), mat("ekran_vaga", rough=.3, tex=natpis_tabla("vaga.jpg", ["0,250"], 320, 60, 44, (120, 255, 160), (10, 30, 18))), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])
    # voce i povrce: kose police u tri reda
    zc, L = LP.R_VOC; [kutija(x1 - .47, 0, zc + s * (L / 2 - .02), .92, .52, .035, HRA, bev=.004) for s in (-1, 1)]; kutija(x1 - .47, 0, zc, .90, .34, L - .06, HRA, bev=.004); VR = [["jabuke", "pomorandže", "zelene", "limun", "kruške", "banane", "šljive", "jabuke"], ["paradajz", "krastavac", "paprika", "luk", "krompir", "šargarepa", "paradajz", "krompir"], ["kupus", "krompir", "luk", "kupus", "banane", "pomorandže", "paprika", "kupus"]]; k = int((L - .1) / .50)
    for r, (dx, y) in enumerate(((.76, .46), (.42, .62), (.13, .90))):
        kutija(x1 - dx, y - .04, zc, .34, .02, L - .06, HRA, bev=.003, rz=0) if r else None
        for j in range(k): gajba(H, VR[r][j % 8], x1 - dx, y - .02, zc - L / 2 + .05 + (j + .5) * (L - .1) / k, -P2, 500 + r * 20 + j)
    kutija(x1 - .012, .0, zc, .024, 1.85, L, HRA, bev=0); uvezi("wicker_basket_01", x1 - .20, 1.30, zc - .8, .3, sir=.34) if 0 else None
    im = Image.new("RGB", (256 * k, 160), (30, 34, 32)); d = ImageDraw.Draw(im)
    for j in range(k): c = j * 256; d.rectangle([c + 5, 5, c + 250, 154], outline=(170, 128, 80), width=5); d.text((c + 128, 52), VR[1][j].upper(), font=slovo(34, "Bold"), fill=(244, 240, 226), anchor="mm"); d.text((c + 128, 106), ("120", "95", "160", "70", "65", "80", "140", "60")[j % 8] + " din", font=slovo(44, "Black"), fill=(252, 214, 90), anchor="mm")
    im.save("svijet/slike/voce_cijene.jpg", quality=92); mv = mat("lk_voce_cijene", rough=.8, tex="svijet/slike/voce_cijene.jpg")
    for j in range(k): z = zc - L / 2 + .05 + (j + .5) * (L - .1) / k; B(x1 - .03, 1.30, z, .014, .20, .32, TAB); rv([(x1 - .038, 1.30, z - .16), (x1 - .038, 1.30, z + .16), (x1 - .038, 1.50, z + .16), (x1 - .038, 1.50, z - .16)], (-1, 0, 0), mv, uvs=[(j / k, 0), ((j + 1) / k, 0), ((j + 1) / k, 1), (j / k, 1)])
    # kase
    for i, x in enumerate(LP.R_KX): stavi(kasa_traka, x, LP.R_KZ, 0, i + 1); stavi(kanc_stolica, x - .58, LP.R_KZ + .30, P2)
    H2 = 0; kutija(LP.R_KX[0] - 1.42, .0, 117.4, .36, 1.25, 1.30, CELI, bev=.006) if 0 else None; stavi(korpe, 219.55, 119.45, 0, 7); [stavi(kolica, 210.0 + i * .30, 119.05 - 0 * i, P2 * 0 + 0) for i in range(1)]; stavi(kolica, 210.0, 118.72, 0) if 0 else None
    for i, (w_, yy) in enumerate(((.9, .30), (.9, .62), (.9, .94))): kutija(209.45, yy, 117.0, .36, .02, w_, POLM, bev=.003); red_robe(H, 209.45, yy + .021, 117.0, w_ - .04, .34, P2, [["ČOKOLADA", "KEKS"], ["KEKS", "ČOKOLADA"], ["ČAJ", "KAFA", "ČOKOLADA"]][i], .28, 700 + i)
    [kutija(209.45, 0, 117.0 + s * .46, .38, 1.30, .02, POLM, bev=.003) for s in (-1, 1)]; kutija(209.27, 0, 117.0, .02, 1.30, .92, POLM, bev=0)
    # plafon: ploce i duge lampe
    for x in (211.0, 213.15, 215.45, 217.8): [(B(x, V - .055, z, .16, .055, 2.3, BP), B(x, V - .062, z, .12, .008, 2.26, SJAJ)) for z in (111.4, 114.1, 117.4)]
    [uvezi("security_camera_01", x, V - .92, z, r, vis=.24) for x, z, r in ((x0 + .30, z1 - .30, PI * .75), (x1 - .30, z0 + .95, -PI / 4))]; uvezi("korean_fire_extinguisher_01", x1 - .16, 0, 113.45, -P2, vis=.52); uvezi("wall_clock", 218.45, 2.55, z1 - .03, PI, vis=.30) if 0 else None; B(v, .002, 119.30, 2.1, .014, .95, mat("z_otirac2", (.10, .10, .11), 1)); H.izlij(n); istresi(); bez_stakla(); return dict(PECE={n: 2048})
