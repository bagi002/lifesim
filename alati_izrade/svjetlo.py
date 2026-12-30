"""Pece mirno svjetlo za kucu, bolnicu i prodavnicu (alati/<paket>.blend) -> svijet/svjetlo/<soba>-<vrsta>.jpg i svjetlo.json

  alati/venv/bin/python alati_izrade/svjetlo.py nebo                 nebo bez sunca -> svijet/nebo.hdr
  alati/venv/bin/python alati_izrade/svjetlo.py slike [mapa paket]   probne slike svih soba
  alati/venv/bin/python alati_izrade/svjetlo.py peci 128 [sobe...]   svjetlo; broj je kvalitet
  alati/venv/bin/python alati_izrade/svjetlo.py spojevi              samo zagladi spojeve u gotovim slikama
"""
import json, math, os, sys, time
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); os.chdir(BASE)
import numpy as np
SUNCE = np.array([.45, .62, .64]); SUNCE /= np.linalg.norm(SUNCE)      # nase koordinate, ka suncu
VEL = {"dnevna": 2048, "spavaca": 2048, "hodnik": 1024, "kupatilo": 1024, "koliba": 1024, "vani": 2048, "teren": 1024,
       "bol_soba": 2048, "ordinacija": 2048, "bol_hodnik": 2048, "balkon": 1024, "bol_vani": 2048, "bol_dolje": 1024, "prodavnica": 2048, "prod_vani": 2048, "baka_kuh": 2048, "baka_vani": 2048,
       "grad_tlo": 2048, "grad_sj": 2048, "grad_ju": 2048, "grad_izl_s": 1024, "grad_izl_j": 1024, "grad_dalj": 1024}
PAKETI = {"kuca": ("dnevna", "spavaca", "hodnik", "kupatilo", "koliba", "vani", "teren"), "bolnica": ("bol_soba", "ordinacija", "bol_hodnik", "balkon", "bol_vani", "bol_dolje"), "prodavnica": ("prodavnica", "prod_vani"), "baka": ("baka_kuh", "baka_vani"),
          "grad": ("grad_tlo", "grad_sj", "grad_ju", "grad_izl_s", "grad_izl_j", "grad_dalj")}
GLB = {"kuca": ("svijet/kuca.glb", "svijet/vani.glb"), "bolnica": ("svijet/bolnica.glb",), "prodavnica": ("svijet/prodavnica.glb",), "baka": ("svijet/baka.glb",), "grad": ("svijet/grad.glb",)}
SAKRIJ = {"bol_vani": ("bol_dolje", "bol_lisce2"), "bol_soba": ("bol_vani", "bol_lisce"), "ordinacija": ("bol_vani", "bol_lisce"), "balkon": ("bol_vani", "bol_lisce"), "bol_dolje": ("bol_vani", "bol_lisce")}      # bolnica: soba je na spratu, ulaz je u prizemlju
DALEKO = ("teren", "bol_dolje")                # bez lampe
LAMPE = {"dnevna": (2.8, 2.40, 2.7, 55), "hodnik": (6.86, 2.40, 3.8, 24), "kupatilo": (6.8, 2.40, 1.25, 28), "spavaca": (10.6, 2.40, 2.7, 46), "koliba": (17.2, 2.30, 10.1, 13), "vani": (6.05, 2.0, 5.75, 16), "bol_soba": (32.6, 2.42, 1.9, 60), "ordinacija": (37.1, 2.42, 1.75, 58), "bol_hodnik": (35.2, 2.42, 4.7, 52), "balkon": (29.35, 2.2, 1.0, 9), "bol_vani": (38.7, 2.35, 7.2, 40), "baka_kuh": (92.35, 2.05, 2.62, 42), "baka_vani": (93.85, 2.35, 5.6, 14), "prodavnica": (53.6, 2.70, 3.3, 92), "prod_vani": (55.1, 2.45, 6.9, 34)}
JOS = {"bol_hodnik": [(31.4, 2.42, 4.7, 46), (38.4, 2.42, 4.7, 46), (41.0, 2.42, 4.7, 30)], "prodavnica": [(51.4, 2.70, 1.7, 55), (51.4, 2.70, 4.6, 50), (56.6, 2.70, 1.6, 55), (57.0, 2.70, 4.6, 50)], "bol_vani": [(31.6, 4.4, 8.6, 160)], "prod_vani": [(60.3, 4.4, 8.6, 160), (51.6, 2.45, 6.9, 26)]}      # ostale lampe u istoj sobi: ispecene cijele
import grad_plan as GR
# ulica: ulicne lampe i svjetla u izlozima su ispecena cijela, i ista su za sve dijelove ulice
_U = [(x, 4.25, GR.Z_LAMPA_S - .0, 150) for x in GR.LAMPE_S] + [(x, 4.25, GR.Z_LAMPA_J, 150) for x in GR.LAMPE_J]
for _n, (_st, _a, _b, _h, _v, _u, _t) in GR.ZGRADE.items():
    _z = (GR.ZS if _n != "fakultet1" else 4.25) if _st == "s" else GR.ZJ; _s = -1 if _st == "s" else 1; _U += [(_u, 2.45, _z + _s * .95, 16)] + ([(_x, 2.72, _z + _s * .55, 22) for _x in {"kafic": (149, 151, 154.2, 156.2), "market": (218.6, 220.2, 222.4, 227.6), "poslovna": (131.6, 134, 140, 142.4), "namestaj": (145.6, 148, 152, 154.4), "moda": (157.6, 160), "tehnika": (167.6, 170.2)}.get(_n, ())])
