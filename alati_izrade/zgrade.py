"""Unutrasnjost stambenih zgrada i prvi stan (dio novo.py). Raspored je u zgrade_plan.py, namjestaj u namjestaj.py. Grupe:
  ulaz_<k>              ulaz sa stepenicama do prvog sprata (ispeceno)
  sprat_<k>             hodnik jednog sprata, isti za sve spratove (ispeceno)
  sprat_<k>_st          stepeniste tog sprata, gore i dolje, sa dijelom susjednih spratova koji se vidi (ispeceno)
  sprat_<k>_br<n>       brojevi stanova i oznaka za n-ti sprat: vidi se samo jedna
  vrata_*, krilo_*, lift_*   dijelovi koji se pokrecu
  ulaz_<k>_sitno, sprat_<k>_sitno   ograde i sitnice bez ispecenog svjetla
"""
import zgrade_plan as ZP
from zgrade_plan import FZ1, FZ2, FZ3, GAZ
SAH = ph("z_sah", "floor_tiles_06", tint=(1.12, 1.08, 1.02)); ZIDA = mat("z_zid_a", tex=f"{PH}/painted_plaster_wall/boja.jpg", nor=f"{PH}/painted_plaster_wall/normala.jpg", rough=.95, jac=.4, tint=(1.34, 1.31, 1.17)); ULA = mat("z_ulje_a", (.34, .43, .36), .34, nor=f"{PH}/painted_plaster_wall/normala.jpg", jac=.35); TRA_ = mat("z_traka_a", (.17, .20, .16), .45)
STA_ = mat("z_step_a", tex="svijet/slike/teraco.jpg", nor=f"{PH}/terrazzo_tiles/normala.jpg", hrap=f"{PH}/terrazzo_tiles/hrapavost.jpg", jac=.15, tint=(1.10, 1.02, .88))
PLOB = mat("z_ploce_b", tex=siva("ploce_svijetle.jpg", "large_floor_tiles_02", 182, .5, .05), nor=f"{PH}/large_floor_tiles_02/normala.jpg", hrap=f"{PH}/large_floor_tiles_02/hrapavost.jpg", jac=.5); ZIDB = mat("z_zid_b", tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.35, tint=(1.04, 1.03, 1.01)); SIVB = mat("z_siva_b", (.40, .42, .44), .8, nor=f"{PH}/white_stucco/normala.jpg", jac=.35); ANT = mat("z_antracit", (.075, .080, .088), .5); LETV = mat("z_letvice", (.45, .30, .18), .55, tex=f"{PH}/kitchen_wood/boja.jpg", nor=f"{PH}/kitchen_wood/normala.jpg", jac=.3, tint=(1.15, .92, .66)); CEL = mat("z_celik", (.58, .59, .60), .32, .9)
ZIDC = mat("z_zid_c", tex=f"{PH}/painted_plaster_wall/boja.jpg", nor=f"{PH}/painted_plaster_wall/normala.jpg", rough=.95, jac=.4, tint=(1.36, 1.36, 1.26)); ULC = mat("z_ulje_c", (.33, .47, .60), .36, nor=f"{PH}/painted_plaster_wall/normala.jpg", jac=.35); TRC = mat("z_traka_c", (.10, .18, .30), .45); CIJ = mat("z_cijev_c", (.16, .22, .30), .5, .2); PLVS = mat("z_plavi_lim", (.16, .30, .46), .45, .15); IZA = mat("z_iza_vrata", (.42, .38, .33), .95)
STILOVI = {"a": dict(pod=SAH, uvp=1.25, zid=ZIDA, dado=ULA, visd=1.48, traka=TRA_, gaz=STA_, celo=STA_, nos=None, laj=BRA, okv=BRA, lamp=lambda v: lampa_kugla(v, .13), sred=0),
           "b": dict(pod=PLOB, uvp=1.8, zid=ZIDB, dado=None, visd=0, traka=None, gaz=PLOB, celo=ANT, nos=ANT, laj=ANT, okv=ANT, lamp=lambda v: lampa_ploca(v, .19), sred=0),
           "c": dict(pod=TER, uvp=1.2, zid=ZIDC, dado=ULC, visd=1.42, traka=TRC, gaz=TER, celo=TER, nos=CRP, laj=CIJ, okv=OKS, lamp=lambda v: lampa_ploca(v, .15), sred=1)}


