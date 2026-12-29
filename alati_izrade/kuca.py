"""Gradi kucu, dvoriste i kolibu u Blenderu (bpy) i pece mirno svjetlo -> svijet/*.glb i svijet/svjetlo/*

  alati/venv/bin/python alati_izrade/kuca.py model            samo model (brzo)
  alati/venv/bin/python alati_izrade/kuca.py svjetlo 256      i svjetlo; broj je kvalitet
"""
import math, os, random, sys
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); os.chdir(BASE)

import bpy
import bmesh
import numpy as np
from mathutils import Euler, Matrix, Vector
sys.path.insert(0, "alati_izrade")
from mjesta import PROZORI, SOBE, VIS, VRATA
import time; t0 = time.time(); sat = lambda n: print(n, round(time.time() - t0, 1), 's', flush=True)
random.seed(4); PI = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
PH = "alati/polyhaven"
C = lambda x, y, z: Vector((x, -z, y))      # nase koordinate -> Blender
MAT, GRUPE, POKRETNO = {}, {}, {}
G = ["dnevna"]                              # u koju grupu se trenutno dodaje


def mat(n, col=(.8, .8, .8), rough=.6, metal=0, emit=None, tex=None, nor=None, hrap=None, prozirno=None, jac=1.0, tint=None):
    if n in MAT: return MAT[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal

    def slika(f, boja):
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(f), check_existing=True)
        if not boja: t.image.colorspace_settings.name = "Non-Color"
        return t
    if tex:
        t = slika(tex, True)
        if tint:
            x = N.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = "MULTIPLY"; x.inputs["Factor"].default_value = 1; x.inputs["B"].default_value = (*tint, 1); L.new(t.outputs[0], x.inputs["A"]); L.new(x.outputs["Result"], b.inputs["Base Color"])
        else: L.new(t.outputs[0], b.inputs["Base Color"])
    if nor:
        t = slika(nor, False); q = N.new("ShaderNodeNormalMap"); q.inputs["Strength"].default_value = jac; L.new(t.outputs[0], q.inputs["Color"]); L.new(q.outputs[0], b.inputs["Normal"])
    if hrap:
        t = slika(hrap, False); s = N.new("ShaderNodeSeparateColor"); L.new(t.outputs[0], s.inputs[0]); L.new(s.outputs["Green"], b.inputs["Roughness"])
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = 1
    if prozirno is not None: b.inputs["Alpha"].default_value = prozirno
    MAT[n] = m; return m


def ph(n, ime, **k):
    d = f"{PH}/{ime}"; return mat(n, tex=f"{d}/boja.jpg", nor=f"{d}/normala.jpg", hrap=f"{d}/hrapavost.jpg" if not k.pop("bez_hrap", 0) else None, **k)


def plocice(f, n, boja, fuga, sj):         # keramicke plocice: slika i neravnina
    from PIL import Image
    v = 512; a = np.ones((v, v, 3)) * boja; r = np.random.default_rng(sj); k = v // n
    for i in range(n):
        for j in range(n): a[i * k:(i + 1) * k, j * k:(j + 1) * k] *= 1 + r.uniform(-.018, .018)
    x = np.arange(v) % k; m = (np.minimum(x, k - x) < 2); a[m, :] = fuga; a[:, m] = fuga
    Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).save(f, quality=93); return f


os.makedirs("svijet/slike", exist_ok=True)
def lan_slika():                            # platno bez boje, da se moze obojiti kako treba
    from PIL import Image
    a = np.asarray(Image.open(f"{PH}/rough_linen/boja.jpg").convert("L")).astype("f4"); a = np.clip(200 + (a - a.mean()) * .9, 0, 255).astype("u1"); Image.fromarray(np.stack([a] * 3, -1)).save("svijet/slike/lan.jpg", quality=90)
lan_slika()
BIJELI = mat("zid", (.86, .855, .84), .92); PLAFON = mat("plafon", (.88, .88, .87), .95)
LAM = ph("laminat", "laminate_floor_02", jac=.6); PLOC = mat("plocice_zid", rough=.22, tex=plocice("svijet/slike/plocice_zid.jpg", 4, (.88, .89, .89), .70, 1)); PLOCP = mat("plocice_pod", rough=.35, tex=plocice("svijet/slike/plocice_pod.jpg", 2, (.50, .51, .52), .36, 2))
BD = mat("bijelo_drvo", (.82, .81, .79), .45); BP = mat("bijela_plastika", (.80, .80, .79), .3); EM = mat("emajl", (.83, .82, .79), .18); KER = mat("keramika", (.86, .86, .85), .1)
HR = mat("hrom", (.72, .72, .73), .18, .95); CR = mat("crno", (.02, .02, .022), .35); CRM = mat("crni_metal", (.03, .03, .032), .5, .6); EKR = mat("ekran", (.008, .009, .012), .08); SIV = mat("sivo", (.32, .33, .34), .6)
DRV = ph("drvo_sto", "kitchen_wood", jac=.5); HRA = mat("hrast", (.42, .29, .18), .5, tex=f"{PH}/kitchen_wood/boja.jpg", nor=f"{PH}/kitchen_wood/normala.jpg", jac=.4, tint=(.95, .82, .68)); TAM = ph("tamno_drvo", "dark_wood", jac=.6)
SOF = mat("tkanina_ugaona", tex="svijet/slike/lan.jpg", nor=f"{PH}/poly_wool_herringbone/normala.jpg", rough=.95, tint=(.50, .51, .52)); LAN = mat("lan", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(1.05, 1.03, .99)); ZAV = mat("zavjesa", (.84, .83, .80), .95, nor=f"{PH}/rough_linen/normala.jpg", jac=.5)
POS = mat("posteljina", (.80, .80, .79), .95, nor=f"{PH}/rough_linen/normala.jpg", jac=.5); PLV = mat("prekrivac", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.42, .50, .60)); ROZ = mat("prekrivac_roze", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.80, .52, .55)); ZEL = mat("prekrivac_zeleni", rough=.95, tex="svijet/slike/lan.jpg", nor=f"{PH}/rough_linen/normala.jpg", tint=(.45, .60, .48))
TEP = mat("tepih", rough=1, tex="svijet/slike/lan.jpg", nor=f"{PH}/poly_wool_herringbone/normala.jpg", tint=(.74, .70, .63)); SJAJ = mat("sijalica", (.9, .9, .88), .5, emit=(1, .93, .82)); ZAR = mat("zar", (.08, .02, .01), emit=(1, .28, .05)); STA = mat("staklo", (.75, .85, .88), .03, prozirno=.13); STP = mat("staklo_prozor", (.8, .88, .92), .02, prozirno=.07); OGL = mat("ogledalo", (.86, .88, .88), .03, 1)
MES = mat("mesing", (.55, .40, .18), .3, .9); CRV = mat("crveno", (.36, .05, .045), .4); PLA = mat("plavo", (.10, .17, .30), .6); ZEM = mat("zemlja", (.12, .08, .05), 1)
FAS = mat("fasada", (.80, .79, .75), .95); SOK = mat("sokla", (.33, .33, .33), .9); CRI = ph("crijep", "clay_roof_tiles_02"); BET = ph("beton", "concrete_floor_02"); STZ = ph("staza", "concrete_pavers"); TRA = ph("trava", "leafy_grass", tint=(.70, .98, .52)); DAS = ph("daske_zid", "raw_plank_wall"); DAP = ph("daske_pod", "old_planks_02"); KOR = ph("kora", "bark_brown_02")


def u_grupu(o, g=None):
    GRUPE.setdefault(g or G[0], []).append(o); return o


def novo(ime, loc, rot=(0, 0, 0), sc=(1, 1, 1), kind="kocka", **k):
    """Osnovno tijelo bez Blenderovih komandi (stotine puta brze)."""
    bm = bmesh.new()
    if kind == "kocka": bmesh.ops.create_cube(bm, size=1)
    elif kind == "kupa": bmesh.ops.create_cone(bm, cap_ends=True, segments=k["seg"], radius1=k["r1"], radius2=k["r2"], depth=k["h"])
    else: bmesh.ops.create_uvsphere(bm, u_segments=k["u"], v_segments=k["v"], radius=k["r"])
    me = bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ime, me); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = sc; return o


