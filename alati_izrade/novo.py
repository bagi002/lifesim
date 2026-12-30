"""Gradi bolnicu, prodavnicu, auto i bakinu kucu u Blenderu, istim alatom kao kucu -> svijet/bolnica.glb, prodavnica.glb, auto.glb, baka.glb

  alati/kuca-venv/bin/python alati_izrade/novo.py bolnica [prodavnica auto]     samo model
  alati/kuca-venv/bin/python alati_izrade/svjetlo.py peci 96 bol_soba ...       pa svjetlo za sobe koje su promijenjene
"""
import sys
KOJI = sys.argv[1:] or ["bolnica", "prodavnica", "auto", "baka"]
if len(KOJI) > 1:                           # svaki u svom programu, da se modeli ne mijesaju
    import subprocess
    sys.exit(max(subprocess.call([sys.executable, __file__, k]) for k in KOJI))
KOJI = KOJI[0]
import json, os, re
_d = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(_d, "kuca.py")
exec(compile(open(__file__, encoding="utf-8").read().split("# ================= sobe =================")[0], __file__, "exec"))      # alat iz kuca.py: kutija, valjak, jastuk, zid, uvezi...
from mjesta import AUTO, MJESTA, PAKET
from PIL import Image, ImageDraw, ImageFont
FONT = next((p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf") if os.path.exists(p)), None)
fnt = lambda v: ImageFont.truetype(FONT, v) if FONT else ImageFont.load_default()

def siva(f, ime, sr, k=.55, zas=.10):       # ista povrsina bez jake boje: sr je srednja svjetlina 0 do 255
    a = np.asarray(Image.open(f"{PH}/{ime}/boja.jpg").convert("RGB")).astype("f4"); g = a.mean(2, keepdims=True); a = g + (a - g) * zas; a = sr + (a - a.mean()) * k; Image.fromarray(np.clip(a, 0, 255).astype("u1")).save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"
TER = mat("teraco", tex=siva("teraco.jpg", "terrazzo_tiles", 158), nor=f"{PH}/terrazzo_tiles/normala.jpg", hrap=f"{PH}/terrazzo_tiles/hrapavost.jpg", jac=.3); ULJ = mat("uljana_boja", (.62, .74, .70), .38); MET = mat("metal_bijeli", (.78, .79, .79), .32, .15); INO = mat("inox", (.62, .63, .64), .28, .9)
PLB = mat("plavo_platno", (.36, .50, .62), .95, nor=f"{PH}/rough_linen/normala.jpg", jac=.6); GUM = mat("guma", (.025, .025, .027), .8); STP2 = mat("staklo_izlog", (.8, .88, .92), .02, prozirno=.10); FLU = mat("sijalica", (.9, .9, .88), .5, emit=(.95, .98, 1))
CB_ = mat("cebe", (.30, .20, .13), .98, nor=f"{PH}/rough_linen/normala.jpg", jac=1.2); ASF = ph("asfalt", "asphalt_02", tint=(.92, .92, .94)); TRO = ph("trotoar", "concrete_pavement", tint=(1.0, 1.0, 1.0)); BIO = mat("bijela_linija", (.78, .78, .75), .8); ZELM = mat("zelena_mreza", (.12, .33, .20), .5)


UV_ = {}                                    # svaki predmet se ucita jednom, pa se samo prekopira; najvise STRANA povrsina po predmetu
STRANA = {"food_apple_01": 220, "lemon": 200, "yellow_onion": 260, "sweet_potato": 240, "food_lime_01": 180, "bananas": 900, "classic_laptop": 5000, "wheelchair_01": 14000, "croissant": 500, "desk_lamp_arm_01": 4000, "medical_box": 3000, "CashRegister_01": 9000, "plastic_crate_01": 5000, "stationery_supplies": 4000, "street_lamp_01": 5000, "SchoolChair_01": 4000, "korean_fire_extinguisher_01": 4000, "potted_plant_04": 9000, "metal_trash_can": 5000}
def uvezi(ime, x, y, z, ry=0, vis=None, sir=None, g=None):
    if ime not in UV_:
        with bpy.data.libraries.load(os.path.abspath(f"{PH}/{ime}/{ime}.blend")) as (a, b): b.objects = a.objects
        ob = [o for o in b.objects if o and o.type == "MESH" and "_LOD" not in o.name.replace("_LOD0", "")]; [bpy.context.collection.objects.link(o) for o in ob]; bpy.context.view_layer.update(); D = []; n = sum(len(o.data.polygons) for o in ob); k = min(1, STRANA.get(ime, 6000) / max(1, n))
        for o in ob:
            M_ = o.matrix_world.copy(); o.data = o.data.copy(); [o.modifiers.remove(q) for q in list(o.modifiers)]
            if k < .9: o.parent = None; o.matrix_world = Matrix(); bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; q = o.modifiers.new("d", "DECIMATE"); q.ratio = k; bpy.ops.object.modifier_apply(modifier="d")
            me = o.data.copy(); me.transform(M_); L = me.uv_layers
            while len(L) > 1: L.remove(L[-1])
            if L: L[0].name = "UVMap"
            D.append((me, [s.material for s in o.material_slots]))
        for o in ob: bpy.data.objects.remove(o)
        P = np.array([v.co for me, _ in D for v in me.vertices]); UV_[ime] = (D, P.min(0), P.max(0)); print("ucitano", ime, n, "->", sum(len(me.polygons) for me, _ in D), flush=True)
    D, lo, hi = UV_[ime]; s = vis / (hi[2] - lo[2]) if vis else sir / (hi[0] - lo[0]) if sir else 1; T = Matrix.Translation(C(x, y, z)) @ Matrix.Rotation(ry, 4, "Z") @ Matrix.Scale(s, 4) @ Matrix.Translation(-Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]))); R = []
    for me, ms in D: q = me.copy(); q.transform(T); o = bpy.data.objects.new(ime, q); bpy.context.collection.objects.link(o); R.append(u_grupu(o, g))
    return R


def natpis(f, tekst, w, h, vel, boja, poz, okvir=None, red=1.18):
    """Tabla sa tekstom -> svijet/slike/f. Vise redova sa \\n."""
    im = Image.new("RGB", (w, h), poz); d = ImageDraw.Draw(im); L = tekst.split("\n"); F = fnt(vel); y = (h - len(L) * vel * red) / 2 + vel * (red - 1) / 2
    for t in L: b = d.textbbox((0, 0), t, font=F); d.text(((w - b[2] + b[0]) / 2 - b[0], y), t, font=F, fill=boja); y += vel * red
    if okvir: d.rectangle((3, 3, w - 4, h - 4), outline=okvir, width=6)
    im.save(f"svijet/slike/{f}", quality=92); return f"svijet/slike/{f}"


def tabla(x, y, z, w, h, f, ry, deb=.02, ram=None):          # ploca sa slikom, x y z je sredina na zidu
    m = mat("t_" + os.path.basename(f).split(".")[0], rough=.45, tex=f); si, co = math.sin(ry), math.cos(ry); kutija(x + si * deb / 2, y - h / 2, z + co * deb / 2, w, h, deb, ram or BP, ry=ry, bev=.002)
    q = lambda u, v: (x + si * (deb + .002) + co * u, y + v, z + co * (deb + .002) - si * u); ravan([q(-w / 2, -h / 2), q(w / 2, -h / 2), q(w / 2, h / 2), q(-w / 2, h / 2)], m, [(0, 0), (1, 0), (1, 1), (0, 1)])


def cijev(P, r, m, **k):                    # savijena cijev kroz tacke P
    for a, b in zip(P, P[1:]):
        a, b = Vector(C(*a)), Vector(C(*b)); d = b - a
        if d.length > 1e-4: zavrsi(novo("c", (a + b) / 2, Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler(), kind="kupa", seg=14, r1=r, r2=r, h=d.length), m, 1, 0, True, **k)
    for p in P[1:-1]: lopta(*p, r * 1.01, m, **k)


def rupe_(osa, na, a, b, ime=None):
    vr = [v for v in VRATA.values() if v["osa"] == osa and (abs(v["na"] - na) < .01 or abs(v["na"] + v["deb"] - na) < .01) and v["a"] >= a - .01 and v["b"] <= b + .01]; pr = [p for p in PROZORI.values() if p[0] == osa and (abs(p[1] - na) < .01 or abs(abs(p[1] - na) - .25) < .01) and a - .01 <= p[2] and p[3] <= b + .01]
    return vr, pr