_U += [(174, 3.4, -5.6, 60)]
for _n in PAKETI["grad"]: JOS[_n] = _U
# stambene zgrade iznutra i stanovi: lampe su na istim mjestima kao u zgrade.py (x, y, z, jacina); prva u spisku je glavna
import zgrade_plan as ZP
_L = {"ulaz_a": [(136.3, 2.80, 58.6, 46), (135.0, 2.80, 54.6, 30), (137.3, 5.90, 51.95, 40)], "sprat_a": [(135.1, 2.40, 78.95, 26), (139.9, 2.40, 78.95, 26)],
      "ulaz_b": [(145.6, 2.70, 58.3, 44), (147.4, 2.70, 56.5, 40), (143.4, 2.70, 56.3, 34), (143.3, 5.90, 51.75, 40)], "sprat_b": [(148.3, 2.50, 79.0, 26), (152.6, 2.50, 79.0, 26), (155.8, 2.50, 79.0, 22)],
      "ulaz_c": [(155.1, 2.70, 58.4, 40), (153.85, 2.70, 53.4, 30), (156.0, 5.90, 51.55, 38)], "sprat_c": [(163.0, 2.36, 79.0, 24), (167.4, 2.36, 79.0, 24)],
      "g1_soba": [(136.7, 1.98, 97.8, 52)], "g1_kuh": [(137.6, 2.55, 94.35, 30), (137.75, 1.55, 93.15, 6), (136.7, 1.40, 93.2, 5)], "g1_kup": [(135.05, 2.55, 94.2, 24), (134.10, 1.92, 94.25, 5)]}
for _k, _P in ZP.SPRAT.items(): _y = _P["dig"] / 2; _L[f"sprat_{_k}_st"] = [(_P["xm"], _y + 2.30, _P["zb"] + .16, 22), (_P["xm"], -_y + 2.30, _P["zb"] + .16, 22), (_P["xm"], _P["dig"] + _P["vis"] - .25, (_P["zs"] + 80) / 2, 26), (_P["xm"], -_P["dig"] + _P["vis"] - .25, (_P["zs"] + 80) / 2, 26), (_P["xm"], _P["dig"] + _P["vis"] - .25, _P["zb"] + .7, 24)] + _L[f"sprat_{_k}"]; _L[f"sprat_{_k}"] = _L[f"sprat_{_k}"] + _L[f"sprat_{_k}_st"][:2]
for _n, _q in _L.items(): LAMPE[_n] = _q[0]; JOS[_n] = _q[1:]
for _k in "abc": PAKETI[f"zgrada_{_k}"] = (f"ulaz_{_k}", f"sprat_{_k}", f"sprat_{_k}_st"); GLB[f"zgrada_{_k}"] = (f"svijet/zgrada_{_k}.glb",); VEL.update({f"ulaz_{_k}": 2048, f"sprat_{_k}": 1024, f"sprat_{_k}_st": 1024})
PAKETI["stan_g1"] = ("g1_soba", "g1_kuh", "g1_kup"); GLB["stan_g1"] = ("svijet/stan_g1.glb",); VEL.update(g1_soba=2048, g1_kuh=2048, g1_kup=1024)
for _k in "abc": SAKRIJ[f"ulaz_{_k}"] = ("van_s3", f"sprat_{_k}", f"sprat_{_k}_st", f"sprat_{_k}_sitno"); SAKRIJ[f"sprat_{_k}"] = SAKRIJ[f"sprat_{_k}_st"] = ("van_u1", "van_u2", "van_u3", f"ulaz_{_k}", f"ulaz_{_k}_sitno")
import lokali_plan as LP, stanovi_plan as SP
for _s in LP.LOKALI.values():
    _s = _s["soba"]; PAKETI[_s] = tuple(n for n in LP.SOBE if LP.PAKET[n] == _s); GLB[_s] = (f"svijet/{_s}.glb",)
for _i in SP.STANOVI:
    if _i != "g1": PAKETI["stan_" + _i] = tuple(n for n in LP.SOBE if LP.PAKET[n] == "stan_" + _i); GLB["stan_" + _i] = (f"svijet/stan_{_i}.glb",)
for _n, _q in LP.LAMPE.items(): LAMPE[_n] = _q[0]; JOS[_n] = _q[1:]; VEL[_n] = LP.VEL[_n]
UNUTRA = lambda paket: paket[:7] == "zgrada_" or paket[:5] == "stan_" or paket[:4] == "lok_"
OUT = "svijet/svjetlo"; os.makedirs(OUT, exist_ok=True)