# ================= brojevi =================
def brojevi(k, P):                          # jedna slika sa svim brojevima stanova i oznakama spratova
    f = f"svijet/slike/brojevi_{k}.jpg"; n = len(P["vrata"]) * P["spratova"]; pz, bo = {"a": ((222, 214, 192), (40, 44, 40)), "b": ((38, 40, 44), (226, 228, 230)), "c": ((206, 200, 184), (30, 48, 78))}[k]; im = Image.new("RGB", (1024, 512), pz); d = ImageDraw.Draw(im); F = slovo(76); F2 = slovo(120 if k == "b" else 84, "Black")
    for i in range(n): x, y = (i % 8) * 128, 128 + (i // 8) * 96; t = str(i + 1); b = d.textbbox((0, 0), t, font=F); d.text((x + 64 - (b[2] + b[0]) / 2, y + 48 - (b[3] + b[1]) / 2), t, font=F, fill=bo); (d.rounded_rectangle((x + 5, y + 5, x + 122, y + 90), 12, outline=bo, width=4) if k != "b" else None)
    for i in range(P["spratova"]): x = i * 256; t = {"a": ("I", "II", "III", "IV")[i] + " SPRAT", "b": str(i + 1), "c": f"SPRAT {i + 1}"}[k]; F3 = slovo(54, "Black") if k == "a" else slovo(50, "Black") if k == "c" else F2; b = d.textbbox((0, 0), t, font=F3); d.text((x + 128 - (b[2] + b[0]) / 2, 64 - (b[3] + b[1]) / 2), t, font=F3, fill=bo); (d.rectangle((x + 5, 5, x + 250, 122), outline=bo, width=5) if k == "a" else None)
    im.save(f, quality=93); m = mat(f"z_brojevi_{k}", rough=.4, tex=f); u = lambda x, y, w, h: [(x / 1024, 1 - (y + h) / 512), ((x + w) / 1024, 1 - (y + h) / 512), ((x + w) / 1024, 1 - y / 512), (x / 1024, 1 - y / 512)]
    return m, lambda i: u((i - 1) % 8 * 128, 128 + (i - 1) // 8 * 96, 128, 96), lambda i: u((i - 1) * 256, 0, 256, 128)


def na_plocu(x, y, z, w, h, zidn, m, uvs, g, od=.004):     # mala ploca na zidu; zidn: "p" prednji (gleda -z), "z" zadnji (+z), "l" (+x), "d" (-x)
    s = {"p": ((-1, 0), (0, -1)), "z": ((1, 0), (0, 1)), "l": ((0, -1), (1, 0)), "d": ((0, 1), (-1, 0))}[zidn]; (ax, az), (nx, nz) = s; q = lambda u, v: (x + ax * u + nx * od, y + v, z + az * u + nz * od); rv([q(-w / 2, -h / 2), q(w / 2, -h / 2), q(w / 2, h / 2), q(-w / 2, h / 2)], (nx, 0, nz), m, g=g, uvs=uvs)


# ================= stepenice =================
def krak_(xa, xb, z0, s, y0, n, R, S, otvoreno=(), g=None):
    """Stepenice od z0 u smjeru s, prvi stepenik je na y0. otvoreno: strane (x, kuda gleda) koje se vide."""
    xm, w = (xa + xb) / 2, xb - xa; L = (n - 1) * GAZ; sof = lambda z: y0 + R * abs(z - z0) / GAZ - .16
    for i in range(n):
        z = z0 + s * i * GAZ; y = y0 + i * R; B(xm, y, z + s * .012, w, R - .034, .024, S["celo"], g, bez=("x-", "x+", "y-", "y+", "z+" if s > 0 else "z-"))
        if i < n - 1: B(xm, y + R - .034, z + s * (GAZ - .02) / 2, w, .034, GAZ + .02, S["gaz"], g, uv=S["uvp"], bez=("x-", "x+") if not otvoreno else ()); (B(xm, y + R - .0335, z + s * .012, w - .02, .035, .045, S["nos"], g, bez=("y-",)) if S["nos"] else None)
    z1 = z0 + s * L; rv([(xa, sof(z0), z0), (xb, sof(z0), z0), (xb, sof(z1), z1), (xa, sof(z1), z1)], (0, -1, 0), S["zid"], 1.2, g)
    for x, k in otvoreno:                   # bocna strana, obraz
        for i in range(n - 1): a, b = z0 + s * i * GAZ, z0 + s * (i + 1) * GAZ; rv([(x, sof(a), a), (x, sof(b), b), (x, y0 + (i + 1) * R - .001, b), (x, y0 + (i + 1) * R - .001, a)], (k, 0, 0), S["zid"], 1.2, g)


def ograda_(k, x, z0, s, y0, n, R, g=None, zidna=0):     # ograda duz jednog kraka; zidna: rukohvat na zidu, broj kaze kuda je zid
    y = lambda z: y0 + R + R * abs(z - z0) / GAZ; L = (n - 1) * GAZ; z1 = z0 + s * L; H = .90; za, zb = z0 - s * .02, z1 - s * .02
    if zidna:
        q = x + zidna * -.07; cijev([(q, y(z0) + H - .05, z0), (q, y(z1) + H - .05, z1)], .020, {"a": ORA, "b": CEL, "c": CRP}[k], g=g); [cijev([(x, y(z) + H - .11, z), (q, y(z) + H - .07, z)], .007, {"a": GVO, "b": CEL, "c": CIJ}[k], g=g) for z in (z0 + s * .25, (z0 + z1) / 2, z1 - s * .25)]; return
    if k == "a":
        for i in range(n - 1):
            for j in (.25, .75): z = z0 + s * (i + j) * GAZ; t = y0 + (i + 1) * R; B(x, t, z, .014, y(z) + H - t, .014, GVO, g); ((B(x, t + .40, z, .040, .040, .014, GVO, g, rz=PI / 4), B(x, t + .33, z, .024, .012, .024, GVO, g), B(x, t + .49, z, .024, .012, .024, GVO, g)) if (2 * i + (j > .5)) % 3 == 1 else None)
        p, q = C(x, y(za) + H, za), C(x, y(zb) + H, zb); d = q - p; o = novo("k", (p + q) / 2, (math.atan2(d.z, d.y), 0, 0), (.058, d.length + .05, .042)); zavrsi(o, ORA, 1, .012, g=g, segm=3)
    elif k == "b":
        P_ = [za + (zb - za) * i / 3 for i in range(4)]
        for z in P_: B(x, y(z) - R - .02, z, .035, H + R, .035, CEL, g)
        for a, b in zip(P_, P_[1:]): a, b = a + s * .04, b - s * .04; rv([(x, y(a) + .04, a), (x, y(b) + .04, b), (x, y(b) + H - .08, b), (x, y(a) + H - .08, a)], (1, 0, 0), mat("staklo_ograda", (.66, .76, .78), .05, prozirno=.22), g="staklo")
        cijev([(x, y(za) + H, za), (x, y(zb) + H, zb)], .021, CEL, g=g)


def stub_(k, x, y, z, h=1.12, g=None):       # stub na pocetku i kraju ograde
    if k == "a": B(x, y, z, .050, h, .050, GVO, g); B(x, y, z, .075, .05, .075, GVO, g); B(x, y + h, z, .075, .018, .075, GVO, g); lopta(x, y + h + .045, z, .036, MES, g=g or None)
    elif k == "b": B(x, y, z, .045, h - .10, .045, CEL, g)


def dado_kosi(x, kuda, z0, z1, y0, y1, S, dolje=.45, g=None):              # uljana boja na zidu prati stepenice
    if not S["dado"]: return
    v = S["visd"]; q = x + kuda * .003; rv([(q, y0 - dolje, z0), (q, y1 - dolje, z1), (q, y1 + v, z1), (q, y0 + v, z0)], (kuda, 0, 0), S["dado"], 1.2, g); rv([(q + kuda * .001, y0 + v, z0), (q + kuda * .001, y1 + v, z1), (q + kuda * .001, y1 + v + .03, z1), (q + kuda * .001, y0 + v + .03, z0)], (kuda, 0, 0), S["traka"], g=g)


def zid2(osa, na, a, b, gl, S, rupe=(), y0=0.0, y1=2.6, g=None, laj=True, dado=True):      # zid sa uljanom bojom do pola i lajsnom; y0 je pod
    if S["dado"] and dado: zid(osa, na, a, b, gl, S["dado"], rupe, y0, y0 + S["visd"], 1.2, g); zid(osa, na, a, b, gl, S["traka"], rupe, y0 + S["visd"], y0 + S["visd"] + .03, 1.2, g); zid(osa, na, a, b, gl, S["zid"], rupe, y0 + S["visd"] + .03, y1, 1.6, g)
    else: zid(osa, na, a, b, gl, S["zid"], rupe, y0, y1, 1.6, g)
    if laj:
        t = a
        for c, d in sorted((r[0] - .06, r[1] + .06) for r in rupe if r[2] - y0 < .05) + [(b, b)]:
            if c - t > .03: s = (t + c) / 2; q = na + gl * .008; (B(s, y0, q, c - t, .10, .016, S["laj"], g) if osa == "z" else B(q, y0, s, .016, .10, c - t, S["laj"], g))
            t = d


def pod_(x0, z0, x1, z1, y, m, uv, g=None, gore=True): rv([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], (0, 1 if gore else -1, 0), m, uv, g)


def prozor_st(k, m, y, zb, w=1.1, h=1.3, g=None):       # prozor na odmoristu, u zadnjem zidu
    a, b = m - w / 2, m + w / 2; z = zb - .14; ok = {"a": BRA, "b": ANT, "c": OKB}[k]; otvor("z", zb, zb - .25, a, b, y, y + h, BIJELI, g=g); [B(u, y, z, .055, h, .06, ok, g) for u in (a + .028, b - .028)]; [B(m, v, z, w, .055, .06, ok, g) for v in (y, y + h - .055)]
    if k == "a": B(m, y, z, .05, h, .05, ok, g); [B(m, y + h * q, z, w, .035, .04, ok, g) for q in (.36, .68)]
    elif k == "c": B(m + .18, y, z, .055, h, .05, ok, g)
    rv([(a, y, z), (b, y, z), (b, y + h, z), (a, y + h, z)], (0, 0, 1), STP, g="staklo"); B(m, y - .03, zb + .04, w + .14, .03, .16, {"a": STA_, "b": BP, "c": TER}[k], g)


# ================= vrata stanova, sanducici, lift =================
def vrata_stana(k, n, i, pravi=True, y0=0.0, g0=None):
    """Okvir i krilo ulaznih vrata stana. pravi=False: ista vrata koja se ne otvaraju, za susjedni sprat."""
    v = VRATA[n]; a, b, na, d = v["a"], v["b"], v["na"], v["deb"]; z_ = v["osa"] == "z"; w = v["ka"]; ul = na + (0 if w > 0 else d); sm = (a + b) / 2; K = lambda u, y, od, su, sy, sw, mm, g=g0, **q: B(*((u, y0 + y, ul - w * od, su, sy, sw) if z_ else (ul - w * od, y0 + y, u, sw, sy, su)), mm, g, **q)      # od: koliko viri u hodnik
    M_ = {"a": (BRA, BRA, MES), "b": (ANT, ANT, CEL), "c": ((OKS, OKS, HR), (BD, BD, HR), (HRA, OKS, MES), (mat("z_vrata_zelena", (.13, .23, .19), .5), OKS, HR))[(i - 1) % 4]}[k]; if_ = {"a": .085, "b": .05, "c": .065}[k]; m, ok, me = M_
    otvor(v["osa"], na + (y0 and 0), na + d, a, b, y0, y0 + 2.05, ok, g=g0)
    for u in (a - if_ / 2, b + if_ / 2): K(u, 0, .010, if_, 2.05 + if_, .024, ok)
    K(sm, 2.05, .010, b - a + 2 * if_, if_, .024, ok); K(sm, 0, -d / 2, b - a, .012, d, STA_ if k != "b" else CEL)
    if k == "a": K(sm, 2.05 + if_, .022, b - a + .26, .04, .05, ok)
    g = "vrata_" + n if pravi else g0; o0 = -.045; sir = b - a - .012; K(sm, .012, o0, sir, 2.03, .046, m, g)
    if k == "a": [[K(sm + e * .205, y, o0 + s_ * .026, .29, h, .012, m, g), K(sm + e * .205, y + .05, o0 + s_ * .034, .19, h - .10, .010, m, g)] for y, h in ((.16, .62), (.90, .94)) for e in (-1, 1) for s_ in (1, -1)]
    elif k == "b": [K(sm, y, o0 + .0235, sir - .01, .010, .003, CEL, g) for y in (.42, .84, 1.26, 1.68)]
    elif (i - 1) % 4 in (0, 3): [K(sm + e * .20, .14, o0 + .025, .27, 1.76, .010, m, g) for e in (-1, 1)]
    else: [K(sm, y, o0 + .025, .62, h, .010, m, g) for y, h in ((.16, .80), (1.06, .82))]
    lj = v["sarka"] == "a"; h = b - .075 if lj else a + .075; e = -1 if lj else 1
    for s_ in (1, -1): q = o0 + s_ * .026; K(h, .94, q, .042, .22, .008, me, g); K(h, 1.045, q + s_ * .022, .016, .016, .04, me, g); K(h + e * .055, 1.045, q + s_ * .042, .125, .018, .016, me, g); K(h, .965, q + s_ * .006, .014, .030, .006, CRP, g)
    K(h, 1.30, o0 + .027, .036, .036, .010, me, g); K(sm, 1.52, o0 + .026, .020, .020, .008, CRP, g); K(sm, 1.512, o0 + .025, .036, .036, .006, me, g)
    if pravi: w0 = ul + w * .045; POKRETNO[g] = C(*((a if lj else b, 0, w0) if z_ else (w0, 0, a if lj else b)))
    if pravi:                               # sta se vidi kad se vrata otvore
        q0, q1 = na + (d if w > 0 else 0), na + (d + 1.1 if w > 0 else -1.1); z0, z1 = sorted((q0, q1)); R = lambda p, nn, mm: rv([(u, y, t) if z_ else (t, y, u) for u, y, t in p], nn if z_ else (nn[2], nn[1], nn[0]), mm, 1.2, g0); a_, b_ = a - .15, b + .15
        R([(a_, 0, z0), (b_, 0, z0), (b_, 0, z1), (a_, 0, z1)], (0, 1, 0), LAM); R([(a_, 2.3, z0), (b_, 2.3, z0), (b_, 2.3, z1), (a_, 2.3, z1)], (0, -1, 0), PLAFON); R([(a_, 0, q1), (b_, 0, q1), (b_, 2.3, q1), (a_, 2.3, q1)], (0, 0, -w), IZA); [R([(u, 0, z0), (u, 0, z1), (u, 2.3, z1), (u, 2.3, z0)], (s_, 0, 0), IZA) for u, s_ in ((a_, 1), (b_, -1))]
        [R([(p, 0, q0), (q, 0, q0), (q, 2.3, q0), (p, 2.3, q0)], (0, 0, w), IZA) for p, q in ((a_, a), (b, b_))]; R([(a, 2.05, q0), (b, 2.05, q0), (b, 2.3, q0), (a, 2.3, q0)], (0, 0, w), IZA)
    # otirac i zvono
    K(sm, .001, .36, .62, .012, .40, {"a": mat("z_otirac1", (.26, .17, .10), 1), "b": mat("z_otirac2", (.10, .10, .11), 1), "c": (mat("z_otirac1", (.26, .17, .10), 1), mat("z_otirac3", (.20, .26, .20), 1))[i % 2]}[k]); K(b + .17 if lj else a - .17, 1.28, .008, .06, .09, .016, BP); K(b + .17 if lj else a - .17, 1.315, .018, .024, .024, .008, me)


def broj_stana(k, n, i, sprat, P, A):
    m, uf, us = A; v = VRATA[n]; w = v["ka"]; z_ = v["osa"] == "z"; ul = v["na"] + (0 if w > 0 else v["deb"]); sm = (v["a"] + v["b"]) / 2; zn = {(1, 1): "p", (1, 0): "d", (-1, 1): "z", (-1, 0): "l"}[(w, int(z_))]; od = -.045 + .037 if k == "a" else -.045 + .034; st = (sprat - 1) * len(P["vrata"]) + i; na_plocu(*((sm, 1.70, ul) if z_ else (ul, 1.70, sm)), .12, .09, zn, m, uf(st), f"sprat_{k}_br{sprat}", od)


def sanducici(k, n, red, x, z, ry, y=.92, w=.36, h=.26, d=.20):             # ledja na zidu; svaka vratanca se otvaraju
    A = BROJ[k]; kol = math.ceil(n / red); mk = {"a": SMR, "b": CEL, "c": PLVS}[k]; mt = {"a": ORA, "b": ANT, "c": PLVS}[k]; W, H_ = kol * w, red * h
    def pravi():
        kutija(0, y - .02, .008, W + .04, H_ + .04, .016, mt, bev=.002); [kutija(-W / 2 + c * w, y - .02, d / 2, .016, H_ + .04, d, mt, bev=.002) for c in range(kol + 1)]; [kutija(0, y + r * h - .008, d / 2, W, .016, d, mt, bev=.002) for r in range(red + 1)]
        if k == "a": kutija(0, y + H_ + .02, d / 2 + .02, W + .12, .035, d + .06, ORA, bev=.008); kutija(0, y - .055, d / 2 + .01, W + .08, .035, d + .04, ORA, bev=.008)
        r_ = random.Random(ord(k))
        for i in range(n):
            c, r = i % kol, red - 1 - i // kol; cx, cy = -W / 2 + (c + .5) * w, y + r * h; g = f"krilo_san_{k}_{i + 1}"; kutija(cx, cy + .012, d - .004, w - .022, h - .026, .014, mk, bev=.003, g=g); kutija(cx, cy + h - .062, d + .0045, w - .10, .020, .004, CRP, bev=0, g=g); kutija(cx, cy + h - .040, d + .010, w - .08, .008, .012, mt if k != "c" else CEL, bev=.002, g=g); valj(cx + w * .36, cy + h * .30, d + .004, .009, .012, MES if k == "a" else HR, rot=(PI / 2, 0, 0), g=g); na_plocu(cx - w * .24, cy + h * .36, d + .003, .085, .064, "z", A[0], A[1](i + 1), g, .001); POKRETNO[g] = C(cx - w / 2 + .012, 0, d - .004)
            for q in range(r_.randrange(0, 4)): B(cx + r_.uniform(-.02, .02), cy + .010 + q * .008, d / 2, .22, .006, .13, r_.choice((STR_, BP, LAN, KNJ[4])), ry=r_.uniform(-.12, .12))
    stavi(pravi, x, z, ry)


def lift_(ime, x, z, ry, k, sprat=False):     # otvor u zidu je 1.00 x 2.10; vrata klize u stranu
    mo = CEL if k == "b" else mat("z_lift_c", (.42, .45, .46), .45, .3); mv = mat("z_lift_vrata", (.54, .55, .56), .30, .85) if k == "b" else mat("z_lift_vrata_c", (.34, .40, .44), .42, .3)
    def pravi():
        [kutija(a * .535, 0, .008, .09, 2.14, .05, mo, bev=.004) for a in (-1, 1)]; kutija(0, 2.10, .008, 1.16, .09, .05, mo, bev=.004); kutija(0, -.02, -.10, 1.0, .022, .24, CEL, bev=0); otvor("z", 0, -.22, -.49, .49, 0, 2.10, mo)
        for s, q in ((-1, "l"), (1, "d")): g = f"lift_{ime}_{q}"; kutija(s * .2475, .004, -.10, .493, 2.09, .035, mv, bev=.002, g=g); kutija(s * .012, .004, -.0815, .010, 2.09, .003, CRP, bev=0, g=g); POKRETNO[g] = C(s * .2475, 0, -.10)
        # kabina
        zz, zk = -.24, -1.55; X = .60; rv([(-X, 0, zz), (X, 0, zz), (X, 0, zk), (-X, 0, zk)], (0, 1, 0), mat("z_lift_pod", (.12, .12, .13), .6)); rv([(-X, 2.2, zz), (X, 2.2, zz), (X, 2.2, zk), (-X, 2.2, zk)], (0, -1, 0), BP); zm = mat("z_lift_zid", (.62, .60, .56), .4, .3) if k == "b" else mat("z_lift_zid_c", (.44, .33, .22), .5)
        rv([(-X, 0, zk), (X, 0, zk), (X, 2.2, zk), (-X, 2.2, zk)], (0, 0, 1), zm); [rv([(s * X, 0, zz), (s * X, 0, zk), (s * X, 2.2, zk), (s * X, 2.2, zz)], (-s, 0, 0), zm) for s in (-1, 1)]; [rv([(p, 0, zz), (q, 0, zz), (q, 2.2, zz), (p, 2.2, zz)], (0, 0, -1), zm) for p, q in ((-X, -.49), (.49, X))]; rv([(-.49, 2.1, zz), (.49, 2.1, zz), (.49, 2.2, zz), (-.49, 2.2, zz)], (0, 0, -1), zm)
        kutija(0, 1.0, zk + .010, .96, 1.0, .012, HR, bev=.002); rv([(-.46, 1.02, zk + .0175), (.46, 1.02, zk + .0175), (.46, 1.98, zk + .0175), (-.46, 1.98, zk + .0175)], (0, 0, 1), OGL); valj(0, .88, zk + .06, .016, 1.0, HR, rot=(0, PI / 2, 0)); kutija(0, 2.185, (zz + zk) / 2, .70, .012, .70, SJAJ, bev=0); kutija(X - .010, .95, -.62, .018, .42, .16, CEL, bev=.002); [valj(X - .022, 1.02 + i * .062, -.62, .016, .010, BP, rot=(0, PI / 2, 0)) for i in range(5)]
        kutija(.70, 1.02, .008, .09, .17, .016, CEL, bev=.003); valj(.70, 1.09, .016, .020, .012, mat("z_dugme", (.92, .86, .70), .4, emit=(1, .66, .30)), rot=(PI / 2, 0, 0)); kutija(0, 2.24, .008, .22, .10, .018, CRP, bev=.003); kutija(0, 2.265, .018, .05, .05, .002, mat("z_dugme", (.92, .86, .70), .4), bev=0)
    stavi(pravi, x, z, ry); return .49


# ================= stvari po ulazu i hodniku =================
def bicikl(boja):                            # duz x ose, tockovi na podu, naslonjen
    r = .33; c1, c2 = (-.50, r), (.50, r)
    for cx, cy in (c1, c2):
        bpy.ops.mesh.primitive_torus_add(major_radius=r - .018, minor_radius=.018, major_segments=40, minor_segments=8, location=C(cx, cy, 0), rotation=(PI / 2, 0, 0)); zavrsi(bpy.context.object, GUM, 1, 0, True); bpy.ops.mesh.primitive_torus_add(major_radius=r - .042, minor_radius=.009, major_segments=40, minor_segments=6, location=C(cx, cy, 0), rotation=(PI / 2, 0, 0)); zavrsi(bpy.context.object, HR, 1, 0, True); valj(cx, cy, 0, .022, .06, HR, rot=(PI / 2, 0, 0))
        for i in range(14): a = i * PI / 7; B(cx + math.cos(a) * r * .46, cy + math.sin(a) * r * .46 - .0012, 0, r * .86, .0024, .0024, HR, rz=-a)
    p, sj, up, vi = (-.06, .30), (-.20, .78), (.33, .84), (.37, .68)
    for a, b, rr in ((c1, p, .010), (c1, sj, .008), (p, sj, .015), (p, vi, .017), (sj, up, .015), (up, vi, .017), (vi, c2, .012)): cijev([(*a, 0), (*b, 0)], rr, boja)
    cijev([(*sj, 0), (-.235, .92, 0)], .012, HR); jastuk(-.25, .915, 0, .27, .06, .15, CRP, naduv=.3); cijev([(*up, 0), (.30, .99, 0)], .012, HR); cijev([(.42, .985, -.27), (.31, .99, -.10), (.31, .99, .10), (.42, .985, .27)], .011, HR); [cijev([(.42, .985, s * .27), (.36, .987, s * .19)], .017, CRP) for s in (-1, 1)]; valj(p[0], p[1], .035, .085, .006, CRM, rot=(PI / 2, 0, 0)); [kutija(p[0] + q * .05, p[1] - .16 * (q > 0) + .15 * (q < 0), q * .10, .09, .02, .08, CRP) for q in (-1, 1)]
    cijev([(-.50, .70, 0), (-.72, .60, 0)], .004, HR); kutija(-.55, .70, 0, .36, .012, .13, CRM, bev=.003); [cijev([(-.50, .33, s * .05), (-.60, .70, s * .06)], .005, CRM) for s in (-1, 1)]


def tabla_plutana(f, w=1.0, h=.7):           # oglasna tabla sa papirima; y= dno
    kutija(0, 0, .010, w, h, .020, SMR, bev=.003); kutija(0, .03, .021, w - .06, h - .06, .003, mat("z_pluta", (.44, .30, .17), .95), bev=0); r = random.Random(8); L = [("KUĆNI RED", (250, 249, 244)), ("Sastanak stanara\nčetvrtak u 19 h", (250, 246, 220)), ("Čišćenje ulaza\nsvake subote", (236, 244, 250)), ("Prodajem bicikl\npitati na II spratu", (252, 236, 226))]
    for i, (t, c) in enumerate(L):
        im = Image.new("RGB", (240, 320), c); d = ImageDraw.Draw(im); y = 26
        for l in t.split("\n"): F = slovo(25); b = d.textbbox((0, 0), l, font=F); d.text((120 - b[2] / 2, y), l, font=F, fill=(40, 42, 50)); y += 34
        for j in range(int((292 - y) / 15)): d.line((26, y + 14 + j * 15, 26 + r.randint(110, 188), y + 14 + j * 15), fill=(150, 152, 158), width=3)
        fi = f"svijet/slike/{f}{i}.jpg"; im.save(fi, quality=90); u = -w / 2 + .15 + i * (w - .24) / 4 + .02; v = h / 2 + r.uniform(-.05, .05); a = r.uniform(-.04, .04); q = lambda x, y: (u + x * math.cos(a) - y * math.sin(a), v + x * math.sin(a) + y * math.cos(a), .0245 + i * .0004); rv([q(-.095, -.127), q(.095, -.127), q(.095, .127), q(-.095, .127)], (0, 0, 1), mat("t_" + f + str(i), rough=.9, tex=fi), uvs=[(0, 0), (1, 0), (1, 1), (0, 1)]); lopta(*q(0, .115)[:2], .029, .007, (CRVN, PLVT, ZELT, ZUTT)[i])


def brojila(n=9):                             # ormaric sa strujomjerima
    kutija(0, 0, .06, .70, .90, .12, mat("z_brojila", (.55, .57, .56), .5, .2), bev=.005); [kutija(a * .172, .02, .124, .335, .86, .010, mat("z_brojila", (.55, .57, .56), .5, .2), bev=.003) for a in (-1, 1)]; kutija(.03, .42, .135, .02, .07, .014, CRP, bev=.002); m = mat("t_struja", rough=.5, tex=natpis("struja.jpg", "OPASNO\nPO ŽIVOT", 200, 140, 34, (30, 30, 30), (240, 200, 40), (30, 30, 30))); rv([(-.26, .55, .1295), (-.08, .55, .1295), (-.08, .676, .1295), (-.26, .676, .1295)], (0, 0, 1), m, uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])


def cipele_stalak(m=None, sj=1):              # nizak stalak za cipele ispred stana
    m = m or SMR; [kutija(a * .28, 0, .13, .018, .36, .24, m, bev=.002) for a in (-1, 1)]; [kutija(0, y, .13, .56, .016, .24, m, bev=.002) for y in (.10, .34)]; r = random.Random(sj); [[kutija(-.19 + i * .13 + e * .0, y, .13, .09, .07, .23, r.choice((CRP, KNJ[1], KNJ[6], BP)), bev=.025) for e in (0,)] for i in range(4) for y in (.116,) if r.random() < .9]


# ================= zgrada =================
def ulaz_zg(k):
    P = ZP.ULAZ[k]; S = STILOVI[k]; s = f"ulaz_{k}"; G[0] = s; (x0, x1), (a, b), zs, zl, zb, D, H, m, u = P["x"], P["sx"], P["zs"], P["zl"], P["zb"], P["dig"], P["H"], P["xm"], P["vrata"]; n = P["n"]; R = D / 2 / n; T = D + 2.6; Y = D / 2; lijevo = a - x0 > .3; q = Lice(FZ1 + .25, 1); sf = {"a": (1.0, 2.35, 2, BRA, .55, .62), "b": (1.0, 2.2, 2, OKT, .85, .45), "c": (1.0, 2.2, 2, OKS, .8, .45)}[k]
    rupa = ulaz(q, s, u, s, "_baci", *sf); istresi(); [bpy.data.objects.remove(o) for o in GRUPE.pop("_baci", [])]; GRUPE.setdefault(f"ulaz_{k}_sitno", []).extend(GRUPE.pop("grad_sitno", [])); otvor("z", FZ1, FZ1 + .09, rupa[0], rupa[1], 0, rupa[3], S["okv"]); [B(x_, 0, FZ1 - .01, .09, rupa[3] + .09, .03, S["okv"]) for x_ in (rupa[0] - .045, rupa[1] + .045)]; B(u, rupa[3], FZ1 - .01, rupa[1] - rupa[0], .09, .03, S["okv"])
    pod_(x0, zb, x1, FZ1 + .10, 0, S["pod"], S["uvp"]); pod_(x0, zs, x1, FZ1, H, PLAFON, 1, gore=False); zid2("z", FZ1, x0, x1, -1, S, [rupa], 0, H); uz = [(x0, a)] if lijevo else [(b, x1)]; hz = k == "b"      # hz: prostor pored stepenica je zatvoren
    # zidovi pored stepenista
    lz, dz = (x0, not lijevo), (x1, lijevo or b >= x1 - .01)
    rl = [(56.4 - .49, 56.4 + .49, 0, 2.10)] if k == "c" else []
    for x, gl, st in ((x0, 1, not lijevo), (x1, -1, lijevo)):
        zid2("x", x, zs, FZ1, gl, S, rl if x == x0 else [], 0, H)
        if st: zid("x", x, zb, zs, gl, S["zid"], (), 0, T, 1.6); dado_kosi(x, gl, *((zs, zl, 0, Y) if gl < 0 else (zl, zs, Y, D)), S, 2.2 if gl > 0 else .4); dado_kosi(x, gl, zl, zb, Y, Y, S, 0); (dado_kosi(x, gl, zs, zs + 1e-3, 0, 0, S) if 0 else None)
        elif not hz: zid2("x", x, zb, zs, gl, S, [], 0, H)
    pr = (m - .55, m + .55, Y + .95, Y + 2.25)
    zid("z", zb, a, b, 1, S["zid"], [pr], 0, T, 1.6)
    if S["dado"]: zid("z", zb + .003, a, b, 1, S["dado"], [pr], Y, Y + S["visd"], 1.2); zid("z", zb + .004, a, b, 1, S["traka"], [pr], Y + S["visd"], Y + S["visd"] + .03)
    prozor_st(k, m, Y + .95, zb)
    if not hz:                              # prolaz pored stepenista do zadnjeg zida
        xa, xb = uz[0]; pod_(xa, zb, xb, zs, H, PLAFON, 1, gore=False); zid2("z", zb, xa, xb, 1, S, [(xa + .30, xa + 1.15, 0, 2.05)] if k == "a" else [], 0, H); xq = a if lijevo else b; g_ = 1 if lijevo else -1; zid("x", xq, zb, zs, g_, S["zid"], (), H, T, 1.6); B(xq - g_ * .06, H - .001, (zb + zs) / 2, .12, D - H, zs - zb, S["zid"], uv=1.6, bez=("x+" if g_ > 0 else "x-",)) if 0 else None
        if k == "a": zid("x", a, zb, zl, 1, S["zid"], (), Y - .19, H, 1.6); dado_kosi(a, 1, zl, zb, Y, Y, S, 0)          # zid odmorista ka prolazu
        if k == "c": zid2("x", a, zb, zs, -1, S, [], 0, H)                       # kod C je stepeniste zatvoreno zidom
        else: zid("x", a, zb, zl, -1, S["zid"], (), 0, H, 1.6); dado_ = zid("x", a - .003, zb, zl, -1, S["dado"], (), 0, S["visd"], 1.2); rv([(m, 0, zl + .001), (a, 0, zl + .001), (a, Y - .19, zl + .001), (m, Y - .19, zl + .001)], (0, 0, 1), S["dado"], 1.2)
    else: xa, xb = uz[0]; zid2("z", zs, xa, xb, 1, S, [(147.0 - .49, 147.0 + .49, 0, 2.10)], 0, H); zid("x", b, zb, zs, -1, S["zid"], (), 0, T, 1.6)
    # kraj prvog sprata koji se vidi odozdo
    zf = zs + 2.1; rv([(a, H, zs), (b, H, zs), (b, D, zs), (a, D, zs)], (0, 0, -1), S["zid"], 1.6); pod_(a, zs, b, zf, D, S["pod"], S["uvp"]); pod_(a, zb, b, zf, T, PLAFON, 1, gore=False); zid2("z", zf, a, b, -1, S, [], D, T); [zid2("x", x, zs, zf, gl, S, [], D, T) for x, gl in ((a, 1), (b, -1))]
    # stepenice
    o = .06; sr = S["sred"]; krak_(m + o, b, zs, -1, 0, n, R, S, () if sr else ((m + o, -1),)); krak_(a, m - o, zl, 1, Y, n, R, S, () if sr else ((m - o, 1),) + (((a, -1),) if k == "a" else ())); B((a + b) / 2, Y - .19, (zb + zl) / 2, b - a, .19, zl - zb, S["zid"], bez=("y+", "z-", "x-", "x+")); pod_(a, zb, b, zl, Y + .0005, S["gaz"], S["uvp"]); (B(m, Y - .033, zl - .01, b - a, .034, .045, S["nos"]) if S["nos"] else None)
    if sr: B(m, 0, (zl + zs) / 2, .12, T, zs - zl, S["zid"], uv=1.6, bez=("y-", "y+")); [dado_kosi(m + e * o, e, zs, zl, *(q_), S, .4) for e, q_ in ((1, (0, Y)), (-1, (D, Y)))]; ograda_(k, m + o, zs, -1, 0, n, R, zidna=-1); ograda_(k, b, zs, -1, 0, n, R, zidna=1); ograda_(k, a, zl, 1, Y, n, R, zidna=-1)
    else:
        sg = f"ulaz_{k}_sitno"; ograda_(k, m + o + .04, zs, -1, 0, n, R, sg); ograda_(k, m - o - .04, zl, 1, Y, n, R, sg); stub_(k, m + o + .04, 0, zs + .06, g=sg); stub_(k, m, Y, zl - .10, 1.22, g=sg); stub_(k, m - o - .04, D, zs + .06, g=sg); ograda_(k, b, zs, -1, 0, n, R, zidna=1)
        rv([(m + o - .001, 0, zs), (m + o - .001, 0, zl), (m + o - .001, Y - .15, zl)], (-1, 0, 0), S["dado"] or S["zid"], 1.2)          # zatvoreno ispod desnog kraka
        if k == "a": ograda_(k, a + .04, zl, 1, Y, n, R, sg); stub_(k, a + .04, Y, zl - .10, 1.22, g=sg)
    if k in "bc":                            # ostava ispod lijevog kraka
        zid2("z", zs, a, m - (o if not sr else 0), 1, S, [(a + .14, a + .94, 0, 2.05)], 0, H); xx = a + .54; B(xx, 0, zs - .04, .80, 2.05, .04, SIVB if k == "b" else ULC); [B(xx + e * .42, 0, zs + .006, .05, 2.09, .02, S["okv"]) for e in (-1, 1)]; B(xx, 2.05, zs + .006, .88, .05, .02, S["okv"]); B(xx + .32, 1.0, zs + .02, .12, .02, .03, CEL); B(xx + .32, .93, zs - .015, .04, .20, .012, CEL)
        if not sr: rv([(m - o, 0, zl), (m - o, 0, zs), (m - o, D - .14, zs), (m - o, Y - .14, zl)], (1, 0, 0), S["zid"], 1.6); B(m - o + .02, 0, zs + .0, .05, H, .02, S["zid"]) if 0 else None
    if k == "a": stub_(k, m + o + .04, 0, zs + .06, g=sg) if 0 else None
    # svjetla
    zx = {"a": ((136.3, 58.6), (135.0, 54.6)), "b": ((145.6, 58.3), (147.4, 56.5), (143.4, 56.3)), "c": ((155.1, 58.4), (153.85, 53.4))}[k]; [stavi(S["lamp"], x, z, 0, H) for x, z in zx]; stavi(S["lamp"], m, (zb + zl) / 2 + .15, 0, T)
    {"a": ulaz_a, "b": ulaz_b, "c": ulaz_c}[k](P, S)


def okacen(t, f, x, y, z, w, h, zn, vel=40, boja=(40, 44, 40), poz=(238, 234, 222), okv=(40, 44, 40), px=512):
    na_plocu(x, y, z, w, h, zn, mat("t_" + f.split(".")[0], rough=.45, tex=natpis(f, t, px, int(px * h / w), vel, boja, poz, okv)), [(0, 0), (1, 0), (1, 1), (0, 1)], None, .012)
    s = {"p": (0, -1), "z": (0, 1), "l": (1, 0), "d": (-1, 0)}[zn]; B(x + s[0] * .005, y - h / 2 - .008, z + s[1] * .005, *((w + .016, h + .016, .010) if s[1] else (.010, h + .016, w + .016)), GVO)


def ulaz_a(P, S):
    sanducici("a", 9, 3, 134.0, 57.45, PI / 2, .93, .50, .24, .20); stavi(tabla_plutana, 134.0, 55.75, PI / 2, "oglas_a", 1.05, .66, y=1.25); stavi(brojila, 138.6, 57.4, -PI / 2, y=1.05); okacen("KUĆNI RED\nMir od 22 do 7 h\nZaključavaj ulaz", "red_a.jpg", 138.6, 1.72, 58.55, .34, .24, "d", 44)
    stavi(bicikl, 136.58, 53.83, PI / 2 - .04, mat("z_bicikl", (.10, .26, .30), .35)); stavi(radijator_, 138.6, 58.7, -PI / 2, .72) if 0 else None; B(136.3, .002, 59.35, 1.7, .014, .75, mat("z_otirac_veliki", (.10, .085, .07), 1))
    x = 134.0 + .725; vz = P["zb"]; B(x, 0, vz - .03, .85, 2.05, .05, BRA); [B(x + e * .45, 0, vz + .01, .08, 2.13, .03, BRA) for e in (-1, 1)]; B(x, 2.05, vz + .01, .82, .08, .03, BRA); [B(x + e * .19, y, vz + .0, .28, h, .014, BRA) for e in (-1, 1) for y, h in ((.15, .70), (.98, .92))]; B(x + .34, 1.02, vz + .035, .12, .018, .016, MES); B(x + .34, .92, vz + .012, .04, .22, .008, MES); okacen("PODRUM", "podrum.jpg", x, 1.62, vz + .006, .26, .08, "z", 80, px=512)
    uvezi("potted_plant_01", 134.42, 0, 59.45, .3, vis=.95); uvezi("vintage_wooden_drawer_01", 134.0 + .25, 0, 54.2, PI / 2, vis=.84) if 0 else None


def ulaz_b(P, S):
    sanducici("b", 20, 4, 142.0, 58.75, PI / 2, .78, .30, .24, .22); lift_("b", 147.0, 55.0, 0, "b"); G[0] = "ulaz_b"
    # drvene letvice na desnom zidu i klupa
    for i in range(64): z = 55.18 + i * .072; B(149.0 - .022, .10, z, .044, 2.62, .034, LETV) if z < 59.75 else None
    B(149.0 - .003, .10, 57.45, .006, 2.62, 4.55, ANT); kutija(148.72, .40, 56.95, .46, .05, 1.90, SMR, bev=.008); [kutija(148.72, 0, z, .40, .40, .05, ANT, bev=.004) for z in (56.15, 57.75)]; jastuk(148.70, .44, 56.95, .44, .05, 1.86, krpa("n_klupa_b", (.40, .42, .44)), naduv=.08)
    uvezi("potted_plant_02", 142.24, 0, 57.42, .2, vis=1.25) if os.path.exists(f"{PH}/potted_plant_02") else None; uvezi("potted_plant_01", 148.62, 0, 59.45, .8, vis=1.05); B(146.6, .002, 59.30, 2.3, .012, .95, mat("z_otirac2", (.10, .10, .11), 1)); okacen("12", "kucni_b.jpg", 144.6 + .75, 1.75, 55.0, .34, .34, "z", 210, (240, 240, 238), (38, 40, 44), None, 320); korean = uvezi("korean_fire_extinguisher_01", 148.85, 0, 55.25, 0, vis=.48)
    B(145.6, 2.885, 57.4, 4.6, .012, .05, SJAJ) if 0 else None


def ulaz_c(P, S):
    sanducici("c", 16, 4, 153.0, 58.60, PI / 2, .72, .34, .25, .20); lift_("c", 153.0, 56.4, PI / 2, "c"); G[0] = "ulaz_c"; stavi(tabla_plutana, 157.3, 56.35, -PI / 2, "oglas_c", 1.25, .80, y=1.18); uvezi("potted_plant_04", 157.10, 0, 58.90, .6, vis=.62); B(155.1, .002, 59.35, 1.7, .012, .8, mat("z_otirac3", (.20, .26, .20), 1))
    stavi(brojila, 153.0, 52.2, PI / 2, y=1.05); stavi(bicikl, 154.42, 52.3, PI / 2 + .04, mat("z_bicikl2", (.44, .10, .08), .35)); uvezi("korean_fire_extinguisher_01", 157.14, 0, 57.55, 0, vis=.48); okacen("ZAKLJUČAVAJTE\nULAZNA VRATA", "zakljucaj_c.jpg", 157.3, 1.72, 58.75, .36, .20, "d", 46, (180, 40, 30), okv=(180, 40, 30))
    [cijev([(153.10 + i * .07, 0, 50.92), (153.10 + i * .07, P["H"], 50.92)], .022, (CIJ, BP, BP)[i]) for i in range(3)]


def hodnik_(k, P, S, y0, pravi, g):           # jedan hodnik; pravi=False je susjedni sprat koji se samo nazire
    (x0, x1), (a, b), zs, V = P["x"], P["sx"], P["zs"], P["vis"]; s = f"sprat_{k}"; r = {q: [] for q in "pzld"}; [r[w].append((c - ZP.SV / 2, c + ZP.SV / 2, y0, y0 + 2.05)) for w, c in P["vrata"]]
    if k in "bc": lx = {"b": 151.3, "c": 167.6}[k]; r["z"].append((lx - .49, lx + .49, y0, y0 + 2.10)) if pravi else None
    pod_(x0, zs, x1, FZ2, y0, S["pod"], S["uvp"], g); pod_(x0, zs, x1, FZ2, y0 + V, PLAFON, 1, g, gore=False); zid2("z", FZ2, x0, x1, -1, S, r["p"], y0, y0 + V, g); zid2("x", x0, zs, FZ2, 1, S, r["l"], y0, y0 + V, g); zid2("x", x1, zs, FZ2, -1, S, r["d"], y0, y0 + V, g)
    for p, q in ((x0, a), (b, x1)): zid2("z", zs, p, q, 1, S, [t for t in r["z"] if p <= t[0] < q], y0, y0 + V, g)
    B((a + b) / 2, y0 + V, zs - .06, b - a, P["dig"] - V, .12, S["zid"], g, uv=1.6) if y0 < 1 else None
    for i, (w, c) in enumerate(P["vrata"], 1): vrata_stana(k, f"{s}_{i}", i, pravi, y0, g)


def sprat_zg(k):
    P = ZP.SPRAT[k]; S = STILOVI[k]; s = f"sprat_{k}"; G[0] = s; (x0, x1), (a, b), zs, zl, zb, D, m, n, V = P["x"], P["sx"], P["zs"], P["zl"], P["zb"], P["dig"], P["xm"], P["n"], P["vis"]; R = D / 2 / n; Y = D / 2; sr = S["sred"]; o = .06; sg = f"sprat_{k}_sitno"
    hodnik_(k, P, S, 0, True, s); st = s + "_st"; [hodnik_(k, P, S, y, False, st) for y in (D, -D)]; G[0] = st; T, D0 = D + V, -D
    pr = [(m - .55, m + .55, q + 1.0, q + 2.2) for q in (Y, -Y)]; zid("z", zb, a, b, 1, S["zid"], pr, D0, T, 1.6); [prozor_st(k, m, q + 1.0, zb, 1.1, 1.2) for q in (Y, -Y)]; pod_(a, zb, b, zs, T, PLAFON, 1, gore=False); pod_(a, zb, b, zs, D0, S["pod"], S["uvp"])
    if S["dado"]: [(zid("z", zb + .003, a, b, 1, S["dado"], pr, q, q + S["visd"], 1.2), zid("z", zb + .004, a, b, 1, S["traka"], pr, q + S["visd"], q + S["visd"] + .03)) for q in (Y, -Y)]
    for x, gl in ((a, 1), (b, -1)):
        zid("x", x, zb, zs, gl, S["zid"], (), D0, T, 1.6)
        for q in (Y, -Y): dado_kosi(x, gl, zl, zb, q, q, S, 0)
        [dado_kosi(x, gl, zs, zl, *q, S, .4) for q in (((0, -Y), (D, Y)) if gl > 0 else ((0, Y), (-D, -Y)))]
        for q in (0, D, -D): B(x + gl * .0, q, zs - .06, .012, V, .12, S["zid"], bez=("z+",)) if 0 else None
    # ivica poda i plafona prema stepenistu
    for q in (0, D): rv([(a, q - (D - V), zs - .121), (b, q - (D - V), zs - .121), (b, q, zs - .121), (a, q, zs - .121)], (0, 0, -1), S["zid"], 1.6); pod_(a, zs - .12, b, zs, q, S["pod"], S["uvp"])
    # cetiri kraka i dva odmorista
    z0 = zs - .0; ot = lambda x, g_: () if sr else ((x, g_),)
    krak_(m + o, b, z0, -1, 0, n, R, S, ot(m + o, -1)); krak_(a, m - o, zl, 1, -Y, n, R, S, ot(m - o, 1)); krak_(a, m - o, zl, 1, Y, n, R, S, ot(m - o, 1)); krak_(m + o, b, z0, -1, -D, n, R, S, ot(m + o, -1))
    for q in (Y, -Y): B((a + b) / 2, q - .19, (zb + zl) / 2, b - a, .19, zl - zb, S["zid"], bez=("y+", "z-", "x-", "x+")); pod_(a, zb, b, zl, q + .0005, S["gaz"], S["uvp"]); (B(m, q - .033, zl - .01, b - a, .034, .045, S["nos"]) if S["nos"] else None)
    if sr:
        B(m, D0, (zl + zs) / 2, .12, T - D0, zs - zl, S["zid"], uv=1.6, bez=("y-", "y+")); [dado_kosi(m + e * o, e, zs, zl, *q, S, .4) for e, q in ((1, (0, Y)), (1, (-D, -Y)), (-1, (0, -Y)), (-1, (D, Y)))]; [ograda_(k, x, z, s_, y, n, R, zidna=w) for x, z, s_, y, w in ((m + o, zs, -1, 0, -1), (b, zs, -1, 0, 1), (a, zl, 1, -Y, -1), (m - o, zl, 1, -Y, 1))]
        B(m, 0, zs + .001, .13, V, .004, S["dado"]) if 0 else None
    else:
        for x, z, s_, y in ((m + o + .04, zs, -1, 0), (m - o - .04, zl, 1, -Y), (m - o - .04, zl, 1, Y), (m + o + .04, zs, -1, -D)): ograda_(k, x, z, s_, y, n, R, sg)
        [stub_(k, m, q, zl - .10, 1.18, g=sg) for q in (Y, -Y)]; [stub_(k, m, q, zs + .05, 1.12, g=sg) for q in (0, D, -D)]; [ograda_(k, x, z, s_, y, n, R, zidna=w) for x, z, s_, y, w in ((b, zs, -1, 0, 1), (a, zl, 1, -Y, -1))]
    vr, gm, zr = f"sprat_{k}_vrh", {"a": GVO, "b": CEL, "c": CRP}[k], zs - .40; yr = R * 2 + .03; nr = round((b - m - .04) / .105)          # resetka ka tavanu, samo na zadnjem spratu
    [B(m + .03 + (b - m - .04) * i / nr, yr, zr, .036 if i in (0, nr) else .016, 2.25 - yr, .036 if i in (0, nr) else .016, gm, vr) for i in range(nr + 1)]; [B((m + b) / 2 + .01, q, zr, b - m - .02, .035, .030, gm, vr) for q in (yr + .02, 1.18, 2.22)]; B(m + .17, 1.10, zr + .030, .055, .065, .022, MES, vr); cijev([(m + .152, 1.16, zr + .03), (m + .152, 1.20, zr + .03), (m + .188, 1.20, zr + .03), (m + .188, 1.16, zr + .03)], .004, CEL, g=vr)
    [stavi(S["lamp"], m, (zb + zl) / 2 + .1, 0, q) for q in (T,)]; stavi(lampa_zidna, m, zb, 0, k, y=Y + 2.38 if k != "c" else Y + 2.32); stavi(lampa_zidna, m, zb, 0, k, y=-Y + 2.38 if k != "c" else -Y + 2.32); [stavi(S["lamp"], m, (zs + FZ2) / 2, 0, V, y=q) for q in (D, -D)]
    G[0] = s; [stavi(S["lamp"], x, (zs + FZ2) / 2, 0, V) for x in {"a": (135.1, 139.9), "b": (148.3, 152.6, 155.8), "c": (163.0, 167.4)}[k]]
    A = BROJ[k]
    for q in range(1, P["spratova"] + 1):
        for i in range(1, len(P["vrata"]) + 1): broj_stana(k, f"{s}_{i}", i, q, P, A)
        zx = {"a": 139.35, "b": 150.05, "c": 163.45}[k]; w = {"a": .40, "b": .56, "c": .46}[k]; na_plocu(zx, 1.75 if k != "b" else 1.70, zs, w, w / 2, "z", A[0], A[2](q), f"{s}_br{q}", .006)
    if k in "bc": lift_("s" + k, {"b": 151.3, "c": 167.6}[k], zs, 0, k); G[0] = s
    # sitnice po hodniku
    if k == "a": uvezi("potted_plant_04", 140.72, 0, 79.72, .5, vis=.75) if 0 else uvezi("potted_plant_01", 135.0, 0, 78.16, .4, vis=.80); stavi(cipele_stalak, 138.72, 80.0, PI); stavi(brojila, 140.2, zs, 0, y=1.0)
    if k == "b": uvezi("potted_plant_02", 152.6, 0, 78.28, .4, vis=1.0); stavi(cipele_stalak, 155.35, 80.0, PI, ANT); uvezi("korean_fire_extinguisher_01", 150.35, 0, 78.16, 0, vis=.48)
    if k == "c": stavi(cipele_stalak, 164.62, 80.0, PI, PLVS, 3); uvezi("potted_plant_04", 165.3, 0, 79.72, .5, vis=.62); uvezi("korean_fire_extinguisher_01", 163.05, 0, 78.16, 0, vis=.48)


def lampa_zidna(k):                           # mala lampa iznad prozora na odmoristu
    if k == "a": kutija(0, 0, .015, .10, .10, .03, MES, bev=.004); lopta(0, .05, .10, .07, mat("n_kugla", (.93, .90, .84), .25, emit=(1, .88, .68)))
    else: kutija(0, 0, .03, .30, .07, .06, SJAJ, bev=.012)


def zgrada_u(k):
    global BROJ
    BROJ = {k: brojevi(k, ZP.SPRAT[k])}; ulaz_zg(k); istresi(); sat("ulaz"); sprat_zg(k); istresi()
    return dict(PECE={f"ulaz_{k}": 2048, f"sprat_{k}": 1024, f"sprat_{k}_st": 1024})


# ================= stan_g1: garsonjera u staroj zgradi =================
def soba2(ime, podm, zidm, vis, rupe=None, uvp=1.2, laj=BD, gore=None, visu=2.1, uvz=1.6, uvd=.8):
    """Prazna soba: pod, plafon, cetiri zida. rupe: {'z0' 'z1' 'x0' 'x1': [(a, b, dno, vrh)]} uz vrata iz plana."""
    G[0] = ime; x0, z0, x1, z1 = SOBE[ime]; pod_(x0, z0, x1, z1, 0, podm, uvp); pod_(x0, z0, x1, z1, vis, PLAFON, 1, gore=False); rupe = rupe or {}
    for w, osa, na, a, b, gl in (("z0", "z", z0, x0, x1, 1), ("z1", "z", z1, x0, x1, -1), ("x0", "x", x0, z0, z1, 1), ("x1", "x", x1, z0, z1, -1)):
        r = [(v["a"], v["b"], 0, 2.05) for v in rupe_(osa, na, a, b)[0]] + list(rupe.get(w, ()))
        if gore: zid(osa, na, a, b, gl, zidm, r, 0, visu, uvd); zid(osa, na, a, b, gl, gore, r, visu, vis, uvz)
        else: zid(osa, na, a, b, gl, zidm, r, 0, vis, uvz)
        t = a
        for c, d in sorted((q[0] - .06, q[1] + .06) for q in r if q[2] < .05) + [(b, b)]:
            if laj and c - t > .03: s = (t + c) / 2; q = na + gl * .007; kutija(*((s, 0, q, c - t, .08, .014) if osa == "z" else (q, 0, s, .014, .08, c - t)), laj, bev=.003)
            t = d


def prozor_stana(a, b, dno, vrh, na, okv=None, stari=True, g=None):       # prozor u prednjem zidu stana (gleda +z)
    okv = okv or BD; otvor("z", na, na + .25, a, b, dno, vrh, BIJELI, g=g); z = na + .15; f = .06; m = (a + b) / 2; [kutija(u, dno, z, f, vrh - dno, .07, okv, g=g, bev=.004) for u in (a + f / 2, b - f / 2)]; [kutija(m, y, z, b - a, f, .07, okv, g=g, bev=.004) for y in (dno, vrh - f)]; kutija(m, dno, z, .075, vrh - dno, .06, okv, g=g, bev=.004)
    if stari: y = dno + (vrh - dno) * .70; kutija(m, y, z, b - a, .055, .06, okv, g=g, bev=.004)
    kutija(m + .05, dno + .50, z - .045, .018, .11, .03, MES if stari else HR, g=g); rv([(a, dno, z), (b, dno, z), (b, vrh, z), (a, vrh, z)], (0, 0, -1), STP, g="staklo"); kutija(m, dno - .035, na - .06, b - a + .16, .035, .24, okv, g=g, bev=.006)
    if stari: [kutija(u, dno - .02, na - .008, .08, vrh - dno + .12, .018, okv, g=g, bev=.003) for u in (a - .04, b + .04)]; kutija(m, vrh, na - .008, b - a + .16, .10, .018, okv, g=g, bev=.003)


def unutrasnja_vrata(n, g0, m=None, ok=None, vrsta="puna", vis=2.05):      # sobna vrata u stanu
    v = VRATA[n]; m = m or BD; ok = ok or m; a, b, na, d = v["a"], v["b"], v["na"], v["deb"]; z_ = v["osa"] == "z"; K = lambda u, y, w, su, sy, sw, mm, **k: kutija(*((u, y, w, su, sy, sw) if z_ else (w, y, u, sw, sy, su)), mm, **k); G[0] = g0; otvor(v["osa"], na, na + d, a, b, 0, vis, ok); sm = (a + b) / 2
    for w in (na - .008, na + d + .008): [K(u, 0, w, .075, vis + .075, .018, ok) for u in (a - .037, b + .037)]; K(sm, vis, w, b - a + .15, .075, .018, ok)
    B(*((sm, 0, na + d / 2) if z_ else (na + d / 2, 0, sm)), *((b - a, .012, d) if z_ else (d, .012, b - a)), SMR); g = "vrata_" + n; w0 = na + d / 2; sir = b - a - .015; K(sm, .014, w0, sir, vis - .02, .040, m, g=g, bev=.003)
    if vrsta == "puna": [K(sm, y, w0 + s * .020, sir - .24, h, .010, m, g=g, bev=.004) for y, h in ((.16, .70), (1.04, .86)) for s in (-1, 1)]
    lj = v["sarka"] == "a"; h = b - .07 if lj else a + .07; ka = -1 if lj else 1
    for s in (-1, 1): K(h, .94, w0 + s * .024, .035, .20, .008, MES, g=g); K(h, 1.03, w0 + s * .045, .015, .015, .04, MES, g=g); K(h + ka * .055, 1.03, w0 + s * .062, .12, .016, .015, MES, g=g, bev=.005)
    POKRETNO[g] = C(*((a if lj else b, 0, w0) if z_ else (w0, 0, a if lj else b)))


def stan_g1():
    V = 2.75; PAR = mat("parket_g1", tex=parket("parket.jpg"), rough=.42, nor=f"{PH}/laminate_floor_02/normala.jpg", jac=.12); ZG = mat("g1_zid", tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.94, jac=.4, tint=(1.02, .98, .90)); ZGZ = mat("g1_zid2", tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.94, jac=.4, tint=(.62, .72, .68)); PLK = mat("g1_plocice", rough=.20, tex=plocice("svijet/slike/plocice_g1.jpg", 6, (.90, .90, .87), .66, 5)); PLG = mat("g1_plocice_zel", rough=.20, tex=plocice("svijet/slike/plocice_g1z.jpg", 4, (.52, .66, .62), .80, 6))
    ot = ZP.G1_OTVOR; soba2("g1_soba", PAR, ZG, V, {"z1": ZP.G1_PROZORI, "z0": [(ot[0], ot[1], 0, ot[2])]}, 1.45); soba2("g1_kuh", SAH, ZG, V, {"z1": [(ot[0], ot[1], 0, ot[2])]}, 1.25); soba2("g1_kup", SAH, PLG, V, {}, 1.25, laj=None, gore=ZG, visu=2.0, uvd=.8)
    # soba
    G[0] = "g1_soba"; x0, z0, x1, z1 = SOBE["g1_soba"]; [prozor_stana(*p, FZ3) for p in ZP.G1_PROZORI]; otvor("z", 95.48, 95.60, ot[0], ot[1], 0, ot[2], BD); [[kutija(u, 0, w, .08, ot[2] + .08, .018, BD, bev=.003) for u in (ot[0] - .04, ot[1] + .04)] + [kutija((ot[0] + ot[1]) / 2, ot[2], w, ot[1] - ot[0] + .16, .08, .018, BD, bev=.003)] for w in (95.61, 95.47)]; B((ot[0] + ot[1]) / 2, 0, 95.54, ot[1] - ot[0], .012, .12, SMR)
    for y, h, d in ((V - .10, .10, .035), (V - .055, .055, .075)): B((x0 + x1) / 2, y, z1 - d / 2, x1 - x0, h, d, BP); B((x0 + x1) / 2, y, z0 + d / 2, x1 - x0, h, d, BP); B(x0 + d / 2, y, (z0 + z1) / 2, d, h, z1 - z0, BP); B(x1 - d / 2, y, (z0 + z1) / 2, d, h, z1 - z0, BP)      # stara lajsna pod plafonom
    stavi(krevet_, 134.50, 97.55, 0, .94, 2.05, ukras=JAS); stavi(nocni, 134.0, 97.29, PI / 2, .40, .40, .50); stavi(lampica, 134.17, 97.26, 0, y=.50); uvezi("alarm_clock_01", 134.24, .50, 97.40, PI / 2 + .3, vis=.09); stavi(ormar_, 134.0, 96.275, PI / 2, 1.35, .60, 2.10, None, "g1_ormar")
    stavi(radni, 139.4, 98.40, -PI / 2, 1.30, .62, .75); stavi(laptop, 139.08, 98.42, -PI / 2 + .06, y=.751); stavi(stona_lampa, 139.20, 98.90, -PI / 2 - .5, y=.751); stavi(lambda: (knjige(-.16, .16, 0, .09, 14)), 139.4, 97.96, -PI / 2, y=.751); uvezi("SchoolChair_01", 138.36, 0, 98.40, PI / 2, vis=.82); valjak(138.98, .751, 98.78, .036, .09, KER, r2=.040, bev=.004); B(138.96, .751, 98.12, .15, .012, .21, KNJ[1], ry=.2)
    stavi(stocic, 137.02, 97.52, 0, .78, .78, .75); [uvezi("painted_wooden_chair_01", 137.02, 0, z, r, vis=.90) for z, r in ((96.86, 0), (98.18, PI))]; uvezi("wooden_bowl_02", 137.02, .75, 97.52, .3, sir=.24); [uvezi(n, 137.02 + a, .775, 97.52 + b, a * 9, sir=s) for n, a, b, s in (("food_apple_01", -.04, .02, .075), ("food_apple_01", .045, -.02, .075), ("lemon", .0, -.055, .07))]
    stavi(polica_, 139.4, 96.45, -PI / 2, 1.38, .30, 1.88); rv([(134.55, .006, 97.0), (136.35, .006, 97.0), (136.35, .006, 99.2), (134.55, .006, 99.2)], (0, 1, 0), krpa("g1_tepih", (.56, .30, .24)), .9); [rv([(134.55 + d, .0075, 97.0 + d), (136.35 - d, .0075, 97.0 + d), (136.35 - d, .0075, 97.06 + d), (134.55 + d, .0075, 97.06 + d)], (0, 1, 0), LAN, .9) for d in (.10,)]; rv([(134.65, .0075, 99.04), (136.25, .0075, 99.04), (136.25, .0075, 99.10), (134.65, .0075, 99.10)], (0, 1, 0), LAN, .9)
    for a, b, c, d in ZP.G1_PROZORI: stavi(radijator_, (a + b) / 2, 100.0, PI, .84, .52, .12); stavi(zavjese, (a + b) / 2, 100.0, PI, b - a, 2.44, y=2.60)
    slika_na_zidu(134.0, 1.62, 98.55, .46, .63, plakat("plakat_brda.jpg", "brda"), PI / 2, HRA); slika_na_zidu(139.4, 1.55, 98.05, .34, .465, plakat("plakat_mapa.jpg", "mapa"), -PI / 2, CRP, .012); slika_na_zidu(139.4, 1.55, 98.52, .34, .465, plakat("plakat_list.jpg", "list"), -PI / 2, CRP, .012); uvezi("wall_clock", 136.0, 1.95, 95.63, 0, vis=.28); stavi(lampa_vis, 136.7, 97.8, 0, V, .19, .55); uvezi("potted_plant_02", 136.72, 0, 99.62, .4, vis=.95); uvezi("potted_plant_04", 137.75, .822, 99.98, .2, vis=.20)
    # kuhinja i predsoblje
    G[0] = "g1_kuh"; stavi(kuhinja_, 137.135, 92.9, 0, 1.83, BD, HRA, True, "g1_kuhinja"); rv([(136.22, .9, 92.904), (138.06, .9, 92.904), (138.06, 1.47, 92.904), (136.22, 1.47, 92.904)], (0, 0, 1), PLK, .8); rv([(136.224, .9, 92.9), (136.224, .9, 93.5), (136.224, 1.47, 93.5), (136.224, 1.47, 92.9)], (1, 0, 0), PLK, .8); stavi(frizider, 136.22, 95.17, PI / 2, 1.70, .58, "g1_frizider"); stavi(cipelarnik, 139.4, 94.90, -PI / 2, .88, .27, .92); stavi(vjesalica, 139.4, 94.90, -PI / 2, .90, y=1.72)
    n = "g1_ulaz"; v = VRATA[n]; ul_ = "g1_kuh"; stan_vrata_iznutra(n, ul_); stavi(lampa_ploca, 137.6, 94.35, 0, V, .16); B(138.75, .002, 93.35, .62, .012, .42, mat("z_otirac1", (.26, .17, .10), 1)); slika_na_zidu(139.4, 1.60, 93.85, .30, .41, plakat("plakat_oblici.jpg", "oblici", 5), -PI / 2, CRP, .012); uvezi("metal_trash_can", 138.17, 0, 95.30, .2, vis=.36) if 0 else None; kutija(139.24, .945, 94.75, .18, .03, .14, KER, bev=.01); lopta(139.24, .98, 94.75, .02, MES)
    # kupatilo
    G[0] = "g1_kup"; unutrasnja_vrata("g1_kup", "g1_kuh"); G[0] = "g1_kup"; stavi(tus_, 134.46, 92.9, 0, .92, .90, "g1_tus"); stavi(lavabo_, 134.0, 94.25, PI / 2, .52, .44); stavi(solja_, 134.0, 95.0, PI / 2); stavi(ves, 135.65, 95.48, PI, "g1_ves"); valj(134.05, .62, 95.32, .052, .10, POS, rot=(0, PI / 2, 0)) if 0 else None; stavi(peskir_na_sipki, 135.60, 92.9, 0, .44, y=1.42); uvezi("wicker_basket_01", 135.80, 0, 93.12, .3, sir=.36); B(135.05, .002, 94.25, .50, .014, .72, krpa("g1_prostirka", (.40, .56, .56))); stavi(lampa_ploca, 135.05, 94.2, 0, V, .15)
    B(135.65, .875, 95.30, .30, .012, .20, BP); [valjak(135.52 + i * .10, .887, 95.33, .034, .20 - .03 * i, m, bev=.006) for i, m in enumerate((PLA, KNJ[4], CRV))]; B(134.9, V - .32, 92.905, .20, .20, .012, BP); [B(134.9, V - .30 + i * .026, 92.915, .16, .008, .01, SIV) for i in range(6)]
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0] and re.match("n_(odj|kaput|prekrivac)", o.data.materials[0].name) and len(o.data.polygons) > 600]:      # odjeca u ormaru je bila sitnije izdijeljena nego lik
        o.data = o.data.copy(); q = o.modifiers.new("d", "DECIMATE"); q.ratio = .16 if "odj" in o.data.materials[0].name else .5; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="d")
    istresi(); return dict(PECE={"g1_soba": 2048, "g1_kuh": 1024, "g1_kup": 1024})


