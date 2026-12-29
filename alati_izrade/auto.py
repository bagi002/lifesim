"""Porodicni auto (dio novo.py). Mjere: x lijevo, z naprijed, y gore, sredina na podu ispod auta. Bez marke.
Karoserija je jedna mreza presjeka duz auta; vrata, stakla i lukovi tockova su njeni dijelovi, pa sve pristaje."""
YP = AUTO["pod"]; YS = YP + AUTO["sjediste"]                       # pod i sjediste
LAK = mat("auto_lak", (.050, .105, .175), .28, .35); GUMA = mat("auto_guma", (.018, .018, .02), .85); PLAS = mat("auto_plastika", (.030, .031, .034), .62); UNUT = mat("auto_unutra", (.055, .057, .062), .8); SVU = mat("auto_svijetlo", (.42, .42, .41), .95)
SJE = mat("auto_sjediste", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.115, .125, .145)); FEL = mat("auto_felna", (.52, .53, .55), .32, .8); ASTA = mat("staklo_auto", (.55, .62, .64), .03, prozirno=.16)
FAR = mat("auto_far", (.80, .82, .84), .08, .1); STOPS = mat("auto_stop", (.42, .02, .02), .15); ZMI = mat("auto_zmigavac", (.72, .32, .05), .2); INS = mat("auto_sat", (.01, .01, .012), .3); TBL = mat("auto_tablica", (.85, .85, .84), .5); TAB = mat("t_tablica", rough=.4, tex=natpis("tablica_auta.jpg", "XX 024-MA", 920, 200, 150, (22, 24, 30), (238, 238, 234), (30, 32, 40)))

# presjek: (z, visina pojasa, visina krova po sredini, pola sirine pojasa, pola sirine krova)
PRES = [(2.140, .60, .66, .60, .50), (2.110, .655, .72, .70, .58), (2.05, .70, .765, .765, .64), (1.95, .745, .81, .80, .68), (1.75, .80, .865, .83, .71), (1.45, .855, .925, .85, .73), (1.12, .905, .985, .862, .735),
        (.98, .92, 1.075, .866, .715), (.70, .93, 1.245, .870, .672), (.42, .935, 1.395, .872, .630), (.24, .938, 1.470, .873, .607), (.05, .94, 1.512, .874, .596), (-.32, .942, 1.535, .875, .590), (-.40, .943, 1.536, .875, .590), (-.90, .948, 1.528, .874, .588), (-1.22, .952, 1.508, .868, .584),
        (-1.45, .956, 1.480, .860, .578), (-1.68, .960, 1.430, .846, .568), (-1.80, .962, 1.30, .836, .580), (-1.98, .965, 1.075, .815, .615), (-2.04, .960, .990, .800, .640), (-2.10, .90, .925, .775, .640), (-2.14, .60, .64, .735, .62)]
TOCAK = ((1.285, .315, .315), (-1.300, .315, .315)); RL = .372            # z, y, poluprecnik; luk
VRATA_Z = {"p": (.98, -.36), "z": (-.36, -1.22)}                          # prednja i zadnja vrata


def presjek(z):
    Z = [p[0] for p in PRES][::-1]; f = lambda i: float(np.interp(z, Z, [p[i] for p in PRES][::-1])); return f(1), f(2), f(3), f(4)


def tacke(z):                               # polovina presjeka: [(x, y, dio)], od praga do sredine krova
    b, t, wb, wr = presjek(z); kraj = max(0.0, (abs(z) - 1.9) / .24); dno = .20 + .10 * kraj ** 2; P = []
    for k in range(13):                     # bok: malo ispupcen, sa linijom ispod stakla
        q = k / 12; y = dno + (b - dno) * q; x = wb * (1 - .055 * (1 - q) ** 3 - .014 * (2 * q - 1.15) ** 2 + .006 * math.exp(-((q - .80) / .06) ** 2)) + .010 * (1 - q); P.append((x, y))
    P.append((wb - .018, b + .012)); vis = t - b; x0, y0 = wb - .030, b + .018; hs = max(.012, vis - .075 * min(1, vis / .3))
    for k in range(1, 7): q = k / 6; P.append((x0 + (wr - x0) * q + .030 * math.sin(q * PI) * min(1, vis / .4), y0 + (hs - .018) * q))
    x1, y1 = P[-1]
    for k in range(1, 10): q = k / 9; a = q * PI / 2; P.append((x1 * (1 - q) + .0 if q == 1 else x1 * math.cos(a) ** .55 if q < .35 else x1 * (1 - q) * (1 + .12 * (1 - q)), y1 + (t - y1) * (math.sin(a) ** .8)))
    return P