def zavrsi(o, m, uv=1.0, bev=.004, glatko=False, g=None, mod=None, segm=2):
    if m: o.data.materials.append(m)
    q = o.rotation_quaternion if o.rotation_mode == "QUATERNION" else o.rotation_euler; o.data.transform(q.to_matrix().to_4x4() @ Matrix.Diagonal((*o.scale, 1))); o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
    if bev:
        bm = bmesh.new(); bm.from_mesh(o.data); e = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .52]
        if e: bmesh.ops.bevel(bm, geom=e, offset=bev, segments=segm, profile=.5, affect="EDGES", clamp_overlap=True)
        bm.to_mesh(o.data); bm.free()
    if mod: bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); mod(o)
    if uv:
        me = o.data; L = me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name="UVMap")
        for p in me.polygons:
            n = p.normal; a = max(range(3), key=lambda i: abs(n[i]))
            for li in p.loop_indices:
                c = me.vertices[me.loops[li].vertex_index].co + o.location; L.data[li].uv = tuple(v / uv for v in ((c.y, c.z) if a == 0 else (c.x, c.z) if a == 1 else (c.x, c.y)))
    for p in o.data.polygons: p.use_smooth = glatko
    return u_grupu(o, g)


def kutija(x, y, z, sx, sy, sz, m, uv=1.0, bev=.004, ry=0, rx=0, rz=0, **k):
    """Sredina x,z; y je DNO kutije."""
    o = novo("k", C(x, y + sy / 2, z), (rx, -rz, ry), (sx, sz, sy)); return zavrsi(o, m, uv, min(bev, sx * .4, sy * .4, sz * .4), **k)


def valjak(x, y, z, r, h, m, r2=None, seg=28, bev=0, rot=(0, 0, 0), **k):
    o = zavrsi(novo("v", C(x, y + h / 2, z), rot, kind="kupa", seg=seg, r1=r, r2=r if r2 is None else r2, h=h), m, 1.0, bev, **k)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o


def lopta(x, y, z, r, m, sy=1, **k):
    return zavrsi(novo("l", C(x, y, z), sc=(1, 1, sy), kind="lopta", u=28, v=16, r=r), m, 1.0, 0, True, **k)


def jastuk(x, y, z, sx, sy, sz, m, ry=0, rx=0, naduv=.35, g=None, uv=.6):
    """Mekan jastuk ili duseciste: zaobljene ivice, blago ispupceno, sa malo neravnina."""
    o = novo("j", C(x, y + sy / 2, z), (rx, 0, ry), (sx, sz, sy)); sj = random.random() * 50

    def mek(o):
        s = o.modifiers.new("s", "SUBSURF"); s.subdivision_type = "SIMPLE"; s.levels = s.render_levels = 4; bpy.ops.object.modifier_apply(modifier="s")
        b = min(sx, sy, sz) * .5
        inv = Matrix.Rotation(-ry, 3, "Z")
        for v in o.data.vertices:
            p = inv @ v.co; u, w, h = p.x / sx * 2, p.y / sz * 2, p.z / sy * 2
            e = lambda q: max(0, 1 - q * q) ** naduv
            k = e(u) * e(w); hh = h * (.35 + .65 * k); f = 1 - .06 * (1 - abs(h))
            n = .006 * math.sin(p.x * 17 + sj) * math.sin(p.y * 13 + sj * 2)
            v.co = Matrix.Rotation(ry, 3, "Z") @ Vector((p.x * (1 - .04 * h * h), p.y * (1 - .04 * h * h), hh * sy / 2 + n * (h > 0)))
    return zavrsi(o, m, uv, 0, True, mod=mek, g=g)


def slozeno(x, y, z, sx, sz, L, ry=0):
    """Slozeni peskiri ili odjeca jedno na drugom. L: [(debljina, materijal)]. Vraca visinu gdje se slaganje zavrsava."""
    st = random.getstate(); random.seed(int(x * 1000) + int(y * 100))           # ne dira ostale slucajne brojeve, da ostale sobe ostanu iste
    for i, (h, m) in enumerate(L):
        a = .985 + .03 * random.random(); jastuk(x + .004 * (random.random() - .5), y, z, sx * a, h * 1.10, sz * a, m, ry=ry + .03 * (random.random() - .5), naduv=.10)
        y += h
    random.setstate(st); return y


def ravan(p, m, uvs=None, uv=1.0, g=None):
    me = bpy.data.meshes.new("q"); me.from_pydata([C(*a) for a in p], [], [tuple(range(len(p)))]); L = me.uv_layers.new(name="UVMap"); n = me.polygons[0].normal; a = max(range(3), key=lambda i: abs(n[i]))
    for i, v in enumerate(p):
        c = C(*v); L.data[i].uv = uvs[i] if uvs else tuple(q / uv for q in ((c.y, c.z) if a == 0 else (c.x, c.z) if a == 1 else (c.x, c.y)))
    me.materials.append(m); o = bpy.data.objects.new("q", me); bpy.context.collection.objects.link(o); return u_grupu(o, g)


def zid(osa, na, a, b, gleda, m, rupe=(), y0=0, y1=VIS, uv=1.0, g=None):
    """Zid okrenut ka gleda (+1/-1 duz ose), sa rupama (a, b, dno, vrh)."""
    f = (lambda u, y: (u, y, na)) if osa == "z" else (lambda u, y: (na, y, u))
    us = sorted({a, b, *[q for r in rupe for q in r[:2]]}); ys = sorted({y0, y1, *[q for r in rupe for q in r[2:4] if y0 < q < y1]})
    for i in range(len(us) - 1):
        for j in range(len(ys) - 1):
            u, v, s, t = us[i], us[i + 1], ys[j], ys[j + 1]
            if any(r[0] <= (u + v) / 2 <= r[1] and r[2] <= (s + t) / 2 <= r[3] for r in rupe): continue
            p = [f(u, s), f(v, s), f(v, t), f(u, t)]
            n = (C(*p[1]) - C(*p[0])).cross(C(*p[2]) - C(*p[0])); smj = C(0, 0, gleda) if osa == "z" else C(gleda, 0, 0)
            if n.dot(smj) < 0: p.reverse()
            ravan(p, m, uv=uv, g=g)


def otvor(osa, od, do, a, b, dno, vrh, m, g=None):       # unutrasnje strane rupe u zidu
    f = (lambda u, y, d: (u, y, d)) if osa == "z" else (lambda u, y, d: (d, y, u))
    for q in ([f(a, dno, od), f(a, dno, do), f(a, vrh, do), f(a, vrh, od)], [f(b, dno, od), f(b, vrh, od), f(b, vrh, do), f(b, dno, do)], [f(a, vrh, od), f(a, vrh, do), f(b, vrh, do), f(b, vrh, od)], [f(a, dno, od), f(b, dno, od), f(b, dno, do), f(a, dno, do)]):
        c = sum((C(*x) for x in q), Vector()) / 4; s = C(*f((a + b) / 2, (dno + vrh) / 2, (od + do) / 2)); n = (C(*q[1]) - C(*q[0])).cross(C(*q[2]) - C(*q[0]))
        ravan(q if n.dot(s - c) > 0 else q[::-1], m, g=g)


def uvezi(ime, x, y, z, ry=0, vis=None, sir=None, g=None, tint=None, dub=1, krila=None):
    """Predmet sa Poly Haven-a: sredina dna na x,y,z. vis/sir: zeljena visina ili sirina. krila: {dio imena: grupa} dijelovi koji se otvaraju oko svoje sarke."""
    f = f"{PH}/{ime}/{ime}.blend"
    with bpy.data.libraries.load(os.path.abspath(f)) as (a, b): b.objects = a.objects
    ob = [o for o in b.objects if o and o.type == "MESH" and "_LOD" not in o.name.replace("_LOD0", "")]
    for o in ob: bpy.context.collection.objects.link(o)
    bpy.context.view_layer.update()
    for o in ob:
        M = o.matrix_world.copy(); o["sarka"] = tuple(M.translation); o.parent = None; o.data = o.data.copy(); o.data.transform(M); o.matrix_world = Matrix()
        for q in list(o.modifiers): o.modifiers.remove(q)
    P = np.array([v.co for o in ob for v in o.data.vertices]); lo, hi = P.min(0), P.max(0); s = vis / (hi[2] - lo[2]) if vis else sir / (hi[0] - lo[0]) if sir else 1
    T = Matrix.Translation(C(x, y, z)) @ Matrix.Rotation(ry, 4, "Z") @ Matrix.Scale(s, 4) @ Matrix.Scale(dub, 4, (0, 1, 0)) @ Matrix.Translation(-Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2])))
    for o in ob:
        o.data.transform(T); L = o.data.uv_layers
        while len(L) > 1: L.remove(L[-1])
        if L: L[0].name = "UVMap"
        k = next((k for d, k in (krila or {}).items() if d in o.name), None)
        if k: POKRETNO[k] = T @ Vector(o["sarka"])
        u_grupu(o, k or g)
    return ob


