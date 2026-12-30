"""Ulica u gradu (dio novo.py). Raspored je u grad_plan.py. Pravi grupe:
  grad_tlo, grad_sj, grad_ju   kolovoz i trotoar, sjeverne i juzne zgrade (ispeceno svjetlo)
  grad_izl_s, grad_izl_j       izlozi i ulazi iza stakla (ispeceno, sa svojim lampama)
  grad_dalj                    ono sto se vidi na krajevima ulice (ispeceno)
  grad_sitno                   okviri prozora, ograde, klupe, auta: bez ispecenog svjetla
"""
import grad_plan as GR
from grad_plan import ZS, IS, IJ, ZJ
STRANA.update({"alarm_clock_01": 1400, "cardboard_box_01": 900, "wicker_basket_01": 3600, "pot_enamel_01": 2600, "classic_laptop": 1200, "street_lamp_01": 2600, "metal_trash_can": 1500, "potted_plant_04": 5000, "potted_plant_01": 5000, "utility_box_01": 1200, "water_manhole_cover": 500, "standing_chalkboard_01": 900})
LATO = "/usr/share/fonts/truetype/lato/Lato-%s.ttf"
def slovo(v, t="Bold"): return ImageFont.truetype(LATO % t, v) if os.path.exists(LATO % t) else fnt(v)
GP = lambda n, tint, uv=None: mat(n, tex=f"{PH}/painted_plaster_wall/boja.jpg", nor=f"{PH}/painted_plaster_wall/normala.jpg", rough=.95, jac=.8, tint=tint)
GS = lambda n, tint: mat(n, tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=.7, tint=tint)
OKER = GP("g_oker", (1.02, .82, .52)); KREM = GP("g_krem", (1.12, 1.04, .88)); ZUT = GP("g_zuta", (1.16, .98, .62)); ROZA = GP("g_roza", (1.10, .82, .74)); PLAV = GP("g_plava", (.70, .84, .96)); SIVF = GS("g_siva", (.62, .63, .65)); BIJ = GS("g_bijela", (.92, .92, .91)); SMED = GP("g_smedja", (.80, .66, .52)); TAMF = GS("g_tamna", (.26, .27, .29))
UKR = mat("g_ukras", (.80, .78, .73), .85); SOKG = mat("g_sokla", (.30, .29, .28), .9); CIG = ph("g_cigla", "red_brick", tint=(1.0, .92, .88)); CIGS = ph("g_cigla2", "red_brick", tint=(1.25, 1.05, .92)); KAM = ph("g_kamen", "stone_tile_wall", tint=(.98, .95, .90)); PLO = ph("g_ploce", "concrete_pavement_02", tint=(1.12, 1.10, 1.06)); PLO2 = ph("g_ploce2", "concrete_pavers_02", tint=(1.15, 1.10, 1.06)); OBL = ph("g_obloga", "exterior_wall_cladding_02", tint=(1.05, .92, .80)); KRG = ph("g_crijep", "clay_roof_tiles_02"); KRS = ph("g_crijep_sivi", "grey_roof_tiles_02")
OKB = mat("g_okvir_bijeli", (.80, .79, .76), .45); OKT = mat("g_okvir_tamni", (.045, .047, .05), .4, .3); OKS = mat("g_okvir_smedji", (.16, .085, .045), .5); BRA = mat("g_brava", (.10, .052, .028), .45); LIM = mat("g_lim", (.42, .43, .44), .4, .7); GVO = mat("g_gvozdje", (.022, .023, .025), .5, .5); DRK = mat("g_daske_klupa", (.34, .19, .09), .55); TAMA = mat("g_tama", (.012, .012, .013), 1); ODS = mat("odsjaj_staklo", (.035, .055, .070), .06, .35); ODA = mat("odsjaj_auto", (.012, .014, .016), .06, .2)
STG = mat("staklo_ulica", (.50, .58, .62), .03, prozirno=.20); STIZ = mat("staklo_izlog2", (.70, .78, .80), .02, prozirno=.10); PLVT = mat("g_plavo", (.05, .16, .34), .45); CRVN = mat("g_crveno", (.42, .035, .03), .45); ZELT = mat("g_zeleno", (.05, .26, .16), .5); ZUTT = mat("g_zuto", (.72, .50, .05), .5); SVJ = mat("g_svijetlo", (.95, .92, .85), .4, emit=(1, .93, .80)); NARZ = mat("g_narandza", (.70, .20, .03), .6)

# ---- mnogo malih kutija odjednom: jedna mreza po grupi i materijalu
BAT = {}
LICA = {"x-": (0, 4, 7, 3), "x+": (1, 2, 6, 5), "y-": (0, 1, 5, 4), "y+": (3, 7, 6, 2), "z-": (0, 3, 2, 1), "z+": (4, 5, 6, 7)}          # sve strane gledaju napolje, inace se u njih ispece mrak
def B(x, y, z, sx, sy, sz, m, g=None, ry=0, uv=1.0, bez=(), rx=0, rz=0):
    """Kutija: x, z sredina, y dno. bez: strane koje se ne vide."""
    BAT.setdefault((g or G[0], m.name), []).append((x, y + sy / 2, z, sx / 2, sy / 2, sz / 2, ry, rx, rz, uv, tuple(bez)))


def istresi():
    for (g, mn), L in BAT.items():
        V, F_, U = [], [], []
        for x, y, z, a, b, c, ry, rx, rz, uv, bez in L:
            R = Matrix.Rotation(ry, 3, "Y") @ Matrix.Rotation(rx, 3, "X") @ Matrix.Rotation(rz, 3, "Z"); P = [Vector((x, y, z)) + R @ Vector(q) for q in ((-a, -b, -c), (a, -b, -c), (a, b, -c), (-a, b, -c), (-a, -b, c), (a, -b, c), (a, b, c), (-a, b, c))]
            for k, f in LICA.items():
                if k in bez: continue
                q = [P[i] for i in f]; i0 = len(V); V += [C(*p) for p in q]; F_.append((i0, i0 + 1, i0 + 2, i0 + 3)); U += [((p.z, p.y) if k[0] == "x" else (p.x, p.z) if k[0] == "y" else (p.x, p.y)) for p in q]; U[-4:] = [(u / uv, v / uv) for u, v in U[-4:]]
        me = bpy.data.meshes.new("b"); me.from_pydata(V, [], F_); l = me.uv_layers.new(name="UVMap"); l.data.foreach_set("uv", [t for u in U for t in u]); me.materials.append(MAT[mn])
        # strane moraju da gledaju napolje
        o = bpy.data.objects.new("b", me); bpy.context.collection.objects.link(o); u_grupu(o, g)
    BAT.clear()


class Lice:
    """Fasada: u je duz ulice (x), d koliko strci ka ulici. s: +1 sjeverna strana, -1 juzna."""
    def __init__(q, na, s): q.na, q.s = na, s; q.unutra = "z-" if s > 0 else "z+"
    def b(q, u, y, d, su, sy, sd, m, g=None, uv=1.0, sve=False, **k): B(u, y, q.na + q.s * d, su, sy, sd, m, g, uv=uv, bez=() if sve else (q.unutra,), **k)      # d: sredina
    def na_zid(q, u, y, su, sy, deb, m, g=None, uv=1.0, od=0): q.b(u, y, od + deb / 2, su, sy, deb, m, g, uv)
    def ravan(q, a, b, y0, y1, d, m, g=None, uvs=None, uv=1.0):
        z = q.na + q.s * d; p = [(a, y0, z), (b, y0, z), (b, y1, z), (a, y1, z)]; t = [(0, 0), (1, 0), (1, 1), (0, 1)]
        if q.s < 0: p = [p[1], p[0], p[3], p[2]]
        return ravan(p, m, uvs or (t if uvs is not None else None), uv, g)
    def pod(q, a, b, d0, d1, y, m, g=None, uv=1.0, gore=True):
        z0, z1 = sorted((q.na + q.s * d0, q.na + q.s * d1)); p = [(a, y, z1), (b, y, z1), (b, y, z0), (a, y, z0)]; ravan(p if gore else p[::-1], m, uv=uv, g=g)