def soba_(ime, podm, zidm, gore=None, visu=1.32, uvp=1.2, vis=VIS, lajsna=None, plafon=PLAFON):
    """Pod, plafon i cetiri zida. gore: boja iznad visine visu (uljana boja je dole, kao u bolnici)."""
    G[0] = ime; x0, z0, x1, z1 = SOBE[ime]; ravan([(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], podm, uv=uvp); ravan([(x0, vis, z0), (x1, vis, z0), (x1, vis, z1), (x0, vis, z1)], plafon)
    for osa, na, a, b, gl in (("z", z0, x0, x1, 1), ("z", z1, x0, x1, -1), ("x", x0, z0, z1, 1), ("x", x1, z0, z1, -1)):
        vr, pr = rupe_(osa, na, a, b); r = [(v["a"], v["b"], 0, 2.05) for v in vr] + [(p[2], p[3], p[4], p[5]) for p in pr]
        if gore: zid(osa, na, a, b, gl, zidm, r, 0, visu); zid(osa, na, a, b, gl, gore, r, visu, vis)
        else: zid(osa, na, a, b, gl, zidm, r, 0, vis)
        t = a
        for c, d in sorted((v["a"] - .06, v["b"] + .06) for v in vr) + [(b, b)]:
            if c - t > .03: s = (t + c) / 2; q = na + gl * .007; kutija(*((s, 0, q, c - t, .09, .014) if osa == "z" else (q, 0, s, .014, .09, c - t)), lajsna or BP, bev=.003)
            t = d


def vrata_(n, grupa, m, staklo=0, ram=BP, prag=None):
    """Okvir i krilo. staklo: koliki dio krila od vrha je staklo (0 do 1)."""
    v = VRATA[n]; G[0] = grupa; a, b, na, d = v["a"], v["b"], v["na"], v["deb"]; z_ = v["osa"] == "z"; K = lambda u, y, w, su, sy, sw, mm, **k: kutija(*((u, y, w, su, sy, sw) if z_ else (w, y, u, sw, sy, su)), mm, **k)
    otvor(v["osa"], na, na + d, a, b, 0, 2.05, ram); ravan([(a, .002, na), (a, .002, na + d), (b, .002, na + d), (b, .002, na)] if z_ else [(na, .002, b), (na + d, .002, b), (na + d, .002, a), (na, .002, a)], prag or TER)
    for w in (na - .008, na + d + .008):
        for u in (a - .035, b + .035): K(u, 0, w, .07, 2.12, .016, ram)
        K((a + b) / 2, 2.05, w, b - a + .14, .07, .016, ram)
    g = "vrata_" + n; w0 = na + d / 2; sir = b - a - .02; sr = (a + b) / 2; hs_ = 2.03 * staklo
    if staklo:
        K(sr, .008, w0, sir, max(.12, 2.03 - hs_ - .09), .042, m, g=g, bev=.003); K(sr, 1.95, w0, sir, .088, .042, m, g=g, bev=.003)
        for u in (a + .055, b - .055): K(u, .1, w0, .09, 1.87, .042, m, g=g, bev=.003)
        K(sr, 2.03 - hs_ - .06, w0, sir - .15, hs_ + .0, .008, mat("staklo_v", (.75, .85, .88), .03, prozirno=.13), g=g, bev=0)
    else: K(sr, .008, w0, sir, 2.03, .042, m, g=g, bev=.003)
    h = b - .075 if v["sarka"] == "a" else a + .075; ka = -1 if v["sarka"] == "a" else 1
    for s in (-1, 1): K(h, .93, w0 + s * .024, .035, .2, .008, HR, g=g); K(h, 1.02, w0 + s * .045, .016, .016, .04, HR, g=g); K(h + ka * .055, 1.02, w0 + s * .062, .125, .017, .015, HR, g=g, bev=.005)
    POKRETNO[g] = C(*((a if v["sarka"] == "a" else b, 0, w0) if z_ else (w0, 0, a if v["sarka"] == "a" else b)))


def prozor_(n, grupa, ram=BP, trake=True, pola=True, stak=STP):
    osa, na, a, b, dno, vrh, soba = PROZORI[n]; G[0] = grupa; van = 1 if na > 3 and osa == "z" else -1; do = na + van * .25; z_ = osa == "z"
    if osa == "x": na, do, van = na + .25, na, -1                           # zapadni zid: unutrasnja strana je na + .25
    K = lambda u, y, w, su, sy, sw, m, **k: kutija(*((u, y, w, su, sy, sw) if z_ else (w, y, u, sw, sy, su)), m, **k); otvor(osa, na, do, a, b, dno, vrh, BIJELI); w = na + van * .13
    for u in (a + .03, b - .03): K(u, dno, w, .06, vrh - dno, .07, ram)
    for y in (dno, vrh - .06): K((a + b) / 2, y, w, b - a, .06, .07, ram)
    if pola and b - a > .8: K((a + b) / 2, dno, w, .07, vrh - dno, .06, ram); K((a + b) / 2 + .05, (dno + vrh) / 2 - .06, w - van * .05, .02, .12, .03, HR)
    K((a + b) / 2, dno - .03, na - van * .06, b - a + .12, .03, .18, BD if ram is BP else ram); f = (lambda u, y: (u, y, w)) if z_ else (lambda u, y: (w, y, u)); ravan([f(a, dno), f(b, dno), f(b, vrh), f(a, vrh)], stak, g="staklo")
    if trake:                                 # trakaste zavjese, pola navucene
        q = na - van * .07; K((a + b) / 2, vrh + .10, q, b - a + .2, .04, .05, BP); n_ = int((b - a + .1) / .105)
        for i in range(n_):
            u = a - .04 + i * .105
            if i < n_ * .26 or i > n_ * .74: K(u + .02, dno - .05, q, .088, vrh - dno + .14, .0025, ZAV, bev=0, **(dict(ry=.9) if z_ else dict(ry=.9)))


def fluo(x, z, ry=0, duz_=1.22, vis=VIS): kutija(x, vis - .075, z, duz_, .075, .20, BP, ry=ry, bev=.008); kutija(x, vis - .088, z, duz_ - .06, .014, .16, FLU, ry=ry, bev=.004)


def radijator(x, z, d, osa="x", gl=1):
    n = int(d / .075)
    for i in range(n): u = (i - (n - 1) / 2) * .075; kutija(*((x + u, .16, z, .060, .58, .075) if osa == "x" else (x, .16, z + u, .075, .58, .060)), BP, bev=.012)
    for y in (.20, .66): kutija(*((x, y, z, d, .035, .035) if osa == "x" else (x, y, z, .035, .035, d)), BP, bev=.01)


def drvce(x, z, h, sj, siri=1.0, y=0.0, grupa="lisce"):
    r = random.Random(sj); L = []
    def grana(p, d, l, w, k):
        q = p + d * l; zavrsi(novo("g", (p + q) / 2, Vector((0, 0, 1)).rotation_difference(d).to_euler(), kind="kupa", seg=8 if k < 2 else 5, r1=w, r2=w * .68, h=l), KOR, .6, 0, True)
        if k >= 2: L.extend([p.lerp(q, r.uniform(.3, 1.0)) for _ in range(13)])
        if k < 3 or k < 4 and r.random() < .5:
            for _ in range(3 if k else 5): a = r.uniform(0, 2 * PI); u = Vector((math.cos(a), math.sin(a), 0)); grana(p + d * l * r.uniform(.72, 1), (d * (.72 if k else .55) + u * r.uniform(.45, .8) * siri + Vector((0, 0, .18))).normalized(), l * r.uniform(.62, .78), w * .62, k + 1)
    grana(C(x, y - .05, z), Vector((r.uniform(-.06, .06), r.uniform(-.06, .06), 1)).normalized(), h * .30, h * .028, 0); vs, fs = [], []
    for p in L:
        for _ in range(6): c = p + Vector((r.gauss(0, .16), r.gauss(0, .16), r.gauss(0, .12))); s = r.uniform(.065, .11); a = Vector([r.gauss(0, 1) for _ in range(3)]).normalized(); b = a.cross(Vector([r.gauss(0, 1) for _ in range(3)])).normalized(); i = len(vs); vs += [c - a * s - b * s * .6, c + a * s - b * s * .6, c + a * s + b * s * .6, c - a * s + b * s * .6]; fs.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new("lisce"); me.from_pydata(vs, [], fs); u = me.uv_layers.new(name="UVMap")
    for i in range(len(fs)):
        for k, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i * 4 + k].uv = q
    o = bpy.data.objects.new("lisce", me); bpy.context.collection.objects.link(o); me.materials.append(LIS); u_grupu(o, grupa)


LIS = mat("list", rough=.7, tex="svijet/slike/list.png"); _q = LIS.node_tree; _q.links.new(next(n for n in _q.nodes if n.type == "TEX_IMAGE").outputs["Alpha"], _q.nodes["Principled BSDF"].inputs["Alpha"])
FA2 = mat("fasada2", (.66, .56, .44), .95); FA3 = mat("fasada3", (.52, .58, .62), .95); PRF = mat("prozor_daleko", (.10, .13, .16), .12)


def zgrada(x, z, w, d, sp, m, ry=0, y0=0.0, krov=None, g=None):      # daleka zgrada: zidovi, redovi prozora
    H = sp * 2.9 + .4; kutija(x, y0, z, w, H, d, m, ry=ry, bev=0, uv=3, g=g); si, co = math.sin(ry), math.cos(ry)
    for s in range(sp):
        for lice, sir, od in ((1, w, d), (-1, w, d)):
            n = max(1, int(sir / 2.6))
            for i in range(n): u = (i - (n - 1) / 2) * sir / n; v = lice * (od / 2 + .01); kutija(x + co * u + si * v, y0 + 1.0 + s * 2.9, z - si * u + co * v, 1.25, 1.35, .04, PRF, ry=ry, bev=0, g=g)
    if krov: kutija(x, y0 + H, z, w + .7, .22, d + .7, krov, ry=ry, bev=0, g=g)


def ulica(x0, x1, zt0, zt1, zu1, g):        # trotoar, ivicnjak, kolovoz sa linijama, druga strana
    ravan([(x0, 0, zt1), (x1, 0, zt1), (x1, 0, zt0), (x0, 0, zt0)], TRO, uv=2.0, g=g); kutija((x0 + x1) / 2, -.12, zt1 + .07, x1 - x0, .125, .14, BET, bev=.012, g=g)
    ravan([(x0, -.11, zu1), (x1, -.11, zu1), (x1, -.11, zt1 + .13), (x0, -.11, zt1 + .13)], ASF, uv=2.6, g=g); zs = zt1 + 2.35
    for i in range(int((x1 - x0) / 5.2) + 1): kutija(x0 + 1 + i * 5.2, -.11, zs + .0, .10, .004, 2.05, BIO, bev=0, g=g) if 0 else None
    n = int((x1 - x0) / 3.4)
    for i in range(n): ravan([(x0 + i * 3.4 + .4, -.1065, zs + 1.75), (x0 + i * 3.4 + 2.2, -.1065, zs + 1.75), (x0 + i * 3.4 + 2.2, -.1065, zs + 1.63), (x0 + i * 3.4 + .4, -.1065, zs + 1.63)], BIO, g=g)
    kutija((x0 + x1) / 2, -.12, zu1 + .07, x1 - x0, .125, .14, BET, bev=.012, g=g)