def slika_na_zidu(x, y, z, w, h, f, ry, ram=BD, fw=.025):
    """Uramljena slika; ry kuda gleda (radijani, 0 = +z)."""
    m = mat("sl_" + os.path.basename(f), rough=.5, tex=f); R = Matrix.Rotation(ry, 3, "Z"); q = lambda u, v, d: tuple(Vector((x, y, z)) + Vector(((R @ C(u, v, d)).x, (R @ C(u, v, d)).z, -(R @ C(u, v, d)).y)))
    p = q(0, -h / 2 - fw, .012); kutija(p[0], p[1], p[2], w + 2 * fw, h + 2 * fw, .022, ram, ry=ry, bev=.003); ravan([q(-w / 2, -h / 2, .0245), q(w / 2, -h / 2, .0245), q(w / 2, h / 2, .0245), q(-w / 2, h / 2, .0245)], m, [(0, 0), (1, 0), (1, 1), (0, 1)])


# ================= sobe =================
PV = {"dnevna": LAM, "spavaca": LAM, "hodnik": PLOCP, "kupatilo": PLOCP}
for ime in ("dnevna", "hodnik", "kupatilo", "spavaca"):
    G[0] = ime; x0, z0, x1, z1 = SOBE[ime]
    ravan([(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], PV[ime], uv=1.6 if PV[ime] is LAM else .9); ravan([(x0, VIS, z0), (x1, VIS, z0), (x1, VIS, z1), (x0, VIS, z1)], PLAFON)
    for osa, na, a, b, gl in (("z", z0, x0, x1, 1), ("z", z1, x0, x1, -1), ("x", x0, z0, z1, 1), ("x", x1, z0, z1, -1)):
        vr = [v for v in VRATA.values() if v["osa"] == osa and (abs(v["na"] - na) < .01 or abs(v["na"] + v["deb"] - na) < .01) and v["a"] >= a and v["b"] <= b]
        pr = [p for p in PROZORI.values() if p[0] == osa and abs(p[1] - na) < .01 and p[6] == ime]
        r = [(v["a"], v["b"], 0, 2.05) for v in vr] + [(p[2], p[3], p[4], p[5]) for p in pr]
        if ime == "kupatilo": zid(osa, na, a, b, gl, PLOC, r, 0, 2.1, .8); zid(osa, na, a, b, gl, BIJELI, r, 2.1, VIS)
        else: zid(osa, na, a, b, gl, BIJELI, r)
        if ime != "kupatilo":                 # lajsna uz pod
            t = a
            for c, d in sorted((v["a"] - .06, v["b"] + .06) for v in vr) + [(b, b)]:
                if c - t > .03:
                    s = (t + c) / 2; q = na + gl * .007; kutija(*((s, 0, q, c - t, .07, .014) if osa == "z" else (q, 0, s, .014, .07, c - t)), BD, bev=.003)
                t = d
# vrata: okviri i krila
for n, v in VRATA.items():
    if n == "koliba": continue
    G[0] = {"ulazna": "hodnik", "dnevna": "hodnik", "spavaca": "hodnik", "kupatilo": "hodnik"}[n]; a, b, na, d = v["a"], v["b"], v["na"], v["deb"]; sr = na + d / 2; z_ = v["osa"] == "z"
    K = lambda u, y, w, su, sy, sw, m, **k: kutija(*((u, y, w, su, sy, sw) if z_ else (w, y, u, sw, sy, su)), m, **k)
    otvor(v["osa"], na, na + d, a, b, 0, 2.05, BD); ravan([(a, .002, na), (a, .002, na + d), (b, .002, na + d), (b, .002, na)] if z_ else [(na, .002, b), (na + d, .002, b), (na + d, .002, a), (na, .002, a)], PLOCP)
    for w in (na - .008, na + d + .008):
        for u in (a - .035, b + .035): K(u, 0, w, .07, 2.12, .016, BD)
        K((a + b) / 2, 2.05, w, b - a + .14, .07, .016, BD)
    g = "vrata_" + n; w0 = na + d / 2; m = BD if n != "ulazna" else HRA; sir = b - a - .02
    K((a + b) / 2, .008, w0, sir, 2.03, .042, m, g=g, bev=.003)
    for y, h in ((.22, .72), (1.12, .72)):
        for s in (-1, 1): K((a + b) / 2, y, w0 + s * .021, sir - .26, h, .008, m, g=g, bev=.003)
    h = b - .075 if v["sarka"] == "a" else a + .075; ka = -1 if v["sarka"] == "a" else 1
    for s in (-1, 1): K(h, .93, w0 + s * .024, .035, .2, .008, HR, g=g); K(h, 1.02, w0 + s * .045, .016, .016, .04, HR, g=g); K(h + ka * .055, 1.02, w0 + s * .062, .125, .017, .015, HR, g=g, bev=.005)
    POKRETNO[g] = C(*((a if v["sarka"] == "a" else b, 0, w0) if z_ else (w0, 0, a if v["sarka"] == "a" else b)))
# prozori
for n, (osa, na, a, b, dno, vrh, soba) in PROZORI.items():
    G[0] = soba; van = 1 if na > 1 else -1; do = na + van * .25; z_ = osa == "z"; K = lambda u, y, w, su, sy, sw, m, **k: kutija(*((u, y, w, su, sy, sw) if z_ else (w, y, u, sw, sy, su)), m, **k)
    otvor(osa, na, do, a, b, dno, vrh, BIJELI); w = na + van * .13
    for u in (a + .03, b - .03): K(u, dno, w, .06, vrh - dno, .07, BP)
    for y in (dno, vrh - .06): K((a + b) / 2, y, w, b - a, .06, .07, BP)
    if b - a > .8: K((a + b) / 2, dno, w, .07, vrh - dno, .06, BP); K((a + b) / 2 + .05, (dno + vrh) / 2 - .06, w - van * .05, .02, .12, .03, HR)
    K((a + b) / 2, dno - .03, na - van * .07, b - a + .16, .03, .2, BD)
    f = (lambda u, y: (u, y, w)) if z_ else (lambda u, y: (w, y, u)); ravan([f(a, dno), f(b, dno), f(b, vrh), f(a, vrh)], STP, g="staklo")
    if n != "kupatilo":                       # zavjese
        q = na - van * .13; K((a + b) / 2, vrh + .16, q, b - a + .7, .025, .025, HR); du = vrh + .15 - (.05 if n in ("spavaca",) else dno - .28 if n != "dnevna" else .9)
        for s0, s1 in ((a - .30, a + .16), (b - .16, b + .30)):
            nn, vs, fs = 56, [], []
            for i in range(nn + 1):
                u = i / nn; uu = s0 + (s1 - s0) * u; v = q + .034 * math.sin(u * 2 * PI * 5.5) + .008 * math.sin(u * 31)
                for y, k in ((vrh + .15 - du, 1.15), (vrh + .15, .8)): vs.append(C(*((uu, y, q + (v - q) * k) if z_ else (q + (v - q) * k, y, uu))))
            for i in range(nn): fs.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
            me = bpy.data.meshes.new("zav"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("zav", me); bpy.context.collection.objects.link(o)
            def deb(o): s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .005; bpy.ops.object.modifier_apply(modifier="s")
            zavrsi(o, ZAV, .5, 0, True, mod=deb)


def lampa_plafon(x, z, r=.2):
    valjak(x, VIS - .03, z, r * .55, .03, BP); o = valjak(x, VIS - .115, z, r, .085, SJAJ, r2=r * .96, bev=.02)


# ---- dnevna sa kuhinjom
G[0] = "dnevna"; lampa_plafon(2.8, 2.7, .24)
kutija(.82, .0, .30, 1.60, .09, .52, CR); kutija(.82, .09, .30, 1.62, .77, .58, BP); kutija(.82, .86, .31, 1.66, .04, .62, HRA)
for i in range(3): x = .29 + i * .53; kutija(x, .12, .595, .515, .72, .02, BP); kutija(x + (.19 if i < 2 else -.19), .52, .612, .012, .16, .02, HR)
kutija(.95, .885, .30, .52, .02, .40, HR, bev=.008); kutija(.95, .893, .30, .46, .014, .34, SIV); valjak(.95, .9, .08, .016, .20, HR); valjak(.95, 1.09, .15, .010, .16, HR, rot=(PI / 2, 0, 0)); valjak(.95, 1.05, .225, .010, .05, HR)
kutija(2.93, .02, .34, .60, 1.80, .62, BP, bev=.012); kutija(2.93, 1.19, .654, .598, .008, .012, SIV); kutija(2.68, 1.24, .675, .02, .34, .03, HR); kutija(2.68, .78, .675, .02, .34, .03, HR)
ravan([(.0, .9, .004), (2.6, .9, .004), (2.6, 1.17, .004), (.0, 1.17, .004)], PLOC, uv=.8)
# sporet na drva: bijeli emajl, crna ploca, dimnjak
sx, sz = 2.125, .33
kutija(sx, .0, sz, .80, .08, .52, CRM); kutija(sx, .08, sz, .86, .77, .60, EM, bev=.014); kutija(sx, .85, sz + .005, .90, .035, .64, CRM, bev=.006)
for dx, r in ((-.2, .105), (.18, .085)): valjak(sx + dx, .884, sz + .03, r, .005, CR)
kutija(sx - .245, .50, sz + .305, .26, .22, .02, EM, bev=.008); kutija(sx - .245, .56, sz + .318, .15, .07, .006, ZAR, bev=0); kutija(sx - .245, .26, sz + .305, .26, .16, .02, EM, bev=.008)
kutija(sx + .16, .24, sz + .305, .46, .48, .02, EM, bev=.008); kutija(sx + .16, .33, sz + .317, .30, .24, .006, CR, bev=.003); valjak(sx + .16, .655, sz + .35, .010, .36, HR, rot=(0, PI / 2, 0)); valjak(sx, .80, sz + .37, .011, .82, HR, rot=(0, PI / 2, 0))
for x in (-.38, .38): kutija(sx + x, .79, sz + .33, .02, .03, .07, HR)
valjak(sx - .30, .88, sz - .16, .062, 1.40, EM); valjak(sx - .30, 2.27, sz - .24, .062, .30, EM, rot=(PI / 2, 0, 0)); lopta(sx - .30, 2.28, sz - .16, .062, EM)
uvezi("pot_enamel_01", sx + .18, .889, sz + .03, .5, sir=.27); valjak(sx - .2, .889, sz + .03, .055, .085, CRV, r2=.04, bev=.004); kutija(sx - .2, .93, sz + .135, .018, .016, .13, CR)
kutija(.34, .90, .28, .30, .015, .20, HRA); uvezi("wooden_bowl_02", 1.42, .90, .30, .3, sir=.24)
for i in range(3): valjak(.24 + i * .1, .915, .26 + .03 * (i % 2), .033, .085, KER, r2=.038, bev=.003)
# trpezarijski sto i stolice
kutija(4.2, .735, 1.25, 1.24, .032, .76, HRA, bev=.006)
for a in (-.55, .55):
    for b in (-.31, .31): kutija(4.2 + a, 0, 1.25 + b, .055, .735, .055, BD)
kutija(4.2, .66, 1.25, 1.08, .075, .02, BD); valjak(4.2, .767, 1.25, .13, .006, KER); uvezi("ceramic_vase_01", 4.22, .77, 1.24, .2, vis=.2)
for x, z, r in ((3.86, .58, 0), (4.54, .58, 0), (3.86, 1.94, PI), (4.54, 1.94, PI)): uvezi("dining_chair_02", x, 0, z, r, vis=.92)
# ugaona garnitura
def ugao():
    b = .10
    kutija(1.45, b, 4.68, 2.72, .17, .92, SOF, bev=.02, uv=.6); kutija(.52, b, 3.42, .92, .17, 1.62, SOF, bev=.02, uv=.6)
    for x, z in ((.12, 2.7), (.92, 2.7), (2.72, 4.3), (2.72, 5.05), (.12, 5.05)): valjak(x, 0, z, .022, .10, CR)
    for x in (1.42, 2.27): jastuk(x, .26, 4.52, .84, .20, .74, SOF, naduv=.10)
    jastuk(.58, .26, 4.60, .82, .20, .78, SOF, naduv=.10); jastuk(.62, .26, 3.72, .76, .20, .92, SOF, naduv=.10); jastuk(.62, .26, 2.98, .76, .20, .56, SOF, naduv=.10)
    kutija(1.45, .27, 5.07, 2.72, .47, .16, SOF, bev=.05, uv=.6, segm=4); kutija(.12, .27, 3.85, .17, .47, 2.50, SOF, bev=.05, uv=.6, segm=4); kutija(2.76, .20, 4.70, .13, .38, .92, SOF, bev=.05, uv=.6, segm=4); kutija(.52, .20, 2.64, .92, .38, .12, SOF, bev=.05, uv=.6, segm=4)
    for x in (1.42, 2.27): jastuk(x, .42, 4.90, .80, .40, .20, SOF, rx=.16, naduv=.18)
    for z in (3.05, 3.90): jastuk(.29, .42, z, .80, .40, .20, SOF, ry=PI / 2, naduv=.18)
    jastuk(.42, .44, 4.86, .44, .42, .16, PLV, ry=.75, rx=.25); jastuk(2.5, .44, 4.72, .42, .40, .15, LAN, ry=-.35, rx=.28)
ugao()
kutija(1.87, .37, 3.31, .92, .035, .56, HRA, bev=.006); kutija(1.87, .13, 3.31, .82, .02, .46, HRA)
for a in (-.42, .42):
    for b in (-.24, .24): kutija(1.87 + a, 0, 3.31 + b, .035, .37, .035, BD)
kutija(2.02, .405, 3.36, .17, .018, .045, CR, ry=.4, bev=.006); valjak(1.62, .405, 3.22, .034, .085, KER, r2=.038, bev=.003)
ravan([(.95, .006, 4.25), (3.75, .006, 4.25), (3.75, .006, 2.25), (.95, .006, 2.25)], TEP, uv=.9)
# tv
kutija(5.38, .10, 2.8, .42, .36, 1.28, BD, bev=.006); kutija(5.38, 0, 2.8, .34, .10, 1.16, CR); kutija(5.166, .13, 2.48, .012, .30, .60, HRA); kutija(5.166, .13, 3.12, .012, .30, .60, HRA)
kutija(5.44, .46, 2.8, .18, .015, .36, CR); kutija(5.46, .47, 2.8, .03, .09, .10, CR); kutija(5.45, .55, 2.8, .035, .65, 1.13, CR, bev=.006); ravan([(5.431, .565, 2.25), (5.431, .565, 3.35), (5.431, 1.185, 3.35), (5.431, 1.185, 2.25)][::-1], EKR, [(0, 0), (1, 0), (1, 1), (0, 1)], g="ekran")
kutija(5.36, .46, 3.27, .13, .035, .20, CR)
# komoda sa porodicnim slikama
kutija(.215, .06, 1.75, .40, .80, 1.06, BD, bev=.006); kutija(.215, .86, 1.75, .43, .03, 1.10, HRA); kutija(.2, 0, 1.75, .34, .06, 1.0, CR)
for i in range(3):
    for j in (-.265, .265): kutija(.42, .09 + i * .26, 1.75 + j, .015, .24, .51, BD); valjak(.43, .20 + i * .26, 1.75 + j, .012, .03, HR, rot=(0, PI / 2, 0))
uvezi("book_encyclopedia_set_01", .20, .89, 2.12, PI / 2, sir=.26); uvezi("wall_clock", 5.58, 1.95, 1.0, -PI / 2, vis=.30)
def ramic(x, y, z, w, h, f, ry):
    m = mat("sl_" + os.path.basename(f), rough=.35, tex=f); c, s = math.cos(ry), math.sin(ry); q = lambda u, v, d: (x + u * c + d * s, y + v, z - u * s + d * c)
    p = q(0, 0, 0); kutija(p[0], p[1], p[2], w + .035, h + .035, .016, HRA, ry=ry, bev=.003); ravan([q(-w / 2, .0175, .0085), q(w / 2, .0175, .0085), q(w / 2, h + .0175, .0085), q(-w / 2, h + .0175, .0085)], m, [(0, 0), (1, 0), (1, 1), (0, 1)])
ramic(.20, .89, 1.62, .17, .17, "teksture/zajednicka.jpg", PI / 2 - .15)
slika_na_zidu(0, 1.62, 1.75, .62, .46, "teksture/pic.jpg", PI / 2, HRA); slika_na_zidu(0, 1.85, .95, .15, .20, "teksture/icon.jpg", PI / 2, MES, .014); slika_na_zidu(3.6, 1.65, 5.2, .44, .34, "teksture/pic.jpg", PI, HRA)
uvezi("potted_plant_04", 5.25, 0, 4.92, .4, vis=1.05)
sat('dnevna')
# ---- hodnik
G[0] = "hodnik"; lampa_plafon(6.86, 3.8, .16)
kutija(5.735, 1.62, 3.0, .025, .11, .92, HRA)
for i in range(5): kutija(5.775, 1.66, 2.62 + i * .19, .06, .018, .018, HR, bev=.005); lopta(5.81, 1.675, 2.62 + i * .19, .015, HR)
def kaput(z, m, h, w):                       # odjeca na cividluku
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=1, location=C(5.86, 1.62 - h / 2, z)); o = bpy.context.object; o.scale = (.075, w / 2, h / 2)
    def nab(o):
        for v in o.data.vertices:
            t = 1 - (v.co.z / (h / 2) + 1) / 2; u = math.atan2(v.co.y, v.co.x); k = .55 + .6 * min(1, t * 1.7) + .10 * t * math.sin(u * 7 + z * 9); v.co.y *= k; v.co.x *= (.8 + .5 * t) * (1 + .25 * t * math.sin(u * 7 + z * 9)); v.co.x = max(v.co.x, -.09)
    zavrsi(o, m, .5, 0, True, mod=nab)
kaput(2.72, mat("kaput1", (.09, .11, .15), .9, nor=f"{PH}/rough_linen/normala.jpg"), .85, .36); kaput(3.12, mat("kaput2", (.30, .19, .13), .95, nor=f"{PH}/rough_linen/normala.jpg"), .95, .40)
kutija(7.83, .06, 2.95, .32, .78, .92, BD, bev=.006); kutija(7.83, .84, 2.95, .34, .025, .96, HRA)
for j in (-.23, .23): kutija(7.665, .09, 2.95 + j, .014, .72, .44, BD); kutija(7.655, .45, 2.95 + j * .2, .012, .12, .014, HR)
kutija(7.985, 1.02, 2.95, .02, 1.05, .62, HRA); ravan([(7.973, 1.05, 2.67), (7.973, 1.05, 3.23), (7.973, 2.04, 3.23), (7.973, 2.04, 2.67)][::-1], OGL); kutija(6.86, .002, 4.78, .75, .012, .48, SIV, bev=.004)
valjak(7.84, .865, 2.7, .045, .03, KER, r2=.06); kutija(5.98, 0, 3.32, .1, .08, .27, CR, bev=.03); kutija(6.1, 0, 3.33, .1, .08, .27, CR, bev=.03, ry=.1)
# ---- kupatilo
G[0] = "kupatilo"; lampa_plafon(6.8, 1.25, .15)
kutija(6.03, .02, .31, .60, .84, .56, BP, bev=.012); valjak(6.03, .27, .595, .165, .025, HR, rot=(PI / 2, 0, 0), bev=.006); valjak(6.03, .305, .615, .13, .012, EKR, rot=(PI / 2, 0, 0)); kutija(6.03, .735, .592, .56, .09, .01, SIV); valjak(6.2, .76, .605, .025, .025, HR, rot=(PI / 2, 0, 0)); kutija(5.86, .755, .60, .15, .05, .006, BP)
kutija(5.92, .86, .22, .10, .22, .07, PLA, bev=.012); kutija(6.05, .86, .20, .09, .18, .06, CRV, bev=.012)
def solja():
    x, z = 6.55, 0
    kutija(x, .40, z + .10, .37, .38, .17, KER, bev=.03, segm=4); kutija(x, .78, z + .10, .39, .025, .19, KER, bev=.01); valjak(x, .805, z + .10, .02, .012, HR)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=20, radius=1, location=C(x, .24, z + .42)); o = bpy.context.object; o.scale = (.185, .25, .24)
    def obl(o):
        for v in o.data.vertices:
            if v.co.z > .155: v.co.z = .155
            if v.co.z < 0: k = 1 - .45 * min(1, -v.co.z / .2); v.co.x *= k; v.co.y = (v.co.y - .06) * (.75 + .25 * k) + .06; v.co.z = max(v.co.z, -.24)
    zavrsi(o, KER, 1, 0, True, mod=obl); kutija(x, 0, z + .32, .22, .34, .34, KER, bev=.05, segm=4)
    bpy.ops.mesh.primitive_torus_add(major_radius=.155, minor_radius=.022, major_segments=40, minor_segments=10, location=C(x, .405, z + .43)); o = bpy.context.object; o.scale = (1, 1.28, .6); zavrsi(o, BP, 1, 0, True)
    kutija(x, .42, z + .215, .35, .40, .025, BP, bev=.02, rx=-.12, segm=3)