def karoserija():
    zs = set()
    for a, b in zip(PRES, PRES[1:]): n = max(1, int(round((a[0] - b[0]) / .055))); zs.update(round(a[0] + (b[0] - a[0]) * i / n, 4) for i in range(n + 1))
    zs = sorted(zs, reverse=True); R = [tacke(z) for z in zs]; m = len(R[0]); V = {}; F = []           # F: (cetiri kljuca, i, j, strana)
    for s in (1, -1):
        for i, z in enumerate(zs):
            for j, (x, y) in enumerate(R[i]):
                zz = z + (.0 if abs(z) < 1.9 else 0)
                if j <= 11:                  # luk tocka: najblize tacke legnu na krug
                    for cz, cy, _ in TOCAK:
                        d = math.hypot(zz - cz, y - cy)
                        if abs(d - RL) < .034 and d > 0: zz = cz + (zz - cz) * RL / d; y = cy + (y - cy) * RL / d
                V[(s, i, j)] = (s * x if j < m - 1 else 0.0, y, zz)
        for i in range(len(zs) - 1):
            for j in range(m - 1): F.append(((s, i, j), (s, i + 1, j), (s, i + 1, j + 1), (s, i, j + 1)))
    D = {}
    for f in F:
        s = f[0][0]; j = f[0][2]; c = np.mean([V[k] for k in f], 0); x, y, z = c
        if j <= 11 and any(math.hypot(z - cz, y - cy) < RL - .002 for cz, cy, _ in TOCAK): continue
        st = "l" if s > 0 else "d"; dio = "kar"; ime = next((k for k, (a, b) in VRATA_Z.items() if b < z < a), None)
        if ime and 1 <= j <= 18: dio = f"vrata_{ime}{st}"
        stak = 0
        if 14 <= j <= 17 and ime:           # bocna stakla
            a, b = VRATA_Z[ime]; stak = z < min(a - .10, .80) and z > b + (.085 if ime == "p" else .10)
        elif 14 <= j <= 17 and -1.62 < z < -1.32: stak = 1
        if j >= 20 and .27 < z < 1.06: stak = 1                    # vjetrobran
        if j >= 20 and -1.97 < z < -1.73: stak = 1                 # zadnje staklo
        D.setdefault((dio, "s" if stak else "l"), []).append(f)
    # prednji i zadnji kraj zatvoreni
    for i in (0, len(zs) - 1):
        L = [(1, i, j) for j in range(m)] + [(-1, i, j) for j in range(m - 2, -1, -1)]; D[("kar", "l")].append(tuple(L if i else L[::-1]))
    return V, D


def u_objekat(ime, V, L, m, okreni=0, deb=0.0, glatko=True, g=None):
    ks = sorted({k for f in L for k in f}); ix = {k: i for i, k in enumerate(ks)}; me = bpy.data.meshes.new(ime); me.from_pydata([tuple(C(*V[k])) for k in ks], [], [[ix[k] for k in (f if f[0][0] < 0 else f[::-1])] for f in L]); o = bpy.data.objects.new(ime, me); bpy.context.collection.objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0004); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if okreni: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    if deb:                                  # ivica prema unutra, da se vidi debljina lima
        e = [e for e in bm.edges if e.is_boundary]; r = bmesh.ops.extrude_edge_only(bm, edges=e); vs = [v for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]; c = Vector((0, 0, .8))
        for v in vs: d = Vector((-v.co.x, 0, (c.z - v.co.z) * .25)); v.co += d.normalized() * deb
    bm.to_mesh(me); bm.free(); me.materials.append(m); u = me.uv_layers.new(name="UVMap")
    for p in me.polygons: p.use_smooth = glatko
    return u_grupu(o, g)