def stan_vrata_iznutra(n, g):                 # ulazna vrata stana gledana iz stana; ista kao u hodniku zgrade A
    v = VRATA[n]; a, b, na, d = v["a"], v["b"], v["na"], v["deb"]; sm = (a + b) / 2; G[0] = g; otvor("z", na, na + d, a, b, 0, 2.05, BRA); w = na + d; [kutija(u, 0, w + .009, .085, 2.135, .022, BRA, bev=.004) for u in (a - .042, b + .042)]; kutija(sm, 2.05, w + .009, b - a + .17, .085, .022, BRA, bev=.004); kutija(sm, 0, na + d / 2, b - a, .014, d, SMR, bev=.002)
    q = "vrata_" + n; w0 = na + d - .045; kutija(sm, .014, w0, b - a - .012, 2.03, .046, BRA, bev=.003, g=q); [kutija(sm + e * .205, y, w0 + s * .026, .29, h, .012, BRA, bev=.004, g=q) for y, h in ((.16, .62), (.90, .94)) for e in (-1, 1) for s in (1, -1)]; h = a + .075
    for s in (-1, 1): kutija(h, .94, w0 + s * .026, .042, .22, .008, MES, g=q); kutija(h, 1.045, w0 + s * .048, .016, .016, .04, MES, g=q); kutija(h + .055, 1.045, w0 + s * .066, .125, .018, .016, MES, g=q, bev=.005)
    kutija(h, 1.30, w0 + .032, .07, .05, .02, MES, g=q); kutija(sm, 1.515, w0 + .026, .034, .034, .008, MES, g=q); kutija(h + .02, 1.62, w0 + .030, .12, .014, .012, MES, g=q); POKRETNO[q] = C(b, 0, w0)
    z = na - 1.0; rv([(a - .4, 0, z), (b + .4, 0, z), (b + .4, 1.48, z), (a - .4, 1.48, z)], (0, 0, 1), ULA, 1.2); rv([(a - .4, 1.48, z), (b + .4, 1.48, z), (b + .4, 2.4, z), (a - .4, 2.4, z)], (0, 0, 1), ZIDA, 1.6); pod_(a - .4, z, b + .4, na, 0, SAH, 1.25)      # dio hodnika koji se vidi kroz otvorena vrata
    [rv([(u, 0, z), (u, 0, na), (u, 2.4, na), (u, 2.4, z)], (s, 0, 0), ULA, 1.2) for u, s in ((a - .4, 1), (b + .4, -1))]; pod_(a - .4, z, b + .4, na, 2.4, PLAFON, 1, gore=False)