def sobe_iza_prozora():                     # sta se vidi kroz prozor: zamucene sobe, bez ljudi
    from PIL import ImageFilter
    R = random.Random(5); L = []
    for i, (zd, na, kv) in enumerate((((196, 170, 132), (120, 74, 44), (150, 60, 50)), ((176, 182, 178), (92, 96, 100), (60, 96, 120)), ((206, 188, 150), (70, 48, 34), (180, 140, 60)), ((186, 168, 176), (128, 96, 80), (70, 70, 90)), ((170, 178, 158), (96, 70, 50), (200, 190, 170)), ((150, 140, 134), (60, 52, 48), (120, 130, 140)))):
        im = Image.new("RGB", (256, 320), zd); d = ImageDraw.Draw(im); d.rectangle((0, 0, 256, 46), fill=tuple(min(255, q + 34) for q in zd)); d.rectangle((0, 268, 256, 320), fill=tuple(q // 2 for q in na))
        x = R.randint(10, 120); d.rectangle((x, 118, x + 86, 280), fill=na); [d.line((x, 118 + k * 40, x + 86, 118 + k * 40), fill=tuple(q // 2 for q in na), width=4) for k in range(5)]
        d.rectangle((150, 96, 220, 150), fill=kv, outline=(236, 230, 214), width=6); d.ellipse((96, 20, 164, 60), fill=(255, 246, 214)); d.rectangle((126, 0, 134, 26), fill=(80, 74, 66)); d.rectangle((150, 214, 256, 284), fill=tuple(int(q * .8) for q in kv))
        for k in range(5): d.rectangle((x + 6 + k * 15, 126, x + 16 + k * 15, 156), fill=(R.randint(60, 200), R.randint(50, 160), R.randint(40, 150)))
        im = im.filter(ImageFilter.GaussianBlur(5)); a = np.asarray(im).astype("f4") / 255; yy, xx = np.mgrid[0:320, 0:256]; a *= (.45 + .75 * np.exp(-(((xx - 130) / 120) ** 2 + ((yy - 60) / 190) ** 2)))[..., None]; f = f"svijet/slike/prozor{i}.jpg"; Image.fromarray((np.clip(a, 0, 1) * 255).astype("u1")).save(f, quality=86); L.append(mat(f"prozor_soba{i}", rough=.9, tex=f))
    return L
SOBE_P = sobe_iza_prozora(); ZAVP = mat("g_zavjesa", (.86, .84, .78), .95); ROL = mat("g_roletna", (.70, .68, .62), .8)
R_ = random.Random(21)


def prozor(q, u, y, w, h, stil="stari", okv=None, ukr=None, g=None, venac=0, dub=.17, podjela=2, prag=True):
    """Prozor u rupi u zidu: okvir, staklo, zavjesa i soba iza njega. Vraca rupu."""
    a, b, t = u - w / 2, u + w / 2, y + h; okv = okv or OKB; s = "grad_sitno"; otvor("z", q.na, q.na - q.s * dub, a, b, y, t, ukr or UKR, g=g); d = -dub + .035
    f = .055 if stil == "stari" else .045
    for x in (a + f / 2, b - f / 2): q.b(x, y, d, f, h, .06, okv, s)
    for yy in (y, t - f): q.b(u, yy, d, w, f, .06, okv, s)
    if podjela == 2: q.b(u, y, d, f * 1.1, h, .05, okv, s)
    if podjela == 3: [q.b(a + w * k / 3, y, d, f, h, .05, okv, s) for k in (1, 2)]
    if stil == "stari" and h > 1.5: q.b(u, y + h * .70, d, w, f * .9, .05, okv, s)
    q.ravan(a, b, y, t, d - .01, STG, "staklo"); k = R_.random(); z1 = -dub - .06
    if k < .50: r = w * R_.uniform(.16, .28); [q.ravan(c, e, y, t, z1, ZAVP, s) for c, e in ((a, a + r), (b - r, b))]
    elif k < .62: q.ravan(a, b, y + h * R_.uniform(.35, .7), t, z1, ROL, s)
    elif k < .80: q.ravan(a, b, y, y + h * .45, z1, ZAVP, s)
    dd = -dub - .55; q.ravan(a - .22, b + .22, y - .1, t + .1, dd, SOBE_P[R_.randrange(len(SOBE_P))], s, uvs=())
    for x0, x1 in ((a - .22, a - .02), (b + .02, b + .22)): q.ravan(x0, x1, y - .1, t + .1, -dub - .02, TAMA, s)
    if ukr:                                 # ukras oko prozora
        for x in (a - .07, b + .07): q.na_zid(x, y - .02, .14, h + .04, .035, ukr, g)
        q.na_zid(u, t, w + .28, .15, .04, ukr, g)
        if venac: q.na_zid(u, t + .19, w + .46, .07, .15, ukr, g); q.na_zid(u, t + .14, w + .36, .05, .09, ukr, g)
        q.na_zid(u, y - .09, w + .34, .08, .13, ukr, g)
    elif prag: q.b(u, y - .035, .02, w + .08, .035, .12 + dub, LIM, s)
    return (a, b, y, t)


def balkon(q, u, y, w, dub=1.15, vrsta="sipke", g=None, m=BET, okv=GVO):
    q.na_zid(u, y - .16, w, .16, dub, m, g); H = 1.02; s = "grad_sitno"
    if vrsta == "staklo":
        q.b(u, y + .06, dub - .04, w - .08, H - .12, .012, mat("staklo_balkon", (.62, .72, .76), .05, prozirno=.30), "staklo", sve=True); [q.b(u + e * (w / 2 - .04), y + .06, dub / 2, .012, H - .12, dub - .1, MAT["staklo_balkon"], "staklo", sve=True) for e in (-1, 1)]
        q.b(u, y + H - .05, dub - .04, w, .05, .05, LIM, s, sve=True); [q.b(u + e * (w / 2 - .025), y + H - .05, dub / 2, .05, .05, dub, LIM, s, sve=True) for e in (-1, 1)]
        for k in range(4): q.b(u - w / 2 + .05 + k * (w - .1) / 3, y, dub - .04, .035, H, .035, LIM, s, sve=True)
    elif vrsta == "puna":
        q.b(u, y, dub - .05, w, .95, .10, m, g, sve=True); [q.b(u + e * (w / 2 - .05), y, dub / 2, .10, .95, dub - .1, m, g, sve=True) for e in (-1, 1)]; q.b(u, y + .95, dub - .05, w + .04, .04, .16, LIM, s, sve=True)
    else:
        q.b(u, y + H, dub - .05, w, .045, .055, okv, s, sve=True); q.b(u, y + .08, dub - .05, w, .03, .035, okv, s, sve=True); n = int(w / .115)
        for i in range(n + 1): q.b(u - w / 2 + .02 + i * (w - .04) / n, y, dub - .05, .016, H, .016, okv, s, sve=True)
        for e in (-1, 1): q.b(u + e * (w / 2 - .02), y + H, dub / 2, .045, .045, dub, okv, s, sve=True); [q.b(u + e * (w / 2 - .02), y, .06 + i * .115, .016, H, .016, okv, s, sve=True) for i in range(int(dub / .115))]


def venac(q, a, b, y, g, m=UKR, k=1.0):    # vijenac pod krovom
    for h0, h1, d in ((0, .09, .07), (.09, .22, .13), (.22, .30, .26), (.30, .37, .34)): q.na_zid((a + b) / 2, y + h0 * k, b - a, (h1 - h0) * k, d * k, m, g)


def krov(q, a, b, y, dub, m, g, vis=2.6, streha=.45):
    zf, zs, zz = q.na + q.s * streha, q.na - q.s * dub / 2, q.na - q.s * (dub + streha); y0 = y - .12
    for z0, z1 in ((zf, zs), (zz, zs)):
        p = [(a - .1, y0, z0), (b + .1, y0, z0), (b + .1, y + vis, z1), (a - .1, y + vis, z1)]; n = (C(*p[1]) - C(*p[0])).cross(C(*p[2]) - C(*p[0])); ravan(p if n.z > 0 else p[::-1], m, uv=1.5, g=g)
    B((a + b) / 2, y0 - .10, zf, b - a + .2, .11, .12, LIM, "grad_sitno")                      # oluk
    q.pod(a, b, 0, streha, y0 - .02, UKR, g, gore=False)
    for x in (a, b):                       # zabat
        ravan([(x, y - .3, q.na), (x, y + vis - .05, zs), (x, y - .3, q.na - q.s * dub)], UKR, g=g); ravan([(x, y - .3, q.na - q.s * dub), (x, y + vis - .05, zs), (x, y - .3, q.na)], UKR, g=g)


def oluk(q, x, y): valjak(x, .1, q.na + q.s * .07, .05, y - .1, LIM, seg=10, g="grad_sitno"); [B(x, k, q.na + q.s * .06, .13, .03, .13, LIM, "grad_sitno") for k in (1.2, y * .5, y - .8)]


FONTI = {}
def slova(q, t, u, y, vel, m, deb=.05, d=.05, g="grad_sitno", rez="Black", razmak=1.06):
    """Prava slova na fasadi, sredina u, dno y."""
    if rez not in FONTI: FONTI[rez] = bpy.data.fonts.load(LATO % rez)
    c = bpy.data.curves.new("t", "FONT"); c.body = t; c.font = FONTI[rez]; c.size = vel / .72; c.extrude = deb / 2; c.resolution_u = 3; c.align_x = "CENTER"; c.space_character = razmak; o = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.transform(Matrix.Translation(C(u, y, q.na + q.s * (d + deb / 2))) @ Matrix.Rotation(0 if q.s > 0 else PI, 4, "Z") @ Matrix.Rotation(PI / 2, 4, "X")); me.materials.clear(); me.materials.append(m)
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    me.uv_layers.new(name="UVMap"); o = bpy.data.objects.new("t", me); bpy.context.collection.objects.link(o); u_grupu(o, g)


def izlog(q, a, b, y0, y1, g, gi, podjela=2, okv=OKT, dub=1.35, zadnji=None, podm=None, lampa=True):
    """Izlog: okvir, staklo i plitka osvijetljena kutija iza njega. Vraca rupu; u kutiju se posle stavljaju stvari."""
    s = "grad_sitno"; f = .06; m = zadnji or mat("g_izlog_zid", (.72, .70, .66), .9); pm = podm or mat("g_izlog_pod", (.38, .30, .22), .6); otvor("z", q.na, q.na - q.s * .12, a, b, y0, y1, okv, g=g)
    for x in [a + f / 2, b - f / 2] + [a + (b - a) * k / podjela for k in range(1, podjela)]: q.b(x, y0, -.06, f, y1 - y0, .09, okv, s)
    for y in (y0, y1 - f): q.b((a + b) / 2, y, -.06, b - a, f, .09, okv, s)
    q.ravan(a, b, y0, y1, -.06, STIZ, "staklo"); q.ravan(a, b, y0, y1 + .15, -dub, m, gi); q.pod(a, b, -.12, -dub, y0, pm, gi); q.pod(a, b, -.12, -dub, y1 + .15, BP, gi, gore=False); q.ravan(a, b, y1, y1 + .15, -.12, m, gi) if 0 else None
    z0, z1 = sorted((q.na - q.s * .12, q.na - q.s * dub))
    for x, lev in ((a, 1), (b, 0)): p = [(x, y0, z0), (x, y0, z1), (x, y1 + .15, z1), (x, y1 + .15, z0)]; ravan(p[::-1] if lev else p, m, g=gi)
    if lampa:
        for k in range(max(1, int((b - a) / 1.5))): n = max(1, int((b - a) / 1.5)); q.b(a + (b - a) * (k + .5) / n, y1 + .11, -.45, .34, .03, .10, SVJ, gi, sve=True)
    return (a, b, y0, y1)


def krila_(q, ime, u, sir, vis, krila, staklo, m):       # samo krila vrata; ista prave i lokali.py za vrata gledana iznutra
    d = -.10
    for k in range(krila):
        c = u + (k - (krila - 1) / 2) * sir; gg = f"vrata_{ime}" + ("" if k == 0 else "_2"); lj = k == 0; h0 = vis * staklo; z = q.na + q.s * d
        for x in (c - sir / 2 + .055, c + sir / 2 - .055): B(x, .01, z, .10, vis - .02, .045, m, gg)
        B(c, .01, z, sir - .02, max(.14, vis - h0 - .13), .045, m, gg); B(c, vis - .12, z, sir - .02, .11, .045, m, gg)
        if staklo: B(c, vis - h0 - .12, z, sir - .2, h0, .010, STG, gg); [B(c, vis - h0 - .12 + h0 * j / 3, z, sir - .2, .03, .03, m, gg) for j in ((1, 2) if m in (BRA, OKS) else ())]
        h = c + (sir / 2 - .10) * (1 if lj else -1) * (1 if krila == 1 or True else 1); [B(h, .95, z + e * .05, .025, .30, .025, HR, gg) for e in (-1, 1)]; [B(h, y, z + e * .032, .018, .018, .035, HR, gg) for e in (-1, 1) for y in (.98, 1.20)]
        POKRETNO[gg] = C(c - sir / 2 if lj else c + sir / 2, 0, z)


def ulaz(q, ime, u, g, gi, sir=1.0, vis=2.2, krila=1, okv=BRA, staklo=.7, svjetlarnik=.55, m=None):
    """Vrata na ulici: krilo koje se otvara (grupa vrata_<ime>), okvir, prozorce iznad i mali osvijetljen ulaz iza njih."""
    w = sir * krila; a, b = u - w / 2 - .07, u + w / 2 + .07; t = vis + .07 + (svjetlarnik + .07 if svjetlarnik else 0); s = "grad_sitno"; m = m or okv; otvor("z", q.na, q.na - q.s * .16, a, b, 0, t, okv, g=g); d = -.10
    for x in (a + .035, b - .035): q.b(x, 0, d, .07, t, .10, okv, s)
    q.b(u, vis, d, w + .14, .07, .10, okv, s); q.b(u, t - .07, d, w + .14, .07, .10, okv, s)
    if svjetlarnik: q.ravan(a, b, vis + .07, t - .07, d, STG, "staklo")
    krila_(q, ime, u, sir, vis, krila, staklo, m)
    # mali ulaz iza vrata, dok unutrasnjost ne postoji
    mz = mat("g_ulaz_zid", (.66, .60, .50), .9); dub = 1.9; q.ravan(a - .3, b + .3, 0, t + .1, -dub, mz, gi); q.pod(a - .3, b + .3, -.16, -dub, .001, TER, gi); q.pod(a - .3, b + .3, -.16, -dub, t + .1, BP, gi, gore=False); z0, z1 = sorted((q.na - q.s * .16, q.na - q.s * dub))
    for x, lev in ((a - .3, 1), (b + .3, 0)): p = [(x, 0, z0), (x, 0, z1), (x, t + .1, z1), (x, t + .1, z0)]; ravan(p[::-1] if lev else p, mz, g=gi)
    q.b(u, t + .06, -1.0, .5, .03, .14, SVJ, gi, sve=True); q.ravan(u - .45, u + .45, .02, 2.0, -dub + .02, BRA, gi); return (a, b, 0, t)


def zgrada_(ime, m, g, rupe, na=None, y0=0.0, uv=2.2, dub=11.0, H=None):
    """Zid fasade sa rupama i oni bocni zidovi koji se vide."""
    st, a, b, h, *_r = GR.ZGRADE[ime]; s = 1 if st == "s" else -1; n0 = na if na is not None else (ZS if s > 0 else ZJ); H = H or h
    zid("z", n0, a, b, s, m, rupe, y0, H, uv=uv, g=g); red = sorted([v for v in GR.ZGRADE.items() if v[1][0] == st], key=lambda v: v[1][1])
    for x, lice in ((a, -1), (b, 1)):
        sus = next((v for _, v in red if abs((v[2] if lice < 0 else v[1]) - x) < .01), None); od = sus[3] if sus else 0
        if od < H and not (abs(x - GR.X0) < .1 or abs(x - GR.X1) < .1): z0, z1 = sorted((n0, n0 - s * dub)); zid("x", x, z0, z1, lice, m, (), od, H, uv=uv, g=g)
    z = n0 - s * dub; zid("z", z, a, b, -s, m, (), 0, H, uv=uv, g="grad_dalj"); return Lice(n0, s)


def rustika(q, segm, H, m, g, red=.42):    # prizemlje od krupnih "kamenih" redova
    n = round(H / red); r = H / n
    for a, b in segm: [q.na_zid((a + b) / 2, i * r + .012, b - a, r - .024, .035, m, g, uv=2.2) for i in range(n)]


def ravan_krov(q, a, b, H, g, dub=11.0, par=.55, m=None):
    m = m or UKR; q.na_zid((a + b) / 2, H - .02, b - a, par, .10, m, g); q.b((a + b) / 2, H + par - .02, -.05, b - a + .06, .05, .40, LIM, "grad_sitno", sve=True); z0, z1 = sorted((q.na, q.na - q.s * dub)); ravan([(a, H, z1), (b, H, z1), (b, H, z0), (a, H, z0)], mat("g_krov_ravan", (.28, .28, .28), .95), g="grad_dalj")


# ================= zgrade =================
def z_stara(ime):                           # stara stambena zgrada: rustika dolje, tri sprata, balkoni od gvozdja
    st, a, b, H, _, u0, _t = GR.ZGRADE[ime]; g = G[0]; s = 1 if st == "s" else -1; q = Lice(ZS if s > 0 else ZJ, s); R = []; X = [a + 1.55 + i * (b - a - 3.1) / 5 for i in range(6)]
    R.append(ulaz(q, ime, u0, g, "grad_izl_s", 1.0, 2.35, 2, BRA, .55, .62)); p = [a + 2.2, a + 5.0, b - 5.0, b - 2.2]; R += [prozor(q, x, 1.15, 1.25, 1.75, ukr=UKR, g=g) for x in p]
    for k in range(3):
        y = 4.55 + k * 3.05
        for i, x in enumerate(X):
            if k == 0 and i in (2, 3): continue
            R.append(prozor(q, x, y, 1.10, 1.85, ukr=UKR, g=g, venac=k == 0))
        if k == 0: R.append(prozor(q, u0, 3.92, 1.5, 2.45, ukr=UKR, g=g, venac=1)); balkon(q, u0, 3.90, 3.4, 1.05, g=g, m=UKR); [B(u0 + e * 1.35, 3.35, q.na + q.s * .30, .22, .40, .60, UKR, g, bez=(q.unutra,)) for e in (-1, 1)]
    zgrada_(ime, OKER, g, R); venac(q, a, b, H - .42, g); q.na_zid((a + b) / 2, 3.55, b - a, .16, .08, UKR, g); q.na_zid((a + b) / 2, 3.70, b - a, .06, .14, UKR, g); q.na_zid((a + b) / 2, 7.35, b - a, .10, .05, UKR, g)
    e = sorted([(r[0] - .16, r[1] + .16) for r in R if r[2] < 2]); t = a; seg = []
    for c, d in e + [(b, b)]: seg.append((t, c)) if c - t > .1 else 0; t = d
    rustika(q, seg, 3.5, SMED, g); [[q.na_zid(x, 3.8 + j * .62, .5 if j % 2 else .36, .50, .05, UKR, g) for j in range(14)] for x in (a + .3, b - .3)]; krov(q, a, b, H, 11, KRG, g); [oluk(q, x, H - .5) for x in (a + .08, b - .08)]
    tabla(u0 + 1.55, 1.75, q.na + q.s * .04, .34, .46, natpis_tabla("zvonce.jpg", ["1  2  3", "4  5  6", "7  8"], 340, 460, 80, (40, 40, 42), (196, 190, 176)), 0 if s > 0 else PI, .02)


def natpis_tabla(f, L, w, h, vel, boja, poz, rez="Bold"):
    im = Image.new("RGB", (w, h), poz); d = ImageDraw.Draw(im); F = slovo(vel, rez); y = (h - len(L) * vel * 1.3) / 2
    for t in L: b = d.textbbox((0, 0), t, font=F); d.text(((w - b[2] + b[0]) / 2 - b[0], y), t, font=F, fill=boja); y += vel * 1.3
    im.save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


def z_kafic():
    st, a, b, H, _, u0, t = GR.ZGRADE["kafic"]; g = G[0]; q = Lice(ZS, 1); R = []; gi = "grad_izl_s"; R.append(ulaz(q, "kafic", u0, g, gi, 1.0, 2.25, 1, OKT, .78, .45))
    ZK = mat("g_kafic_zid", (.30, .20, .13), .8)
    for c, d in ((a + .55, u0 - .85), (u0 + .85, b - .55)): R.append(izlog(q, c, d, .55, 2.75, g, gi, 3, zadnji=ZK, podm=HRA, dub=1.9))
    X = [a + 1.5, a + 4.15, b - 4.15, b - 1.5]; R += [prozor(q, x, 4.35, 1.15, 1.65, okv=OKT, ukr=None, g=g, stil="novi") for x in X]; [q.na_zid(x, 6.0, 1.45, .22, .03, UKR, g) for x in X]
    zgrada_("kafic", CIG, g, R, uv=1.6); venac(q, a, b, H - .34, g, UKR, .9); q.na_zid((a + b) / 2, 0, b - a, .0 + .30, .05, SOKG, g) if 0 else None; krov(q, a, b, H, 11, KRS, g, 3.0); [oluk(q, x, H - .4) for x in (a + .1, b - .1)]
    B((a + b) / 2, 2.98, q.na + .09, b - a - .7, .62, .14, OKT, g, bez=("z-",)); slova(q, "KAFE", u0, 3.12, .36, SVJ, .05, .17)
    # tenda preko baste
    TD = mat("g_tenda", rough=.92, tex="svijet/slike/lan.jpg", tint=(.10, .24, .19)); TB = mat("g_tenda2", rough=.92, tex="svijet/slike/lan.jpg", tint=(.94, .90, .80))
    for c, d in ((a + .5, u0 - .7), (u0 + .7, b - .5)):
        n = 10; w = (d - c) / n
        for i in range(n):
            x = c + i * w; p = [(x, 2.92, q.na + .05), (x + w, 2.92, q.na + .05), (x + w, 2.42, q.na + 1.95), (x, 2.42, q.na + 1.95)]; r = [(x, 2.42, q.na + 1.95), (x + w, 2.42, q.na + 1.95), (x + w, 2.20, q.na + 1.96), (x, 2.20, q.na + 1.96)]; mm = TD if i % 2 else TB
            for z in (p, p[::-1], r, r[::-1]): ravan(z, mm, g="grad_sitno")
        [cijev([(x, 2.90, q.na + .04), (x, 2.41, q.na + 1.93)], .013, GVO, g="grad_sitno") for x in (c + .02, d - .02)]
    for x, z in GR.STOLOVI: garnitura(x, z)
    for c in (148.5, 156.55): zardinjera(c, 8.6, 2.7)
    x = 151.75; zz = 8.35; B(x, .0, zz, .62, .02, .5, OKS, "grad_sitno") if 0 else None; uvezi("standing_chalkboard_01", 153.75, 0, 7.05, .35, vis=1.0, g="grad_sitno")
    for i, c in enumerate((a + 1.5, a + 3.4, b - 3.4, b - 1.5)): viseca(c, 2.62, q.na - 1.0, gi)
    for c, d in ((a + .8, a + 4.2), (b - 4.2, b - .8)): B((c + d) / 2, .55, q.na - 1.70, d - c, .92, .30, HRA, gi); [valjak(c + .2 + k * .28, 1.47, q.na - 1.70, .045, .22 + .06 * (k % 3), (ZELT, BRA, CRVN)[k % 3], seg=10, g=gi) for k in range(12)]


def viseca(x, y, z, g): B(x, y, z, .012, .28, .012, CR, g); valjak(x, y - .16, z, .13, .16, GVO, r2=.03, seg=16, g=g); lopta(x, y - .16, z, .05, SVJ, g=g)


def garnitura(x, z):
    g = "grad_sitno"; valjak(x, 0, z, .22, .02, GVO, seg=20, g=g); valjak(x, .02, z, .025, .70, GVO, seg=10, g=g); valjak(x, .715, z, .34, .025, HRA, seg=28, bev=.004, g=g)
    for s in (-1, 1):
        c = x + s * .74; [B(c + i * .19, 0, z + j * .19, .022, .44, .022, GVO, g) for i in (-1, 1) for j in (-1, 1)]; [B(c, .44, z - .17 + k * .085, .42, .018, .07, DRK, g) for k in range(5)]
        [B(c + s * .205, .44, z + j * .19, .022, .42, .022, GVO, g, rz=-s * .10) for j in (-1, 1)]; [B(c + s * (.215 + .008 * k), .60 + k * .09, z, .016, .065, .42, DRK, g) for k in range(3)]
    valjak(x + .08, .74, z - .08, .035, .06, BP, r2=.045, seg=14, g=g); valjak(x - .1, .74, z + .1, .04, .012, STZ if 0 else BP, seg=14, g=g)


def grm(x, y, z, r, sj, g="grad_lisce", h=None):
    """Zbun od listova."""
    rr = random.Random(sj); vs, fs = [], []; h = h or r
    for _ in range(int(420 * r / .5)):
        t = Vector([rr.gauss(0, 1) for _ in range(3)]).normalized() * rr.uniform(.65, 1); c = C(x + t.x * r, y + h * .5 + t.z * h * .5, z + t.y * r); s = rr.uniform(.035, .06); a = Vector([rr.gauss(0, 1) for _ in range(3)]).normalized(); b = a.cross(Vector([rr.gauss(0, 1) for _ in range(3)])).normalized(); i = len(vs); vs += [c - a * s - b * s * .6, c + a * s - b * s * .6, c + a * s + b * s * .6, c - a * s + b * s * .6]; fs.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new("lisce"); me.from_pydata(vs, [], fs); u = me.uv_layers.new(name="UVMap"); u.data.foreach_set("uv", [t for _ in fs for t in (0, 0, 1, 0, 1, 1, 0, 1)]); o = bpy.data.objects.new("lisce", me); bpy.context.collection.objects.link(o); me.materials.append(LIS); u_grupu(o, g)


def zardinjera(x, z, d): g = "grad_sitno"; B(x, 0, z, d, .46, .30, OBLT, g); B(x, .40, z, d - .06, .03, .24, ZEM, g); [grm(x - d / 2 + .25 + i * .42, .40, z, .20, int(x * 10) + i, h=.42) for i in range(int(d / .42))]
OBLT = mat("g_zardinjera", rough=.7, tex=f"{PH}/kitchen_wood/boja.jpg", tint=(.42, .30, .20))


def z_banka():
    st, a, b, H, _, u0, t = GR.ZGRADE["banka"]; g = G[0]; q = Lice(ZS, 1); gi = "grad_izl_s"; R = [ulaz(q, "banka", u0, g, gi, 1.0, 2.5, 2, OKT, .85, .75)]
    for x in (a + 2.1, a + 4.35, b - 4.35): R.append(prozor(q, x, .95, 1.35, 2.45, "novi", OKT, UKR, g))
    X = [a + 1.7 + i * (b - a - 3.4) / 4 for i in range(5)]
    for k in range(2): R += [prozor(q, x, 4.95 + k * 3.0, 1.25, 1.95, "novi", OKT, UKR, g, venac=k == 0) for x in X]
    zgrada_("banka", KAM, g, R, uv=1.9); q.na_zid((a + b) / 2, 0, b - a, .55, .07, SOKG, g) if 0 else None
    for x in (a + .45, u0 - 1.62, u0 + 1.62, b - .45): q.na_zid(x, 0, .62, 4.0, .16, UKR, g); q.na_zid(x, 0, .78, .32, .22, SOKG, g); q.na_zid(x, 3.78, .78, .22, .24, UKR, g)
    B((a + b) / 2, 4.0, q.na + .16, b - a, .52, .32, UKR, g, bez=("z-",)); B((a + b) / 2, 4.52, q.na + .22, b - a + .0, .10, .44, UKR, g, bez=("z-",)); slova(q, "BANKA", u0, 4.10, .32, PLVT, .05, .33); venac(q, a, b, H - .42, g); ravan_krov(q, a, b, H, g, par=.5)
    # bankomat
    x = GR.BANKOMAT; B(x, .0, q.na + .14, .84, 2.15, .28, PLVT, g, bez=("z-",)); B(x, 1.02, q.na + .285, .60, .72, .02, OKT, "grad_sitno"); q.ravan(x - .18, x + .18, 1.36, 1.63, .306, mat("ekran_bankomat", rough=.3, tex=natpis_tabla("bankomat.jpg", ["DOBAR DAN", "Ubacite karticu"], 480, 360, 48, (240, 246, 252), (18, 74, 138))), "grad_sitno", uvs=[]); B(x - .08, 1.07, q.na + .33, .24, .02, .12, LIM, "grad_sitno", rx=.35)
    [B(x - .17 + i * .055, 1.095 - .0 + (.035 * (1 - j)) * .5, q.na + .30 + j * .035, .042, .012, .026, BP, "grad_sitno", rx=.35) for i in range(4) for j in range(3)]; B(x + .19, 1.16, q.na + .30, .13, .03, .03, SVJ, "grad_sitno"); slova(q, "BANKOMAT", x, 1.88, .12, BP, .015, .285)


def z_klasik():                             # prvi fakultet: stubovi, zabat, visoki prozori
    st, a, b, H, _, u0, t = GR.ZGRADE["fakultet1"]; g = G[0]; na = 4.25; q = Lice(na, 1); gi = "grad_izl_s"; R = [ulaz(q, "fakultet1", u0, g, gi, 1.05, 2.6, 2, BRA, .6, .9)]; p0, p1 = u0 - 5.4, u0 + 5.4
    X = [a + 1.4, a + 4.0, u0 - 3.7, u0 - 1.9 - .15, u0 + 1.9 + .15, u0 + 3.7, b - 4.0, b - 1.4]
    for x in X: R.append(prozor(q, x, 1.0, 1.25, 2.3, ukr=UKR, g=g)); R.append(prozor(q, x, 4.75, 1.25, 2.35, ukr=UKR, g=g, venac=1)); R.append(prozor(q, x, 8.45, 1.25, 1.85, ukr=UKR, g=g))
    R.append(prozor(q, u0, 4.75, 1.35, 2.35, ukr=UKR, g=g, venac=1)); R.append(prozor(q, u0, 8.45, 1.35, 1.85, ukr=UKR, g=g)); zgrada_("fakultet1", ZUT, g, R, na=na)
    e = sorted([(r[0] - .16, r[1] + .16) for r in R if r[2] < 2]); t = a; seg = []
    for c, d in e + [(b, b)]: seg.append((t, c)) if c - t > .1 else 0; t = d
    rustika(q, seg, 3.85, KREM, g, .48); q.na_zid((a + b) / 2, 3.9, b - a, .20, .10, UKR, g); q.na_zid((a + b) / 2, 7.75, b - a, .12, .06, UKR, g); venac(q, a, b, H - .42, g, k=1.1); krov(q, a, b, H, 12, KRG, g, 2.9); [oluk(q, x, H - .5) for x in (a + .1, b - .1)]
    # trijem: cetiri stuba, greda sa imenom i trougao iznad
    zz = 5.65; dub = 2.0
    for x in (183.2, 185.1, 190.9, 192.8):
        B(x, 0, zz, .78, .24, .78, UKR, g); valjak(x, .24, zz, .33, .10, UKR, seg=28, g=g); valjak(x, .34, zz, .275, 6.0, UKR, r2=.225, seg=28, g=g); valjak(x, 6.34, zz, .235, .10, UKR, r2=.31, seg=28, g=g); B(x, 6.44, zz, .70, .14, .70, UKR, g)
        q.na_zid(x, 0, .5, 6.58, .08, UKR, g)
    w = p1 - p0; B(u0, 6.58, na + dub / 2 + .02, w, .95, dub + .04, UKR, g, bez=("z-",)); B(u0, 7.53, na + dub / 2 + .10, w + .3, .10, dub + .3, UKR, g, bez=("z-",)); y = 7.63; zf = na + dub + .04
    for zp, r in ((zf, 1), (na + .3, 0)): p = [(p0 + .1, y, zp), (p1 - .1, y, zp), (u0, y + 1.65, zp)]; ravan(p if r else p[::-1], UKR, g=g)
    for e in (-1, 1):
        L = math.hypot(5.55, 1.72); an = math.atan2(1.72, 5.55); x = u0 + e * 2.72; B(x, y + .80, na + dub / 2 + .10, L, .13, dub + .36, UKR, g, rz=-e * an); p = [(u0, y + 1.80, na + .1), (u0, y + 1.80, zf + .22), (u0 + e * 5.6, y + .06, zf + .22), (u0 + e * 5.6, y + .06, na + .1)]; ravan(p if e > 0 else p[::-1], KRG, uv=1.5, g=g)
    q2 = Lice(zf, 1); q2.ravan(u0 - 4.9, u0 + 4.9, 6.72, 7.40, .02, mat("natpis_fakultet1", rough=.7, tex=natpis_fak("fakultet1.jpg", "FAKULTET")), "grad_sitno", uvs=()); q2.na_zid(u0, y + .45, .86, .86, .06, KREM, g) if 0 else None; valjak(u0, y + .30, zf - .02, .40, .06, KREM, seg=36, rot=(PI / 2, 0, 0), g=g); valjak(u0, y + .30, zf + .02, .33, .04, OKT, seg=36, rot=(PI / 2, 0, 0), g="grad_sitno") if 0 else None
    pl = PLO; q.pod(a, b, 0, ZS - na, .002, pl, "grad_tlo", uv=2.0); [viseca(x, 6.3, 5.3, "grad_sitno") for x in ()]


def natpis_fak(f, t, boja=(58, 50, 40), poz=(214, 208, 194)):
    im = Image.new("RGB", (2048, 142), poz); d = ImageDraw.Draw(im); F = slovo(96, "Black"); b = d.textbbox((0, 0), t, font=F); d.text(((2048 - b[2]) / 2, 12), t, font=F, fill=boja); im.save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


def z_blok(ime):                            # studentski dom: red malih prozora, plave ploce
    st, a, b, H, _, u0, t = GR.ZGRADE[ime]; g = G[0]; s = 1 if st == "s" else -1; q = Lice(ZS if s > 0 else ZJ, s); gi = "grad_izl_s" if s > 0 else "grad_izl_j"; R = [ulaz(q, ime, u0, g, gi, 1.0, 2.2, 2, OKT, .85, .45)]
    for x in (a + 2.0, a + 4.4, b - 4.4, b - 2.0): R.append(prozor(q, x, 1.0, 1.7, 1.6, "novi", OKB, None, g, podjela=2))
    n = 6; X = [a + (b - a) * (i + .5) / n for i in range(n)]; P1, P2 = GS("g_panel_plavi", (.36, .52, .66)), GS("g_panel_svijetli", (.80, .82, .82))
    for k in range(4):
        y = 4.15 + k * 2.9
        for i, x in enumerate(X): R.append(prozor(q, x, y, 1.45, 1.5, "novi", OKB, None, g)); q.na_zid(x, y - .95, 1.45, .88, .03, P1 if (i + k) % 3 else P2, g)
        q.na_zid((a + b) / 2, y - 1.10, b - a, .12, .06, UKR, g)
    zgrada_(ime, BIJ, g, R); ravan_krov(q, a, b, H, g); B(u0, 2.95, q.na + q.s * .75, 4.6, .16, 1.5, UKR, g, bez=(q.unutra,)); [valjak(u0 + e * 2.05, 0, q.na + q.s * 1.35, .06, 2.95, LIM, seg=14, g="grad_sitno") for e in (-1, 1)] if 0 else None
    slova(q, t, u0, 3.22, .34, PLVT, .05, .62 + .5) if 0 else slova(q, t, u0, 3.16, .30, PLVT, .05, 1.40); [B(x, H + .5, q.na - q.s * 1.5, .06, 1.6, .06, LIM, "grad_sitno") for x in (a + 2, b - 3)]


def police_izlog(q, a, b, y0, gi, sj):
    for x in np.arange(a + .55, b - .4, 1.05):
        for y in (y0, y0 + .42, y0 + .84): roba(float(x), y + .02, q.na - q.s * 1.12, .98, .30, 0 if q.s > 0 else PI, sj + int(x * 7) + int(y * 10), .26); q.b(float(x), y, -1.12, 1.0, .02, .34, BP, gi, sve=True)


def z_market():
    global ROBA
    ROBA = [mat(f"roba{i}", rough=.45, tex=etikete(f"roba{i}.jpg", 11 + i)) for i in range(11)]
    st, a, b, H, _, u0, t = GR.ZGRADE["market"]; g = G[0]; q = Lice(ZS, 1); gi = "grad_izl_s"; R = [ulaz(q, "market", u0, g, gi, 1.0, 2.35, 2, OKT, .88, .40)]
    for c, d in ((a + .5, a + 3.7), (a + 3.9, u0 - 1.35), (u0 + 1.35, b - .4)): R.append(izlog(q, c, d, .35, 2.85, g, gi, 2 if d - c > 2.4 else 1))
    G[0] = gi; [police_izlog(q, c, d, .37, gi, 300 + i * 40) for i, (c, d) in enumerate(((a + .5, a + 3.7), (a + 3.9, u0 - 1.35)))]; G[0] = g
    zgrada_("market", BIJ, g, R); ravan_krov(q, a, b, H, g, par=.35); B((a + b) / 2, 3.35, q.na + .14, b - a - .3, 1.25, .28, CRVN, g, bez=("z-",)); slova(q, "MARKET", a + 4.3, 3.62, .68, SVJ, .06, .29); [B(x, H, 2.0, 1.1, .9, .8, LIM, "grad_sitno") for x in (a + 3, b - 3)]
    tabla(b - .95 + .55 - .28, 1.75, q.na, .42, .60, natpis_tabla("radno2.jpg", ["RADNO VREME", "07 - 22", "nedelja", "08 - 15"], 420, 600, 54, (250, 250, 248), (150, 30, 28)), 0, .015) if 0 else None
    for i, x in enumerate((a + 1.3, a + 2.5)): B(x, .0, q.na + .45, .55, .50, .40, DAP, "grad_sitno"); [lopta(x - .18 + (k % 4) * .12, .54, q.na + .32 + (k // 4) * .12, .055, (CRVN, NARZ)[i], g="grad_sitno") for k in range(12)]


def z_nova(ime):                            # nova stambena zgrada: veliki balkoni sa staklom, drvena obloga
    st, a, b, H, _, u0, _t = GR.ZGRADE[ime]; g = G[0]; s = 1 if st == "s" else -1; q = Lice(ZS if s > 0 else ZJ, s); gi = "grad_izl_s" if s > 0 else "grad_izl_j"; R = [ulaz(q, ime, u0, g, gi, 1.0, 2.35, 2, OKT, .88, .5)]
    for x in (a + 2.1, a + 5.0, b - 5.0, b - 2.1): R.append(prozor(q, x, .9, 2.1, 1.8, "novi", OKT, None, g))
    for k in range(4):
        y = 3.55 + k * 3.0
        for x, w in ((a + 3.35, 4.6), (b - 3.35, 4.6)): R.append(prozor(q, x - 1.15, y + .02, 1.9, 2.25, "novi", OKT, None, g, prag=False)); R.append(prozor(q, x + 1.25, y + .75, 1.6, 1.5, "novi", OKT, None, g)); balkon(q, x, y, w, 1.35, "staklo", g, UKR)
        R.append(prozor(q, u0, y + .55, 1.5, 1.9, "novi", OKT, None, g))
        q.na_zid(u0, y - .35, 2.5, .80, .04, OBL, g, uv=1.6); [q.na_zid(u0 + e * 1.0, y + .45, .5, 2.2, .04, OBL, g, uv=1.6) for e in (-1, 1)]
    zgrada_(ime, BIJ, g, R); ravan_krov(q, a, b, H, g, m=TAMF); q.na_zid((a + b) / 2, 0, b - a, .0 + .02, .02, SOKG, g) if 0 else None; e = sorted([(r[0], r[1]) for r in R if r[2] < 2]); t = a
    for c, d in e + [(b, b)]: q.na_zid((t + c) / 2, 0, c - t, 3.05, .05, TAMF, g, uv=2.2) if c - t > .1 else 0; t = d
    B(u0, 2.98, q.na + q.s * .6, 3.2, .14, 1.2, OKT, g, bez=(q.unutra,)); q.b(u0, 2.955, .6, .5, .025, .3, SVJ, "grad_sitno", sve=True); slova(q, "12", u0 - 1.35, 2.3, .26, LIM, .03, .06)


def z_staklo():                             # poslovna zgrada: staklena fasada
    st, a, b, H, _, u0, t = GR.ZGRADE["poslovna"]; g = G[0]; q = Lice(ZJ, -1); gi = "grad_izl_j"; R = [ulaz(q, "poslovna", u0, g, gi, 1.1, 2.5, 2, OKT, .9, .6)]
    for c, d in ((a + .5, u0 - 1.6), (u0 + 1.6, b - .5)): R.append(izlog(q, c, d, .30, 3.2, g, gi, 3, zadnji=mat("g_lobi", (.60, .60, .58), .8), podm=TER, dub=2.2))
    zgrada_("poslovna", TAMF, g, R, H=3.95); q.na_zid((a + b) / 2, 3.60, b - a, .35, .12, LIM, g)
    zid("x", a, ZJ, ZJ + 11, -1, TAMF, (), 0, H, g=g) if 0 else None; n = 9; w = (b - a) / n
    for k in range(3):
        y = 3.95 + k * 3.35
        for i in range(n):
            x = a + (i + .5) * w; q.ravan(x - w / 2, x + w / 2, y, y + .75, -.02, mat("odsjaj_ploca", (.10, .13, .15), .12, .3), g); r = R_.random(); q.ravan(x - w / 2, x + w / 2, y + .75, y + 3.35, -.02, ODS, g)
            if r < .45: q.ravan(x - w / 2 + .06, x + w / 2 - .06, y + .95, y + 3.1, .0, mat(f"staklo_kanc{int(r * 6)}", (.8, .86, .88), .05, prozirno=.05), "staklo") if 0 else None
    for i in range(n + 1): q.b(a + min(max(i * w, .035), b - a - .035), 3.95, .04, .07, H - 3.95, .12, LIM, "grad_sitno")
    for k in range(3): [q.b((a + b) / 2, 3.95 + k * 3.35 + e, .03, b - a, .06, .09, LIM, "grad_sitno") for e in (0, .75)]
    ravan_krov(q, a, b, H, g, m=TAMF); [zid("x", x, ZJ, ZJ + 11, l, TAMF, (), y0, H, g=g) for x, l, y0 in ((b, 1, 9.9),)]
    B(u0, 3.05, q.na - .9, 4.4, .16, 1.8, OKT, g, bez=(q.unutra,)); [q.b(u0 + e * 1.0, 3.025, .9, .3, .025, .3, SVJ, "grad_sitno", sve=True) for e in (-1, 1)]; slova(q, t, u0, 3.25, .30, SVJ, .05, 1.70)
    for c in (a + 1.3, b - 1.3): uvezi("potted_plant_04", c, .30, ZJ + 1.1, .4, vis=1.35, g=gi)
    for c in (a + 3.2, b - 3.2): fotelja(c, .30, ZJ + 1.25, PI, TAMF, gi)


def fotelja(x, y, z, ry, m, g): si, co = math.sin(ry), math.cos(ry); P = lambda u, v: (x + co * u + si * v, z - si * u + co * v); jastuk(x, y + .16, z, .74, .26, .74, m, ry=ry, g=g); a, b = P(0, -.36); jastuk(a, y + .16, b, .80, .66, .18, m, ry=ry, g=g); [jastuk(*(lambda p: (p[0], y + .12, p[1]))(P(e * .40, 0)), .15, .48, .76, m, ry=ry, g=g) for e in (-1, 1)]; [valjak(*(lambda p: (p[0], y, p[1]))(P(e * .32, f * .30)), .018, .16, LIM, seg=8, g=g) for e in (-1, 1) for f in (-1, 1)]


def z_radnja(ime, m, boja, sp, sadrzaj, okv=OKT, stari=False, tenda=None, u_izlog=None):
    """Uska zgrada: radnja u prizemlju, stanovi iznad."""
    st, a, b, H, _, u0, t = GR.ZGRADE[ime]; g = G[0]; q = Lice(ZJ, -1); gi = "grad_izl_j"; R = [ulaz(q, ime, u0, g, gi, 1.0, 2.3, 1, okv, .85, .45)]; I = []
    for c, d in ((a + .45, u0 - .85), (u0 + .85, b - .45)):
        if d - c > .9: R.append(izlog(q, c, d, .32, 2.80, g, gi, max(1, int((d - c) / 2.0)), okv, 1.7)); I.append((c, d))
    n = max(2, int((b - a) / 2.7)); X = [a + (b - a) * (i + .5) / n for i in range(n)]; r = (H - 4.1 - .5) / sp
    for k in range(sp):
        for x in X: R.append(prozor(q, x, 4.55 + k * r, 1.15 if stari else 1.7, 1.75 if stari else 1.45, "stari" if stari else "novi", OKB if stari else okv, UKR if stari else None, g, venac=stari and k == 0))
    zgrada_(ime, m, g, R); venac(q, a, b, H - .40, g) if stari else ravan_krov(q, a, b, H, g); krov(q, a, b, H, 11, KRG, g) if stari else None; [oluk(q, x, H - .5) for x in ((a + .09,) if stari else ())]
    B((a + b) / 2, 3.12, q.na - .08, b - a - .24, .72, .16, boja, g, bez=(q.unutra,)); slova(q, t, (a + b) / 2, 3.32, .34, SVJ, .05, .17); q.na_zid((a + b) / 2, 3.86, b - a, .10, .12, UKR, g); sadrzaj(q, I, gi)


def u_namestaj(q, I, gi):
    G0 = G[0]; G[0] = gi; T1 = mat("g_sofa1", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.20, .36, .38)); T2 = mat("g_sofa2", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.72, .46, .18))
    (a, b), (c, d) = I; x = (a + b) / 2; z = ZJ + 1.05; y = .33; ravan([(a + .3, y + .004, z + .55), (b - .3, y + .004, z + .55), (b - .3, y + .004, z - .8), (a + .3, y + .004, z - .8)], TEP, uv=.6)
    [jastuk(x + e * .52, y + .20, z, 1.02, .24, .78, T1, ry=PI, g=gi) for e in (-1, 1)]; jastuk(x, y + .16, z + .36, 2.2, .66, .20, T1, g=gi); [jastuk(x + e * 1.12, y + .12, z, .18, .50, .84, T1, g=gi) for e in (-1, 1)]; [valjak(x + e * .95, y, z + f * .3, .022, .16, HRA, seg=8) for e in (-1, 1) for f in (-1, 1)]; jastuk(x - .6, y + .44, z + .16, .42, .40, .14, T2, rx=.25, g=gi)
    valjak(b - .42, y, z + .2, .15, .02, GVO, seg=20); valjak(b - .42, y, z + .2, .012, 1.45, GVO, seg=8); valjak(b - .42, y + 1.32, z + .2, .20, .26, mat("abazur", (.82, .74, .58), .9, emit=(1, .82, .55)), r2=.14, seg=24)
    fotelja(c + .75, y, z, PI * .9, T2, gi); valjak((c + d) / 2 + .35, y + .42, z - .25, .34, .025, HRA, seg=28); valjak((c + d) / 2 + .35, y, z - .25, .03, .42, GVO, seg=10); uvezi("potted_plant_01", (c + d) / 2 + .35, y + .445, z - .25, 0, vis=.42, g=gi); B(d - .5, y, z + .25, .8, 1.75, .32, HRA, gi); [B(d - .5, y + .10 + k * .42, z + .20, .72, .36, .30, mat("g_polica_u", (.62, .54, .44), .8), gi) for k in range(4)]; [B(d - .75 + k * .09, y + .12 + .42, z + .05, .06, .22 + .02 * (k % 3), .16, (PLVT, CRVN, ZELT, NARZ, OKT)[k % 5], gi) for k in range(6)]; G[0] = G0


def lutka(x, y, z, m, m2, g, sj=0):         # krojacka lutka sa odjecom
    P = [(.115, .0), (.125, .10), (.150, .20), (.145, .30), (.118, .42), (.135, .55), (.160, .66), (.150, .76), (.075, .84), (.045, .88), (.045, .95)]; y0 = y + .78; valjak(x, y, z, .16, .02, GVO, seg=22, g=g); valjak(x, y, z, .014, .80, GVO, seg=8, g=g)
    for (r0, h0), (r1, h1) in zip(P, P[1:]): o = valjak(x, y0 + h0, z, r0, h1 - h0, m if h0 < .76 else BP, r2=r1, seg=24, g=g); [setattr(v, "co", Vector((v.co.x, v.co.y * .72, v.co.z))) for v in o.data.vertices]
    if m2: [setattr(v, "co", Vector((v.co.x, v.co.y * .8, v.co.z))) for v in valjak(x, y0 - .52, z, .24, .56, m2, r2=.120, seg=26, g=g).data.vertices]; valjak(x, y0 + .86, z, .055, .015, BRA, seg=16, g=g)


def u_moda(q, I, gi):
    S = [mat(f"g_odjeca{i}", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=t) for i, t in enumerate(((.62, .12, .14), (.12, .20, .36), (.86, .80, .68), (.20, .36, .28), (.70, .50, .16)))]; z = ZJ + .85; y = .33
    a, b = I[0]; [lutka(a + .7 + i * .95, y, z + .12 * (i % 2), S[i % 5], S[(i + 1) % 5] if i % 2 == 0 else None, gi) for i in range(int((b - a - .6) / .95))]
    x = b - .9; B(x, y + 1.42, z + .45, 1.3, .025, .025, LIM, gi); [B(x + e * .64, y, z + .45, .025, 1.44, .025, LIM, gi) for e in (-1, 1)]; [jastuk(x - .52 + k * .13, y + .62, z + .45, .05, .78, .42, S[k % 5], g=gi) for k in range(9)]


def u_tehnika(q, I, gi):
    y = .33; z = ZJ + 1.25; a, b = I[-1]; SL = []
    for i, (p, c) in enumerate((((24, 70, 130), (240, 170, 70)), ((140, 40, 60), (250, 220, 120)), ((20, 110, 100), (230, 240, 250)))):
        yy, xx = np.mgrid[0:144, 0:256]; k = (np.sin(xx / 34 + i) * 18 + yy) / 160; im = np.array(p) * (1 - k[..., None]) + np.array(c) * k[..., None]; f = f"svijet/slike/ekran_izlog{i}.jpg"; Image.fromarray(np.clip(im, 0, 255).astype("u1")).save(f, quality=88); SL.append(mat(f"ekran_izlog{i}", rough=.25, tex=f))
    for i, (x, w, yy) in enumerate(((a + .95, 1.35, 1.30), (a + 2.55, 1.35, 1.30), (a + 4.1, 1.1, 1.36))):
        if x + w / 2 > b - .1: continue
        B(x, yy, z, w, w * .58, .05, CR, gi); q.ravan(x - w / 2 + .02, x + w / 2 - .02, yy + .03, yy + w * .58 - .02, -(z - ZJ) + .027, SL[i % 3], "grad_sitno", uvs=()); B(x, yy - .12, z, .3, .12, .10, CR, gi)
    B((a + b) / 2, y, z - .05, b - a - .3, .80, .55, BP, gi); G0 = G[0]; [uvezi("classic_laptop", a + .7 + k * 1.15, y + .80, z - .15, PI, sir=.36, g=gi) for k in range(int((b - a - .6) / 1.15))]; [B(a + .3 + k * .34, y + .80, z - .28, .075, .15, .012, CR, gi, rx=.3) for k in range(int((b - a - .5) / .34)) if k % 3]; G[0] = G0


def z_bijela():
    st, a, b, H, _, u0, t = GR.ZGRADE["ambulanta"]; g = G[0]; q = Lice(ZJ, -1); gi = "grad_izl_j"; R = [ulaz(q, "ambulanta", u0, g, gi, 1.05, 2.3, 2, OKB, .85, .45)]
    for x in (a + 1.7, a + 4.0, b - 4.0, b - 1.7): R.append(prozor(q, x, 1.05, 1.6, 1.55, "novi", OKB, None, g))
    for x in (a + 1.7, a + 4.0, u0, b - 4.0, b - 1.7): R.append(prozor(q, x, 4.35, 1.6, 1.55, "novi", OKB, None, g))
    zgrada_("ambulanta", BIJ, g, R); ravan_krov(q, a, b, H, g); q.na_zid((a + b) / 2, 3.42, b - a, .30, .04, ZELT, g); B(u0, 2.98, q.na - .85, 4.2, .15, 1.7, UKR, g, bez=(q.unutra,)); [valjak(u0 + e * 1.9, 0, q.na - 1.55, .05, 2.98, LIM, seg=14, g="grad_sitno") for e in (-1, 1)]; slova(q, t, u0 + .3, 3.18, .26, ZELT, .04, 1.62)
    x = a + 4.95 - 3.4; [q.na_zid(u0 - 1.92, 3.17 + h, w, v, .05, ZELT, "grad_sitno", od=1.62) for w, v, h in ((.30, .10, .10), (.10, .30, 0))]


def z_cigla():                              # drugi fakultet: cigla, visoki uski prozori
    st, a, b, H, _, u0, t = GR.ZGRADE["fakultet2"]; g = G[0]; q = Lice(ZJ, -1); gi = "grad_izl_j"; R = [ulaz(q, "fakultet2", u0, g, gi, 1.05, 2.6, 2, OKT, .88, .8)]; X = [a + 1.35 + i * 1.75 for i in range(3)]; X += [2 * u0 - x for x in X]
    for x in X: R.append(prozor(q, x, .8, 1.15, 2.7, "novi", OKT, None, g, dub=.28)); [R.append(prozor(q, x, 4.75 + k * 3.3, 1.15, 2.35, "novi", OKT, None, g, dub=.28)) for k in range(2)]
    [R.append(prozor(q, u0, 4.75 + k * 3.3, 3.0, 2.35, "novi", OKT, None, g, dub=.28, podjela=3)) for k in range(2)]
    zgrada_("fakultet2", CIG, g, R, uv=1.6); ravan_krov(q, a, b, H, g, par=.6); [q.na_zid((a + b) / 2, y, b - a, .22, .05, UKR, g) for y in (4.05, 7.60, 10.85)]; [q.na_zid(u0 + e * 2.05, 0, .45, H, .18, UKR, g) for e in (-1, 1)]
    B(u0, 3.70, q.na - .8, 5.2, .75, 1.6, UKR, g, bez=(q.unutra,)); Lice(ZJ - 1.6, -1).ravan(u0 - 2.5, u0 + 2.5, 3.90, 4.25, .012, mat("natpis_fakultet2", rough=.7, tex=natpis_fak("fakultet2.jpg", "FAKULTET")), "grad_sitno", uvs=()); [q.b(u0 + e * 1.2, 3.675, .8, .3, .025, .3, SVJ, "grad_sitno", sve=True) for e in (-1, 1)]


def z_loge(ime):                            # starija visespratnica sa lodjama
    st, a, b, H, _, u0, _t = GR.ZGRADE[ime]; g = G[0]; s = 1 if st == "s" else -1; q = Lice(ZS if s > 0 else ZJ, s); gi = "grad_izl_s" if s > 0 else "grad_izl_j"; R = [ulaz(q, ime, u0, g, gi, 1.0, 2.2, 2, OKS, .8, .45)]; NAR = GS("g_loga", (.74, .40, .24))
    for x in (a + 1.7, a + 4.3, b - 4.3, b - 1.7): R.append(prozor(q, x, 1.05, 1.5, 1.45, "novi", OKB, None, g))
    for k in range(4):
        y = 3.55 + k * 2.75
        for e in (-1, 1): x = u0 + e * 4.3; R.append(prozor(q, x - .95, y + .02, .95, 2.15, "novi", OKB, None, g, podjela=1, prag=False)); R.append(prozor(q, x + .55, y + .80, 1.6, 1.37, "novi", OKB, None, g)); balkon(q, x, y, 4.4, 1.25, "puna", g, NAR); [q.b(x + f * 2.15, y, .62, .10, 2.75, 1.25, UKR, g, sve=True) for f in (-1, 1)]
        R.append(prozor(q, u0, y + .7, 1.2, 1.3, "novi", OKB, None, g))
        if k % 2 == 0: uvezi("exterior_aircon_unit", u0 + 1.35, y + .2, q.na + q.s * .28, 0 if s > 0 else PI, sir=.85, g="grad_sitno") if 0 else B(u0 + 1.32, y + .25, q.na + q.s * .18, .78, .55, .30, BP, "grad_sitno")
    zgrada_(ime, SIVF, g, R); ravan_krov(q, a, b, H, g); B(u0, 2.80, q.na + q.s * .6, 3.2, .14, 1.2, UKR, g, bez=(q.unutra,)); slova(q, "9", u0 - 1.3, 2.2, .26, LIM, .03, .05)


# ================= ono sto stoji na ulici =================
def klupa_ul(x, z, ry):
    g = "grad_sitno"; r = math.radians(ry); si, co = math.sin(r), math.cos(r); P = lambda u, v: (x + co * u + si * v, z - si * u + co * v)
    for i in range(5): a, b = P(0, -.18 + i * .09); B(a, .425, b, 1.70, .03, .072, DRK, g, ry=r)
    for i in range(3): a, b = P(0, -.245 - .022 * i); B(a, .56 + i * .11, b, 1.70, .085, .026, DRK, g, ry=r)
    for e in (-.68, .68):
        for v in (-.16, .16): a, b = P(e, v); B(a, 0, b, .05, .42, .05, GVO, g, ry=r)
        a, b = P(e, 0); B(a, .39, b, .05, .035, .42, GVO, g, ry=r); a, b = P(e, -.265); B(a, .39, b, .05, .50, .03, GVO, g, ry=r); a, b = P(e * 1.18, .0); B(a, .62, b, .05, .03, .40, GVO, g, ry=r); a, b = P(e * 1.18, .16); B(a, .0, b, .04, .62, .04, GVO, g, ry=r)


def kanta(x, z): g = "grad_sitno"; valjak(x, .06, z, .20, .74, GVO, r2=.22, seg=24, g=g); valjak(x, .80, z, .23, .04, LIM, seg=24, g=g); valjak(x, .0, z, .12, .06, GVO, seg=16, g=g); [B(x + .205 * math.sin(k * PI / 8), .12, z + .205 * math.cos(k * PI / 8), .04, .60, .012, DRK, g, ry=k * PI / 8) for k in range(16)]


def lampa_ul(x, z, s): uvezi("street_lamp_01", x, 0, z, PI / 2, vis=4.6, g="grad_sitno")


def znak_x(x, y, z, v, m):                  # ploca znaka sa obje strane, gleda duz ulice
    for e in (-1, 1): d = e * .0165; p = [(x + d, y, z + e * v / 2), (x + d, y, z - e * v / 2), (x + d, y + v, z - e * v / 2), (x + d, y + v, z + e * v / 2)]; ravan(p, m, [(0, 0), (1, 0), (1, 1), (0, 1)], g="grad_sitno")


def stajaliste():
    a, b, c, d = GR.STAJALISTE; g = "grad_sitno"; ST = mat("staklo_stajaliste", (.68, .78, .80), .04, prozirno=.16)
    for x in (a + .04, (a + c) / 2, c - .04): B(x, 0, b + .05, .07, 2.35, .07, OKT, g)
    for x in (a + .04, c - .04): B(x, 0, d - .3, .07, 2.35, .07, OKT, g); B(x, .25, (b + d) / 2 - .1, .012, 1.9, d - b - .5, ST, "staklo")
    B((a + c) / 2, 2.35, (b + d) / 2, c - a + .3, .10, d - b + .3, OKT, g); B((a + c) / 2, 2.33, (b + d) / 2, c - a - .3, .02, .16, SVJ, g); [B(a + (c - a) * (k + .5) / 2, .25, b + .05, (c - a) / 2 - .12, 1.95, .012, ST, "staklo") for k in range(2)]
    [B(a + 1.95, .44, b + .20 + k * .10, 2.9, .03, .08, DRK, g) for k in range(4)]; [B(a + .7 + k * 1.25, 0, b + .35, .05, .44, .34, OKT, g) for k in range(3)]
    im = Image.new("RGB", (600, 860), (246, 246, 242)); D = ImageDraw.Draw(im); D.rectangle((0, 0, 600, 120), fill=(20, 84, 150)); D.text((40, 28), "RED VOŽNJE", font=slovo(58, "Black"), fill=(255, 255, 255)); D.text((40, 150), "Autobus za selo", font=slovo(42), fill=(30, 30, 34)); F = slovo(38, "Medium")
    for i, v in enumerate(("06:10", "07:40", "10:15", "12:30", "14:20", "16:45", "18:30", "21:05")): D.text((60 + (i % 2) * 270, 240 + (i // 2) * 90), v, font=F, fill=(40, 40, 46)); D.line((40, 300 + (i // 2) * 90, 560, 300 + (i // 2) * 90), fill=(200, 200, 200), width=2)
    D.text((40, 700), "Nedeljom vozi svaki drugi", font=slovo(32, "Regular"), fill=(120, 40, 40)); im.save("svijet/slike/red_voznje.jpg", quality=92); B(c - .55, .95, b + .075, .62, .90, .02, mat("t_red_voznje", (.9, .9, .9), .4), g); Lice(b + .086, 1).ravan(c - .84, c - .26, .97, 1.83, 0, mat("t_red_voznje2", rough=.4, tex="svijet/slike/red_voznje.jpg"), g, uvs=())
    x, z = c + .75, IS - .35; valjak(x, 0, z, .035, 2.75, LIM, seg=12, g=g); BUS = natpis_tabla("bus.jpg", ["BUS"], 400, 400, 150, (255, 255, 255), (20, 84, 150), "Black"); B(x, 2.25, z, .03, .52, .52, LIM, g); znak_x(x, 2.27, z, .48, mat("t_bus", rough=.4, tex=BUS))


def oglasna():
    x, z = GR.OGLASI; g = "grad_sitno"; [B(x + e * 1.02, 0, z, .09, 2.15, .09, OKS, g) for e in (-1, 1)]; B(x, .85, z, 1.96, 1.20, .06, OKS, g); B(x, 2.10, z, 2.4, .05, .42, OKS, g); im = Image.new("RGB", (1500, 920), (150, 112, 70)); D = ImageDraw.Draw(im); r = random.Random(3)
    for _ in range(26000): a, b = r.randrange(1500), r.randrange(920); k = r.randrange(-22, 22); D.point((a, b), fill=(150 + k, 112 + k, 70 + k))
    L = [("IZDAJE SE", ["Garsonjera kod", "fakulteta,", "nameštena.", "32.000 din"], (252, 250, 240)), ("TRAŽI SE", ["Konobar u kafeu,", "može student.", "Popodnevna", "smena."], (250, 236, 170)), ("CIMER", ["Tražim cimera,", "dvosoban stan,", "mirna zgrada."], (214, 234, 246)), ("ČASOVI", ["Matematika i", "fizika, za", "srednjoškolce."], (252, 250, 246)), ("PRODAJE SE", ["Stan, 38 m²,", "drugi sprat,", "uknjižen."], (238, 246, 222)), ("MAGACIN", ["Radnici na", "dan. Isplata", "istog dana."], (252, 226, 206)), ("KNJIGE", ["Polovni", "udžbenici za", "prvu godinu."], (250, 250, 250)), ("SOBA", ["Kod gazdarice,", "grejanje i voda", "u ceni."], (246, 232, 240))]
    for i, (n, T, p) in enumerate(L):
        a, b = 50 + (i % 4) * 362 + r.randrange(-14, 14), 44 + (i // 4) * 432 + r.randrange(-12, 12); c = Image.new("RGBA", (320, 390), (*p, 255)); d = ImageDraw.Draw(c); d.text((22, 20), n, font=slovo(44, "Black"), fill=(150, 30, 28) if i % 2 else (24, 60, 110)); [d.text((22, 92 + k * 46), t, font=slovo(34, "Medium"), fill=(40, 40, 44)) for k, t in enumerate(T)]; [d.line((k * 32, 330, k * 32, 390), fill=(150, 150, 150), width=2) for k in range(1, 10)]; d.line((0, 330, 320, 330), fill=(170, 170, 170), width=2); c = c.rotate(r.uniform(-3, 3), expand=True, resample=Image.BICUBIC); im.paste(c, (a, b), c); D.ellipse((a + 160, b + 8, a + 178, b + 26), fill=(190, 30, 30))
    im.save("svijet/slike/oglasi.jpg", quality=92); Lice(z + .031, 1).ravan(x - .95, x + .95, .88, 2.02, 0, mat("t_oglasi", rough=.8, tex="svijet/slike/oglasi.jpg"), g, uvs=())


AUTO_D = {}
def parkirano(x, z, ry, boja):
    """Parkirana auta: porodicni auto iz auto.glb, bez unutrasnjosti, sa tamnim staklima i drugom bojom."""
    if not AUTO_D:
        pre = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath("svijet/auto.glb")); L = [o for o in bpy.data.objects if o not in pre]; D = []
        for o in L:
            if o.type == "MESH" and re.match(r"auto_kar|auto_tocak|vrata_", o.name):
                # glb cijepa mrezu po ivicama: prvo se spoji, a rubovi (vrata, hauba) ostaju netaknuti, inace puca
                bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0003); bm.to_mesh(o.data); bm.verts.ensure_lookup_table(); sl = [v.index for v in bm.verts if not any(e.is_boundary or len(e.link_faces) == 2 and e.link_faces[0].material_index != e.link_faces[1].material_index for e in v.link_edges)]; bm.free()
                if o.data.attributes.get("custom_normal"): o.data.attributes.remove(o.data.attributes["custom_normal"])
                bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; g = o.vertex_groups.new(name="slobodno"); g.add(sl, 1.0, "REPLACE"); q = o.modifiers.new("d", "DECIMATE"); q.ratio = .34 if "tocak" in o.name else .6; q.vertex_group = "slobodno"; q.vertex_group_factor = 10; bpy.ops.object.modifier_apply(modifier="d")
                o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(38)); me = o.data.copy(); me.transform(o.matrix_world); D.append((o.name, me, [s.material.name.split(".")[0] for s in o.material_slots]))
        for o in L: bpy.data.objects.remove(o)
        AUTO_D["d"] = D
    M_ = {"auto_lak": mat(f"g_lak_{boja}", LAKOVI[boja], .25, .35), "staklo_auto": ODA, "auto_guma": GUM, "auto_felna": LIM, "auto_plastika": CR, "auto_unutra": CR, "auto_svijetlo": CR, "auto_far": mat("g_far", (.75, .78, .80), .08, .2), "auto_stop": CRVN, "auto_zmigavac": NARZ, "auto_tablica": BP, "t_tablica": BP}; T = Matrix.Translation(C(x, -.11, z)) @ Matrix.Rotation(ry, 4, "Z")
    for n, me, ms in AUTO_D["d"]:
        q = me.copy(); q.transform(T); [q.materials.__setitem__(i, M_.get(m, CR)) for i, m in enumerate(ms)]; o = bpy.data.objects.new("a", q); bpy.context.collection.objects.link(o); u_grupu(o, "grad_auta")
        while len(q.uv_layers) > 1: q.uv_layers.remove(q.uv_layers[-1])
    B(x, .55 - .11, z, 2.0 if abs(math.sin(ry)) > .7 else 1.3, .04, 1.3 if abs(math.sin(ry)) > .7 else 2.0, CR, "grad_auta")
LAKOVI = {"siva": (.30, .31, .33), "bijela": (.80, .80, .79), "crvena": (.34, .02, .02), "plava": (.03, .09, .22), "zelena": (.03, .12, .07)}


STABLA = {}
def stablo(x, z, i, k=None):                # tri drveta, svako na vise mjesta: ista mreza, drugi ugao i velicina
    import copy
    k = i % 3 if k is None else k
    if k not in STABLA:
        n0 = {g: len(L) for g, L in GRUPE.items()}; G0 = G[0]; G[0] = f"_stablo{k}"; drvce(0, 0, (6.6, 7.2, 6.0)[k], 91 + k * 7, (.95, .85, 1.05)[k], 0, f"_kruna{k}"); G[0] = G0; T, L = GRUPE.pop(f"_stablo{k}"), GRUPE.pop(f"_kruna{k}")
        STABLA[k] = [spoji(T, f"stablo{k}"), spoji(L, f"kruna{k}")]
        for o in STABLA[k]: o.hide_render = True
    r = random.Random(i * 13 + 5); ry = r.uniform(0, 6.28); s = r.uniform(.88, 1.10)
    for o, n in zip(STABLA[k], ("drvo", "lisce")): c = bpy.data.objects.new(f"grad_{n}_{i:02d}", o.data); bpy.context.collection.objects.link(c); c.location = C(x, 0, z); c.rotation_euler = (0, 0, ry); c.scale = (s, s, s); GRUPE[c.name] = [c]


def tlo():
    g = "grad_tlo"; W, E = 88, 288; G[0] = g
    def plocnik(x0, x1, z0, z1, m=PLO, uv=2.0, n=6):          # podijeljeno, da se vide i uglovi drveca
        ravan([(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], m, uv=uv, g=g)
    D_S, D_J = sorted(GR.DRVECE_S), sorted(GR.DRVECE_J); h = .52
    for z0, z1, zd, D in ((ZS, IS, GR.Z_DRVO_S, D_S), (IJ, ZJ, GR.Z_DRVO_J, D_J)):
        zid_("pod", z0, z1, W, E, [(x - h, x + h, zd - h, zd + h) for x in D], g)
        for x in D: ravan([(x - h, -.03, zd + h), (x + h, -.03, zd + h), (x + h, -.03, zd - h), (x - h, -.03, zd - h)], ZEM, uv=1, g=g); [B(x + a * h, -.03, zd + b * h, .05 if a else 2 * h + .05, .04, .05 if b else 2 * h + .05, GVO, "grad_sitno") for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    B((W + E) / 2, -.13, IS + .07, E - W, .135, .15, BET, g, uv=1.4, bez=("y-", "z-")); B((W + E) / 2, -.13, IJ - .07, E - W, .135, .15, BET, g, uv=1.4, bez=("y-", "z+"))
    ravan([(W, -.11, IJ - .14), (E, -.11, IJ - .14), (E, -.11, IS + .14), (W, -.11, IS + .14)], ASF, uv=2.8, g=g); y = -.107; L = lambda a, b, c, d: ravan([(a, y, d), (b, y, d), (b, y, c), (a, y, c)], BIO, g=g)
    for a, b in GR.PRELAZI: [L(a, b, IS + .35 + k * .92, IS + .35 + k * .92 + .50) for k in range(7)]; L(a - 1.1, a - .7, IS + .25, IJ - 2.6)
    zp = IJ - 2.5
    for x in np.arange(W, E, 5.4):
        if all(not (a - 4.4 < x < b + 1.4) for a, b in GR.PRELAZI): L(x, x + .12, zp, IJ - .2); L(x + .0, x + 1.2, zp, zp + .12)
    for x, z in ((149, 12.2), (167.5, 14.0), (194, 12.6), (208, 13.6), (228, 12.0)): uvezi("water_manhole_cover", x, -.108, z, x, sir=.72, g="grad_sitno")
    for x in (145, 169, 200, 222): [B(x, -.112, IS + .28 + (0 if s else 6.4), .50, .008, .26, GVO, "grad_sitno") for s in (0, 1)]
    # prolaz do servisa, zelenilo, pred parkom i gradiliste
    ravan([(171, .0, ZS), (177, .0, ZS), (177, .0, -12), (171, .0, -12)], PLO2, uv=2.2, g=g); ravan([(199, .0, ZS), (203, .0, ZS), (203, .0, -14), (199, .0, -14)], TRA, uv=2.4, g=g); ravan([(199, .003, ZS), (203, .003, ZS), (203, .003, 5.5), (199, .003, 5.5)], PLO, uv=2.0, g=g)
    a, b = GR.PARK; ravan([(a, 0, 62), (b, 0, 62), (b, 0, ZJ), (a, 0, ZJ)], TRA, uv=2.4, g=g); ravan([(179.2, .006, 62), (182.8, .006, 62), (182.8, .006, ZJ), (179.2, .006, ZJ)], PLO2, uv=2.2, g=g); a, b = GR.GRADILISTE; ravan([(a, 0, 40), (b, 0, 40), (b, 0, ZJ), (a, 0, ZJ)], ZEM, uv=2, g=g)
    ravan([(40, -.2, 130), (340, -.2, 130), (340, -.2, 41), (40, -.2, 41)], TRA, uv=2.6, g="grad_dalj"); ravan([(40, -.2, -13), (340, -.2, -13), (340, -.2, -100), (40, -.2, -100)], TRA, uv=2.6, g="grad_dalj")


def zid_(v, z0, z1, x0, x1, rupe, g):       # pod sa rupama za drvece
    us = sorted({x0, x1, *[q for r in rupe for q in r[:2]]}); zs = sorted({z0, z1, *[q for r in rupe for q in r[2:]]})
    for j in range(len(zs) - 1):
        t = None
        for i in range(len(us) - 1):
            pun = not any(r[0] <= (us[i] + us[i + 1]) / 2 <= r[1] and r[2] <= (zs[j] + zs[j + 1]) / 2 <= r[3] for r in rupe)
            if pun and t is None: t = us[i]
            if t is not None and (not pun or i == len(us) - 2): e = us[i] if not pun else us[i + 1]; ravan([(t, 0, zs[j + 1]), (e, 0, zs[j + 1]), (e, 0, zs[j]), (t, 0, zs[j])], PLO, uv=2.0, g=g); t = None


def servis():                               # dvoriste na kraju prolaza: servis i magacin
    g = "grad_sj"; q = Lice(-7.0, 1); a, b = GR.PROLAZ; w = a + 3.2
    zid("x", a, -13, -4.75, 1, KAM, (), 0, 10.6, uv=1.9, g=g); zid("x", b, -13, -7.75, -1, ZUT, (), 0, 11.8, uv=2.2, g=g); mural(b, -4.6, 2.6)
    for zl in (-2.6, 3.4): [B(a + .10, 2.9, zl, .20, .05, .05, GVO, "grad_sitno"), lopta(a + .24, 2.86, zl, .11, SVJ, g="grad_sitno"), valjak(a + .24, 2.93, zl, .14, .05, GVO, r2=.05, seg=18, g="grad_sitno")]
    B(a + .17, 2.3, .6, .32, .60, .82, BP, "grad_sitno"); valjak(a + .345, 2.34, .6, .0, .0, BP, g="grad_sitno") if 0 else None
    R = [(a + .5, a + 3.4, 0, 2.7), (a + 4.1, a + 5.1, 0, 2.1)]; zid("z", -7.0, a, b, 1, CIGS, R, 0, 4.6, uv=1.6, g=g); q.na_zid((a + b) / 2, 4.55, b - a, .14, .14, LIM, g); ROLO = mat("g_rolo", (.50, .52, .54), .45, .5); [q.b(a + 1.95, k * .10, -.12, 2.9, .092, .03, ROLO, "grad_sitno") for k in range(27)]; otvor("z", -7.0, -7.16, a + .5, a + 3.4, 0, 2.7, SOKG, g=g)
    otvor("z", -7.0, -7.16, a + 4.1, a + 5.1, 0, 2.1, SOKG, g=g); q.b(a + 4.6, .01, -.10, .98, 2.08, .05, mat("g_vrata_servis", (.10, .20, .30), .5, .3), "vrata_servis", sve=True); POKRETNO["vrata_servis"] = C(a + 4.1, 0, -7.1); q.b(a + 4.98, 1.0, -.05, .12, .02, .05, HR, "vrata_servis", sve=True); q.na_zid(a + 1.95, 3.0, 3.6, .70, .05, PLVT, g); slova(q, "AUTO SERVIS", a + 1.95, 3.24, .24, BP, .02, .05); q.na_zid(a + 4.85, 2.55, 1.6, .40, .04, OKT, g); slova(q, "MAGACIN", a + 4.85, 2.66, .17, BP, .02, .04)
    uvezi("metal_trash_can", a + .55, 0, -4.4, .4, vis=.85, g="grad_sitno"); [B(b - .55, .0 + k * .16, -4.6, 1.1, .12, .9, DAP, "grad_sitno", ry=.04 * k) for k in range(4)]; uvezi("utility_box_01", b - .3, 0, 1.6, -PI / 2, vis=1.1, g="grad_sitno"); ravan([(a, 0, -7), (a, 0, -14), (b, 0, -14), (b, 0, -7)], SOKG, g="grad_dalj") if 0 else None
    krov(q, a, b, 4.6, 6, KRS, g, 1.2, .3)


def mural(x, z0, z1):                       # oslikan zid u prolazu: planine, sunce i rijeka
    im = Image.new("RGB", (1536, 640), (236, 196, 132)); d = ImageDraw.Draw(im); r = random.Random(12); d.rectangle((0, 0, 1536, 190), fill=(228, 142, 96)); d.rectangle((0, 190, 1536, 320), fill=(238, 178, 112)); d.ellipse((960, 90, 1200, 330), fill=(250, 226, 150))
    for k, (boja, y0, h) in enumerate((((120, 96, 128), 330, 190), ((70, 92, 124), 400, 170), ((38, 82, 88), 470, 140), ((28, 58, 54), 540, 90))):
        P = [(0, 640)]; x_ = 0
        while x_ < 1600: P.append((x_, y0 - r.uniform(.2, 1) * h if len(P) % 2 else y0 + r.uniform(0, 30))); x_ += r.uniform(90, 210)
        P.append((1600, 640)); d.polygon(P, fill=boja)
    d.polygon([(560, 640), (700, 560), (660, 520), (800, 480), (840, 480), (730, 525), (790, 565), (720, 640)], fill=(150, 200, 210)); a = np.asarray(im).astype("f4"); n = np.random.default_rng(4).normal(0, 1, (80, 192)); n = np.kron(n, np.ones((8, 8))); a += (n * 3)[..., None]; Image.fromarray(np.clip(a, 0, 255).astype("u1")).save("svijet/slike/mural.jpg", quality=88)
    ravan([(x - .006, .25, z0), (x - .006, .25, z1), (x - .006, 3.25, z1), (x - .006, 3.25, z0)], mat("t_mural", rough=.9, tex="svijet/slike/mural.jpg"), [(0, 0), (1, 0), (1, 1), (0, 1)], g="grad_sj")


def gradiliste():
    g = "grad_ju"; a, b = GR.GRADILISTE; s = "grad_sitno"; z = ZJ + .08; TR = mat("g_trapez", (.62, .64, .66), .45, .4); r = random.Random(8)
    for i in range(int((b - a) / .28)):
        x = a + .14 + i * .28
        if a + 5.6 < x < a + 8.4: continue
        B(x, .08, z, .15, 1.92, .035, TR, s); B(x + .14, .08, z + .02, .13, 1.92, .03, TR, s)
    for x in np.arange(a + .05, b, 2.8): B(float(x), 0, z + .07, .07, 2.1, .07, GVO, s)
    for e in (-1, 1): [B(a + 7 + e * (.72), .10 + k * .62, z, 1.35, .05, .04, GVO, s) for k in range(4)]; [B(a + 7 + e * (.05 + k * .19), .10, z, .02, 1.9, .02, GVO, s) for k in range(8)]
    [B(x, 3.0 * k + 2.75, z + 5.2, 13.0, .25, 8.4, BET, g, uv=2.2) for k in range(3) for x in ((a + b) / 2,)]; [B(a + .8 + i * 4.1, 3.0 * k, z + 1.3 + j * 3.8, .34, 2.76, .34, BET, g, uv=2.2) for i in range(4) for j in range(3) for k in range(3)]
    [B(a + 2.85 + i * 4.1, 3.0 * k, z + 8.9, 3.7, 2.75, .22, CIG, g, uv=1.4) for i in range(3) for k in range(2)]; [B(a + 2.85, 3.0 * k, z + 1.3, 3.7, h, .22, CIG, g, uv=1.4) for k, h in ((0, 2.75), (1, 1.1))]
    ZS_ = mat("g_skela", (.55, .40, .10), .5, .5); zz = z + .75
    for x in np.arange(a + .6, b - .3, 2.2): [B(float(x), 0, zz - e, .05, 9.4, .05, ZS_, s) for e in (0, -.0 + .0)]; B(float(x), 0, zz + .45, .05, 9.4, .05, ZS_, s) if 0 else None
    for k in (2.0, 4.0, 6.0, 8.0): B((a + b) / 2, k, zz + .1, b - a - .8, .05, .42, DAP, s); [B((a + b) / 2, k + e, zz - .02, b - a - .8, .04, .04, ZS_, s) for e in (.5, 1.0)]
    [uvezi("cement_bag", a + 1.4 + (i % 3) * .55, .0 + (i // 3) * .13, z + 2.4, PI / 2 + r.uniform(-.1, .1), sir=.5, g=s) for i in range(6)] if 0 else None
    Lice(z - .02, -1).ravan(a + 1.0, a + 2.9, 1.05, 1.95, .02, mat("t_gradiliste", rough=.5, tex=natpis_tabla("gradiliste.jpg", ["GRADILIŠTE", "Zabranjen prolaz", "Primamo radnike"], 950, 450, 84, (30, 30, 32), (240, 190, 40), "Black")), s, uvs=())


def park_ulaz():
    a, b = GR.PARK; g = "grad_ju"; s = "grad_sitno"; z = ZJ + .25
    for x0, x1 in ((a, 178.4), (183.6, b)): B((x0 + x1) / 2, 0, z, x1 - x0, .52, .34, KAM, g, uv=1.6); B((x0 + x1) / 2, .52, z, x1 - x0, .07, .42, UKR, g); [B(x, .59, z, .02, .62, .02, GVO, s) for x in np.arange(x0 + .1, x1, .14)]; B((x0 + x1) / 2, 1.18, z, x1 - x0, .035, .035, GVO, s)
    for x in (178.6, 183.4): B(x, 0, z, .52, 1.75, .52, KAM, g, uv=1.6); B(x, 1.75, z, .66, .10, .66, UKR, g); lopta(x, 2.0, z, .17, UKR, g=g)
    for e in (-1, 1): [B(181 + e * (2.35 - .0) - e * .12 * k * 0, .12, z + .25 + .14 * k, .025, 1.25, .025, GVO, s) for k in range(12)]; [B(181 + e * 2.35, y, z + 1.0, .035, .035, 1.7, GVO, s) for y in (.14, 1.35)]
    for i, (x, zz) in enumerate(((174.6, 26.5), (187.2, 27.2), (176.4, 33.0), (186.0, 34.5), (173.8, 40.0), (188.4, 41.0), (177.0, 47.0), (185.0, 48.5))): stablo(x, zz, 40 + i)
    [grm(a + .5 + i * .8, 0, ZJ + .95, .42, 500 + i, h=.85) for i in range(8)]; [grm(183.9 + i * .8, 0, ZJ + .95, .42, 520 + i, h=.85) for i in range(8)]; [klupa_ul(x, zz, r) for x, zz, r in ((178.6, 28.5, 90), (183.4, 31.0, -90))]


def daljina():                              # krajevi ulice: zgrade koje se samo vide, i sat na kraju
    g = "grad_dalj"
    for x, z, w, d, sp, m, ry, k in ((121.5, .75, 16, 11, 3, KREM, 0, KRG), (105, .75, 16, 11, 4, SIVF, 0, SIV), (121.5, 27.75, 16, 11, 4, SMED, 0, SIV), (105, 27.75, 15, 11, 3, ZUT, 0, KRG), (254.5, .75, 16, 11, 3, KREM, 0, KRG), (271, .75, 16, 11, 4, PLAV, 0, SIV), (254.5, 27.75, 16, 11, 4, BIJ, 0, SIV), (271, 27.75, 16, 11, 3, OKER, 0, KRG), (201, -22, 26, 10, 3, FA2, 0, KRG), (174, -22, 16, 10, 4, FA3, 0, SIV), (181, 72, 30, 11, 4, FA2, 0, KRG)): zgrada(x, z, w, d, sp, m, ry, 0, k, g)
    zgrada(84, 14, 12, 26, 4, ROZA, 0, 0, KRG, g); x = 292; zgrada(x, 14, 12, 30, 3, KREM, 0, 0, KRG, g); B(x - 4, 0, 14, 5, 19, 5, UKR, g, uv=3); B(x - 4, 19, 14, 5.7, .5, 5.7, UKR, g); [valjak(x - 6.52 + .0, 16.2, 14, 1.35, .10, mat("g_sat", (.90, .88, .80), .6), seg=40, rot=(0, -PI / 2, 0), g=g)]; B(x - 6.62, 16.25, 14, .04, 1.0, .12, CR, g); B(x - 6.62, 16.25, 14.32, .04, .12, .75, CR, g)
    for z0, z1 in ((0, 0),): p = (x - 4, 14); kup = 3.0; [ravan([(p[0] + a * kup, 19.5, p[1] + b * kup), (p[0] + c * kup, 19.5, p[1] + d * kup), (p[0], 25, p[1])], KRS, uv=1.5, g=g) for a, b, c, d in ((-1, 1, 1, 1), (1, 1, 1, -1), (1, -1, -1, -1), (-1, -1, -1, 1))]
    [stablo(x, z, 60 + i) for i, (x, z) in enumerate(((200.9, -4), (201.4, 1.6), (112, 9.4), (122, 18.2), (258, 9.4), (268, 18.2), (99, 18), (280, 9)))]


def znakovi():
    g = "grad_sitno"
    def tr(x, z, s, f): valjak(x, 0, z, .03, 2.5, LIM, seg=10, g=g); B(x, 1.95, z, .03, .55, .55, LIM, g); znak_x(x, 1.97, z, .51, mat("t_" + f.split(".")[0], rough=.4, tex="svijet/slike/" + f))
    im = Image.new("RGB", (400, 400), (24, 84, 160)); d = ImageDraw.Draw(im); d.polygon(((200, 50), (360, 330), (40, 330)), fill=(250, 250, 250)); d.ellipse((186, 120, 214, 148), fill=(20, 20, 22)); d.line((200, 150, 196, 220), fill=(20, 20, 22), width=20); d.line((196, 215, 160, 290), fill=(20, 20, 22), width=15); d.line((198, 215, 236, 288), fill=(20, 20, 22), width=15); d.line((200, 165, 240, 200), fill=(20, 20, 22), width=11); [d.line((90 + k * 50, 312, 120 + k * 50, 312), fill=(20, 20, 22), width=10) for k in range(5)]; im.save("svijet/slike/prelaz.jpg", quality=92)
    for a, b in GR.PRELAZI: tr(a - .35, IS - .25, 1, "prelaz.jpg"); [[valjak(x, 0, z, .055, .85, GVO, seg=14, g=g), valjak(x, .72, z, .058, .06, BP, seg=14, g=g)] for x in (a - .3, b + .3) for z in (IS - .22, IJ + .22) if not (x == a - .3 and z < 12)]


def grad_():
    global ROBA
    G[0] = "grad_sj"; z_stara("zgrada_a"); z_kafic(); z_banka(); z_klasik(); z_blok("dom"); z_market(); z_nova("zgrada_b"); servis(); sat("sjever")
    G[0] = "grad_ju"; z_staklo(); z_radnja("namestaj", SIVF, OKT, 2, u_namestaj); z_radnja("moda", ROZA, mat("g_moda", (.10, .07, .07), .5), 2, u_moda, OKT, True); z_radnja("tehnika", PLAV, PLVT, 2, u_tehnika, OKB, True); z_bijela(); z_cigla(); z_loge("zgrada_c"); gradiliste(); park_ulaz(); sat("jug")
    tlo(); G[0] = "grad_sitno"; [stablo(x, GR.Z_DRVO_S, i) for i, x in enumerate(GR.DRVECE_S)]; [stablo(x, GR.Z_DRVO_J, 20 + i) for i, x in enumerate(GR.DRVECE_J)]; [lampa_ul(x, GR.Z_LAMPA_S, 1) for x in GR.LAMPE_S]; [lampa_ul(x, GR.Z_LAMPA_J, -1) for x in GR.LAMPE_J]; [klupa_ul(*k) for k in GR.KLUPE]; [kanta(*k) for k in GR.KANTE]
    stajaliste(); oglasna(); znakovi(); [parkirano(x, GR.Z_AUTA, PI / 2 if k else -PI / 2, c) for x, k, c in GR.AUTA]; daljina(); istresi(); sat("ulica")
    for im in bpy.data.images:               # sitnim stvarima na ulici ne treba velika slika
        if re.match(r"utility|metal_trash|water_man|street_lamp|standing_chalk|potted_plant|classic_laptop|exterior", im.name) and im.size[0] > 512: im.scale(512, 512)
    for k in STABLA: [bpy.data.objects.remove(o) for o in STABLA[k]]
    return dict(PECE={"grad_tlo": 2048, "grad_sj": 2048, "grad_ju": 2048, "grad_izl_s": 1024, "grad_izl_j": 1024, "grad_dalj": 1024})