def napravi_auto():
    G[0] = "auto_kar"; V, D = karoserija()
    ob = {}
    for (dio, v), L in D.items():
        g = "auto_kar" if dio == "kar" else dio; ob[(dio, v)] = u_objekat(dio + v, V, L, ASTA if v == "s" else LAK, deb=0 if v == "s" else (.035 if dio != "kar" else .028), g=g)
        if v == "l":                         # unutrasnja obloga: ista povrsina malo uvucena, tamna dole i svijetla gore
            W = {k: (V[k][0] * (1 - .040 / max(.2, abs(V[k][0]))) if abs(V[k][0]) > .05 else V[k][0], V[k][1] - (.030 if k[2] > 18 else 0), V[k][2]) for f in L for k in f}
            for gd, mm in ((0, UNUT), (1, SVU)):
                Q = [f for f in L if len(f) == 4 and -1.95 < V[f[0]][2] < 1.02 and (f[0][2] >= 13) == bool(gd)]
                if Q: u_objekat(dio + "u", W, Q, mm, okreni=1, g=g)
    # sarke vrata
    for k, (a, b) in VRATA_Z.items():
        for s, st in ((1, "l"), (-1, "d")): POKRETNO[f"vrata_{k}{st}"] = C(s * .845, .3, a - .01)
    for k, (a, b) in VRATA_Z.items():
        for s, st in ((1, "l"), (-1, "d")):
            g = f"vrata_{k}{st}"; mz = (a + b) / 2; du = a - b - .16 if k == "p" else .50; mz = mz if k == "p" else a - .08 - du / 2; x = s * .800
            kutija(x, .32, mz, .055, .56, du, UNUT, g=g, bev=.02); kutija(s * .757, .60, mz - .03, .075, .045, du * .62, PLAS, g=g, bev=.014); kutija(s * .768, .70, mz + du * .22, .03, .022, .11, FEL, g=g, bev=.005); kutija(s * .772, .35, mz + .05, .05, .13, du * .55, PLAS, g=g, bev=.012)
            kutija(s * .8775, .775, b + .14, .022, .032, .17, LAK, g=g, bev=.008); valjak(s * .862, .905, 0, .001, .001, PLAS, g=g) if 0 else None
            zz = [z for z in np.linspace(a - .02, b + .02, 8)]; [kutija(s * (presjek((p + q) / 2)[2] - .012), .938, (p + q) / 2, .014, .012, abs(p - q) + .004, PLAS, g=g, bev=.002) for p, q in zip(zz, zz[1:])]
    for s, st in ((1, "l"), (-1, "d")):      # retrovizori
        g = f"vrata_p{st}"; kutija(s * .905, .955, .72, .09, .035, .05, PLAS, g=g, bev=.01); zavrsi(novo("r", C(s * .985, 1.035, .735), (0, 0, 0), (.105, .055, .068), kind="lopta", u=20, v=12, r=1), LAK, 1, 0, True, g=g); kutija(s * .985, .985, .690, .165, .10, .008, OGL_A, g=g, bev=.004)
    # branici, maska, svjetla, tablice
    for s in (-1, 1):
        zavrsi(novo("f", C(s * .600, .655, 2.035), (0, 0, -s * .62), (.165, .085, .070), kind="lopta", u=24, v=14, r=1), FAR, 1, 0, True); zavrsi(novo("f", C(s * .735, .650, 1.945), (0, 0, -s * 1.0), (.060, .040, .055), kind="lopta", u=16, v=10, r=1), ZMI, 1, 0, True)
        kutija(s * .745, .66, -2.055, .15, .30, .10, STOPS, ry=s * .42, bev=.02); kutija(s * .752, .70, -2.075, .12, .06, .085, ZMI, ry=s * .42, bev=.01); zavrsi(novo("m", C(s * .52, .345, 2.112), (0, 0, 0), (.055, .035, .045), kind="lopta", u=16, v=10, r=1), FAR, 1, 0, True)
    kutija(0, .565, 2.118, .74, .075, .05, PLAS, bev=.012); [kutija(0, .575 + i * .022, 2.146, .70, .007, .006, FEL, bev=0) for i in range(3)]; kutija(0, .30, 2.115, .92, .085, .06, PLAS, bev=.012); kutija(0, .43, 2.150, .46, .105, .012, TBL, bev=.003); kutija(0, .70, -2.115, .50, .115, .03, TBL, bev=.003); ravan([(-.225, .435, 2.1575), (.225, .435, 2.1575), (.225, .53, 2.1575), (-.225, .53, 2.1575)], TAB, [(0, 0), (1, 0), (1, 1), (0, 1)]); ravan([(.245, .705, -2.1315), (-.245, .705, -2.1315), (-.245, .81, -2.1315), (.245, .81, -2.1315)], TAB, [(0, 0), (1, 0), (1, 1), (0, 1)])
    for z, w in ((2.055, 1.16), (-2.05, 1.30)): kutija(0, .215, z, w, .10, .13, PLAS, bev=.03)
    [kutija(s * .845, .195, -.02, .05, .075, 1.85, PLAS, bev=.015) for s in (-1, 1)]; kutija(0, .17, 0, 1.55, .06, 3.9, PLAS, bev=.01); kutija(0, 1.02, -2.03, 1.0, .02, .03, PLAS) if 0 else None; cijev([(-.4, .22, -2.05), (-.4, .22, -2.17)], .025, FEL)
    [cijev([(s * .18 + .22, .995, 1.10), (s * .18 - .30, 1.025, 1.02)], .008, PLAS) for s in (0, 2.2)]
    for cz, cy, _ in TOCAK:                   # unutrasnjost luka
        for s in (-1, 1):
            n = 14
            for i in range(n): a0, a1 = [-.25 + (PI + .5) * q / n for q in (i, i + 1)]; ravan([(s * .56, cy + RL * math.sin(a0), cz + RL * math.cos(a0)), (s * .845, cy + RL * math.sin(a0), cz + RL * math.cos(a0)), (s * .845, cy + RL * math.sin(a1), cz + RL * math.cos(a1)), (s * .56, cy + RL * math.sin(a1), cz + RL * math.cos(a1))][:: s], GUMA)
            kutija(s * .555, .20, cz, .01, .52, RL * 2.05, GUMA, bev=0)
    def na_boku(y, z): P = [p for p in tacke(z)[:14]]; return float(np.interp(y, [p[1] for p in P], [p[0] for p in P]))
    for cz, cy, _ in TOCAK:                   # plasticni rub oko tocka
        for s, st in ((1, "l"), (-1, "d")):
            n = 40; A = [-.34 + (PI + .68) * i / n for i in range(n + 1)]
            for a0, a1 in zip(A, A[1:]):
                p = []
                for a in (a0, a1): p.append([(ra, cy + ra * math.sin(a), cz + ra * math.cos(a)) for ra in (RL - .022, RL - .012, RL + .040, RL + .046)])
                if min(q[3][1] for q in p) < .20: continue
                pt = lambda q, i: (s * (na_boku(q[i][1], q[i][2]) + (-.040, .013, .010, -.006)[i]), q[i][1], q[i][2]); zs_ = cz + RL * math.cos((a0 + a1) / 2); g = f"vrata_z{st}" if -1.22 < zs_ < -.36 else "auto_kar"
                for i in range(3): F_ = [pt(p[0], i), pt(p[0], i + 1), pt(p[1], i + 1), pt(p[1], i)]; o = ravan(F_[:: s], PLAS, g=g)
    # tockovi, svaki svoj dio da se okrece
    for a, (cz, cy, r) in zip("pz", TOCAK):
        for s, st in ((1, "l"), (-1, "d")):
            g = f"auto_tocak_{a}{st}"; POKRETNO[g] = C(s * .765, cy, cz); K = dict(g=g); X = s * .765
            zavrsi(novo("t", C(X, cy, cz), (0, PI / 2, 0), kind="kupa", seg=40, r1=r, r2=r, h=.195), GUMA, 1, .022, True, segm=4, **K); zavrsi(novo("t", C(X + s * .080, cy, cz), (0, PI / 2, 0), kind="kupa", seg=36, r1=.222, r2=.222, h=.045), PLAS, 1, .004, True, **K); zavrsi(novo("t", C(X + s * .102, cy, cz), (0, s * PI / 2, 0), kind="kupa", seg=30, r1=.062, r2=.045, h=.022), FEL, 1, .004, True, **K)
            for i in range(7): f = i * 2 * PI / 7; q = novo("k", C(X + s * .098, cy + math.sin(f) * .125, cz + math.cos(f) * .125), (0, 0, 0), (1, 1, 1)); q.data.transform(Matrix.Rotation(-f, 4, "X") @ Matrix.Diagonal((.018, .175, .052, 1))); zavrsi(q, FEL, 1, .006, False, **K)
            for i in range(36): f, f2 = i * PI / 18, (i + 1) * PI / 18; [ravan([(X + s * .1045, cy + ra * math.sin(p), cz + ra * math.cos(p)) for ra, p in ((.205, f), (.228, f), (.228, f2), (.205, f2))][:: k], FEL, g=g) for k in (1, -1)]
    # ---- unutra
    G[0] = "auto_unutra"; kutija(0, YP - .03, -.42, 1.50, .03, 2.75, mat("auto_pod", (.028, .029, .032), 1), bev=0); kutija(0, YP, .96, 1.46, .42, .03, UNUT, bev=0)
    for x in (.37, -.37):                     # prednja sjedista
        kutija(x, YP, .08, .40, .12, .44, PLAS, bev=.02); jastuk(x, YS - .115, .115, .49, .125, .52, SJE, naduv=.16); jastuk(x, YS - .02, -.225, .47, .60, .105, SJE, naduv=.16, rx=-.20); jastuk(x, YS + .605, -.355, .25, .18, .085, SJE, naduv=.30, rx=-.16); [valjak(x + a, YS + .52, -.337, .007, .12, FEL, rot=(.16, 0, 0)) for a in (-.06, .06)]
        for s in (-1, 1): jastuk(x + s * .215, YS - .035, .13, .075, .085, .46, SJE, naduv=.3); jastuk(x + s * .205, YS + .02, -.185, .07, .44, .11, SJE, naduv=.3, rx=-.20)
    jastuk(0, YS - .13, -.80, 1.32, .14, .50, SJE, naduv=.10); jastuk(0, YS - .02, -1.115, 1.32, .60, .11, SJE, naduv=.10, rx=-.22); [jastuk(x, YS + .57, -1.255, .24, .15, .08, SJE, naduv=.3, rx=-.16) for x in (.37, -.37)]; [kutija(x, YS + .02, -1.055, .008, .5, .02, PLAS, rx=-.22, bev=0) for x in (.0,)]
    kutija(0, YS + .42, -1.52, 1.16, .02, .62, UNUT, bev=.004); kutija(0, YP, -1.25, 1.30, .30, .04, UNUT, bev=0)
    # kontrolna tabla
    zavrsi(novo("d", C(0, .845, .865), (0, 0, 0), (.745, .225, .135), kind="lopta", u=40, v=20, r=1), PLAS, 1, 0, True); kutija(0, .52, .80, 1.44, .34, .22, PLAS, bev=.045, rx=.10); kutija(0, .955, .93, 1.36, .02, .30, PLAS, bev=.008, rx=-.10); kutija(-.37, .60, .685, .46, .13, .02, UNUT, bev=.008, rx=.10); kutija(-.37, .70, .670, .10, .018, .012, FEL, rx=.10)
    zavrsi(novo("d", C(.37, .950, .735), (0, 0, 0), (.185, .125, .085), kind="lopta", u=28, v=16, r=1), PLAS, 1, 0, True)
    for x, r in ((.305, .052), (.435, .052), (.37, .030)): valjak(x, .905 if r > .04 else .885, .628, r, .010, INS, rot=(PI / 2 - .25, 0, 0), seg=28); valjak(x, .905 if r > .04 else .885, .632, r + .005, .008, FEL, rot=(PI / 2 - .25, 0, 0), seg=28); kutija(x, .907 if r > .04 else .887, .619, .003, r * .8, .002, CRV, rz=.7, bev=0)
    kutija(0, .70, .655, .25, .20, .03, PLAS, rx=.16, bev=.01); kutija(0, .775, .636, .19, .058, .012, EKR, rx=.16, bev=.002); [valjak(a, .735, .632, .016, .018, FEL, rot=(PI / 2 - .16, 0, 0), seg=18) for a in (-.07, 0, .07)]; [kutija(a, .855, .675, .10, .055, .02, INS, rx=.16, bev=.004) for a in (-.06, .06)]
    kutija(0, YP, .30, .20, .24, .78, PLAS, bev=.03); cijev([(0, .50, .42), (.005, .62, .385)], .010, FEL); lopta(.005, .645, .378, .028, PLAS); cijev([(0, .50, .05), (0, .575, .20)], .014, PLAS); [kutija(a, YP + .02, .80, .055, .08, .015, PLAS, rx=-.5) for a in (.27, .37, .47)]
    kutija(0, 1.345, .33, .23, .062, .035, PLAS, bev=.012); kutija(0, 1.352, .309, .21, .048, .004, OGL_A, bev=0); cijev([(0, 1.40, .345), (0, 1.445, .36)], .008, PLAS); [kutija(a, 1.415, .115, .36, .012, .13, SVU, rx=-.16, bev=.005) for a in (.36, -.36)]
    kutija(0, 1.475, -.05, .16, .018, .10, mat("auto_lampica", (.8, .78, .7), .4), bev=.006)
    # volan: vijenac, tri kraka, sredina; okrece se oko svoje ose
    G[0] = "auto_volan"; vx, vy, vz = VOLAN["c"]; nag = VOLAN["nagib"]; POKRETNO["auto_volan"] = C(0, 0, 0); r = VOLAN["r"]; bm = bmesh.new(); n, k = 48, 10; vs = [[bm.verts.new(((r + .0145 * math.cos(b)) * math.cos(a), .0145 * math.sin(b), (r + .0145 * math.cos(b)) * math.sin(a))) for b in [q * 2 * PI / k for q in range(k)]] for a in [q * 2 * PI / n for q in range(n)]]
    for i in range(n):
        for j in range(k): bm.faces.new((vs[i][j], vs[(i + 1) % n][j], vs[(i + 1) % n][(j + 1) % k], vs[i][(j + 1) % k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("volan"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("volan", me); bpy.context.collection.objects.link(o); zavrsi(o, PLAS, 1, 0, True)      # u ravni xz oko ishodista; u pogonu se nagne
    for a in (0, PI, PI / 2): kutija(math.cos(a) * r * .55, -.012, -math.sin(a) * r * .55, *( (r * .95, .014, .040) if a != PI / 2 else (.044, .014, r * .95)), PLAS, bev=.005)
    zavrsi(novo("d", C(0, .002, 0), (0, 0, 0), (.068, .060, .026), kind="lopta", u=24, v=12, r=1), PLAS, 1, 0, True); kutija(0, -.17, 0, .05, .16, .05, PLAS, bev=.01)
    # ---- put kraj kog se vozi: isjecak koji se ponavlja, u pogonu klizi unazad
    G[0] = "put"; L = 48.0; q = lambda x0, x1, y, m, uv: ravan([(x0, y, L / 2), (x1, y, L / 2), (x1, y, -L / 2), (x0, y, -L / 2)], m, uv=uv)
    q(-1.85, 5.35, 0, ASF, 2.4); [q(a, b, -.03, ZEM, 2) for a, b in ((-2.6, -1.85), (5.35, 6.1))]; q(-46, -2.55, -.05, TRA, 2.4); q(6.05, 46, -.05, TRA, 2.4)
    for i in range(8): kutija(1.75, -.004, -L / 2 + 3 + i * 6, .11, .008, 3.0, BIO, bev=0)
    for x in (-1.68, 5.18): kutija(x, -.004, 0, .10, .008, L, BIO, bev=0)
    for i in range(6):
        for x in (-2.75, 6.25): kutija(x, 0, -L / 2 + 4 + i * 8, .09, .95, .05, BP, bev=.01); kutija(x, .72, -L / 2 + 4 + i * 8, .094, .10, .054, CR, bev=0)
    for i in range(2): z = -12 + i * 24; valjak(-5.2, -.1, z, .12, 7.4, DAP, r2=.09); kutija(-5.2, 6.5, z, 1.7, .10, .10, DAP, bev=0); [valjak(-5.2 + a, 6.6, z, .03, .10, KER) for a in (-.7, 0, .7)]
    for a in (-.7, 0, .7):
        for i in range(2):
            z0 = -36 + i * 24 + 24; P = [(-5.2 + a, 6.72 - .55 * (1 - ((k - 6) / 6) ** 2), z0 - 12 + k * 2) for k in range(13)]
            for p, r_ in zip(P, P[1:]): d = Vector(C(*r_)) - Vector(C(*p)); zavrsi(novo("z", (Vector(C(*p)) + Vector(C(*r_))) / 2, Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), kind="kupa", seg=5, r1=.011, r2=.011, h=d.length), CR, 0, 0, False)
    r0 = random.Random(9)
    for i, (x, z, h) in enumerate(((-9, -19, 6.5), (-13, -5, 7.5), (-8.5, 8, 5.8), (-15, 18, 7.8), (10.5, -14, 6.8), (13.5, 3, 7.4), (9.6, 15, 5.6), (18, -4, 7.6))): drvce(x, z, h, 120 + i, 1.1, 0, "put_lisce")
    kuca_kraj(-22, 2, .15, FAS); kuca_kraj(24, 14, -2.9, FA2); kuca_kraj(27, -15, 3.0, FA3)
    for i in range(24): z = -L / 2 + 1 + i * 2; [kutija(x, -.05, z, .08, 1.05, .08, DAP, bev=0) for x in (7.9,)]; [kutija(7.9, y, z + 1, .03, .09, 2.0, DAP, bev=0) for y in (.45, .82)]
    return dict(PECE={})


def kuca_kraj(x, z, ry, m):                 # mala kuca pored puta
    zgrada(x, z, 9, 7.5, 1, m, ry, -.05); si, co = math.sin(ry), math.cos(ry); H = 3.25; q = lambda u, y, v: (x + co * u + si * v, y, z - si * u + co * v); a, b, c_, d, e, f = q(-5, H, 4.3), q(5, H, 4.3), q(5, H + 2.5, 0), q(-5, H + 2.5, 0), q(5, H, -4.3), q(-5, H, -4.3)
    for F_ in ([a, b, c_, d], [e, f, d, c_]): ravan(F_, CRI); ravan(F_[::-1], CRI)
    for F_ in ([q(4.5, H, 3.7), q(4.5, H, -3.7), q(4.5, H + 2.2, 0)], [q(-4.5, H, -3.7), q(-4.5, H, 3.7), q(-4.5, H + 2.2, 0)]): F_ = F_ + [F_[2]]; me = bpy.data.meshes.new("t"); me.from_pydata([tuple(C(*p)) for p in F_[:3]], [], [(0, 1, 2), (2, 1, 0)][:1]); o = bpy.data.objects.new("t", me); bpy.context.collection.objects.link(o); me.materials.append(m); me.uv_layers.new(name="UVMap"); u_grupu(o)


OGL_A = mat("auto_ogledalo", (.55, .58, .60), .04, .95); VOLAN = AUTO["volan"]