def nebo():
    import bpy
    im = bpy.data.images.load(os.path.abspath("alati/polyhaven/alps_field/alps_field.hdr")); w, h = im.size; a = np.empty(w * h * 4, "f4"); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1, :, :3]
    L = a.sum(2); y, x = np.unravel_index(L[:h // 2].argmax(), (h // 2, w)); u = (math.atan2(SUNCE[2], SUNCE[0]) / (2 * math.pi) + .5) * w; a = np.roll(a, int(round(u - x)), 1)
    print("sunce na slici: visina", round(90 - y / h * 180, 1), "stepeni, najjace", L.max(), "sredina neba", a[:h // 2].mean((0, 1)))
    a = np.minimum(a, 6.0); s = .75 / a[: h // 2].mean(); a = a * s; a = a.reshape(h // 2, 2, w // 2, 2, 3).mean((1, 3)); h, w = a.shape[:2]
    m = a.max(2); e = np.ceil(np.log2(np.maximum(m, 1e-9))); r = np.zeros((h, w, 4), "u1"); r[..., :3] = np.clip(a / 2.0 ** e[..., None] * 256, 0, 255); r[..., 3] = np.clip(e + 128, 0, 255)
    with open("svijet/nebo.hdr", "wb") as f: f.write(b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n" % (h, w)); f.write(r.tobytes())
    print("svijet/nebo.hdr", w, h)


def okolina(bpy, s, C, paket):
    """Sta je napolju dok se pece unutrasnjost: ulica i kuce preko puta, dvoriste iza. Ne ide u model."""
    def ploca(p, b, n):
        me = bpy.data.meshes.new(n); me.from_pydata([C(*q) for q in p], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new(n, me); s.collection.objects.link(o); m = bpy.data.materials.new(n); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*b, 1); m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1; me.materials.append(m)
    y = -SP.STANOVI[paket[5:]].get("y", 6.75) if paket[:5] == "stan_" else 0
    for zf, zb in ([(LP.FL + LP.DEB, None)] if paket[:4] == "lok_" else [(100.25, None)] if paket[:5] == "stan_" else [(60.25, 50.2), (None, 73.8)]):
        if zf: ploca([(110, y - .02, zf), (260, y - .02, zf), (260, y - .02, zf + 16), (110, y - .02, zf + 16)], (.38, .36, .34), "van_u1"); ploca([(110, y, zf + 16), (260, y, zf + 16), (260, y + 11, zf + 16), (110, y + 11, zf + 16)], (.55, .48, .40), "van_u2")
        if zb: ploca([(110, y - .5, zb - 9), (180, y - .5, zb - 9), (180, y + 6, zb - 9), (110, y + 6, zb - 9)], (.50, .46, .40), "van_u3" if zf else "van_s3")


def scena(paket="kuca"):
    import bpy
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f"alati/{paket}.blend")); s = bpy.context.scene; s.render.engine = "CYCLES"
    p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices()
    for d in p.devices: d.use = d.type == "OPTIX"
    c = s.cycles; c.device = "GPU"; c.max_bounces = 8; c.diffuse_bounces = 6; c.glossy_bounces = 2; c.transparent_max_bounces = 12; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.use_adaptive_sampling = False
    for o in bpy.data.objects:
        if o.name.startswith("krilo_"): o.hide_render = True                      # ormari se peku otvoreni, da unutra ne bude mrak
    for m in bpy.data.materials:
        b = m.node_tree and m.node_tree.nodes.get("Principled BSDF")
        if b: b.inputs["Emission Strength"].default_value = 0
    W = bpy.data.worlds.new("w"); s.world = W; W.use_nodes = True; N, L = W.node_tree.nodes, W.node_tree.links; bg = next(n for n in N if n.type == "BACKGROUND"); t = N.new("ShaderNodeTexEnvironment"); t.image = bpy.data.images.load(os.path.abspath("svijet/nebo.hdr")); L.new(t.outputs[0], bg.inputs[0])
    C = lambda x, y, z: (x, -z, y)
    from mathutils import Vector
    sd = bpy.data.lights.new("sunce", "SUN"); sd.energy = 4.2; sd.color = (1, .97, .90); sd.angle = .009; so = bpy.data.objects.new("sunce", sd); s.collection.objects.link(so); so.rotation_euler = Vector(C(*SUNCE)).to_track_quat("Z", "Y").to_euler()
    LS = {}; moje = set(PAKETI[paket])
    for n, (x, y, z, w) in {**{k: v for k, v in LAMPE.items() if k in moje}, **({"nocna": (10.37, .80, .22, 11)} if paket == "kuca" else {}), **{f"{k}+{i}": v for k, L_ in JOS.items() if k in moje for i, v in enumerate(L_)}}.items():
        l = bpy.data.lights.new("l_" + n, "POINT"); l.energy = w; l.color = (1, .84, .62) if n != "nocna" else (1, .66, .34); l.color = (1, 1, 1); l.shadow_soft_size = .08; o = bpy.data.objects.new("l_" + n, l); s.collection.objects.link(o); o.location = C(x, y, z); LS[n] = o
    sys.path.insert(0, "svijet"); from mjesta import PAKET, PROZORI                     # prozori kao vrata za svjetlo neba: manje suma
    for n, (osa, na, a, b, dno, vrh, soba) in {**PROZORI, "k": ("z", 11.6, 16.0, 16.6, 1.1, 1.65, "koliba")}.items():
        if PAKET.get(soba) != paket: continue
        l = bpy.data.lights.new("p", "AREA"); l.shape = "RECTANGLE"; l.size = b - a; l.size_y = vrh - dno; l.cycles.is_portal = True; o = bpy.data.objects.new("p", l); s.collection.objects.link(o); van = 1 if na > 1 and osa == "z" or osa == "x" and paket == "kuca" and na > 1 else -1; q = na + van * .20 * (soba != "koliba"); o.location = C((a + b) / 2, (dno + vrh) / 2, q) if osa == "z" else C(q, (dno + vrh) / 2, (a + b) / 2)
        o.rotation_euler = Vector(C(0, 0, van) if osa == "z" else C(van, 0, 0)).to_track_quat("Z", "Y").to_euler()
    for x, y, z, sx, sy, van in {**ZP.PORTALI, **LP.PORTALI}.get(paket, ()):
        l = bpy.data.lights.new("p", "AREA"); l.shape = "RECTANGLE"; l.size = sx; l.size_y = sy; l.cycles.is_portal = True; o = bpy.data.objects.new("p", l); s.collection.objects.link(o); o.location = C(x, y, z); o.rotation_euler = Vector(C(0, 0, van)).to_track_quat("Z", "Y").to_euler()
    if UNUTRA(paket): okolina(bpy, s, C, paket)

    def vrsta(v, soba=None):
        bg.inputs[1].default_value = 1 if v in ("nebo", "dan", "uzivo") else 0; so.hide_render = v not in ("sunce", "dan", "uzivo") or paket == "zgrada_c" or paket[4:] in LP.LOKALI and LP.LOKALI[paket[4:]]["st"] == "j"          # juzna strana ulice: izlozi gledaju na sjever, sunce ne ulazi
        for n, o in LS.items(): o.hide_render = not (v == "nocna" and n == "nocna" or v == "lampa" and n == soba or v == "jos" and n.startswith(f"{soba}+") or v in ("sve", "uzivo") and n != "nocna")
    return bpy, s, vrsta, C, Vector


POGLED = {"dnevna1": ((5.3, 1.7, 4.9), (1.2, .9, 1.4), 75), "dnevna2": ((.4, 1.7, .9), (4.6, .8, 3.9), 80), "kuhinja": ((3.6, 1.6, 3.2), (1.6, .9, 0), 65), "hodnik": ((6.9, 1.6, 2.5), (6.6, 1.0, 5.2), 80), "kupatilo": ((7.7, 1.75, 2.15), (6.4, .7, .4), 80), "spavaca1": ((8.4, 1.8, 4.3), (11.4, .5, 1.0), 75), "spavaca2": ((12.3, 1.8, 2.6), (8.6, .7, 2.9), 80),
           "koliba": ((18.5, 1.7, 11.3), (16.3, .8, 8.9), 80), "koliba2": ((15.8, 1.6, 8.9), (18.2, .9, 10.8), 80), "dvoriste1": ((9, 1.7, 15.5), (7, 1.4, 5), 65), "dvoriste2": ((3, 1.7, 8), (16, 1.0, 10.5), 65), "dvoriste3": ((14.4, 1.6, 7.0), (3, 1.2, 11), 70)}
POGLED3 = {"zgrada_a": {"u1": ((134.6, 1.65, 59.6), (137.4, 1.3, 53), 78), "u2": ((137.9, 1.65, 56.2), (134.6, 1.2, 59.8), 80), "u3": ((134.6, 1.6, 52.4), (136.8, 1.1, 59), 80), "u4": ((137.95, 1.7, 55.9), (137.7, 2.3, 51.3), 70), "u5": ((138.0, 3.5, 51.6), (136.4, 3.6, 56), 85), "u6": ((135.4, 1.55, 57.4), (134, 1.25, 57.5), 60), "s1": ((139.9, 1.65, 79.5), (136.6, 1.0, 76.5), 85), "s2": ((134.5, 1.65, 78.3), (140.5, 1.2, 79.4), 80), "s3": ((137.5, 1.65, 78.4), (137.5, 1.3, 75), 85), "s4": ((138.2, 3.15, 74.9), (137.0, 1.2, 80), 85), "s5": ((136.8, .1, 74.9), (137.9, .3, 80), 85), "s6": ((137.4, 1.6, 78.6), (137.5, 1.35, 80), 75)},
           "zgrada_b": {"u1": ((146.9, 1.65, 59.7), (144.6, 1.2, 54), 82), "u2": ((143.4, 1.65, 56.2), (148.6, 1.0, 58.6), 82), "u3": ((148.4, 1.65, 55.6), (142.4, 1.0, 59.2), 82), "u4": ((143.95, 1.7, 56.0), (143.7, 2.3, 51.2), 72), "u5": ((144.0, 3.4, 51.5), (142.6, 3.5, 56), 85), "u6": ((145.6, 1.6, 57.6), (147.2, 1.15, 55.0), 60), "s1": ((153.6, 1.65, 79.6), (147.6, 1.0, 77.2), 80), "s2": ((146.5, 1.65, 78.3), (156.8, 1.2, 79.4), 78), "s3": ((148.3, 1.65, 78.6), (148.3, 1.2, 75), 85), "s4": ((149.0, 3.1, 75.0), (147.8, 1.2, 80), 85), "s5": ((147.6, .1, 75.0), (148.7, .3, 80), 85), "s6": ((152.6, 1.6, 79.7), (151.0, 1.2, 78), 75)},
           "zgrada_c": {"u1": ((153.6, 1.65, 59.7), (156.4, 1.2, 53), 82), "u2": ((156.9, 1.65, 55.6), (153.4, 1.1, 59.4), 82), "u3": ((153.5, 1.6, 53.2), (155.4, 1.1, 59.5), 82), "u4": ((156.65, 1.7, 55.7), (156.4, 2.3, 51.0), 72), "u5": ((156.7, 3.4, 51.3), (155.1, 3.5, 56), 85), "u6": ((155.9, 1.6, 57.2), (153.0, 1.15, 56.6), 66), "s1": ((167.9, 1.65, 79.6), (164.2, 1.0, 77.2), 85), "s2": ((162.4, 1.65, 78.3), (168.4, 1.1, 79.4), 80), "s3": ((165.3, 1.65, 78.6), (165.3, 1.1, 75), 85), "s4": ((166.0, 2.95, 75.2), (164.8, 1.2, 80), 85), "s5": ((164.6, .1, 75.2), (165.7, .3, 80), 85), "s6": ((166.2, 1.6, 79.6), (167.4, 1.1, 78), 75)},
           "stan_g1": {"g1": ((139.0, 1.65, 95.9), (134.8, .9, 99.2), 80), "g2": ((134.4, 1.7, 99.6), (138.6, .8, 95.8), 82), "g3": ((137.3, 1.6, 99.5), (137.4, 1.0, 95), 80), "g4": ((136.0, 1.6, 96.0), (138.9, .9, 99.4), 80), "k1": ((139.1, 1.65, 95.2), (136.4, .95, 93.1), 80), "k2": ((136.6, 1.65, 94.2), (139.3, 1.0, 94.3), 85), "b1": ((135.85, 1.75, 95.2), (134.3, .7, 93.4), 85), "b2": ((134.6, 1.75, 93.1), (135.4, .7, 95.4), 85), "g5": ((136.9, 1.2, 98.6), (134.4, .5, 98.0), 65), "g6": ((137.6, 1.35, 98.0), (139.3, .8, 98.5), 60)}}
POGLED2 = {"bolnica": {"soba1": ((34.9, 1.7, 3.2), (31.4, .8, .4), 78), "soba2": ((30.4, 1.7, .6), (34.4, 1.0, 3.2), 80), "ord1": ((35.7, 1.7, 3.2), (38.4, .8, .6), 80), "ord2": ((39.0, 1.75, .4), (35.9, .9, 2.6), 80), "bhod1": ((30.3, 1.65, 5.3), (41, 1.1, 4.5), 75), "bhod2": ((41.4, 1.7, 4.0), (33, 1.0, 4.9), 75), "balkon1": ((29.5, 1.7, 3.3), (28.3, 1.0, -1.0), 80), "balkon2": ((28.45, 1.7, .25), (29.5, 1.0, 3.2), 80), "dvor1": ((33.5, 1.7, 13.5), (39, 1.9, 6), 70), "dvor2": ((44.5, 1.7, 9.5), (34, 1.7, 8.0), 70)},
           "baka": {"bak1": ((94.4, 1.7, 4.0), (90.8, .9, .8), 80), "bak2": ((90.4, 1.7, .9), (94.2, .8, 3.4), 80), "bak3": ((90.9, 1.6, 4.0), (94.2, .8, .3), 75), "ispred1": ((90.6, 1.6, 11.8), (92.4, 1.5, 4.6), 65), "ispred2": ((97.5, 1.7, 9.5), (91.0, 1.2, 5.0), 65), "ispred3": ((93.8, 1.6, 5.4), (92.5, 1.0, 16), 70)},
           "grad": {"ispred_auto1": ((158.6, 1.5, 13.0), (162.4, .55, 16.1), 50), "ispred_auto2": ((187.6, 1.3, 13.2), (184.8, .5, 16.1), 50), "ispred_atm": ((169.0, 1.6, 8.0), (169.2, 1.35, 6.3), 45), "ispred_z1": ((133, 1.7, 12.5), (160, 3.2, 8), 70), "ispred_i1": ((243, 1.7, 13), (205, 3.0, 12), 70), "ispred_kafic": ((152, 1.7, 15.5), (152.6, 2.2, 6), 72), "ispred_banka": ((166, 1.7, 17.5), (165, 4.0, 6), 72), "ispred_fak1": ((180, 1.7, 17.5), (188.5, 4.2, 5), 75), "ispred_dom": ((206, 1.7, 17.5), (212, 5, 6), 75), "ispred_market": ((226, 1.7, 14.5), (222, 2.2, 6), 72), "ispred_zb": ((233, 1.7, 17.5), (238.5, 6, 6), 78), "ispred_poslovna": ((142, 1.7, 8.0), (136.5, 5, 22), 75), "ispred_radnje": ((166, 1.7, 9.0), (155, 3.0, 22), 75), "ispred_park": ((177, 1.7, 9), (182, 2.4, 24), 72), "ispred_fak2": ((206, 1.7, 8), (209, 4.5, 22), 78), "ispred_zc": ((221, 1.7, 8.0), (227, 5, 22), 78), "ispred_grad": ((235, 1.7, 9.5), (240, 3.5, 24), 72), "ispred_prolaz": ((174.2, 1.7, 8.5), (173.8, 2.4, -7), 65), "ispred_stajaliste": ((137.6, 1.7, 12), (134, 1.3, 8), 65), "ispred_s01": ((152.5, 1.8, 14.6), (152.5, 2.6, 6), 74), "ispred_s02": ((160.2, 1.8, 14.5), (165.5, 4.2, 6), 78), "ispred_s03": ((188, 1.9, 16.6), (188, 4.6, 5), 80), "ispred_s04": ((214.6, 1.8, 15.5), (209, 5.4, 6), 80), "ispred_s05": ((223.4, 1.8, 14.0), (223.2, 2.7, 6), 78), "ispred_s06": ((237.6, 1.9, 17.0), (237.6, 6.2, 6), 84), "ispred_s07": ((131.4, 1.9, 11.4), (138, 5.4, 22), 80), "ispred_s08": ((149.6, 1.8, 14.2), (150.4, 2.2, 22.5), 76), "ispred_s09": ((163.5, 1.8, 11.8), (163.6, 3.2, 22), 78), "ispred_s10": ((181, 1.9, 13.2), (181, 2.2, 30), 74), "ispred_s11": ((190.4, 1.9, 11.4), (197.4, 3.4, 22), 74), "ispred_s12": ((213.6, 1.9, 11.0), (208.8, 4.6, 22), 80), "ispred_s13": ((226.6, 1.9, 10.8), (224.6, 6.0, 22), 82), "ispred_s14": ((240, 1.9, 11.2), (239, 3.6, 24), 80), "ispred_s15": ((202.3, 1.65, 9.3), (201, 1.45, 6.75), 60), "ispred_s16": ((168.0, 1.65, 8.4), (169.3, 1.35, 6.25), 62), "ispred_a1": ((146.2, 2.1, 13.6), (166, 3.4, 5.5), 72), "ispred_a2": ((200.6, 2.0, 13.4), (184, 4.0, 5.5), 74), "ispred_a3": ((214.5, 2.0, 12.6), (236, 4.2, 6.5), 74), "ispred_a4": ((179, 2.0, 11.2), (153, 3.6, 22.5), 74)},
           "prodavnica": {"prod1": ((57.4, 1.75, 5.4), (51.5, 1.0, 1.0), 80), "prod2": ((50.9, 1.75, 4.6), (57.2, 1.0, 2.6), 78), "prod3": ((54.6, 1.7, 1.2), (56.8, 1.0, 4.2), 78), "prod4": ((54.6, 1.6, 4.4), (51.8, .7, 5.8), 70), "ispred1": ((52.0, 1.7, 14.5), (54.6, 1.8, 6), 68), "ispred2": ((61.5, 1.7, 10.5), (54, 1.6, 6.8), 68)}}


def slike(mapa, paket="kuca"):
    bpy, s, vrsta, C, Vector = scena(paket); os.makedirs(mapa, exist_ok=True); s.cycles.samples = 40; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = 640, 360; s.view_settings.view_transform = "AgX"
    cd = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cd); s.collection.objects.link(co); s.camera = co; cd.clip_start = .02
    if paket == "grad": s.cycles.samples = 24
    if os.environ.get("VELIKO"): s.cycles.samples = 64; s.render.resolution_x, s.render.resolution_y = 1280, 720
    for n, (p, t, f) in (POGLED if paket == "kuca" else {**POGLED2, **POGLED3, **LP.SLIKE}[paket]).items():
        if len(sys.argv) > 4 and not any(k in n for k in sys.argv[4:]): continue
        t0 = time.time(); vrsta("uzivo" if UNUTRA(paket) else "dan"); [setattr(q, "hide_render", q.name in SAKRIJ.get({"soba": "bol_soba", "ord1": "bol_soba", "ord2": "bol_soba", "balk": "balkon", "dvor": "bol_vani"}.get(n[:4]), ())) for q in bpy.data.objects if q.type == "MESH" and q.name.startswith("bol_")]; vn = "dvo" in n or "ispred" in n or "balkon" in n; s.view_settings.exposure = float(os.environ.get("EKSP", -.6)) if vn else float(os.environ.get("EKSP", .35)) if UNUTRA(paket) else 1.0; [setattr(q, "hide_render", q.name.startswith("sprat_") and "_br" in q.name and not q.name.endswith("_br2")) for q in bpy.data.objects if q.type == "MESH" and "_br" in q.name]; [setattr(q, "hide_render", q.name in SAKRIJ[f"{'ulaz' if n[0] == 'u' else 'sprat'}_{paket[-1]}"]) for q in bpy.data.objects if q.type == "MESH" and paket[:7] == "zgrada_" and q.name.split("_")[0] in ("van", "ulaz", "sprat") and "_br" not in q.name]; [setattr(q, "hide_render", False) for q in bpy.data.objects if q.name.startswith("krilo_") and UNUTRA(paket)]; co.location = C(*p); co.rotation_euler = (Vector(C(*t)) - Vector(C(*p))).to_track_quat("-Z", "Y").to_euler(); cd.angle = math.radians(f)
        s.render.filepath = os.path.abspath(f"{mapa}/{n}.png"); bpy.ops.render.render(write_still=True); print(n, round(time.time() - t0, 1), "s", flush=True)


TMP = "alati/skinuto/svjetlo"


def peci(spp, sobe):
    sobe = sobe or list(VEL); os.makedirs(TMP, exist_ok=True); [os.remove(f"{TMP}/{q}") for q in os.listdir(TMP) if q.endswith(".npy") and q.rsplit("-", 1)[0] in sobe]          # samo svoje: drugo pecenje moze jos da radi
    for p, L in PAKETI.items():
        if set(L) & set(sobe): peci_paket(spp, p, [n for n in L if n in sobe])
    cisti(None, sobe)


def auto_slike(mapa):                       # auto sam, na dnevnom svjetlu
    import bpy
    PAKETI["auto"] = (); GLB["auto"] = (); from mathutils import Matrix; from mjesta import AUTO; bpy, s, vrsta, C, Vector = scena("auto"); os.makedirs(mapa, exist_ok=True); s.cycles.samples = 48; s.cycles.use_denoising = True; s.render.resolution_x, s.render.resolution_y = 640, 360; s.view_settings.view_transform = "AgX"
    v = bpy.data.objects["auto_volan"]; c = AUTO["volan"]; v.location = C(*c["c"]); v.rotation_euler = (c["nagib"], 0, 0); cd = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cd); s.collection.objects.link(co); s.camera = co; cd.clip_start = .02; vrsta("dan")
    for n, p, t, f, e, ot in (("1", (3.6, 1.5, 4.6), (0, .6, .2), 40, -.6, 0), ("2", (4.4, 1.4, -3.6), (0, .6, -.2), 40, -.6, 0), ("3", (5.6, .9, 0), (0, .75, 0), 45, -.6, 0), ("4", (3.2, 1.7, 1.4), (0, .7, -.2), 55, -.4, 1), ("5", (0, 1.22, -.95), (.1, .95, 1.5), 75, .6, 0), ("6", (.55, 1.25, .75), (-.1, .85, -1.0), 85, .8, 0), ("7", (0, 1.7, 6.2), (0, .6, 0), 32, -.6, 0), ("8", (0, 1.4, -6), (0, .7, 0), 32, -.6, 0), ("9", (-14, 5, 18), (2, 0, -4), 60, -.6, 0)):
        for g, k in (("pl", -1.05), ("zl", -1.0)): bpy.data.objects["vrata_" + g].rotation_euler = (0, 0, k * ot)
        s.view_settings.exposure = e; co.location = C(*p); co.rotation_euler = (Vector(C(*t)) - Vector(C(*p))).to_track_quat("-Z", "Y").to_euler(); cd.angle = math.radians(f); s.render.filepath = os.path.abspath(f"{mapa}/{n}.png"); bpy.ops.render.render(write_still=True)


def peci_paket(spp, paket, sobe):
    bpy, s, vrsta, C, Vector = scena(paket); s.cycles.use_denoising = False; os.makedirs(TMP, exist_ok=True); s.render.bake.margin = 8; s.render.bake.margin_type = "EXTEND"
    for n in sobe:
        if n not in LAMPE and n in JOS: v = VEL[n]; np.save(f"{TMP}/{n}-lampa.npy", np.zeros((v, v, 3), "f2"))      # nema glavne lampe, samo ulicne
        for q in bpy.data.objects: q.hide_render = q.name in SAKRIJ.get(n, ()) or q.name.startswith("krilo_") if q.type == "MESH" else q.hide_render
        o = bpy.data.objects[n]; v = VEL[n]; o.data.uv_layers.active = o.data.uv_layers["SVJETLO"]; im = bpy.data.images.new("b_" + n, v, v, alpha=True, float_buffer=True); im.colorspace_settings.name = "Non-Color"
        for sl in [q for q in o.material_slots if q.material]: t = sl.material.node_tree.nodes; q = t.get("PECI") or t.new("ShaderNodeTexImage"); q.name = "PECI"; q.image = im; t.active = q; [setattr(k, "select", k == q) for k in t]
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        for vr in ["nebo", "sunce", "lampa"][:2 if n in DALEKO or n not in LAMPE else 3] + (["jos"] if n in JOS else []) + (["nocna"] if n == "spavaca" else []):
            t0 = time.time(); vrsta(vr, n); im.pixels.foreach_set(np.zeros(v * v * 4, "f4")); s.cycles.samples = spp * (2 if vr == "nebo" and not n.endswith("vani") and n not in DALEKO else 1)
            bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"} if vr in ("nebo", "jos") else {"INDIRECT"}, use_clear=True, margin=8); a = np.empty(v * v * 4, "f4"); im.pixels.foreach_get(a); a = a.reshape(v, v, 4)[:, :, :3]; ld = f"{TMP}/{n}-lampa.npy"; np.save(ld if vr == "jos" else f"{TMP}/{n}-{vr}.npy", (a + np.load(ld) if vr == "jos" else a).astype("f2")); print("peceno", n, vr, round(time.time() - t0, 1), "s", flush=True)
        bpy.data.images.remove(im)


def pokrivenost(v_od):
    """Koji dio slike svjetla stvarno pripada nekoj povrsini (iz UV rasporeda u glb)."""
    import struct
    from PIL import Image, ImageDraw
    M = {}
    for f in [f for p, L in PAKETI.items() if set(L) & set(v_od) for f in GLB[p]]:
        d = open(f, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + n]); B = d[28 + n:]

        def niz(i):
            a = J["accessors"][i]; w = J["bufferViews"][a["bufferView"]]; t = {5126: "f4", 5125: "u4", 5123: "u2", 5121: "u1"}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}[a["type"]]; return np.frombuffer(B, t, a["count"] * k, w.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
        for no in J["nodes"]:
            if "mesh" not in no or no.get("name") not in v_od: continue
            v = v_od[no["name"]]; im = M.setdefault(no["name"], Image.new("L", (v, v))); D = ImageDraw.Draw(im)
            for p in J["meshes"][no["mesh"]]["primitives"]:
                if "TEXCOORD_1" not in p["attributes"]: continue
                u = niz(p["attributes"]["TEXCOORD_1"]).astype("f8") * v - .5; q = niz(p["indices"]).ravel() if "indices" in p else np.arange(len(u))
                for t in u[q].reshape(-1, 3, 2): D.polygon([tuple(x) for x in t], fill=255)
    return {k: np.asarray(x) > 0 for k, x in M.items()}


def popuni(a, m):                           # prazno izmedju povrsina popuni glatko, od najblizih povrsina
    P = [(a * m[..., None], m.astype("f4"))]
    while P[-1][0].shape[0] > 4: x, w = P[-1]; k = x.shape[0] // 2; S = w.reshape(k, 2, k, 2).sum((1, 3)); P.append((x.reshape(k, 2, k, 2, 3).sum((1, 3)) / np.maximum(S, 1)[..., None], np.minimum(S, 1)))
    o = P[-1][0]
    for x, w in P[-2::-1]: o = np.where(w[..., None] > 0, x, np.repeat(np.repeat(o, 2, 0), 2, 1))
    return o


def uske(a, m, sirina=22, koraka=46):
    """Uske trake (okviri, ivice, noge stolica) imaju samo nekoliko tacaka po sirini, pa im ciscenje ostavi mrlje. Svjetlo se zagladi duz trake, samo unutar iste povrsine."""
    from scipy.ndimage import distance_transform_edt as edt, label, maximum
    L, n = label(m); d = edt(m); naj = np.r_[0, maximum(d, L, np.arange(1, n + 1))]; z = m & (naj[L] < sirina / 2); o = a.astype("f4") * z[..., None]; w = z.astype("f4"); br = np.zeros_like(w)
    ps = lambda q: (np.pad(q, ((1, 1), (1, 1)) + ((0, 0),) * (q.ndim - 2)))
    q = ps(w); br = q[1:-1, 1:-1] * 2 + q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]; br = np.maximum(br, 1)
    for _ in range(koraka): q = ps(o); o = (q[1:-1, 1:-1] * 2 + q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]) / br[..., None] * w[..., None]
    r = a.copy(); r[z] = o[z]; return r