solja(); valjak(6.88, .62, .03, .052, .10, POS, rot=(0, PI / 2, 0)); valjak(6.88, .66, .05, .008, .13, HR, rot=(0, PI / 2, 0))
kutija(5.95, .24, 1.45, .42, .52, .62, BD, bev=.006); kutija(6.165, .27, 1.30, .012, .46, .29, BD); kutija(6.165, .27, 1.60, .012, .46, .29, BD); kutija(5.955, .76, 1.45, .47, .10, .68, KER, bev=.025, segm=4)
bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=C(5.98, .865, 1.45)); o = bpy.context.object; o.scale = (.15, .22, .012); zavrsi(o, SIV, 1, 0, True)
valjak(5.80, .86, 1.45, .018, .15, HR); valjak(5.86, .995, 1.45, .011, .13, HR, rot=(0, PI / 2, 0)); kutija(5.735, 1.12, 1.45, .02, .78, .60, HR); ravan([(5.748, 1.14, 1.17), (5.748, 1.14, 1.73), (5.748, 1.88, 1.73), (5.748, 1.88, 1.17)], OGL); kutija(5.76, 1.95, 1.45, .05, .05, .42, SJAJ)
valjak(5.86, .86, 1.70, .032, .10, KER); valjak(5.86, .86, 1.20, .028, .15, PLA, bev=.006)
kutija(7.54, 0, .45, .90, .10, .88, KER, bev=.02); valjak(7.93, .10, .45, .014, 2.0, HR); valjak(7.80, 2.06, .45, .012, .26, HR, rot=(0, PI / 2, 0)); valjak(7.68, 2.02, .45, .10, .02, HR); kutija(7.95, 1.05, .45, .05, .05, .22, HR)
for p in ([(7.09, .1, .03), (7.09, .1, .89), (7.09, 2.0, .89), (7.09, 2.0, .03)], [(7.09, .1, .89), (7.52, .1, .89), (7.52, 2.0, .89), (7.09, 2.0, .89)]): ravan(p, STA, g="staklo")
for x, z in ((7.09, .89), (7.52, .89), (7.97, .89), (7.09, .03)): kutija(x, .1, z, .025, 1.92, .025, HR)
kutija(7.53, 2.0, .89, .90, .03, .03, HR); kutija(7.09, 2.0, .46, .03, .03, .86, HR)
valjak(7.96, 1.35, 1.45, .010, .55, HR, rot=(PI / 2, 0, 0)); jastuk(7.945, .85, 1.45, .06, .52, .40, PLV, naduv=.08); uvezi("wicker_basket_01", 7.78, 0, 2.02, .3, sir=.40); kutija(6.95, .002, 1.35, .75, .015, .5, PLV, bev=.006)
# ormaric za peskire, na zidu iznad ves masine: dva krila, dvije police, slozeni peskiri
PB, PP, PZ, PK_ = (mat("peskir" + str(i), c, .97, nor=f"{PH}/rough_linen/normala.jpg", jac=.9) for i, c in enumerate(((.84, .83, .80), (.40, .53, .62), (.55, .62, .50), (.74, .60, .50))))
OX, OY, OS, OV, OD = 5.985, 1.30, .50, .62, .24
kutija(OX, OY, .008, OS, OV, .014, BD, bev=0); kutija(OX, OY, OD / 2, OS, .016, OD, BD, bev=.002); kutija(OX, OY + OV - .016, OD / 2, OS, .016, OD, BD, bev=.002); kutija(OX, OY + .315, OD / 2, OS - .03, .014, OD - .02, BD, bev=.002)
for a in (-1, 1): kutija(OX + a * (OS / 2 - .008), OY, OD / 2, .016, OV, OD, BD, bev=.002)
for a, g in ((-1, "krilo_ormaric_1"), (1, "krilo_ormaric_2")):
    kutija(OX + a * OS / 4, OY + .003, OD + .010, OS / 2 - .004, OV - .006, .018, BD, bev=.004, g=g); kutija(OX + a * .028, OY + .10, OD + .028, .010, .11, .012, HR, bev=.003, g=g); POKRETNO[g] = C(OX + a * OS / 2, 0, OD + .010)