# ================= bolnica =================
def bolnicki_krevet(x, sj):                 # uzglavlje uz zid z=0, sirina .95, duzina 2.05
    z0, z1 = .06, 2.08; r = .019
    for z, h in ((z0 + .02, .98), (z1 - .02, .80)):
        cijev([(x - .44, .10, z), (x - .44, h, z), (x + .44, h, z), (x + .44, .10, z)], r, MET); kutija(x, .50, z, .80, h - .56, .022, mat("panel_krevet", (.70, .78, .80), .4), bev=.01)
        for s in (-1, 1): valjak(x + s * .44, .012, z, .052, .028, GUM, rot=(0, PI / 2, 0), bev=.006); kutija(x + s * .44, .055, z, .03, .06, .045, SIV)
    for s in (-1, 1): kutija(x + s * .44, .34, (z0 + z1) / 2, .035, .055, z1 - z0, MET, bev=.008); cijev([(x + s * .475, .42, .62), (x + s * .475, .70, .64), (x + s * .475, .70, 1.22), (x + s * .475, .42, 1.24)], .011, INO); cijev([(x + s * .475, .56, .63), (x + s * .475, .56, 1.23)], .009, INO)
    kutija(x, .385, (z0 + z1) / 2, .88, .03, z1 - z0 - .06, SIV); jastuk(x, .415, 1.07, .90, .15, 1.93, POS, naduv=.12); jastuk(x, .545, .33, .66, .13, .40, POS, naduv=.42, ry=.02 * sj)
    jastuk(x, .558, 1.74, .88, .055, .46, PLB, naduv=.12); jastuk(x + .01, .60, 1.77, .82, .04, .34, PLB, naduv=.12); kutija(x, .62, z1 + .012, .22, .16, .008, mat("t_karton", rough=.6, tex=natpis("karton.jpg", "TEMPERATURNA LISTA", 512, 372, 34, (60, 70, 80), (236, 236, 230), (120, 130, 140))), bev=0)