def savovi(a, m, r=2.5, dalje=7):
    """Na ivici svake povrsine svjetlo je nepouzdano, pa se na zidu vide tanke pukotine: ivica se uzme od susjeda malo dublje."""
    from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
    d = edt(m); dob = d > r; k, (y, x) = edt(~dob, return_indices=True); z = (d <= r) & (k > 0) & (k < dalje); o = a.copy(); o[z] = a[y[z], x[z]]
    w = (z | dob).astype("f4"); W = gaussian_filter(w, 1.6) + 1e-6; gl = np.stack([gaussian_filter(o[..., i] * w, 1.6) / W for i in range(3)], -1); q = z & m; o[q] = gl[q]; return o


def polozaji(n, v):
    """Za svaku tacku slike svjetla: gdje je u prostoru i kuda gleda povrsina (iz glb). Vraca polozaj, smjer i masku, u redoslijedu slike."""
    import struct
    from PIL import Image, ImageDraw
    f = next(f for p, L in PAKETI.items() if n in L for f in GLB[p]); d = open(f, "rb").read(); k = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + k]); B = d[28 + k:]; no = next(q for q in J["nodes"] if q.get("name") == n and "mesh" in q)

    def niz(i):
        a = J["accessors"][i]; w = J["bufferViews"][a["bufferView"]]; t = {5126: "f4", 5125: "u4", 5123: "u2"}[a["componentType"]]; r = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}[a["type"]]; return np.frombuffer(B, t, a["count"] * r, w.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, r)
    U, P, N = [], [], []
    for q in J["meshes"][no["mesh"]]["primitives"]:
        A = q["attributes"]
        if "TEXCOORD_1" in A: I = niz(q["indices"]).ravel().astype("i8"); U.append(niz(A["TEXCOORD_1"])[I].astype("f8") * v - .5); P.append(niz(A["POSITION"])[I]); N.append(niz(A["NORMAL"])[I])
    U, P, N = np.concatenate(U).reshape(-1, 3, 2), np.concatenate(P).reshape(-1, 3, 3), np.concatenate(N).reshape(-1, 3, 3); im = Image.new("I", (v, v), 0); D = ImageDraw.Draw(im)
    for i, t in enumerate(U.tolist(), 1): D.polygon([tuple(x) for x in t], fill=i)
    T = np.asarray(im).astype("i8"); y, x = np.nonzero(T); t = T[y, x] - 1; a, b, c = U[t, 0], U[t, 1], U[t, 2]; q = np.stack([x, y], 1) - a; e, g = b - a, c - a; det = e[:, 0] * g[:, 1] - e[:, 1] * g[:, 0]; det = np.where(np.abs(det) < 1e-9, 1e-9, det)
    w1, w2 = (q[:, 0] * g[:, 1] - q[:, 1] * g[:, 0]) / det, (e[:, 0] * q[:, 1] - e[:, 1] * q[:, 0]) / det; w = np.clip(np.stack([1 - w1 - w2, w1, w2], 1), 0, 1); w /= w.sum(1, keepdims=True)
    M = (N[t] * w[..., None]).sum(1); M /= np.linalg.norm(M, axis=1, keepdims=True) + 1e-9; return y, x, (P[t] * w[..., None]).sum(1).astype("f4"), M.astype("f4")