slozeno(OX - .125, OY + .016, .115, .20, .19, [(.040, PP), (.038, PB), (.042, PP), (.038, PB)]); slozeno(OX + .135, OY + .016, .115, .18, .19, [(.040, PK_), (.040, PK_), (.040, PB)]); slozeno(OX - .11, OY + .329, .115, .20, .18, [(.045, PZ), (.045, PZ), (.042, PB)]); slozeno(OX + .125, OY + .329, .115, .20, .18, [(.045, PB), (.045, PB)])
# ---- spavaca
G[0] = "spavaca"; lampa_plafon(10.6, 2.7, .22)
def krevet(x, z0, w, l, smjer, h, prek, glava=1.0):
    """smjer +1: uzglavlje na z0, noge ka +z; -1 obrnuto."""
    s = smjer; q = lambda d: z0 + s * d
    kutija(x, .10, q(l / 2), w, .20, l, HRA, bev=.01); kutija(x, .0, q(.02), w + .04, glava, .05, HRA, bev=.012)
    for a in (-1, 1): kutija(x + a * (w / 2 - .06), 0, q(l - .08), .06, .12, .06, HRA)
    jastuk(x, .27, q(l / 2 + .02), w - .04, h - .30, l - .06, POS, naduv=.05)
    for a in ((-.38, .38) if w > 1.2 else (0,)): jastuk(x + a, h - .04, q(.32), .66, .17, .42, POS, ry=.04 * a, naduv=.30)
    # pokrivac: spusta se preko ivica, sa naborima
    nx, nz = 64, 72; v, f = [], []; od, do = .62, l + .03; W = w / 2 + .035
    for j in range(nz + 1):
        for i in range(nx + 1):
            u = (i / nx * 2 - 1) * (W + .24); d = od + (do + .20 - od) * j / nz; pad = max(0, abs(u) - W); pad2 = max(0, d - do); xx = math.copysign(min(abs(u), W), u); dd = min(d, do)
            y = h + .035 - pad - pad2 + .010 * math.sin(u * 9 + d * 4) * math.sin(d * 7 + u * 3) + .006 * math.sin(d * 23 + u * 11)
            iz = .012 * math.sin(d * 19 + 2 * u) * (pad > .02) ; xx += math.copysign(iz + .02 * min(1, pad * 8), u) * (pad > 0); dd += (.012 * math.sin(u * 17) + .015) * (pad2 > .02)
            if pad == 0 and pad2 == 0: y -= .03 * max(0, 1 - (W - abs(u)) / .05) ** 2 + .03 * max(0, 1 - (do - d) / .05) ** 2
            v.append(C(x + xx, y, q(dd)))
    for j in range(nz):
        for i in range(nx): a = j * (nx + 1) + i; f.append((a, a + 1, a + nx + 2, a + nx + 1) if s < 0 else (a, a + nx + 1, a + nx + 2, a + 1))
    me = bpy.data.meshes.new("pok"); me.from_pydata(v, [], f); o = bpy.data.objects.new("pok", me); bpy.context.collection.objects.link(o)
    def deb(o): m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = .02; m.offset = -1; bpy.ops.object.modifier_apply(modifier="s")
    zavrsi(o, prek, .5, 0, True, mod=deb); jastuk(x, h + .02, q(.66), w + .05, .05, .20, POS, naduv=.12)