def bolnica():
    # ---- bolnicka soba
    soba_("bol_soba", TER, ULJ, BIJELI, uvp=1.3); prozor_("bol_soba", "bol_soba"); prozor_("bol_soba2", "bol_soba"); vrata_("bol_soba", "bol_hodnik", BD); vrata_("balkon", "bol_soba", BP, .62); G[0] = "bol_soba"
    bolnicki_krevet(31.575, 1); bolnicki_krevet(34.075, -1)
    for x in (32.29, 33.36):                 # nocni ormarici na tockovima
        kutija(x, .10, .21, .42, .60, .40, BD, bev=.008); kutija(x, .70, .21, .44, .03, .42, mat("ploca_siva", (.58, .60, .61), .4), bev=.006); kutija(x, .50, .415, .12, .015, .018, HR); [valjak(x + a, .0, .21 + b, .028, .10, GUM) for a in (-.17, .17) for b in (-.15, .15)]
    valjak(32.24, .73, .20, .032, .11, STA, g="staklo"); valjak(32.24, .732, .20, .029, .06, mat("staklo_voda", (.75, .85, .9), .02, prozirno=.25), g="staklo"); valjak(32.38, .73, .15, .036, .22, mat("flasa_plava", (.35, .55, .70), .15), r2=.030, bev=.006); valjak(32.38, .95, .15, .014, .03, PLA)
    uvezi("food_apple_01", 32.18, .73, .33, .4, vis=.07); uvezi("ceramic_vase_01", 33.44, .73, .14, 0, vis=.17)
    valjak(31.02 - .06, 0, .32, .008, 1.85, INO); [kutija(30.96 + .16 * math.sin(i * PI * .4), .03, .32 + .16 * math.cos(i * PI * .4), .025, .02, .32, INO, ry=i * PI * .4, bev=.004) for i in range(5)]; cijev([(30.86, 1.84, .32), (31.06, 1.84, .32)], .006, INO); jastuk(30.87, 1.54, .32, .10, .22, .035, mat("staklo_kesa", (.86, .90, .90), .15, prozirno=.55), naduv=.4, g="staklo"); cijev([(30.87, 1.54, .32), (30.88, 1.2, .33), (30.98, .85, .40), (31.14, .62, .62)], .0028, mat("cjevcica", (.85, .88, .88), .3))
    uvezi("SchoolChair_01", 30.515, 0, 1.02, PI / 2, vis=.84); radijator(32.82, .06, .9)
    kutija(35.02, .72, 2.75, .36, .13, .46, KER, bev=.03); kutija(35.02, .80, 2.75, .27, .06, .36, mat("lavabo_unutra", (.70, .71, .70), .15), bev=.02); valjak(35.08, 0, 2.75, .055, .72, KER, r2=.07); cijev([(35.14, .85, 2.75), (35.14, 1.04, 2.75), (35.02, 1.05, 2.75), (35.01, 1.01, 2.75)], .011, HR); kutija(35.13, .86, 2.75, .05, .03, .10, HR)
    ravan([(35.194, 1.25, 2.52), (35.194, 1.25, 2.98), (35.194, 1.85, 2.98), (35.194, 1.85, 2.52)], OGL); kutija(35.12, 1.05, 3.12, .10, .20, .10, BP, bev=.01); kutija(35.11, 1.30, 3.14, .12, .26, .22, BP, bev=.012)
    zid("x", 35.194, 2.3, 3.2, -1, PLOC, (), .6, 1.75, .8)
    kutija(32.8, 1.36, .035, 3.9, .14, .06, mat("sina", (.72, .73, .72), .4), bev=.01) if 0 else None
    for x in (31.575, 34.075): kutija(x, 1.42, .025, .75, .16, .05, mat("sina", (.72, .75, .76), .4), bev=.008); [valjak(x - .25 + i * .16, 1.46, .052, .024, .02, m_, rot=(PI / 2, 0, 0)) for i, m_ in enumerate((ZELM, PLA, BP, CRV))]; kutija(x + .27, 1.60, .05, .22, .05, .08, FLU, bev=.01); kutija(x + .27, 1.60, .03, .26, .08, .04, BP, bev=.01)
    tabla(34.9, 1.72, 3.5, .34, .24, natpis("tiho.jpg", "MOLIMO\nTIŠINU", 480, 340, 86, (30, 70, 110), (240, 242, 240), (30, 70, 110)), PI); uvezi("wall_clock", 32.6, 1.95, 3.44, PI, vis=.28); fluo(32.6, 1.75, PI / 2)
    # ---- ordinacija
    soba_("ordinacija", TER, ULJ, BIJELI, uvp=1.3); prozor_("ordinacija", "ordinacija"); vrata_("ordinacija", "bol_hodnik", BD); G[0] = "ordinacija"
    kutija(36.95, .735, 1.285, 1.50, .032, .67, HRA, bev=.005); [kutija(x, 0, 1.285, .03, .735, .62, HRA, bev=.003) for x in (36.225, 37.675)]; kutija(36.95, .30, 1.56, 1.42, .43, .018, HRA, bev=.003); kutija(37.44, .10, 1.24, .40, .62, .55, HRA, bev=.004); [kutija(37.44, .22 + i * .2, .955, .12, .014, .02, HR) for i in range(3)]
    uvezi("classic_laptop", 37.02, .767, 1.22, PI + .12, sir=.36); uvezi("clipboard", 36.55, .768, 1.20, PI + .25, sir=.23); uvezi("binder_notebook", 37.45, .768, 1.42, .2, sir=.24); uvezi("desk_lamp_arm_01", 36.36, .767, 1.46, 2.4, vis=.46)
    # doktorska stolica na tockovima
    [kutija(36.95 + .15 * math.sin(i * PI * .4), .045, .50 + .15 * math.cos(i * PI * .4), .04, .03, .30, CR, ry=i * PI * .4, bev=.008) for i in range(5)]; [lopta(36.95 + .29 * math.sin(i * PI * .4), .028, .50 + .29 * math.cos(i * PI * .4), .028, GUM) for i in range(5)]; valjak(36.95, .07, .50, .028, .33, CRM); KOZA = mat("koza_crna", (.035, .036, .038), .42, nor=f"{PH}/poly_wool_herringbone/normala.jpg", jac=.15); jastuk(36.95, .39, .51, .48, .09, .47, KOZA, naduv=.2); jastuk(36.95, .56, .275, .44, .52, .075, KOZA, naduv=.22, rx=-.10); [cijev([(36.95 + s * .25, .42, .42), (36.95 + s * .27, .64, .40), (36.95 + s * .27, .65, .62)], .014, CRM) for s in (-1, 1)]
    for x in (36.95, 37.68): uvezi("SchoolChair_01", x, 0, 2.125, PI, vis=.84)
    # lezaj za pregled sa papirnom prostirkom
    for z in (.68, 2.36): [cijev([(38.60 + a, .02, z), (38.60 + a, .50, z)], .018, INO) for a in (0, .50)]; cijev([(38.60, .18, z), (39.10, .18, z)], .012, INO)
    [cijev([(x, .49, .62), (x, .49, 2.42)], .018, INO) for x in (38.60, 39.10)]; jastuk(38.855, .505, 1.52, .62, .11, 1.86, mat("koza_zelena", (.16, .30, .30), .38), naduv=.12); jastuk(38.855, .60, .79, .52, .085, .32, mat("koza_zelena", (.16, .30, .30), .38), naduv=.3); jastuk(38.855, .605, 1.66, .46, .016, 1.50, mat("papir", (.86, .86, .84), .9), naduv=.05)
    # ormar sa staklom i lijekovima
    kutija(35.52, 0, .95, .38, .80, 1.18, MET, bev=.006); kutija(35.335, .80, .95, .015, 1.02, 1.18, MET, bev=0); [kutija(35.52, y, .95, .37, .014, 1.16, mat("polica_staklo", (.72, .80, .80), .1), bev=0) for y in (.82, 1.14, 1.46)]; kutija(35.52, 1.80, .95, .38, .03, 1.18, MET); [kutija(35.52, .80, z, .37, 1.02, .015, MET, bev=0) for z in (.367, 1.533)]; [kutija(35.705, .80, .95 + s * .29, .012, 1.0, .55, STA, bev=0, g="staklo") for s in (-1, 1)]; [kutija(35.72, .42, .95 + s * .07, .02, .12, .015, HR) for s in (-1, 1)]; [kutija(35.72, 1.22, .95 + s * .05, .02, .12, .015, HR) for s in (-1, 1)]
    r = random.Random(3); BOJ = [mat(f"kut{i}", c, .5) for i, c in enumerate(((.80, .80, .78), (.20, .38, .58), (.62, .20, .18), (.24, .50, .36), (.78, .62, .25), (.46, .52, .58)))]
    for y in (.834, 1.154, 1.474):
        z = .42
        while z < 1.46:
            w = r.uniform(.045, .10); h = r.uniform(.08, .20)
            if r.random() < .3: valjak(35.50 + r.uniform(-.04, .05), y, z + w / 2, w * .42, h * .8, mat("bocica", (.30, .16, .06), .15) if r.random() < .5 else BP, bev=.004, seg=14)
            else: kutija(35.50 + r.uniform(-.05, .05), y, z + w / 2, r.uniform(.05, .14), h, w, BOJ[r.randrange(6)], bev=.002)
            z += w + r.uniform(.008, .03)
    kutija(38.875, 0, .225, .62, .82, .42, MET, bev=.006); kutija(38.875, .82, .225, .65, .025, .45, INO, bev=.004); uvezi("medical_box", 38.98, .845, .22, .1, sir=.26); jastuk(38.68, .845, .20, .16, .06, .20, mat("papir", (.86, .86, .84), .9), naduv=.1)
    im = Image.new("RGB", (420, 640), (242, 243, 240)); d = ImageDraw.Draw(im); y = 26
    for t, v in (("E", 130), ("F P", 92), ("T O Z", 70), ("L P E D", 54), ("P E C F D", 42), ("E D F C Z P", 34), ("F E L O P Z D", 26)): b = d.textbbox((0, 0), t, font=fnt(v)); d.text(((420 - b[2]) / 2, y), t, font=fnt(v), fill=(20, 20, 22)); y += v * 1.22 + 8
    im.save("svijet/slike/tablica.jpg", quality=92); tabla(39.2, 1.62, 3.0, .36, .55, "svijet/slike/tablica.jpg", -PI / 2); tabla(38.2, 1.65, 3.5, .52, .38, natpis("ruke.jpg", "PERITE RUKE\nČESTO I TEMELJNO", 720, 520, 62, (245, 248, 250), (28, 104, 140)), PI); radijator(36.9, .06, .9); fluo(36.95, 1.65); uvezi("wall_clock", 37.7, 1.95, 3.44, PI, vis=.28); uvezi("potted_plant_04", 35.58, 0, 3.12, .4, vis=.75) if 0 else None
    for s in (0,): valjak(38.2, 0, .30, .13, .30, INO, bev=.006, r2=.14)
    # ---- hodnik sa cekaonicom i pultom
    soba_("bol_hodnik", TER, ULJ, BIJELI, uvp=1.3); prozor_("bol_hodnik", "bol_hodnik", trake=False); prozor_("bol_hodnik2", "bol_hodnik", trake=False); vrata_("bolnica", "bol_hodnik", MET, .72, MET); G[0] = "bol_hodnik"; NAR = mat("stolica_plava", (.09, .20, .36), .45)
    kutija(32.33, .36, 5.46, 1.70, .05, .06, CRM, bev=.008); [cijev([(x, 0, 5.24), (x, .02, 5.62), (x, .36, 5.46)], .018, CRM) for x in (31.62, 33.04)]
    for x in (31.75, 32.33, 32.91): jastuk(x, .405, 5.32, .47, .055, .44, NAR, naduv=.12); jastuk(x, .50, 5.545, .46, .38, .05, NAR, naduv=.12, rx=-.14); kutija(x, .38, 5.48, .10, .26, .03, CRM, rx=-.1)
    # preko puta ordinacije je zid sa stolicama i obavjestenjima, a ne prozor: kroz otvorena vrata mora da se vidi da je to hodnik
    kutija(36.19, .36, 5.46, 1.12, .05, .06, CRM, bev=.008); [cijev([(x, 0, 5.24), (x, .02, 5.62), (x, .36, 5.46)], .018, CRM) for x in (35.76, 36.62)]
    for x in (35.9, 36.48): jastuk(x, .405, 5.32, .47, .055, .44, NAR, naduv=.12); jastuk(x, .50, 5.545, .46, .38, .05, NAR, naduv=.12, rx=-.14); kutija(x, .38, 5.48, .10, .26, .03, CRM, rx=-.1)
    tabla(36.2, 2.10, 5.8, 1.10, .22, natpis("cekaonica.jpg", "ČEKAONICA", 1100, 220, 140, (245, 248, 250), (28, 104, 140)), PI); tabla(35.86, 1.52, 5.8, .42, .58, natpis("tisina.jpg", "MOLIMO\nZA TIŠINU", 520, 715, 84, (28, 104, 140), (245, 248, 250)), PI); tabla(36.50, 1.52, 5.8, .42, .58, natpis("hitna.jpg", "HITNA POMOĆ\n194", 520, 715, 70, (246, 246, 243), (176, 34, 30)), PI)
    kutija(40.72, 0, 4.70, .48, 1.02, 1.50, BD, bev=.006); kutija(40.68, 1.02, 4.70, .62, .035, 1.58, HRA, bev=.006); kutija(40.47, .12, 4.70, .02, .78, 1.36, ULJ, bev=.003); kutija(41.05, .70, 4.70, .36, .03, 1.45, HRA, bev=.004); uvezi("vintage_telephone_wall_clock", 40.7, 1.055, 5.2, 0, vis=.1) if 0 else None; uvezi("office_notepads", 40.72, 1.055, 5.12, 1.2, sir=.24); uvezi("stationery_supplies", 40.80, 1.055, 4.28, .3, sir=.20); kutija(41.08, .73, 4.62, .05, .30, .48, CR, bev=.008); kutija(41.08, 1.02, 4.62, .02, .001, .01, CR) if 0 else None; ravan([(41.11, .76, 4.85), (41.11, .76, 4.39), (41.11, 1.01, 4.39), (41.11, 1.01, 4.85)], EKR)
    kutija(41.85, 1.25, 4.70, .28, .02, 1.7, HRA); [kutija(41.86, 1.27, 4.05 + i * .075, .24, .30, .062, BOJ[(i * 7) % 6], bev=.002) for i in range(17)]; kutija(41.9, 0, 5.45, .2, .9, .5, BD) if 0 else None; tabla(42.0, 1.95, 4.70, .90, .24, natpis("prijem.jpg", "PRIJEM", 900, 240, 150, (245, 248, 250), (28, 104, 140)), -PI / 2)
    for x, t, f in ((33.0, "SOBA 4", "soba4.jpg"), (35.62, "ORDINACIJA", "ordin.jpg"), (37.35, "WC", "wc.jpg")): tabla(x, 1.72, 3.62, .34, .13, natpis(f, t, 680, 260, 92, (245, 248, 250), (28, 104, 140)), 0)
    # jos jedna vrata koja se ne otvaraju, i klizna sipka uz zid
    for x in (38.05, 40.6): kutija(x, 0, 3.635, .92, 2.08, .05, BP, bev=.004); kutija(x, .02, 3.655, .82, 2.0, .04, BD, bev=.004); kutija(x + .32, 1.02, 3.70, .12, .017, .015, HR); kutija(x + .36, .93, 3.68, .035, .2, .008, HR)
    for a, b in ((30.05, 33.45), (34.55, 35.9), (37.0, 37.5), (38.6, 40.1)): kutija((a + b) / 2, .92, 3.67, b - a, .10, .03, BP, bev=.01); [kutija(u, .94, 3.645, .04, .06, .05, SIV) for u in (a + .15, b - .15)]
    uvezi("wheelchair_01", 30.62, 0, 4.15, 1.9, vis=.92); uvezi("korean_fire_extinguisher_01", 37.45, 0, 5.62, PI, vis=.52); uvezi("potted_plant_04", 33.75, 0, 5.45, 1.0, vis=.85); [kutija(33.75, 0, 5.45, .30, .24, .30, BD, bev=.02)] if 0 else None; uvezi("wall_clock", 35.2 + .3, 2.12, 3.68, 0, vis=.30); radijator(40.1, 5.74, .7); radijator(32.3, 5.74, .75) if 0 else None
    fluo(32.0, 4.7); fluo(35.2, 4.7); fluo(38.4, 4.7); fluo(40.9, 4.7); tabla(34.0, 1.70, 5.8, .40, .55, natpis("posjete.jpg", "POSJETE\n\n15:00 - 16:00\n\nsvaki dan", 520, 715, 58, (30, 60, 90), (240, 242, 240), (30, 100, 140)), PI)
    zid("x", 42.0, 3.62, 5.8, -1, BIJELI, (), 0, .01) if 0 else None
    # ---- balkon (na spratu: dole je dvoriste bolnice)
    G[0] = "balkon"; x0, z0, x1, z1 = SOBE["balkon"]; ravan([(x0 - .15, 0, z1 + .1), (x1, 0, z1 + .1), (x1, 0, z0 - .1), (x0 - .15, 0, z0 - .1)], mat("plocice_balkon", rough=.7, tex="svijet/slike/teraco.jpg", tint=(.72, .72, .70)), uv=1.1); kutija((x0 + x1) / 2 - .06, -.22, 1.75, x1 - x0 + .2, .215, 3.75, BET, bev=.01)
    vr, pr = rupe_("x", 29.75, -.25, 6.05); zid("x", 29.75, -.25, 6.05, -1, FAS, [(v["a"], v["b"], 0, 2.05) for v in vr] + [p[2:6] for p in pr], -3.4, 3.5)
    kutija(28.27, 1.0, 1.75, .06, .045, 3.62, CRM, bev=.012); [kutija(28.27, y, 1.75, .025, .025, 3.6, CRM) for y in (.10, .90)]; [kutija(28.27, .11, z0 + .02 + i * .1015, .014, .80, .014, CRM, bev=0) for i in range(35)]; [kutija(28.27, 0, z, .045, 1.02, .045, CRM) for z in (-.03, 1.75, 3.53)]
    for z in (-.05, 3.55): kutija((28.27 + x1) / 2, 1.0, z, x1 - 28.27, .045, .05, CRM); kutija((28.27 + x1) / 2, .10, z, x1 - 28.27, .025, .025, CRM); [kutija(28.36 + i * .1, .11, z, .014, .80, .014, CRM, bev=0) for i in range(14)]
    uvezi("plastic_monobloc_chair_01", 29.22, 0, .62, -PI / 2, vis=.84); uvezi("potted_plant_04", 29.45, .16, 3.22, .5, vis=.5); valjak(29.45, 0, 3.22, .10, .20, mat("saksija", (.42, .20, .12), .9), r2=.14); uvezi("exterior_aircon_unit", 29.55, 2.25, 1.45, -PI / 2, sir=.75) if 0 else None; kutija(29.70, 2.2, 1.0, .05, .16, .20, BP, bev=.01); kutija(29.66, 2.18, 1.0, .05, .05, .14, FLU)
    # ---- ono sto se vidi sa balkona i kroz prozore sobe: park, staza i zgrade, jedan sprat nize
    G[0] = "bol_dolje"; Y = -3.4; ravan([(-10, Y, 40), (45, Y, 40), (45, Y, -60), (-10, Y, -60)], TRA, uv=2.4); ravan([(20.5, Y + .02, 40), (23.2, Y + .02, 40), (23.2, Y + .02, -60), (20.5, Y + .02, -60)], STZ, uv=1.6); ravan([(8, Y + .02, 40), (15, Y + .02, 40), (15, Y + .02, -60), (8, Y + .02, -60)], ASF, uv=3)
    for i in range(14): ravan([(11.42, Y + .03, -50 + i * 6), (11.58, Y + .03, -50 + i * 6), (11.58, Y + .03, -53 + i * 6), (11.42, Y + .03, -53 + i * 6)], BIO)
    zgrada(-2, 4, 26, 11, 5, FAS, PI / 2, Y, SIV); zgrada(0, -27, 24, 12, 4, FA2, PI / 2, Y, CRI); zgrada(26, -40, 30, 12, 5, FA3, 0, Y, SIV); zgrada(52, -34, 18, 12, 3, FA2, 0, Y, CRI)
    for i, (x, z, h) in enumerate(((25.2, 5.5, 6.4), (25.6, -4.2, 5.6), (18.0, 1.0, 6.6), (18.6, -10, 6.0), (31.0, -8.5, 6.8), (35.5, -10.5, 6.2), (39.5, -8.0, 5.8), (26, -15, 6.4))): drvce(x, z, h, 40 + i, 1.1, Y, "bol_lisce2")
    [uvezi("modular_street_seating", 19.4, Y + .02, z, PI / 2, sir=1.8) for z in ()]; valjak(23.6, Y, 1.6, .05, 4.3, CRM, r2=.035); kutija(23.35, Y + 4.25, 1.6, .55, .07, .16, SIV, bev=.02)
    kutija(36, 2.8, 2.9, 12.5, 3.6, 6.3, FAS, bev=0); zid("z", -.25, 29.75, 42.25, -1, FAS, [p[2:6] for n, p in PROZORI.items() if n in ("bol_soba", "ordinacija")], -3.4, 2.8)
    # ---- ispred bolnice
    G[0] = "bol_vani"; zid("z", 6.05, 29.75, 42.25, 1, FAS, [(VRATA["bolnica"]["a"], VRATA["bolnica"]["b"], 0, 2.05)] + [p[2:6] for n, p in PROZORI.items() if n.startswith("bol_hodnik")], 0, 6.9); zid("z", 6.05, 22, 29.75, 1, FAS, (), 0, 6.9); zid("z", 6.05, 42.25, 50, 1, FAS, (), 0, 6.9)
    for x in list(range(23, 50, 3)):
        for y in ((1.0, 4.35) if x < 29 or x > 42 else (4.35,)): kutija(x + .6, y, 6.06, 1.7, 1.45, .03, PRF, bev=0); [kutija(x + .6 + u, y, 6.08, .07, 1.45, .05, BP, bev=0) for u in (-.85, 0, .85)]; [kutija(x + .6, y + v, 6.08, 1.75, .06, .05, BP, bev=0) for v in (0, 1.42)]; kutija(x + .6, y - .05, 6.12, 1.85, .04, .16, SIV)
    kutija(36, 3.25, 6.08, 28, .18, .06, SOK, bev=0); kutija(36, 0, 6.07, 28, .50, .05, SOK, bev=0) if 0 else [kutija((a + b) / 2, 0, 6.07, b - a, .50, .05, SOK, bev=0) for a, b in ((22, 38.12), (39.28, 50))]; kutija(36, 6.9, 6.0, 28.4, .25, .7, SOK, bev=.01)
    kutija(38.7, 2.55, 7.1, 3.1, .14, 2.0, BET, bev=.015); [valjak(38.7 + s * 1.35, 0, 7.95, .055, 2.55, INO) for s in (-1, 1)]; kutija(38.7, 2.52, 7.1, .5, .04, .5, FLU); tabla(38.7, 3.0, 8.1, 2.6, .46, natpis("bolnica.jpg", "OPŠTA BOLNICA", 1300, 230, 140, (248, 250, 252), (24, 92, 130)), 0, .05)
    c = (41.2, 4.6); kutija(c[0] + .6, 5.0, 6.10, .9, .28, .05, CRV) if 0 else None; ravan([(a, .012, b) for a, b in ((37.9, 8.0), (39.5, 8.0), (39.5, 6.3), (37.9, 6.3))], mat("otirac", (.07, .07, .075), 1))
    ulica(8, 64, 6.05, 8.8, 15.2, "bol_vani"); ravan([(8, 0, 60), (64, 0, 60), (64, 0, 15.33), (8, 0, 15.33)], TRA, uv=2.4)
    for z in (6.45, 6.60, 6.75): kutija(41.72, .42, z, 1.55, .035, .12, HRA, bev=.006)
    for y in (.60, .76): kutija(41.72, y, 6.36, 1.55, .10, .03, HRA, rx=.12, bev=.006)
    for dx in (-.65, .65): kutija(41.72 + dx, 0, 6.80, .06, .42, .06, CRM); kutija(41.72 + dx, 0, 6.42, .06, .88, .05, CRM, rx=.08); kutija(41.72 + dx, .38, 6.6, .05, .04, .42, CRM)
    uvezi("metal_trash_can", 43.1, 0, 6.6, 0, vis=.75); uvezi("wheelchair_01", 36.6, 0, 6.55, .3, vis=.92); uvezi("street_lamp_01", 31.6, 0, 8.35, PI / 2, vis=4.6)
    for i, (x, z, h) in enumerate(((27.5, 17.5, 6.6), (33.6, 18.4, 7.2), (40.2, 17.2, 6.4), (47.0, 18.0, 6.9), (21, 18.6, 6.6))): drvce(x, z, h, 60 + i, 1.1, 0, "bol_lisce")
    zgrada(24, 34, 20, 11, 3, FA2, 0, 0, CRI); zgrada(49, 36, 22, 11, 4, FA3, 0, 0, SIV); zgrada(2, 30, 16, 11, 3, FAS, .3, 0, CRI)
    return dict(PECE={"bol_soba": 2048, "ordinacija": 2048, "bol_hodnik": 2048, "balkon": 1024, "bol_vani": 2048, "bol_dolje": 1024})