SUSJEDI = {}


def u_prostoru(sirovo, cisto, n, sirina=64, k=44):
    """Kao uske(), samo se gleda ko je blizu u sobi, a ne na slici: inace svaki komadic jastuka, rukava ili lutke dobije svoju nijansu, pa izgleda uglasto."""
    from scipy.ndimage import distance_transform_edt as edt, label, maximum
    from scipy.spatial import cKDTree
    v = cisto.shape[0]
    if n not in SUSJEDI:
        y, x, P, N = polozaji(n, v); m = np.zeros((v, v), bool); m[y, x] = 1; L, br = label(m); d = edt(m); naj = np.r_[0, maximum(d, L, np.arange(1, br + 1))]; uz = (naj[L] < sirina / 2)[y, x]; iv = np.where(d[y, x] <= 1, .2, 1).astype("f4"); vuz = (naj[L] < 9)[y, x]
        T = cKDTree(P); Pu, Nu, J, W = P[uz], N[uz], [], []
        for q in range(0, len(Pu), 200000):    # u dijelovima, da ne pojede memoriju
            r, j = T.query(Pu[q:q + 200000], k=k, workers=-1); r = r.astype("f4"); sg = np.maximum(r[:, -1:] * .5, .012); w = np.exp(-(r / sg) ** 2 / 2) * np.clip((np.einsum("ik,ijk->ij", Nu[q:q + 200000], N[j]) - .72) / .2, 0, 1) * iv[j]; w[:, 0] += 1e-4; J.append(j.astype("i4")); W.append((w / w.sum(1, keepdims=True)).astype("f4"))
        SUSJEDI.clear(); SUSJEDI[n] = y, x, uz, np.concatenate(J), np.concatenate(W), m, vuz; print("susjedi", n, round(uz.mean(), 2), flush=True)
    y, x, uz, j, w, m, vuz = SUSJEDI[n]; F = cisto[y, x].astype("f4"); F[vuz] = np.minimum(sirovo[y, x][vuz], np.percentile(sirovo[y, x], 99.8))          # u najuzim trakama ciscenje ostavi mrlje, pa se krece od sirovog
    for _ in range(3): F[uz] = np.stack([(F[:, i][j] * w).sum(1) for i in range(3)], 1)
    return y, x, uz, F, m