krevet(9.35, .05, 1.64, 2.03, 1, .50, PLV, 1.08); krevet(12.08, .05, .92, 1.96, 1, .44, ROZ, .85); krevet(12.08, 5.15, .92, 1.96, -1, .44, ZEL, .85)
for x in (8.33, 10.37):
    kutija(x, .08, .24, .40, .40, .38, BD, bev=.006); kutija(x, .48, .24, .42, .02, .40, HRA); kutija(x, .30, .436, .36, .15, .014, BD); kutija(x, .12, .436, .36, .15, .014, BD); valjak(x, .37, .45, .010, .03, HR, rot=(PI / 2, 0, 0)); valjak(x, .19, .45, .010, .03, HR, rot=(PI / 2, 0, 0))
valjak(10.37, .50, .22, .065, .02, HRA, bev=.004); valjak(10.37, .52, .22, .013, .16, HR); valjak(10.37, .66, .22, .12, .16, mat("abazur", (.80, .74, .63), .95, emit=(1, .72, .42)), r2=.085); uvezi("alarm_clock_01", 8.30, .50, .26, .3, vis=.10)
kutija(9.495, .06, 4.88, 1.19, 2.10, .58, BD, bev=.006); kutija(9.8, 0, 4.90, 1.72, .06, .5, CR)
kutija(10.395, .06, 5.16, .61, 2.10, .02, BD, bev=0); kutija(10.691, .06, 4.88, .018, 2.10, .58, BD, bev=.003); kutija(10.395, 2.142, 4.88, .61, .018, .58, BD, bev=.003); kutija(10.395, .06, 4.88, .60, .018, .57, BD, bev=0)
for y in (.55, 1.09, 1.60): kutija(10.387, y, 4.89, .588, .018, .54, BD, bev=.002)
O1, O2, O3 = (mat("odjeca" + str(i), c, .97, nor=f"{PH}/rough_linen/normala.jpg", jac=.9) for i, c in enumerate(((.20, .23, .30), (.42, .30, .26), (.60, .57, .52))))
slozeno(10.52, 1.108, 4.86, .27, .34, [(.045, O2), (.05, O1), (.045, O3), (.045, O2)]); slozeno(10.25, 1.108, 4.99, .25, .26, [(.05, O3), (.045, O1)]); slozeno(10.27, .568, 4.86, .27, .36, [(.06, O1), (.06, O1), (.055, O2)]); slozeno(10.55, .568, 4.86, .25, .36, [(.05, O3), (.05, O3)]); slozeno(10.39, 1.618, 4.86, .46, .38, [(.07, POS), (.07, POS), (.06, PLV)]); slozeno(10.39, .078, 4.86, .44, .36, [(.09, PLV), (.08, POS)])
for i in (-1, 0, 1): g = "krilo_ormar_1" if i == 1 else None; kutija(9.8 + i * .595, .10, 4.585, .585, 2.02, .018, BD if i else HRA, g=g); kutija(9.8 + i * .595 + (.24 if i < 1 else -.24), 1.0, 4.57, .012, .22, .02, HR, g=g)
POKRETNO["krilo_ormar_1"] = C(10.687, 0, 4.585)
ravan([(9.52, .16, 4.574), (10.08, .16, 4.574), (10.08, 2.06, 4.574), (9.52, 2.06, 4.574)][::-1], OGL)
slika_na_zidu(9.35, 1.62, 0, .70, .46, "teksture/pic.jpg", 0, HRA); slika_na_zidu(8.12, 1.75, 1.3, .15, .20, "teksture/icon.jpg", PI / 2, MES, .014)
ravan([(10.45, .006, 3.45), (11.5, .006, 3.45), (11.5, .006, 1.6), (10.45, .006, 1.6)], TEP, uv=.9)
kutija(11.25, 0, .24, .5, .62, .36, BD, bev=.006); uvezi("throw_pillows_01", 11.25, .62, .24, .3, sir=.4)
# ---- koliba
G[0] = "koliba"; x0, z0, x1, z1 = SOBE["koliba"]; KH = 2.25
ravan([(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], DAP, uv=1.4)
v = VRATA["koliba"]; PK = ("z", 11.6, 16.0, 16.6, 1.1, 1.65)
zid("z", z0, x0, x1, 1, DAS, (), 0, KH, 1.6); zid("z", z1, x0, x1, -1, DAS, [PK[2:]], 0, KH, 1.6); zid("x", x0, z0, z1, 1, DAS, [(v["a"], v["b"], 0, 1.98)], 0, KH, 1.6); zid("x", x1, z0, z1, -1, DAS, (), 0, KH, 1.6)
sz = (z0 + z1) / 2
for s in (-1, 1): p = [(x0, KH, sz + s * 1.5), (x1, KH, sz + s * 1.5), (x1, KH + .85, sz), (x0, KH + .85, sz)]; ravan(p if s < 0 else p[::-1], DAP, uv=1.4)
for x, s in ((x0, 1), (x1, -1)): p = [(x, KH, z0), (x, KH, z1), (x, KH + .85, sz)]; ravan(p[::-1] if s > 0 else p, DAS, uv=1.6)
for x in (x0 + .05, (x0 + x1) / 2, x1 - .05): kutija(x, KH - .05, sz, .09, .11, z1 - z0, TAM); kutija(x, KH, sz, .08, .8, .08, TAM)
for z in (z0 + .04, z1 - .04): kutija((x0 + x1) / 2, KH - .02, z, x1 - x0, .09, .09, TAM)
otvor("z", z1, z1 + .1, *PK[2:], DAP); kutija(16.3, 1.1, 11.65, .035, .55, .04, TAM); kutija(16.3, 1.36, 11.65, .6, .035, .04, TAM); ravan([(16.0, 1.1, 11.65), (16.6, 1.1, 11.65), (16.6, 1.65, 11.65), (16.0, 1.65, 11.65)], STP, g="staklo")
uvezi("vintage_wooden_drawer_01", 16.62, 0, 8.88, 0, vis=.84, dub=.72); uvezi("painted_wooden_cabinet", 18.31, 0, 10.0, -PI / 2, vis=1.85, krila={"door_01": "krilo_stari_1", "door_02": "krilo_stari_2"});
CB1, CB2 = mat("cebe", (.30, .20, .13), .98, nor=f"{PH}/rough_linen/normala.jpg", jac=1.2), mat("cebe2", (.24, .27, .22), .98, nor=f"{PH}/rough_linen/normala.jpg", jac=1.2)
kutija(18.34, .27, 9.58, .52, .42, .66, DAP, bev=.008); slozeno(18.34, .69, 9.58, .50, .64, [(.12, CB1), (.12, CB2), (.12, CB1)]); slozeno(18.34, .27, 10.42, .50, .60, [(.12, CB2), (.10, CB1), (.12, CB2)])
uvezi("painted_wooden_chair_01", 17.0, 0, 11.05, PI, vis=.92)
valjak(16.98, .842, 8.8, .05, .16, mat("tegla", (.55, .60, .55), .1, prozirno=.35), g="staklo"); uvezi("wooden_bowl_02", 16.3, .842, 8.85, 0, sir=.22); valjak(17.2, KH + .18, sz, .004, .62, CR); lopta(17.2, KH + .13, sz, .032, SJAJ, 1.25)
kutija(18.45, 0, 8.95, .5, .32, .4, DAP, bev=.008); kutija(18.4, .32, 8.98, .42, .28, .36, DAP, ry=.2, bev=.008); valjak(15.8, 0, 8.8, .016, 1.5, HRA, rot=(.06, .05, 0)); kutija(15.78, 0, 8.86, .26, .18, .06, KOR)
g = "vrata_koliba"
for i in range(6): kutija(15.55, .02, v["a"] + .08 + i * .149, .03, 1.94, .141, TAM, g=g, bev=.004)
for y in (.3, 1.6): [kutija(x_, y, 10.05, .025, .10, .84, DAP, g=g) for x_ in (15.525, 15.578)]
[kutija(x_, 1.0, v["a"] + .1, .04, .14, .025, CRM, g=g) for x_ in (15.50, 15.60)]; POKRETNO[g] = C(15.55, 0, v["b"])
sat('koliba')
# ---- spolja
G[0] = "vani"; X0, X1, Z0, Z1 = -.25, 12.85, -.25, 5.45; GY = -.15; EH = 2.85
def rupe(osa, na): return [(p[2], p[3], p[4], p[5]) for p in PROZORI.values() if p[0] == osa and abs(p[1] - na) < .3] + [(v["a"], v["b"], GY, 2.05) for v in VRATA.values() if v["osa"] == osa and abs(v["na"] - na) < .3 and v is not VRATA["koliba"]]
for osa, na, a, b, gl in (("z", Z0, X0, X1, -1), ("z", Z1, X0, X1, 1), ("x", X0, Z0, Z1, -1), ("x", X1, Z0, Z1, 1)):
    zid(osa, na, a, b, gl, FAS, rupe(osa, na), GY, EH)
    if not (osa == "z" and gl > 0): kutija(*(((a + b) / 2, GY, na + gl * .015, b - a + .06, .45, .03) if osa == "z" else (na + gl * .015, GY, (a + b) / 2, .03, .45, b - a + .06)), SOK, bev=.004)
for a, b in ((X0 - .03, 6.35), (7.37, X1 + .03)): kutija((a + b) / 2, GY, Z1 + .015, b - a, .45, .03, SOK, bev=.004)
sz = (Z0 + Z1) / 2; EO, RH = .55, 1.75; nag = math.atan2(RH, sz - Z0)
for s in (-1, 1):
    zi = sz + s * (sz - Z0 + EO); yi = EH - EO * math.tan(nag); p = [(X0 - .4, yi, zi), (X1 + .4, yi, zi), (X1 + .4, EH + RH, sz), (X0 - .4, EH + RH, sz)]; L = math.hypot(zi - sz, EH + RH - yi)
    q = p if s > 0 else p[::-1]; uvp = [(0, 0), (6.7, 0), (6.7, L / 2), (0, L / 2)]; ravan(q, CRI, uvp if s > 0 else uvp[::-1]); d = [(a, y - .10, z) for a, y, z in q]; ravan(d[::-1], TAM, uv=1.5)
    kutija((X0 + X1) / 2, yi - .14, zi + s * .01, X1 - X0 + .8, .16, .03, BD); valjak((X0 + X1) / 2, yi - .10, zi + s * .07, .055, X1 - X0 + .8, SIV, rot=(0, PI / 2, 0))
for x, s in ((X0, -1), (X1, 1)): p = [(x, EH, Z0), (x, EH, Z1), (x, EH + RH, sz)]; ravan(p if s < 0 else p[::-1], FAS)
kutija(1.85, EH + .6, .5, .45, 1.9, .45, FAS); kutija(1.85, EH + 2.5, .5, .55, .08, .55, SOK)
for n, (osa, na, a, b, dno, vrh, soba) in PROZORI.items():
    van = 1 if na > 1 else -1; w = na + van * .28; kutija(*(((a + b) / 2, dno - .05, w, b - a + .14, .04, .12) if osa == "z" else (w, dno - .05, (a + b) / 2, .12, .04, b - a + .14)), SIV)
kutija(7.0, GY, 6.32, 4.4, .13, 1.74, BET, bev=.012); kutija(6.86, GY - .01, 7.42, 1.5, .07, .46, BET, bev=.012)
for x in (5.0, 9.0): kutija(x, -.02, 7.05, .11, 2.42, .11, HRA)
kutija(7.0, 2.40, 7.05, 4.2, .12, .12, HRA); p = [(4.7, 2.40, 7.35), (9.3, 2.40, 7.35), (9.3, 2.78, 5.45), (4.7, 2.78, 5.45)]; ravan(p, CRI, [(0, 0), (2.3, 0), (2.3, 1), (0, 1)]); ravan([(a, y - .05, z) for a, y, z in p][::-1], DAP, uv=1.5)
kutija(6.05, 2.02, 5.52, .12, .16, .11, SJAJ); kutija(6.05, 2.18, 5.52, .16, .03, .14, CR)
# klupa
for dz in (-.13, .0, .13): kutija(9.47, .40, 5.93 + dz, 1.4, .035, .11, HRA, bev=.006)
for dy in (.60, .76): kutija(9.47, dy, 5.70, 1.4, .10, .03, HRA, rx=.12, bev=.006)
for dx in (-.6, .6): kutija(9.47 + dx, -.02, 6.05, .06, .42, .06, CRM); kutija(9.47 + dx, -.02, 5.74, .06, .90, .05, CRM, rx=.08); kutija(9.47 + dx, .36, 5.9, .05, .04, .36, CRM)
for x, c in ((5.25, CRV), (8.72, ROZ)): valjak(x, -.02, 5.75, .10, .20, mat("saksija", (.42, .20, .12), .9), r2=.14); uvezi("potted_plant_04", x, .12, 5.75, x, vis=.5)
# koliba spolja
A0, A1, B0, B1 = 15.5, 18.9, 8.5, 11.7
zid("z", B0, A0, A1, -1, DAS, (), GY, KH + .1, 1.6); zid("z", B1, A0, A1, 1, DAS, [PK[2:]], GY, KH + .1, 1.6); zid("x", A0, B0, B1, -1, DAS, [(v["a"], v["b"], GY, 1.98)], GY, KH + .1, 1.6) if (v := VRATA["koliba"]) else 0; zid("x", A1, B0, B1, 1, DAS, (), GY, KH + .1, 1.6)
otvor("x", A0, A0 + .1, v["a"], v["b"], 0, 1.98, DAP); sz = (B0 + B1) / 2
for s in (-1, 1): zi = sz + s * 1.95; p = [(A0 - .3, KH - .02, zi), (A1 + .3, KH - .02, zi), (A1 + .3, KH + 1.12, sz), (A0 - .3, KH + 1.12, sz)]; q = p if s > 0 else p[::-1]; ravan(q, CRI, [(0, 0), (2, 0), (2, 1.1), (0, 1.1)] if s > 0 else [(2, 1.1), (0, 1.1), (0, 0), (2, 0)][::1]); ravan([(a, y - .06, z) for a, y, z in q][::-1], DAP, uv=1.5)
for x, s in ((A0, -1), (A1, 1)): p = [(x, KH + .1, B0), (x, KH + .1, B1), (x, KH + 1.05, sz)]; ravan(p if s < 0 else p[::-1], DAS, uv=1.6)
for a in (B0, B1): kutija(A0, GY, a, .12, KH + .2, .12, TAM); kutija(A1, GY, a, .12, KH + .2, .12, TAM)
for r in range(6):                            # naslagana drva uz kolibu
    for i in range(18 - r % 2): valjak(19.28, GY + .07 + r * .145, 8.75 + i * .155 + (r % 2) * .077, .072 + random.uniform(-.012, .004), .62 + random.uniform(-.05, .05), KOR, rot=(0, PI / 2, random.uniform(-.04, .04)), seg=10)
# ograda, kapija, staza
def ograda(xa, za, xb, zb):
    d = math.hypot(xb - xa, zb - za); n = int(d / .145); r = math.atan2(-(zb - za), xb - xa)
    for i in range(n + 1): t = i / n; kutija(xa + (xb - xa) * t, GY + .06, za + (zb - za) * t, .09, .98 + random.uniform(-.03, .03), .018, DAP, ry=r, bev=0, uv=1.2)
    for y in (.22, .72): kutija((xa + xb) / 2, y, (za + zb) / 2 - .02, d, .07, .03, DAP, ry=r, bev=0)
    for i in range(int(d / 2.2) + 1): t = i * 2.2 / d; kutija(xa + (xb - xa) * t, GY, za + (zb - za) * t - .04, .09, 1.18, .09, TAM, ry=r)
ograda(-5, 17.4, 6.0, 17.4); ograda(7.75, 17.4, 23, 17.4); ograda(-5, -3, -5, 17.4); ograda(23, 17.4, 23, -3); ograda(6.1, 17.4, 7.65, 17.4)
for i in range(16): kutija(6.86 + .03 * math.sin(i * 2.3), GY - .035, 8.05 + i * .60, .95, .05, .53, STZ, bev=.012, ry=.02 * math.sin(i * 1.7), uv=1.3)
for i in range(13): t = i / 12; kutija(7.6 + 7.1 * t, GY - .04, 9.2 + .75 * math.sin(t * 1.5), .46, .045, .60, STZ, bev=.012, ry=.1 * math.sin(i), uv=1.3)
# drvece: stablo i grane, krosnja od listova
def drvo(x, z, h, sj, siri=1.0):
    r = random.Random(sj); L = []
    def grana(p, d, l, w, k):
        q = p + d * l; zavrsi(novo("g", (p + q) / 2, Vector((0, 0, 1)).rotation_difference(d).to_euler(), kind="kupa", seg=9 if k < 2 else 5, r1=w, r2=w * .68, h=l), KOR, .6, 0, True)
        if k >= 2: L.extend([p.lerp(q, r.uniform(.3, 1.0)) for _ in range(16)])
        if k < 4:
            for _ in range(3 if k else 5):
                a = r.uniform(0, 2 * PI); u = Vector((math.cos(a), math.sin(a), 0)); grana(p + d * l * r.uniform(.72, 1), (d * (.72 if k else .55) + u * r.uniform(.45, .8) * siri + Vector((0, 0, .18))).normalized(), l * r.uniform(.62, .78), w * .62, k + 1)
    grana(C(x, GY - .05, z), Vector((r.uniform(-.06, .06), r.uniform(-.06, .06), 1)).normalized(), h * .30, h * .028, 0)
    vs, fs, uv = [], [], []
    for p in L:
        for _ in range(5):
            c = p + Vector((r.gauss(0, .13), r.gauss(0, .13), r.gauss(0, .10))); s = r.uniform(.055, .095); a = Vector([r.gauss(0, 1) for _ in range(3)]).normalized(); b = a.cross(Vector([r.gauss(0, 1) for _ in range(3)])).normalized(); i = len(vs); vs += [c - a * s - b * s * .6, c + a * s - b * s * .6, c + a * s + b * s * .6, c - a * s + b * s * .6]; fs.append((i, i + 1, i + 2, i + 3))
    me = bpy.data.meshes.new("lisce"); me.from_pydata(vs, [], fs); u = me.uv_layers.new(name="UVMap")
    for i in range(len(fs)):
        for k, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i * 4 + k].uv = q
    o = bpy.data.objects.new("lisce", me); bpy.context.collection.objects.link(o); me.materials.append(LIS); u_grupu(o, "lisce")