# ================= prodavnica =================
def roba(x, y, z, w, d, ry, sj, visi=.24, sir=(.05, .13)):
    """Red robe na polici: kutije, konzerve i flase raznih boja. x z sredina police, w duzina, d dubina, ry kuda gleda."""
    r = random.Random(sj); si, co = math.sin(ry), math.cos(ry); u = -w / 2 + .03; P = lambda u, v: (x + co * u + si * v, z - si * u + co * v)
    while u < w / 2 - .06:
        vr = r.random(); s = r.uniform(*sir); h = min(visi, r.uniform(.10, visi)); m = ROBA[r.randrange(len(ROBA))]; n = r.randint(1, 3)
        for k in range(n):
            if u + s > w / 2 - .02: break
            for v in (d / 2 - .10,) + ((d / 2 - .24,) if d > .4 else ()):
                a, b = P(u + s / 2, v)
                if vr < .30: valjak(a, y, b, s * .46, h * .75, m, seg=14, bev=.003)
                elif vr < .48: valjak(a, y, b, s * .40, h * .72, m, seg=12); valjak(a, y + h * .72, b, s * .40, h * .16, m, r2=s * .16, seg=12); valjak(a, y + h * .88, b, s * .15, h * .10, BP, seg=10)
                else: kutija(a, y, b, s * .94, h, .10, m, ry=ry, bev=.002)
            u += s + .006
        u += r.uniform(.004, .03)


def etikete(f, sj):                         # slika sa etiketama za robu: bez pravih marki
    r = random.Random(sj); im = Image.new("RGB", (256, 256)); d = ImageDraw.Draw(im); a, b, c = BOJE_R[sj % len(BOJE_R)]
    d.rectangle((0, 0, 256, 256), fill=a); d.rectangle((0, 90, 256, 170), fill=b if r.random() < .5 else (238, 236, 228)); d.ellipse((78, 92, 178, 168), fill=c); d.rectangle((0, 226, 256, 256), fill=c)
    for i in range(3): d.rectangle((60, 184 + i * 13, 196 - i * 22, 189 + i * 13), fill=(235, 235, 230))
    im.save(f"svijet/slike/{f}", quality=88); return f"svijet/slike/{f}"


ROBA = []
BOJE_R = [((196, 40, 34), (244, 232, 200), (226, 170, 40)), ((236, 232, 220), (40, 92, 150), (200, 50, 40)), ((226, 176, 60), (240, 236, 224), (120, 60, 30)), ((38, 88, 146), (242, 240, 234), (226, 176, 60)), ((222, 206, 176), (150, 74, 36), (90, 50, 30)), ((62, 118, 66), (240, 234, 212), (206, 60, 44)), ((214, 110, 40), (248, 240, 220), (150, 40, 30)), ((240, 238, 232), (70, 130, 90), (40, 90, 60)), ((120, 34, 40), (232, 214, 180), (210, 160, 70)), ((206, 200, 190), (196, 60, 60), (60, 60, 70)), ((250, 226, 120), (198, 44, 36), (250, 250, 240))]