def lokal_(a, o, j, sl, n, mk):             # siroke povrsine kao i do sada, a uske iz susjeda u prostoru; prazno okolo se popuni od najblize tacke
    from scipy.ndimage import distance_transform_edt as edt
    y, x, uz, F, m = u_prostoru(a[::-1], o, n); r = savovi(sl, mk); r[y[uz], x[uz]] = np.cbrt(np.clip(F[uz] / j, 0, 1)) * 255; d, (yy, xx) = edt(~m, return_indices=True); z = (d > 0) & (d < 7); r[z] = r[yy[z], xx[z]]; return r


def spojevi():
    """Popravlja ivice u vec sacuvanim slikama svjetla, bez ponovnog pecenja."""
    from PIL import Image
    SK = json.load(open(f"{OUT}/svjetlo.json")); MK = pokrivenost({k: x["vel"] for k, x in SK.items() if isinstance(x, dict)})
    for n, x in SK.items():
        for vr in x["slike"] if isinstance(x, dict) and n != "teren" else []:
            p = f"{OUT}/{n}-{vr}.jpg"; a = np.asarray(Image.open(p).convert("RGB")).astype("f4"); o = savovi(a, MK[n]); Image.fromarray(np.clip(o + .5, 0, 255).astype("u1")).save(p, quality=96, subsampling=0); print("spojevi", n, vr, "promjena", round(float(np.abs(o - a)[MK[n]].mean()), 2), flush=True)


