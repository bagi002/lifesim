"""Sije ono cega nema u gotovoj odjeci: jakne, maramu i mantile za doktoricu i doktora -> likovi/*-jakna.glb, *-mantil.glb.
U fajlu je samo odjeca sa kostima; pogon je obuce liku preko majice (ODJECA u pogon/gluma.js).

  node alati_izrade/likovi.cjs && alati/venv/bin/python alati_izrade/krojac.py [ucenici | jakna | komsije | marama | mantil]
"""
import os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); sys.path.insert(0, "alati_izrade/krojenje")
from glb import *
from odjeca import dugme, gust_D, lanci, rezi, spakuj, spoji, tez, traka
from PIL import Image
import io
from scipy.spatial import cKDTree
PI = np.pi; R = np.random.default_rng(4); S = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def usitni(m):                              # svaka ivica na pola: jakna treba gustu mrezu za savove
    P, U, D, I = m["POSITION"].astype(float), m["TEXCOORD_0"].astype(float), gust_D(m), m["I"]; E = np.sort(np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), 1); u, inv = np.unique(E, axis=0, return_inverse=True); inv = inv.ravel() + len(P); n = len(I); a, b, c = inv[:n], inv[n:2 * n], inv[2 * n:]
    q = lambda A: np.r_[A, (A[u[:, 0]] + A[u[:, 1]]) / 2]; return spakuj(m, q(P), q(U), q(D), np.r_[np.c_[I[:, 0], a, c], np.c_[a, I[:, 1], b], np.c_[c, b, I[:, 2]], np.c_[a, b, c]])


def slikaj(m, boja, V=1024):                # tekstura po mjestu na tijelu: boja(P, N) -> rgb 0..1
    P, N, U, I = m["POSITION"], m["NORMAL"], m["TEXCOORD_0"], m["I"]; O = np.zeros((V, V, 6), "f4"); ima = np.zeros((V, V), "u1")
    for t in I:
        q = U[t] * V; x0, y0 = np.maximum(0, np.floor(q.min(0)).astype(int) - 1); x1, y1 = np.minimum(V - 1, np.ceil(q.max(0)).astype(int) + 1)
        if x1 < x0 or y1 < y0: continue
        X, Y = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5); d = (q[1, 1] - q[2, 1]) * (q[0, 0] - q[2, 0]) + (q[2, 0] - q[1, 0]) * (q[0, 1] - q[2, 1])
        if abs(d) < 1e-9: continue
        a = ((q[1, 1] - q[2, 1]) * (X - q[2, 0]) + (q[2, 0] - q[1, 0]) * (Y - q[2, 1])) / d; b = ((q[2, 1] - q[0, 1]) * (X - q[2, 0]) + (q[0, 0] - q[2, 0]) * (Y - q[2, 1])) / d; c = 1 - a - b; z = (a > -.06) & (b > -.06) & (c > -.06); z &= ~((ima[y0:y1 + 1, x0:x1 + 1] == 2) & ~((a >= 0) & (b >= 0) & (c >= 0))); W = np.stack([a, b, c], -1)[z]
        O[y0:y1 + 1, x0:x1 + 1][z] = W @ np.c_[P[t], N[t]]; ima[y0:y1 + 1, x0:x1 + 1][z] = np.where((W >= 0).all(1), 2, 1)
    C = boja(O[..., :3].reshape(-1, 3), O[..., 3:].reshape(-1, 3)).reshape(V, V, 3); z = ima > 0; sr = np.median(C[z], 0); C[~z] = sr; return np.clip(C, 0, 1) ** (1 / 2.2) * 255


def jpg(a, q=88): b = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(b, "JPEG", quality=q); return b.getvalue()


def sum3(P, k, sj=0):                       # mirni nabori: zbir par talasa u prostoru
    r = np.random.default_rng(sj); o = 0
    for i in range(6): v = r.standard_normal(3) * k * (1 + .5 * i); o = o + np.sin(P @ v + r.random() * 6.3) / (1 + .5 * i)
    return o / 2.6


def rub_traka(m, E, D, L, f, **k): return traka(m, E, D, L, f, k.pop("sir"), k.pop("uz", .002), k.pop("deb", .004), lambda u, v: np.c_[.02 + (u % .5) * .5, .955 + v * .03], **k)[0]


def ispeglaj(P, I, maska, k=30):            # zaravni povrsinu tamo gdje je maska; ivica otvora ostaje na mjestu
    _, r, v = np.unique(np.round(P * 2e4).astype(int), axis=0, return_index=True, return_inverse=True); v = v.ravel(); Q = P[r].astype(float); T = v[I]; e = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); e = e[e[:, 0] != e[:, 1]]; u, n = np.unique(e, axis=0, return_counts=True); w = maska(Q); w[u[n == 1].ravel()] = 0; br = np.zeros(len(Q))
    for q in (0, 1): np.add.at(br, u[:, q], 1)
    for _ in range(k):
        Z = np.zeros_like(Q); np.add.at(Z, u[:, 0], Q[u[:, 1]]); np.add.at(Z, u[:, 1], Q[u[:, 0]]); Q = Q + (Z / np.maximum(br, 1)[:, None] - Q) * w[:, None] * .7
    return Q[v]