def list_slika():
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (256, 160), (62, 92, 34, 0)); d = ImageDraw.Draw(im)
    pts = [(8 + 240 * t, 80 - 62 * math.sin(PI * t ** .8) * (1 - .15 * t)) for t in np.linspace(0, 1, 40)]; d.polygon(pts + [(x, 160 - y) for x, y in reversed(pts)], fill=(70, 104, 38, 255)); d.line([(0, 80), (240, 80)], fill=(120, 146, 74, 255), width=5)
    for i in range(6): x = 40 + i * 32; d.line([(x, 80), (x + 26, 44)], fill=(98, 128, 58, 255), width=2); d.line([(x, 80), (x + 26, 116)], fill=(98, 128, 58, 255), width=2)
    im.save("svijet/slike/list.png")
list_slika(); LIS = mat("list", rough=.7, tex="svijet/slike/list.png"); q = LIS.node_tree; q.links.new(next(n for n in q.nodes if n.type == "TEX_IMAGE").outputs["Alpha"], q.nodes["Principled BSDF"].inputs["Alpha"])
drvo(2.4, 10.0, 5.2, 3, 1.1); drvo(-2.6, 14.2, 6.0, 8); drvo(20.8, 14.6, 5.6, 5); drvo(12.4, 15.4, 4.6, 12, 1.15)
G[0] = "teren"
def teren():
    n = 70; xa, xb, za, zb = -30, 48, -26, 46; v, f = [], []
    for j in range(n + 1):
        for i in range(n + 1):
            x, z = xa + (xb - xa) * i / n, za + (zb - za) * j / n; dv = max(0, max(-6 - x, x - 24, -4 - z, z - 18.5)); y = GY - .012 + .02 * math.sin(x * 1.3) * math.sin(z * 1.1) * min(1, max(0, z - 7) / 2) + .10 * math.sin(x * .21 + 1) * math.sin(z * .17) * min(dv, 12) + .012 * dv ** 1.5
            if X0 - .5 < x < X1 + .5 and Z0 - .5 < z < Z1 + 2.2 or A0 - .6 < x < A1 + .6 and B0 - .6 < z < B1 + .6: y = GY - .03
            v.append(C(x, y, z))
    for j in range(n):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + n + 1, a + n + 2, a + 1))
    me = bpy.data.meshes.new("teren"); me.from_pydata(v, [], f); o = bpy.data.objects.new("teren", me); bpy.context.collection.objects.link(o); zavrsi(o, TRA, 1.5, 0, True)