def prodavnica():
    global ROBA
    ROBA = [mat(f"roba{i}", rough=.45, tex=etikete(f"roba{i}.jpg", 11 + i)) for i in range(11)]; PLP = mat("plocice_prod", tex=siva("plocice_prod.jpg", "large_floor_tiles_02", 172, .7, .25), nor=f"{PH}/large_floor_tiles_02/normala.jpg", hrap=f"{PH}/large_floor_tiles_02/hrapavost.jpg", jac=.4); POL = mat("polica_metal", (.76, .77, .76), .4, .1)
    soba_("prodavnica", PLP, BIJELI, uvp=1.6, vis=2.9); prozor_("izlog", "prodavnica", CRM, False, True, STP2); prozor_("izlog2", "prodavnica", CRM, False, False, STP2); vrata_("prodavnica", "prodavnica", CRM, .80, CRM, PLP); G[0] = "prodavnica"
    zid("z", 6.0, 50, 58, -1, BIJELI, (), VIS, 2.9) if 0 else None
    # police uz zadnji zid
    def regal(x, z, w, d, ry, H, nivoi, sj, visi):
        si, co = math.sin(ry), math.cos(ry); L = lambda u, v: (x + co * u + si * v, z - si * u + co * v); a, b = L(0, -d / 2 + .012); kutija(a, .08, b, w, H - .08, .024, POL, ry=ry, bev=0); a, b = L(0, 0); kutija(a, 0, b, w, .12, d, POL, ry=ry, bev=.004)
        for s in (-1, 1): a, b = L(s * (w / 2 - .012), 0); kutija(a, .08, b, .024, H - .08, d, POL, ry=ry, bev=.003)
        for i, y in enumerate(nivoi):
            a, b = L(0, 0); kutija(a, y - .022, b, w - .03, .022, d - .02, POL, ry=ry, bev=0) if y > .13 else 0; a, b = L(0, d / 2 - .002); kutija(a, y - .045, b, w - .03, .045, .008, mat("cijene", (.82, .80, .70), .5), ry=ry, bev=0); roba(*[*L(0, 0)][:1], y + .001, L(0, 0)[1], w - .06, d, ry, sj * 10 + i, visi)
    for i in range(4): regal(50.55 + i * 1.02 + .02, .24, 1.0, .44, 0, 2.0, (.125, .52, .90, 1.28, 1.66), 5 + i, .28)
    # hljeb i pecivo: drvena kosa polica
    kutija(55.35, 0, .24, 1.55, .80, .44, HRA, bev=.006); kutija(55.35, .80, .02, 1.55, 1.2, .03, HRA, bev=0); HLJ = mat("hljeb", (.46, .25, .10), .85)
    for j, y in enumerate((.86, 1.22, 1.58)):
        kutija(55.35, y - .03, .23, 1.5, .02, .40, HRA, rx=.10, bev=.003); kutija(55.35, y - .03, .43, 1.5, .06, .015, HRA, bev=.003)
        for i in range(6 if j else 8): x = 54.70 + i * (.25 if j else .185); lopta(x, y + .045, .24, .072 if j else .062, HLJ, sy=.75) if j != 1 else zavrsi(novo("l", C(x, y + .05, .23), (.0, 0, .1 * i), (.055, .16, .055), kind="lopta", u=20, v=12, r=1), HLJ, 1, 0, True)
    [uvezi("croissant", 54.75 + i * .15, .835, .33, .6 + i, sir=.13) for i in range(3)]; tabla(55.35, 2.18, .0, 1.2, .24, natpis("hljeb.jpg", "HLJEB I PECIVO", 1200, 240, 120, (250, 244, 230), (110, 60, 28)), 0, .03)
    regal(56.98, .24, 1.15, .44, 0, 2.0, (.125, .52, .90, 1.28, 1.66), 15, .28)
    # frizider sa picem
    for z in (1.26, 2.24):
        kutija(50.30, 0, z, .58, .16, .97, CR, bev=.004); kutija(50.03, .16, z, .05, 1.82, .97, BP, bev=0); [kutija(50.30, .16, z + s * .47, .58, 1.82, .03, BP, bev=.004) for s in (-1, 1)]; kutija(50.30, 1.86, z, .58, .16, .97, mat("t_pice", rough=.4, tex=natpis("pice.jpg", "OSVJEŽENJE", 900, 150, 96, (250, 250, 252), (22, 78, 140))), bev=.004); kutija(50.32, 1.80, z, .4, .025, .86, FLU, bev=0)
        for i, y in enumerate((.20, .53, .86, 1.19, 1.50)): kutija(50.30, y - .018, z, .52, .012, .90, INO, bev=0); roba(50.32, y, z, .88, .46, PI / 2, 60 + i + int(z * 7), .25, (.062, .078))
        kutija(50.60, .18, z, .012, 1.68, .88, STA, bev=0, g="staklo"); [kutija(50.605, .17, z + s * .455, .035, 1.70, .045, CR) for s in (-1, 1)]; [kutija(50.605, y, z, .035, .045, .94, CR) for y in (.16, 1.83)]; kutija(50.645, .85, z + .40, .03, .40, .025, HR)
    # srednja polica, roba sa obje strane
    regal(52.95, 2.55, 2.66, .40, PI, 1.55, (.125, .50, .86, 1.20), 31, .27); regal(52.95, 2.95, 2.66, .40, 0, 1.55, (.125, .50, .86, 1.20), 41, .27)
    # voce i povrce u gajbama pod izlogom
    for i, (ime, sir, n) in enumerate((("food_apple_01", .078, 26), ("lemon", .066, 24), ("yellow_onion", .078, 22), ("sweet_potato", .12, 12), ("food_lime_01", .060, 24), ("bananas", .22, 5))):
        x = 50.90 + (i % 6) * .50; y = .52; z = 5.55; kutija(x, 0, z + .05, .46, .50, .50, DAP, bev=.004); r = random.Random(70 + i)
        [kutija(x + s * .225, y - .02, z, .018, .15, .60, DAP, rx=.14, bev=.002) for s in (-1, 1)]; [kutija(x, y - .02 - s * .035, z + s * .30, .47, .15, .018, DAP, bev=.002) for s in (-1, 1)]; kutija(x, y - .03, z, .45, .015, .60, DAP, rx=.14, bev=0)
        for k in range(n): a, b = (k % 4 - 1.5) * sir * 1.12, ((k // 4) % 6 - 2.5) * sir * 1.12; h = .06 + (k // 24) * sir * .7; uvezi(ime, x + a + r.uniform(-.008, .008) if n > 6 else x, y + h - .10 * b + r.uniform(-.006, .01), z + (b if n > 6 else (k - 2) * .10), r.uniform(0, 6), sir=sir * r.uniform(.92, 1.06))
        tabla(x, y + .30, z + .30, .16, .11, natpis(f"cijena{i}.jpg", ("1,80", "2,40", "1,10", "2,90", "3,20", "2,60")[i], 320, 220, 120, (170, 20, 20), (252, 246, 200)), PI, .006)
    # kasa
    kutija(56.49, 0, 3.82, .66, .92, 2.20, BD, bev=.006); kutija(56.49, .92, 3.82, .74, .045, 2.26, mat("pult_tamni", (.16, .13, .11), .35), bev=.008); kutija(56.145, .10, 3.82, .02, .74, 2.0, HRA, bev=.003); uvezi("CashRegister_01", 56.60, .965, 3.30, -PI / 2 + PI, sir=.40)
    kutija(56.45, .966, 4.25, .30, .015, .34, STA, bev=.003); kutija(56.36, .966, 4.70, .28, .20, .30, mat("t_zvake", rough=.4, tex="svijet/slike/roba3.jpg"), bev=.004); roba(56.33, 1.17, 4.70, .26, .22, -PI / 2, 91, .10, (.03, .05)); uvezi("office_notepads", 56.62, .965, 3.75, .8, sir=.16)
    kutija(57.86, 0, 3.75, .24, .72, 3.0, BD, bev=.004); kutija(57.985, .72, 3.75, .02, 1.28, 3.0, HRA, bev=0)
    for i, y in enumerate((.80, 1.08, 1.36, 1.64, 1.88)): kutija(57.87, y - .016, 3.75, .22, .016, 2.96, HRA, bev=0); roba(57.87, y, 3.75, 2.9, .22, -PI / 2, 100 + i, .20 if i else .24, (.05, .09))
    tabla(58.0, 2.42, 3.75, 1.5, .28, natpis("kasa.jpg", "KASA", 1000, 190, 130, (250, 248, 240), (150, 32, 28)), -PI / 2, .03); uvezi("plastic_crate_01", 57.55, 0, 5.62, .1, sir=.50); uvezi("cardboard_box_01", 57.5, .30, 5.6, .3, sir=.42) if 0 else None; uvezi("wicker_basket_01", 54.35, 0, 5.72, .2, sir=.36); uvezi("WetFloorSign_01", 51.2, 0, 4.6, .8, vis=.60) if 0 else None
    for x in (51.6, 54.6): [fluo(x, z, PI / 2, 1.5, 2.9) for z in (1.6, 4.1)]
    fluo(57.2, 3.2, PI / 2, 1.5, 2.9); uvezi("wall_clock", 53.4, 2.35, .06, 0, vis=.32); uvezi("security_camera_01", 57.7, 2.55, .35, -2.2, sir=.18) if 0 else None
    # ---- ispred
    G[0] = "prod_vani"; vr, pr = rupe_("z", 6.0, 49.75, 58.25); zid("z", 6.25, 49.75, 58.25, 1, FAS, [(v["a"], v["b"], 0, 2.05) for v in vr] + [p[2:6] for p in pr], 0, 4.4); zid("x", 58.25, -.25, 6.25, 1, FAS, (), 0, 4.4); zid("x", 49.75, -.25, 6.25, -1, FAS, (), 0, 4.4); [kutija((a + b) / 2, 0, 6.265, b - a, .42, .03, SOK, bev=0) for a, b in ((49.75, 54.52), (55.68, 58.27))]; kutija(54, 4.4, 3.0, 8.9, .22, 6.9, SOK, bev=.01)
    tabla(54.0, 3.05, 6.25, 6.4, .62, natpis("market.jpg", "MINI MARKET", 2000, 194, 150, (252, 250, 244), (156, 30, 28)), 0, .08); TEN = mat("tenda", rough=.9, tex="svijet/slike/lan.jpg", tint=(.55, .12, .10)); TE2 = mat("tenda2", rough=.9, tex="svijet/slike/lan.jpg", tint=(.95, .92, .85))
    for i in range(22): x = 50.3 + i * .345; p = [(x, 2.62, 6.28), (x + .345, 2.62, 6.28), (x + .345, 2.30, 7.35), (x, 2.30, 7.35)]; ravan(p[::-1], TEN if i % 2 else TE2); ravan(p, TEN if i % 2 else TE2); q = [(x, 2.30, 7.35), (x + .345, 2.30, 7.35), (x + .345, 2.14, 7.36), (x, 2.14, 7.36)]; ravan(q[::-1], TEN if i % 2 else TE2); ravan(q, TEN if i % 2 else TE2)
    [cijev([(x, 2.62, 6.27), (x, 2.29, 7.34)], .012, CRM) for x in (50.3, 54.1, 57.9)]; kutija(54.6 - .45, 1.35, 6.26, .30, .42, .02, mat("t_radno", rough=.5, tex=natpis("radno.jpg", "RADNO VRIJEME\n\n07:00 - 21:00\nnedjelja\n08:00 - 14:00", 420, 590, 42, (40, 40, 44), (240, 240, 236), (156, 30, 28))), bev=0)
    ulica(26, 84, 6.25, 8.8, 15.2, "prod_vani"); ravan([(26, 0, 60), (84, 0, 60), (84, 0, 15.33), (26, 0, 15.33)], TRA, uv=2.4)
    for i in range(3): uvezi("plastic_crate_01", 57.35, .0 + i * .30, 6.62, .05 * i, sir=.52) if i < 2 else None
    uvezi("metal_trash_can", 50.25, 0, 6.65, 0, vis=.75); uvezi("street_lamp_01", 60.3, 0, 8.35, PI / 2, vis=4.6); uvezi("planter_box_01", 59.8, 0, 7.0, 0, sir=1.1) if 0 else None
    zgrada(41.5, 1.6, 13.5, 9.0, 2, FA2, 0, 0, CRI); zgrada(68.5, 1.4, 14, 9.4, 2, FA3, 0, 0, CRI)
    for i, (x, z, h) in enumerate(((44, 17.8, 6.8), (51.2, 18.6, 7.2), (58.4, 17.4, 6.4), (66.0, 18.4, 7.0), (36, 18.2, 6.6))): drvce(x, z, h, 80 + i, 1.1, 0, "prod_lisce")
    zgrada(40, 34, 18, 11, 3, FAS, .1, 0, CRI); zgrada(63, 35, 20, 11, 4, FA2, -.05, 0, SIV); zgrada(86, 30, 16, 11, 3, FA3, -.3, 0, CRI)
    return dict(PECE={"prodavnica": 2048, "prod_vani": 2048})


# ================= bakina kuca: stara kuhinja i dvoriste ispred nje =================
def krpara(f):                              # tkana krpara: uske sarene pruge
    r = np.random.default_rng(12); a = np.zeros((512, 1024, 3), "f4"); B = np.array([(.55, .16, .14), (.80, .74, .62), (.20, .26, .36), (.62, .50, .30), (.26, .33, .24), (.74, .68, .58), (.42, .14, .16)]); x = 0
    while x < 1024: w = int(r.integers(10, 46)); a[:, x:x + w] = B[r.integers(0, len(B))] * r.uniform(.85, 1.1); x += w
    a *= 1 + .16 * r.standard_normal((512, 1, 1)) * .5 + .05 * r.standard_normal((512, 1024, 1)); Image.fromarray((np.clip(a, 0, 1) * 255).astype("u1")).save(f"svijet/slike/{f}", quality=90); return f"svijet/slike/{f}"


def stari_pejzaz(f):                        # izblijedjela slika sela na zidu
    im = Image.new("RGB", (600, 420), (196, 190, 168)); d = ImageDraw.Draw(im); d.polygon([(0, 230), (130, 120), (260, 210), (400, 90), (600, 220), (600, 420), (0, 420)], fill=(140, 142, 128)); d.rectangle((0, 260, 600, 420), fill=(150, 142, 98)); d.polygon([(270, 420), (300, 262), (318, 262), (380, 420)], fill=(186, 170, 132)); d.rectangle((120, 236, 190, 284), fill=(206, 196, 172)); d.polygon([(110, 238), (155, 204), (200, 238)], fill=(140, 82, 62)); [d.ellipse((x, y, x + 46, y + 56), fill=(98, 108, 70)) for x, y in ((60, 226), (210, 220), (430, 214), (490, 232))]
    im.save(f"svijet/slike/{f}", quality=88); return f"svijet/slike/{f}"


def baka():
    X, D_ = 90.0, 4.4; KRC = mat("krec", (.88, .87, .82), .95); ZELB = mat("zelena_boja", (.56, .66, .58), .5); PLP = ph("pod_baka", "old_planks_02", tint=(1.05, .92, .78)); STO_ = mat("stolnjak", rough=.9, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.86, .82, .72)); LIV = mat("liveno", (.045, .043, .042), .55, .7); KRP = mat("krpara", rough=1, tex=krpara("krpara.jpg"), nor=f"{PH}/rough_linen/normala.jpg", jac=1.2)
    soba_("baka_kuh", PLP, ZELB, KRC, 1.10, 1.4, lajsna=TAM); prozor_("baka", "baka_kuh", TAM, False, True); prozor_("baka2", "baka_kuh", TAM, False, True); vrata_("baka", "baka_kuh", ZELB, .42, TAM, PLP); G[0] = "baka_kuh"
    for i in range(4): kutija(X + .6 + i * 1.2, VIS - .13, D_ / 2, .13, .13, D_, TAM, bev=.01)          # grede
    q = .025; pr = [(90.95, 2.12, 4.36), (92.45, 2.12, 4.36)]; cijev(pr, .011, MES)                     # karirane zavjesice na prozoru
    for a, b in ((90.98, 91.28), (92.12, 92.42)):
        for i in range(7): u = a + (b - a) * (i + .5) / 7; valjak(u, 1.02, 4.355, .026, 1.09, STO_, seg=10)
    # sporet na drva sa cunkom i dimnjakom
    sx, sz = 93.95, .36; kutija(sx, .10, sz, .92, .70, .58, EM, bev=.012); kutija(sx, .80, sz, .98, .035, .64, LIV, bev=.008); [kutija(sx + a, 0, sz + b, .05, .10, .05, LIV) for a in (-.40, .40) for b in (-.23, .23)]
    kutija(sx - .24, .42, sz + .295, .34, .24, .02, EM, bev=.006); kutija(sx + .18, .22, sz + .295, .42, .42, .02, EM, bev=.006); kutija(sx - .24, .20, sz + .295, .34, .16, .02, EM, bev=.006); cijev([(sx + .02, .69, sz + .335), (sx + .34, .69, sz + .335)], .009, MES); cijev([(sx - .36, .70, sz + .335), (sx - .12, .70, sz + .335)], .009, MES); cijev([(sx - .46, .86, sz + .36), (sx + .46, .86, sz + .36)], .010, MES)
    valjak(sx - .22, .836, sz, .125, .006, CRM); valjak(sx + .20, .836, sz + .02, .10, .006, CRM); cijev([(sx + .30, .83, .20), (sx + .30, 1.92, .20), (sx + .30, 2.02, .02)], .060, LIV); uvezi("pot_enamel_01", sx - .22, .842, sz, .4, sir=.26)
    kutija(sx - .02, 0, sz + .62, .60, .012, .44, LIV, bev=0); kutija(94.60, 0, .95, .34, .30, .42, DAP, bev=.006); r = random.Random(3)
    for i in range(9): valjak(94.52 + (i % 3) * .085, .26 + (i // 3) * .075, .95 + r.uniform(-.02, .02), .040, .34, KOR, rot=(PI / 2, 0, r.uniform(-.1, .1)), seg=9)
    # kredenca, sudopera, radna daska
    uvezi("painted_wooden_cabinet", 90.52, 0, .28, 0, vis=1.88); kutija(92.10, 0, .30, 1.90, .84, .56, ZELB, bev=.006); kutija(92.10, .84, .31, 1.96, .035, .62, HRA, bev=.006); [kutija(91.32 + i * .475, .10, .586, .44, .66, .014, mat("zelena_svj", (.42, .54, .47), .5), bev=.005) for i in range(4)]; [lopta(91.48 + i * .475, .62, .60, .014, MES) for i in range(4)]
    kutija(92.55, .80, .31, .52, .082, .42, KER, bev=.02); kutija(92.55, .884, .31, .42, .002, .32, mat("sudo_dno", (.60, .60, .58), .3), bev=0); cijev([(92.55, .88, .06), (92.55, 1.16, .06), (92.55, 1.19, .20), (92.55, 1.13, .22)], .012, HR); uvezi("wooden_bowl_02", 91.55, .876, .30, .3, sir=.24); [valjak(91.95 + i * .11, .876, .20, .045, .14, mat("tegla", (.55, .60, .55), .1, prozirno=.35), g="staklo") for i in range(3)]; [valjak(91.95 + i * .11, .88, .20, .040, .10, m) for i, m in enumerate((CRV, mat("pekmez", (.10, .02, .03), .3), mat("med", (.62, .34, .06), .2)))]
    kutija(94.70, 1.50, 1.35, .20, .025, .80, HRA, bev=.004); [valjak(94.70, 1.526, 1.05 + i * .15, .040, .10, m) for i, m in enumerate((KER, PLA, KER, CRV, KER))]
    # sto sa stolnjakom i cetiri stolice
    cx, cz = 92.35, 2.62; kutija(cx, .715, cz, 1.24, .035, .76, HRA, bev=.006); [kutija(cx + a, 0, cz + b, .06, .715, .06, HRA) for a in (-.55, .55) for b in (-.31, .31)]; kutija(cx, .752, cz, 1.27, .004, .79, STO_, bev=0); [kutija(cx, .62, cz + b, 1.27, .134, .004, STO_, bev=0) for b in (-.396, .396)]; [kutija(cx + a, .62, cz, .004, .134, .79, STO_, bev=0) for a in (-.636, .636)]
    for x, z_, a in ((cx - .34, cz - .68, 0), (cx + .34, cz - .68, 0), (cx - .34, cz + .68, PI), (cx + .34, cz + .68, PI)): uvezi("painted_wooden_chair_01", x, 0, z_, a, vis=.92)
    uvezi("ceramic_vase_01", cx + .05, .757, cz, 0, vis=.20)
    # stara klupa sa jastucima (otomana) uz lijevi zid, krpare na podu
    kutija(90.40, 0, 2.95, .74, .26, 1.86, HRA, bev=.006); jastuk(90.41, .25, 2.95, .74, .20, 1.84, CB_, naduv=.12); [jastuk(90.13, .43, z_, .16, .38, .56, m, naduv=.4, rx=0, ry=0) for z_, m in ((2.35, ROZ), (2.95, STO_), (3.55, ZEL))]
    kutija(91.45, .001, 1.30, .001, .001, .001, KRP) if 0 else None; ravan([(91.05, .006, 1.55), (94.15, .006, 1.55), (94.15, .006, .92), (91.05, .006, .92)], KRP, [(0, 0), (1, 0), (1, .4), (0, .4)]); ravan([(93.45, .006, 4.25), (94.25, .006, 4.25), (94.25, .006, 2.2), (93.45, .006, 2.2)], KRP, [(0, 0), (0, .4), (1, .4), (1, 0)])
    # zidovi: sat, slika, porodicni ram, vjesalica
    uvezi("vintage_telephone_wall_clock", 93.10, 1.60, .10, 0, vis=.34) if 0 else uvezi("wall_clock", 93.12, 1.78, .06, 0, vis=.28); slika_na_zidu(X, 1.72, 2.95, .58, .40, stari_pejzaz("pejzaz.jpg"), PI / 2, TAM); uvezi("standing_picture_frame_01", 90.52, 1.885, .30, .1, vis=.22); uvezi("wicker_basket_01", 94.55, 0, 1.75, .3, sir=.36); uvezi("potted_plant_04", 91.70, .955, 4.33, .4, vis=.24)
    kutija(94.78, 1.62, 3.2, .025, .10, .80, TAM); [cijev([(94.76, 1.66, 2.95 + i * .25), (94.69, 1.65, 2.95 + i * .25), (94.68, 1.70, 2.95 + i * .25)], .007, MES) for i in range(3)]; valjak(92.35, VIS - .42, 2.62, .15, .14, EM, r2=.05); valjak(92.35, VIS - .30, 2.62, .005, .30, CR); lopta(92.35, VIS - .44, 2.62, .045, SJAJ)
    # ---- dvoriste ispred: bijela kuca, klupa pod prozorom, drveni trijem, staza, tarabe, put
    G[0] = "baka_vani"; vr, pr = rupe_("z", D_, 89.75, 95.05); FSM = mat("krec_vani", (.80, .79, .74), .95); RU = [(v["a"], v["b"], 0, 2.05) for v in vr] + [p[2:6] for p in pr]
    zid("z", 4.65, 86.6, 95.05, 1, FSM, RU, 0, 2.9); zid("x", 95.05, -4, 4.65, 1, FSM, (), 0, 2.9); zid("x", 86.6, -4, 4.65, -1, FSM, (), 0, 2.9)
    for a, b in ((86.6, 93.33), (94.36, 95.05)): kutija((a + b) / 2, 0, 4.665, b - a, .34, .03, SOK, bev=0)
    kutija(88.2, .98, 4.66, 1.10, 1.10, .04, PRF, bev=0); [kutija(88.2 + a, .93, 4.685, .07, 1.20, .04, ZELB) for a in (-.56, 0, .56)]; [kutija(88.2, y, 4.685, 1.18, .07, .04, ZELB) for y in (.93, 2.06)]
    for s_ in (0, 1): p = [(86.0, 2.78 if s_ else 4.75, 6.15 if s_ else .3), (95.65, 2.78 if s_ else 4.75, 6.15 if s_ else .3)]
    ravan([(86.0, 2.72, 6.2), (95.65, 2.72, 6.2), (95.65, 4.9, .3), (86.0, 4.9, .3)], CRI, uv=1.6); ravan([(86.0, 4.9, .3), (95.65, 4.9, .3), (95.65, 2.72, -5.4), (86.0, 2.72, -5.4)], CRI, uv=1.6); ravan([(86.0, 2.70, 6.2), (86.0, 2.74, 4.6), (95.65, 2.74, 4.6), (95.65, 2.70, 6.2)], DAP, uv=1.4); kutija(90.82, 2.62, 6.16, 9.65, .12, .05, TAM)
    for x in (86.4, 89.6, 92.7, 95.3): kutija(x, 0, 6.0, .12, 2.64, .12, TAM, bev=.01)
    kutija(90.8, -.14, 5.45, 9.4, .145, 1.55, BET, bev=.012); kutija(93.85, -.14, 6.42, 1.3, .07, .36, BET, bev=.01)
    kutija(91.3, .40, 4.98, 1.7, .045, .38, DAP, bev=.008); [kutija(91.3 + a, 0, 4.98, .07, .40, .32, DAP) for a in (-.70, .70)]; kutija(91.3, .55, 4.74, 1.7, .24, .03, DAP, bev=.005)
    [uvezi("potted_plant_04", x, 0, 5.98, i, vis=.42) for i, x in enumerate((90.1, 92.2))]; uvezi("wicker_basket_01", 94.75, 0, 5.05, .5, sir=.40); uvezi("metal_trash_can", 87.0, 0, 5.05, 0, vis=.62)
    for i in range(26): x = 87.2 + (i % 13) * .135; valjak(x, .02 + (i // 13) * .13, 5.0, .062, .40, KOR, rot=(PI / 2, 0, 0), seg=9) if 0 else None
    zt = 12.6; ravan([(70, -.145, zt), (116, -.145, zt), (116, -.145, -14), (70, -.145, -14)], TRA, uv=2.4); [kutija(93.85 + .05 * math.sin(i * 2.1), -.15, 6.95 + i * .62, .95, .022, .52, BET, bev=.02, ry=.05 * math.sin(i * 3.3)) for i in range(9)]
    for x in np.arange(82.0, 104.0, .135):
        if not 93.2 < x < 94.5: kutija(float(x), -.12, 12.5 + .01 * math.sin(x * 9), .085, .92 + .05 * math.sin(x * 5.3), .022, DAP, bev=.004)
    for a, b in ((82, 93.2), (94.5, 104)): [kutija((a + b) / 2, y, 12.47, b - a, .07, .03, DAP, bev=0) for y in (.15, .58)]
    [kutija(x, -.14, 12.48, .11, 1.12, .11, TAM, bev=.01) for x in (93.15, 94.55)]
    ravan([(60, -.16, 18.2), (126, -.16, 18.2), (126, -.16, 12.7), (60, -.16, 12.7)], TRA, uv=2.4); ravan([(60, -.13, 17.0), (126, -.13, 17.0), (126, -.13, 13.7), (60, -.13, 13.7)], ASF, uv=2.6); ravan([(60, -.16, 70), (126, -.16, 70), (126, -.16, 18.2), (60, -.16, 18.2)], TRA, uv=2.4)
    for i, (x, z_, h) in enumerate(((85.2, 8.4, 4.6), (102.2, 9.4, 5.4), (82.4, 11.0, 5.0), (99.6, 20.4, 7.0), (88.0, 21.0, 6.4), (78.0, 15.0, 6.6))): drvce(x, z_, h, 140 + i, 1.15, -.14, "baka_lisce")
    zgrada(104.5, 24.5, 9, 7.5, 1, FA2, .2, -.16, CRI); zgrada(79.5, 27, 9.5, 8, 1, FAS, -.15, -.16, CRI); zgrada(113, 4, 9, 8, 1, FA3, .1, -.16, CRI)
    return dict(PECE={"baka_kuh": 2048, "baka_vani": 2048})


# ================= auto =================
def grad_u():
    exec(compile(open(os.path.join(_d, "grad.py"), encoding="utf-8").read(), "grad.py", "exec"), globals()); return grad_()


def zgrade_u():                             # tri stambene zgrade iznutra i stanovi
    for f in ("grad.py", "namjestaj.py", "zgrade.py") + (("lokali.py", "komadi.py", "prodavnice.py", "market.py") + (("stanovi.py",) if KOJI[:5] == "stan_" else ()) if KOJI[:4] == "lok_" or KOJI == "namjestaj" or KOJI[:5] == "stan_" and KOJI != "stan_g1" else ()): exec(compile(open(os.path.join(_d, f), encoding="utf-8").read(), f, "exec"), globals())
    return zgrada_u(KOJI[-1]) if KOJI.startswith("zgrada_") else globals()[KOJI]()


def auto_():
    exec(compile(open(os.path.join(_d, "auto.py"), encoding="utf-8").read(), "auto.py", "exec"), globals()); return napravi_auto()


# ================= spajanje i zapis =================
def spoji(L, ime, izvor=None):
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active = L[0]
    if len(L) > 1: bpy.ops.object.join()
    o = bpy.context.object; o.name = o.data.name = ime; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if izvor is not None: bpy.context.scene.cursor.location = izvor; bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    return o


P_ = {"bolnica": bolnica, "prodavnica": prodavnica, "auto": auto_, "baka": baka, "grad": grad_u}.get(KOJI, zgrade_u)(); PECE = P_["PECE"]; sat("sagradjeno")


PR_ = KOJI if KOJI[:5] in ("zgrad", "stan_") or KOJI[:4] == "lok_" else KOJI[:4]
if "staklo" in GRUPE: GRUPE[PR_ + "_staklo"] = GRUPE.pop("staklo")
if "lisce" in GRUPE: GRUPE[PR_ + "_lisce"] = GRUPE.pop("lisce")
OB = {k: L[0] if len(L) == 1 and L[0].name == k else spoji(L, k, POKRETNO.get(k)) for k, L in GRUPE.items()}      # drvece dijeli istu mrezu, pa se ne spaja; sat("spojeno")
for ime in PECE:
    o = OB[ime]; me = o.data
    while len(me.uv_layers) > 1: me.uv_layers.remove(me.uv_layers[-1])
    l = me.uv_layers.new(name="SVJETLO"); me.uv_layers.active = l; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.reveal(); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.001, area_weight=.0); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(shape_method="AABB", margin_method="FRACTION", margin=.0010 if PECE[ime] > 1024 else .002, rotate=True)
    bpy.ops.object.mode_set(mode="OBJECT"); me.uv_layers[0].active_render = True; print(ime, len(me.polygons), "strana", round(time.time() - t0, 1), "s", flush=True)
bpy.ops.object.select_all(action="DESELECT")
for o in OB.values(): o.select_set(True)
F = f"svijet/{KOJI}.glb"; bpy.ops.export_scene.gltf(filepath=os.path.abspath(F), use_selection=True, export_format="GLB", export_yup=True, export_lights=False, export_image_format="JPEG", export_jpeg_quality=86, export_animations=False)
print(F, os.path.getsize(F) // 1024, "KB", {k: len(o.data.polygons) for k, o in OB.items()}, flush=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f"alati/{KOJI}.blend"), compress=True); sat("gotovo")