def kragna(m, E, D, L, vis, van, deb=.006, osa=None):
    """Uspravna kragna po rubu vrata: ide gore i malo se siri. L je niz tacaka ruba. osa: gdje je vrat (z), pa se kragna slozi po uglu oko njega i zaobli naprijed."""
    p, w = E[L].copy(), D[L]; h_ = 1.
    if osa is not None:
        u = np.arctan2(p[:, 0], -(p[:, 2] - osa)); r = np.hypot(p[:, 0], p[:, 2] - osa); a = np.linspace(u.min(), u.max(), 90); d = np.abs(a[:, None] - u[None]); k = np.array([max(np.where(q < max(.06, q.min() + 1e-6))[0], key=lambda i: r[i]) for q in d])
        rr, yy = r[k], p[k, 1]
        for _ in range(8): rr[1:-1], yy[1:-1] = .5 * rr[1:-1] + .25 * (rr[:-2] + rr[2:]), .5 * yy[1:-1] + .25 * (yy[:-2] + yy[2:])
        p, w = np.c_[rr * np.sin(a), yy, osa - rr * np.cos(a)], w[k]; e = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; e = np.minimum(e, e[-1] - e); h_ = (.45 + .55 * np.sqrt(np.clip(1 - (1 - np.clip(e / .022, 0, 1)) ** 2, 0, 1)))[:, None]
    for _ in range(10): p[1:-1] = .5 * p[1:-1] + .25 * (p[:-2] + p[2:])
    c = p.mean(0); o = p - c; o[:, 1] = 0; o /= np.linalg.norm(o, axis=1, keepdims=True) + 1e-9; n = len(p); RR = [(-.012, .004, 0), (vis * .5, van * .5 + .004, .3), (vis, van + .004, .5), (vis + .002, van - deb * .4, .55), (vis * .5, van * .5 - deb, .8), (-.004, -deb * .6, 1)]; Q, U = [], []
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    for h, r, v in RR: Q.append(p + np.array([[0, h, 0]]) * (h_ if h > 0 else 1.) + o * r); U.append(np.c_[.02 + (s % .5) * .5, np.full(n, .955 + v * .03)])
    T = [t for r in range(len(RR) - 1) for i in range(n - 1) for x in [r * n + i] for t in ([x, x + 1, x + n], [x + 1, x + n + 1, x + n])]; T = np.array(T); Q = np.concatenate(Q); G = normale(Q, T)
    if (G[:n] * o).sum() < 0: T = T[:, ::-1]
    return spakuj(m, Q, np.concatenate(U), np.tile(w, (len(RR), 1)), T)