teren()

sat('vani')
# ================= spajanje i zapis =================
def spoji(L, ime, izvor=None):
    bpy.ops.object.select_all(action="DESELECT")
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active = L[0]
    if len(L) > 1: bpy.ops.object.join()
    o = bpy.context.object; o.name = o.data.name = ime; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if izvor is not None: bpy.context.scene.cursor.location = izvor; bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    return o
OB = {k: spoji(L, k, POKRETNO.get(k)) for k, L in GRUPE.items()}
PECE = {"dnevna": 2048, "spavaca": 2048, "hodnik": 1024, "kupatilo": 1024, "koliba": 1024, "vani": 2048, "teren": 1024}
for ime in PECE:                             # raspored slike svjetla
    o = OB[ime]; me = o.data
    while len(me.uv_layers) > 1: me.uv_layers.remove(me.uv_layers[-1])
    l = me.uv_layers.new(name="SVJETLO"); me.uv_layers.active = l; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.reveal(); bpy.ops.mesh.select_all(action="SELECT")
    if ime == "teren": bpy.ops.uv.unwrap(method="ANGLE_BASED", margin=.001) if 0 else bpy.ops.uv.smart_project(angle_limit=1.5, island_margin=.001)
    else:
        bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.001, area_weight=.0); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(shape_method="AABB", margin_method="FRACTION", margin=.0010 if PECE[ime] > 1024 else .002, rotate=True)
    bpy.ops.object.mode_set(mode="OBJECT"); me.uv_layers[0].active_render = True; print(ime, len(me.polygons), "strana", round(time.time() - t0, 1), "s", flush=True)
def zapisi(L, f):
    bpy.ops.object.select_all(action="DESELECT")
    for k in L: OB[k].select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.abspath(f), use_selection=True, export_format="GLB", export_yup=True, export_lights=False, export_image_format="JPEG", export_jpeg_quality=86, export_animations=False)
    print(f, os.path.getsize(f) // 1024, "KB", flush=True)
unutra = [k for k in OB if k in ("dnevna", "hodnik", "kupatilo", "spavaca", "ekran") or k.startswith(("vrata_", "krilo_orm"))]
zapisi(unutra, "svijet/kuca.glb"); zapisi([k for k in OB if k not in unutra], "svijet/vani.glb")
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("alati/kuca.blend"), compress=False)