def cisti(bpy=None, sobe=()):
    """Skida zrnce sa ispecenog svjetla i zapisuje male slike za pogon."""
    if not bpy: import bpy
    from PIL import Image
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; g = bpy.data.node_groups.new("k", "CompositorNodeTree"); s.compositing_node_group = g; g.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    I = g.nodes.new("CompositorNodeImage"); D = g.nodes.new("CompositorNodeDenoise"); O = g.nodes.new("NodeGroupOutput"); g.links.new(I.outputs[0], D.inputs[0]); g.links.new(D.outputs[0], O.inputs[0]); D.inputs["HDR"].default_value = True
    s.render.engine = "BLENDER_WORKBENCH"; s.render.use_compositing = True; c = bpy.data.objects.new("c", bpy.data.cameras.new("c")); s.collection.objects.link(c); s.camera = c; s.view_settings.view_transform = "Raw"; s.render.image_settings.file_format = "OPEN_EXR"; s.render.image_settings.color_depth = "16"; s.render.filepath = os.path.abspath(TMP + "/cisto.exr"); s.render.compositor_device = "CPU"; s.render.compositor_denoise_device = "CPU"      # kad je kartica zauzeta, na njoj se zrno ne skine
    f = f"{OUT}/svjetlo.json"; SK = json.load(open(f)) if os.path.exists(f) else {}; SK["_sunce"] = SUNCE.round(4).tolist()
    from mjesta import SOBE
    MK = pokrivenost({k: v for k, v in VEL.items() if not sobe or k in sobe})
    for q in sorted(os.listdir(TMP)):
        if not q.endswith(".npy") or sobe and q.split("-")[0] not in sobe: continue
        n, vr = q[:-4].split("-"); a = np.load(f"{TMP}/{q}").astype("f4"); v = a.shape[0]; mk = MK[n][::-1]; a = popuni(a, mk) if n not in DALEKO else a; im = bpy.data.images.new("u", v, v, alpha=True, float_buffer=True); im.colorspace_settings.name = "Non-Color"; k = np.ones((v, v, 4), "f4"); k[..., :3] = a; im.pixels.foreach_set(k.ravel()); im.update(); I.image = im
        s.render.resolution_x = s.render.resolution_y = v; bpy.ops.render.render(write_still=True); b = bpy.data.images.load(s.render.filepath); b.colorspace_settings.name = "Non-Color"; o = np.empty(v * v * 4, "f4"); b.pixels.foreach_get(o); bpy.data.images.remove(b); bpy.data.images.remove(im)
        o = np.maximum(o.reshape(v, v, 4)[::-1, :, :3], 0)
        if a.max() > 0 and np.abs(o - a[::-1]).mean() < 1e-3 * a.mean(): raise SystemExit(f"NIJE OCISCENO {n} {vr}: zrno je ostalo, pokreni ponovo")
        j = float(np.percentile(o, 99.7)) * 1.15 + 1e-6; d = SK.setdefault(n, dict(vel=v, slike={})); d["vel"] = v; d["slike"][vr] = round(j, 5)
        sl = np.cbrt(np.clip(o / j, 0, 1)) * 255; sl = (lokal_(a, o, j, sl, n, MK[n]) if n.startswith("lok_") or n[2:3] == "_" else savovi(uske(sl, MK[n] > 0), MK[n])) if n not in DALEKO else sl; Image.fromarray(np.clip(sl + .5, 0, 255).astype("u1")).save(f"{OUT}/{n}-{vr}.jpg", quality=96, subsampling=0); print("cisto", n, vr, "najjace", round(j, 3), "sredina", o.mean().round(4), flush=True)
    json.dump(SK, open(f, "w"))


if __name__ == "__main__":
    k = sys.argv[1] if len(sys.argv) > 1 else "slike"
    if k == "nebo": nebo()
    elif k == "slike": slike(sys.argv[2] if len(sys.argv) > 2 else "out/kuca", sys.argv[3] if len(sys.argv) > 3 else "kuca")
    elif k == "auto": auto_slike(sys.argv[2])
    elif k == "cisti": cisti(None, sys.argv[2:])
    elif k == "spojevi": spojevi()
    else: peci(int(sys.argv[2]) if len(sys.argv) > 2 else 128, sys.argv[3:])