def pise(f, g, M, SL): pisi(f, g, M, SL, g.ibm, dict(opis="odjeca")); print(f, os.path.getsize(f) // 1024, "KB", {n: len(m["I"]) for n, m in M.items()})


def dzemper(f):
    g = Glb(f); W = g.svijet(); m = dict(g.M["toigo_fisherman_sweater"]); m["mat"] = {}; m["T"] = {}; m = usitni(m); y = lambda v: W["neck_01"][1] + (v - 1.355) * (W["neck_01"][1] - W["thigh_l"][1]) / .534; return g, W, m, y


def jakna(f, van, boja=(.045, .062, .105), preko=None):
    """Zimska jakna do kukova: prosivena, rajfeslus otvoren, uspravna kragna."""
    g, W, m, y = dzemper(f); mj = (W["neck_01"][1] - W["thigh_l"][1]) / .534; mj = mj if mj < .9 else 1                          # djeca: kroji se kao za odraslu osobu, pa smanji
    if mj < 1: m["POSITION"] = m["POSITION"] / mj; W = {n: p / mj for n, p in W.items()}; y = lambda v: W["neck_01"][1] + v - 1.355
    m["POSITION"] = ispeglaj(m["POSITION"], m["I"], lambda P: S(P[:, 1], y(1.295), y(1.325)) * (1 - S(np.abs(P[:, 0]), .080, .118)))      # porub dzempera oko vrata bi se ispod jakne zguzvao
    P = m["POSITION"]; N = glatke(P, m["I"]); ruk = S(np.abs(P[:, 0]), .15, .21); T_ = .078                     # razmak savova
    sav = lambda P, ruk: np.where(ruk > .5, np.abs(np.sin(PI * (np.abs(P[:, 0]) - .20) / T_)), np.abs(np.sin(PI * (P[:, 1] - y(.86)) / T_))); s = sav(P, ruk) ** .55; dno = S(P[:, 1], y(.90), y(.82)) * (1 - ruk); lak = np.exp(-((np.abs(P[:, 0]) - .386) / .03) ** 2)
    P = P + N * ((.0075 + .0095 * s) * (1 - .35 * ruk) + .004 * sum3(P, 22) * (1 - .4 * ruk) + .004 * dno + .002 * lak)[:, None]; P[:, 1] -= .035 * dno; m["POSITION"] = P; m["NORMAL"] = glatke(P, m["I"])
    if preko:                               # odjeca ispod jakne je sira od dzempera: jakna se odmakne taman toliko da je pokrije
        O = [q["POSITION"] / mj for n, q in Glb(preko).M.items() if re.search("suit|shirt", n)]; k = cKDTree(np.concatenate(O)); Q = np.concatenate(O)
        for kr in range(6):
            Nn = glatke(P, m["I"]); d, j = k.query(P, k=6); h = np.max(np.where(d < .09, ((Q[j] - P[:, None]) * Nn[:, None]).sum(2), -1), 1); w = np.clip(h + .010, 0, .05); tr = cKDTree(P); _, J = tr.query(P, k=24); w = np.maximum(w, w[J].mean(1)); w = np.maximum(w * .8, w[J].mean(1)); P = P + Nn * w[:, None]; P = ispeglaj(P, m["I"], lambda q: np.full(len(q), .8), 3 if kr < 5 else 1)      # odmicanje izguzva platno, pa se svaki put ispegla
        m["POSITION"] = P; m["NORMAL"] = glatke(P, m["I"])
    ot = lambda q: np.interp(q, [y(.78), y(.95), y(1.10), y(1.25), y(1.33), y(1.40)], [.066, .050, .046, .050, .060, .066]); zc = W["neck_01"][2]; pr = lambda P: S(P[:, 2], zc - .03, zc + .03)
    fr = lambda P: np.maximum(np.abs(P[:, 0]) - ot(P[:, 1]), zc + .01 - P[:, 2]); vr = lambda P: np.where(P[:, 1] > y(1.27), pr(P) * (np.hypot(P[:, 0], P[:, 2] - zc) - .082) + (1 - pr(P)) * (y(1.356) - P[:, 1]), 9); ff = lambda P: np.minimum(np.minimum(fr(P), vr(P)), P[:, 1] - y(.795))
    m, (E, D, rub) = rezi(m, ff); L = [l for l in lanci(E, rub) if len(l) > 30]; L0 = max(L, key=lambda l: np.ptp(E[l][:, 1])); ost = [l for l in L if l is not L0 and np.ptp(E[l][:, 1]) > .2]
    for l in ost:                           # rub prekinut na potiljku: spoji obje polovine
        for a, b in ((L0[::-1], l), (L0[::-1], l[::-1]), (L0, l), (L0, l[::-1])):
            if np.linalg.norm(E[a[-1]] - E[b[0]]) < .035: L0 = list(a) + list(b); break
    print("rub", [len(l) for l in L], E[L0][0].round(2), E[L0][-1].round(2))
    if np.linalg.norm(E[L0[0]] - E[L0[-1]]) < .01: k = int(np.argmin(E[L0][:, 1] + 9 * (E[L0][:, 2] < zc + .03))); L0 = L0[k:-1] + L0[:k + 1]
    vrh = [i for i in L0 if E[i][1] > y(1.315) - .03 * (E[i][2] < zc)]; dijelovi = [m, rub_traka(m, E, D, [i for i in L0 if E[i][1] > y(.80)], ff, sir=.013, uz=.003, deb=.0035, glat=12)]
    dijelovi.append(kragna(m, E, D, vrh, .046, .010, osa=zc)); M = spoji(*dijelovi)

    def b(P, N):
        r = S(np.abs(P[:, 0]), .165, .175); q = sav(P, r); c = np.array(boja)[None] * (1.12 - .62 * np.exp(-(q / .16) ** 2) + .10 * sum3(P, 60, 3) + .05 * sum3(P, 260, 5))[:, None]; dz = (np.abs(np.abs(P[:, 0]) - (.125 - (P[:, 1] - y(.90)) * .22)) < .0032) & (np.abs(P[:, 1] - y(.90)) < .062) & (P[:, 2] > zc + .03); c[dz] = [.012, .013, .016]; return c
    T = slikaj(m, b, 1024); T[int(.95 * 1024):, :300] = np.array([.020, .024, .034]) ** (1 / 2.2) * 255 * (.92 + .16 * (np.arange(300) % 4 < 2))[None, :, None]; M["mat"] = dict(tex="jakna", ds=True, r=.62); M["POSITION"] = M["POSITION"] * mj; pise(van, g, {"jakna": M}, {"jakna": jpg(T)})


def mantil(f, van, boja=(.80, .82, .83)):
    """Bijeli mantil do koljena: V izrez sa reverima, dugmad, dzepovi, donji dio prati butine."""
    g, W, m, y = dzemper(f); P = m["POSITION"]; N = glatke(P, m["I"]); zc = W["neck_01"][2]; ruk = S(np.abs(P[:, 0]), .15, .21); sak = S(np.abs(P[:, 0]), .50, .58)
    P = P + N * (.0075 + .0035 * sum3(P, 16) * (1 - .3 * ruk) + .003 * sak)[:, None]; m["POSITION"] = P; m["NORMAL"] = glatke(P, m["I"]); ys, yv = y(.905), y(1.165)          # ys: spoj gornjeg i donjeg dijela, yv: dno izreza
    pr = lambda P: S(P[:, 2], zc - .03, zc + .03); izr = lambda P: np.maximum(np.abs(P[:, 0]) - .070 * np.clip((P[:, 1] - yv) / (y(1.36) - yv), 0, 1.3) ** .8, np.maximum(zc + .01 - P[:, 2], yv - P[:, 1])); vr = lambda P: np.where(P[:, 1] > y(1.27), pr(P) * (np.hypot(P[:, 0], P[:, 2] - zc) - .084) + (1 - pr(P)) * (y(1.368) - P[:, 1]), 9); ff = lambda P: np.minimum(np.minimum(izr(P), vr(P)), P[:, 1] - ys)
    m, (E, D, rub) = rezi(m, ff); L = [l for l in lanci(E, rub) if len(l) > 20]; L0 = max((l for l in L if E[l][:, 1].max() > y(1.3)), key=len); print("rub", [len(l) for l in L])
    if np.linalg.norm(E[L0[0]] - E[L0[-1]]) < .01: k = int(np.argmin(E[L0][:, 1])); L0 = L0[k:-1] + L0[:k + 1]
    dijelovi = [m, rub_traka(m, E, D, L0, ff, sir=.038, uz=.002, deb=.0042, glat=14)]
    # donji dio: krug oko kukova koji se spusta do koljena, sprijeda rasjecen
    svi = np.concatenate([q["POSITION"] for n, q in g.M.items() if n in ("body", "toigo_wool_pants")]); c = np.array([0, zc * 0 + (m["POSITION"][np.abs(m["POSITION"][:, 1] - ys) < .02][:, 2].max() + m["POSITION"][np.abs(m["POSITION"][:, 1] - ys) < .02][:, 2].min()) / 2]); n, nr = 97, 15; th = np.linspace(.035, 2 * PI - .035, n); dk = ys - y(.50); Yr = ys + .012 - np.linspace(0, 1, nr) * (dk + .012)      # th: od prednje sredine u krug
    def polup(Q, y0, h): z = np.abs(Q[:, 1] - y0) < h; q = Q[z][:, [0, 2]] - c; a = np.arctan2(q[:, 0], q[:, 1]) % (2 * PI); r = np.hypot(q[:, 0], q[:, 1]); return np.array([r[np.abs((a - t + PI) % (2 * PI) - PI) < .13].max(initial=0) for t in th])
    r0 = polup(m["POSITION"], ys + .008, .014) + .0012; Q, U, Dd = [], [], []; rp = r0; kd = cKDTree(m["POSITION"]); Dm = gust_D(m); bi = {k: g.zgl.index(k) for k in ("pelvis", "thigh_l", "thigh_r")}
    for i, yy in enumerate(Yr):
        r = r0 if i == 0 else np.maximum(rp + (.0016 if i < nr * .4 else .0024), polup(svi[np.abs(svi[:, 0]) < .30], yy, .02) + .012); r = r if i == 0 else np.convolve(np.r_[r[:1].repeat(3), r, r[-1:].repeat(3)], np.ones(7) / 7, "valid"); r = np.maximum(r, r0) if i else r; rp = r; dub = S(ys - yy, 0, .30); nab = .010 * dub * np.sin(th * 11 + 1.3 * np.sin(th * 3)) * (np.abs(np.sin(th / 2)) > .12); x, z = np.sin(th) * (r + nab) + c[0], np.cos(th) * (r + nab) + c[1]; q = np.c_[x, np.full(n, yy), z]; Q.append(q); U.append(np.c_[.02 + .96 * np.linspace(0, 1, n), np.full(n, .02 + .90 * i / (nr - 1))])
        d, j = kd.query(q, k=3); w0 = Dm[j].mean(1); w1 = np.zeros_like(w0); str_ = S(x, -.045, .045); pre = .5 + .5 * np.cos(th); kol = S(ys - yy, .02, .22) * (.62 + .36 * pre); w1[:, bi["pelvis"]] = 1 - kol; w1[:, bi["thigh_l"]] = kol * str_; w1[:, bi["thigh_r"]] = kol * (1 - str_); pp = S(ys - yy, .0, .07)[..., None] if np.ndim(yy) else S(ys - yy, .0, .07); Dd.append(w0 * (1 - pp) + w1 * pp)
    T = np.array([t for r in range(nr - 1) for i in range(n - 1) for x in [r * n + i] for t in ([x, x + n, x + 1], [x + 1, x + n, x + n + 1])]); Q = np.concatenate(Q); G = normale(Q, T); od = Q - [c[0], 0, c[1]]; od[:, 1] = 0; T = T[:, ::-1] if (G * od).sum() < 0 else T; don = spakuj(m, Q, np.concatenate(U), np.concatenate(Dd), T); don["mat"] = dict(tex="mantil2", ds=True, r=.85)
    pz = m["POSITION"]; nz = m["NORMAL"]; Dg = []
    for yb in (yv - .025, yv - .13, yv - .235 if yv - .235 > ys + .01 else ys + .02):              # dugmad po sredini
        k = np.argmin(np.hypot(pz[:, 0] - .006, pz[:, 1] - yb) + 9 * (pz[:, 2] < zc + .03)); Dg.append(dugme(m, pz[k] + nz[k] * .0015, nz[k], np.array([1., 0, 0]), Dm[k], .0078, [.70, .97]))
    M = spoji(*dijelovi, *Dg); b0 = np.array(boja)

    def b(P, N):
        s = 1 + .035 * sum3(P, 18, 2) + .02 * sum3(P, 300, 7); c = b0[None] * s[:, None]; pre = P[:, 2] > zc + .02; L = lambda d, w=.0011: np.exp(-(d / w) ** 2)[:, None]; c = c * (1 - .42 * L(np.where(pre & (P[:, 1] < yv + .01), P[:, 0] - .020, 9)) - .16 * L(np.where(pre & (P[:, 1] < yv), P[:, 0] + .012, 9))); c = c * (1 - .28 * L(np.abs(P[:, 0]) - .578)); q = np.maximum(np.abs(np.abs(P[:, 0]) - .098) - .040, np.abs(P[:, 1] - y(1.125)) - .048); lij = pre & (P[:, 0] > 0); return c * (1 - .40 * L(np.where(lij, q, 9))) * (1 - .18 * L(np.where(lij & (np.abs(np.abs(P[:, 0]) - .098) < .040), P[:, 1] - y(1.150), 9)))

    def b2(P, N):
        s = 1 + .03 * sum3(P, 18, 2) + .02 * sum3(P, 300, 7); c = b0[None] * s[:, None]; L = lambda d, w=.0012: np.exp(-(d / w) ** 2)[:, None]; q = np.maximum(np.abs(np.abs(P[:, 0]) - .118) - .062, np.abs(P[:, 1] - y(.775)) - .078); pre = P[:, 2] > c0 + .02; c = c * (1 - .42 * L(np.where(pre, q, 9))) * (1 - .22 * L(np.where(pre & (np.abs(np.abs(P[:, 0]) - .118) < .062), P[:, 1] - y(.828), 9))); return c * (1 - .25 * L(P[:, 1] - Yr[-1] - .022)) * (1 - .22 * L(np.where((P[:, 2] < c0) & (P[:, 1] < y(.74)), P[:, 0], 9)))
    c0 = c[1]; T1 = slikaj(m, b, 1024); T1[int(.95 * 1024):, :340] = np.clip(b0 * 1.0, 0, 1) ** (1 / 2.2) * 255; T1[int(.955 * 1024):, 680:760] = 205; M["mat"] = dict(tex="mantil", ds=True, r=.85); pise(van, g, {"mantil": M, "mantil_donji": don}, {"mantil": jpg(T1, 90), "mantil2": jpg(slikaj(don, b2, 1024), 90)})


def majica(f, lik, van):
    """Ljetna majica kratkih rukava iz jednog komada: ista tkanina kao ona ispod dzempera (sklopi.py), ali cijela, sa svojim okruglim izrezom i preko pojasa pantalona."""
    g = Glb(f); m = dict(g.M["toigo_basic_tucked_t-shirt"]); m["T"] = {}; P = m["POSITION"].astype(float); y = P[:, 1].copy(); q = np.clip((.985 - y) / .06, 0, 1); P[:, 1] -= q * .042; P[:, 2] += (P[:, 2] - .045) * .05 * q; P[:, 0] *= 1 + .04 * q
    U = m["TEXCOORD_0"].astype(float).copy(); Uc = U[np.argmin(np.linalg.norm(P - [0, 1.12, .155], axis=1))].copy(); I = m["I"]; e = np.arange(len(P))      # komadi koji ne pripadaju platnu (etiketa, porub vrata) uzimaju boju sredine
    for _ in range(200):
        n = e.copy(); np.minimum.at(n, I.ravel(), e[I].min(1).repeat(3)); n = n[n]
        if (n == e).all(): break
        e = n
    for k in np.unique(e):
        z = e == k
        if P[z][:, 1].min() > 1.22 and np.abs(P[z][:, 0]).max() < .16: U[z] = Uc + (U[z] - U[z].mean(0)) * .1
    N = glatke(P, I); trup = 1 - S(np.abs(P[:, 0]), .15, .21); P = P + N * (.003 + .0018 * sum3(P, 20, 4) * S(P[:, 1], 1.33, 1.24))[:, None]
    H = Glb(lik).M["toigo_wool_pants"]; W_ = R.dirichlet([1, 1, 1], (len(H["I"]), 8)); O = np.r_[H["POSITION"], (W_ @ H["POSITION"][H["I"]]).reshape(-1, 3)].astype(float); k = cKDTree(O[O[:, 1] > .82])          # donji dio stoji preko pantalona, taman toliko da ne provire kad se sagne
    for kr in range(8):
        Nn = glatke(P, I) * [1, 0, 1]; Nn /= np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-9; d, j = k.query(P, k=12); h = np.max(np.where(d < .07, ((k.data[j] - P[:, None]) * Nn[:, None]).sum(2), -1), 1); w = np.clip(h + .013, 0, .03) * trup * (P[:, 1] < 1.03); _, J = cKDTree(P).query(P, k=14); w = np.maximum(w, w[J].mean(1)); P = P + Nn * (w * .6)[:, None]
    P = np.where((P[:, 1] < 1.06)[:, None] & (trup > .9)[:, None], ispeglaj(P, I, lambda q: 1 - S(q[:, 1], .99, 1.06), 6), P); m.update(POSITION=P, TEXCOORD_0=U, NORMAL=glatke(P, I))
    # izrez se ravnomjerno rasiri, da koza vrata ne proviri preko ruba; traka oko vrata malo vise od platna ispod nje
    P = m["POSITION"]; ok = np.zeros(len(P), bool)
    for c in np.unique(e):
        z = e == c
        if P[z][:, 1].min() > 1.22 and np.abs(P[z][:, 0]).max() < .16: ok |= z
    o = (P - [0, 0, .012]) * [1, 0, 1]; o /= np.linalg.norm(o, axis=1, keepdims=True) + 1e-9; P = P + o * (S(P[:, 1], 1.27, 1.31) * (1 - S(np.abs(P[:, 0]), .10, .14)) * np.where(ok, .0065, .0040))[:, None]
    m.update(POSITION=P, NORMAL=glatke(P, I)); M = {k: v for k, v in m.items() if k != "I"}; M["I"] = I; M["mat"] = dict(tex="majica", ds=True, r=.9); pise(van, g, {"majica_ljetna": M}, {"majica": Glb(lik).slike["majica"]})


def marama(f, van, boja=(.155, .026, .034)):
    """Seoska marama vezana na potiljku: prati oblik glave i kose, ostavlja celo i lice, pozadi pada u trougao. Vezana je samo za kost glave."""
    g = Glb(f); W = g.svijet(); gl = W["head"]; Q = np.concatenate([m["POSITION"] for n, m in g.M.items() if re.search("body|hair|short|bob|head", n)]).astype(float); Q = Q[Q[:, 1] > gl[1] - .06]; z = np.abs(Q[:, 0]) < .13; Q = Q[z]
    vrh = Q[:, 1].max(); C = np.array([0, vrh - .118, np.median(Q[Q[:, 1] > vrh - .10][:, 2])]); d = Q - C; r = np.linalg.norm(d, axis=1); d /= r[:, None]; k = cKDTree(d); na, nv = 112, 40; A = np.linspace(0, 2 * PI, na + 1); V = np.linspace(0, 1, nv + 1)         # A: 0 je lice, PI potiljak
    pol = np.abs((A + PI) % (2 * PI) - PI); rub = np.interp(pol, [0, .35, .80, 1.20, 1.55, 1.95, 2.45, PI], np.radians([46, 43, 24, 4, -20, -36, -45, -47]))          # dokle marama silazi (ugao iznad sredine glave)
    E = PI / 2 + (rub[None] - PI / 2) * V[:, None]; D = np.stack([np.sin(A)[None] * np.cos(E), np.sin(E), np.cos(A)[None] * np.cos(E)], -1); q = D.reshape(-1, 3); J = k.query_ball_point(q, .17); Rr = np.array([np.percentile(r[j], 97) if len(j) else .11 for j in J]).reshape(E.shape)
    for _ in range(5): Rr = np.maximum(Rr, (np.roll(Rr[:, :-1], 1, 1)[:, :] + np.roll(Rr[:, :-1], -1, 1) + Rr[:, :-1]).repeat(1, 0).__truediv__(3)[:, np.r_[0:na, 0]]); Rr[1:-1] = np.maximum(Rr[1:-1] * .5 + (Rr[:-2] + Rr[2:]) * .25, Rr[1:-1] * .98)
    ivica = np.clip((V - .90) / .10, 0, 1)[:, None]; nab = np.sin(A * 9 + 3 * V[:, None]) * .0022 * V[:, None] ** 2 * np.clip(pol / 1.2, 0, 1) + .0030 * np.sin(E * 26 + 2.2 * np.cos(A * 2)) * np.clip((pol - 1.0) / .8, 0, 1) * V[:, None]          # nabori se skupljaju ka cvoru
    Rr = Rr + .0085 + nab - .0060 * ivica; P = (C + D * Rr[..., None]); P[:, -1] = P[:, 0]; U = np.stack(np.broadcast_arrays(A[None] / (2 * PI) * 6, V[:, None] * 2.6), -1); n = na + 1; T = np.array([t for i in range(nv) for j in range(na) for x in [i * n + j] for t in ([x, x + n, x + 1], [x + 1, x + n, x + n + 1])])
    ih = g.zgl.index("head"); iv = g.zgl.index("neck_01"); osn = dict(mat={}); w = lambda n_, u=0: (lambda D_: (D_.__setitem__((slice(None), ih), 1 - np.asarray(u)), D_.__setitem__((slice(None), iv), np.asarray(u)), D_)[2])(np.zeros((n_, 80)))
    kapa = spakuj(osn, P.reshape(-1, 3), U.reshape(-1, 2), w(P.size // 3), T); O_ = kapa["POSITION"] - C
    if (kapa["NORMAL"] * O_).sum() < 0: T = T[:, ::-1]; kapa = spakuj(osn, P.reshape(-1, 3), U.reshape(-1, 2), w(P.size // 3), T)
    p0 = P[-1, na // 2]; lE = P[int(nv * .62)]; nz, nx = 15, 25; Y = np.linspace(0, 1, nz); X = np.linspace(-1, 1, nx); sir = (1 - Y) ** .8 * .078 + .006; ty = lE[na // 2][1]; Z0 = np.interp(np.linspace(-1, 1, nx), np.linspace(-1, 1, 21), [lE[int(na / 2 + q * na * .16)][2] for q in np.linspace(1, -1, 21)])          # trougao pozadi
    ZZ = np.stack([Z0 - .006 - .010 * y_ * (1 - y_) * 4 + y_ * .030 for y_ in Y]); P2 = np.stack([X[None] * sir[:, None], ty - Y[:, None] * .155 + 0 * X[None], ZZ + .0030 * np.sin(X[None] * 9 + 2 * Y[:, None]) * Y[:, None]], -1); T2 = np.array([t for i in range(nz - 1) for j in range(nx - 1) for x in [i * nx + j] for t in ([x, x + 1, x + nx], [x + 1, x + nx + 1, x + nx])]); U2 = np.stack(np.broadcast_arrays(X[None] * .7 + 3, 1.2 + Y[:, None] * 1.5), -1)
    rep = spakuj(osn, P2.reshape(-1, 3), U2.reshape(-1, 2), w(nz * nx, np.repeat(S(Y, .35, 1) * .7, nx)), T2)
    if rep["NORMAL"][:, 2].mean() > 0: T2 = T2[:, ::-1]; rep = spakuj(osn, P2.reshape(-1, 3), U2.reshape(-1, 2), w(nz * nx, np.repeat(S(Y, .35, 1) * .7, nx)), T2)
    def grudva(c, a, b, h, ug=0, n1=16, n2=10):          # cvor i dva kraja
        t, f_ = np.meshgrid(np.linspace(0, 2 * PI, n1 + 1), np.linspace(0, PI, n2 + 1)); q = np.stack([a * np.sin(f_) * np.cos(t), b * np.cos(f_), h * np.sin(f_) * np.sin(t)], -1).reshape(-1, 3) * (1 + .07 * np.sin(5 * t + 3 * f_)).reshape(-1, 1); q = q @ np.array([[np.cos(ug), np.sin(ug), 0], [-np.sin(ug), np.cos(ug), 0], [0, 0, 1]]) + c; I = np.array([tr for i in range(n2) for j in range(n1) for x in [i * (n1 + 1) + j] for tr in ([x, x + 1, x + n1 + 1], [x + 1, x + n1 + 2, x + n1 + 1])]); m = spakuj(osn, q, np.c_[t.ravel() * .15, f_.ravel() * .2], w(len(q)), I); return m if (m["NORMAL"] * (m["POSITION"] - c)).sum() > 0 else spakuj(osn, q, np.c_[t.ravel() * .15, f_.ravel() * .2], w(len(q)), I[:, ::-1])
    cv = np.array([0, p0[1] + .020, min(p0[2], ZZ[int(nz * .3), nx // 2]) + .003]); M = spoji(kapa, rep, grudva(cv, .017, .013, .012), grudva(cv + [.026, -.030, .002], .010, .032, .005, .55), grudva(cv + [-.026, -.030, .002], .010, .032, .005, -.55))
    N_ = 768; im = np.zeros((N_, N_, 3)) + np.array(boja); y, x = np.mgrid[0:N_, 0:N_] / N_; im *= (1 + .10 * np.sin(x * 2 * PI * 190) * np.sin(y * 2 * PI * 190) + .06 * R.standard_normal((N_, N_)))[..., None]; cv_ = [(.17, .20, .060), (.67, .12, .048), (.42, .45, .062), (.90, .52, .050), (.13, .70, .050), (.63, .80, .062), (.38, .93, .036), (.88, .88, .034)]
    for a, b, v in cv_:                      # sitni cvjetovi i listici
        dx = (x - a + .5) % 1 - .5; dy = (y - b + .5) % 1 - .5; u = np.arctan2(dy, dx); h = np.hypot(dx, dy)
        for q in (.6, 2.7, 4.6): lx = dx - 1.35 * v * np.cos(q); ly = dy - 1.35 * v * np.sin(q); s1 = lx * np.cos(q) + ly * np.sin(q); s2 = -lx * np.sin(q) + ly * np.cos(q); im[(s1 / (.55 * v)) ** 2 + (s2 / (.20 * v)) ** 2 < 1] = [.10, .17, .075]
        im[h < v * (.72 + .28 * np.cos(5 * u))] = [.60, .47, .33]; im[h < v * .30] = [.50, .22, .035]
    T_ = np.clip(im, 0, 1) ** (1 / 2.2) * 255; M["mat"] = dict(tex="marama", ds=True, r=.88); pise(van, g, {"marama": M}, {"marama": jpg(T_, 90)}); print(van, "glava", C.round(3), "poluprecnik", Rr.min().round(3), Rr.max().round(3))


def osnova(f, kap, van):
    """Lik koji nosi mantil: majica i pantalone koje mantil pokriva se izbacuju, da ne provire kroz njega kad se lik savije."""
    import struct
    d = bytearray(open(f, "rb").read()); g, k = Glb(f), Glb(kap); C, V = [], []
    for n, m in k.M.items():
        P, I = m["POSITION"], m["I"]; W = R.dirichlet([1, 1, 1], (len(I), 6)); C.append((W @ P[I]).reshape(-1, 3)); w = np.round(P * 1e4).astype(int); _, inv = np.unique(w, axis=0, return_inverse=True); J = inv.ravel()[I]; E = np.sort(np.r_[J[:, [0, 1]], J[:, [1, 2]], J[:, [2, 0]]], 1); u, c = np.unique(E, axis=0, return_counts=True); rub = np.isin(inv.ravel(), u[c == 1]); V.append((n, P[rub]))
    pojas = [p for n, p in V if n == "mantil_donji"][0][:, 1].max(); kC = cKDTree(np.concatenate(C)); kR = cKDTree(np.concatenate([p[np.abs(p[:, 1] - pojas) > .035] for _, p in V])); of = 28 + struct.unpack("<I", d[12:16])[0]; o = {}
    for x in g.j["meshes"]:
        n = x["name"]
        if not re.search("shirt|pants", n): continue
        m = g.M[n]; P = m["POSITION"]; po = (kC.query(P)[0] < .05) & (kR.query(P)[0] > .016) & (P[:, 1] > pojas - .09) & ~((np.abs(P[:, 0]) < .085) & (P[:, 2] > 0) & (P[:, 1] > pojas + .30)); I = m["I"]; z = po[I].all(1); a = g.j["accessors"][x["primitives"][0]["indices"]]; T = I.copy(); T[z] = I[0, 0]; r = T.reshape(-1).astype(CT[a["componentType"]]).tobytes(); q = of + g.j["bufferViews"][a["bufferView"]].get("byteOffset", 0) + a.get("byteOffset", 0); d[q:q + len(r)] = r; o[n] = f"{z.sum()}/{len(I)}"
    open(van, "wb").write(d); print(van, "skriveno", o)


if __name__ == "__main__":
    S_ = sys.argv[1:]
    if not S_ or "jakna" in S_: jakna("likovi/djevojcica.glb", "likovi/djevojcica-jakna.glb", (.36, .075, .13)); jakna("out/krojenje/kroj-djecak.glb", "likovi/djecak-jakna.glb", (.30, .16, .035), "likovi/djecak.glb")
    if not S_ or "ucenici" in S_: jakna("likovi/ucenica.glb", "likovi/ucenica-jakna.glb", (.16, .20, .30)); jakna("out/krojenje/kroj-ucenik.glb", "likovi/ucenik-jakna.glb", (.060, .085, .070), "likovi/ucenik.glb"); jakna("likovi/mama.glb", "likovi/mama-jakna.glb")
    if not S_ or "komsije" in S_: jakna("likovi/komsinica.glb", "likovi/komsinica-jakna.glb", (.040, .075, .050)); jakna("out/krojenje/kroj-komsija.glb", "likovi/komsija-jakna.glb", (.105, .070, .040), "likovi/komsija.glb")
    if not S_ or "marama" in S_: marama("likovi/baka.glb", "likovi/baka-marama.glb")
    if not S_ or "mantil" in S_:
        mantil("out/krojenje/mantil-doktorica-b.glb", "likovi/doktorica-mantil.glb"); mantil("out/krojenje/mantil-doktor-b.glb", "likovi/doktor-mantil.glb")
        for x in ("doktorica", "doktor"): osnova(f"out/krojenje/mantil-{x}-a.glb", f"likovi/{x}-mantil.glb", f"likovi/{x}.glb")
