# Stanovi poslije prvog. Ucitava ih novo.py (python alati_izrade/novo.py stan_g2). Raspored, prepreke i mjesta su u stanovi_plan.py, a namjestaj je iz kataloga u komadi.py.
import stanovi_plan as SP
Z2 = lambda i, c, j=.3: mat("st_zid_" + i, tex=f"{PH}/white_stucco/boja.jpg", nor=f"{PH}/white_stucco/normala.jpg", rough=.93, jac=j, tint=c)


def vrata_iz_hodnika_b(n, g):               # ulazna vrata stana u novoj zgradi, gledana iz stana, i dio hodnika koji se vidi kroz njih
    v = VRATA[n]; a, b, na, d = v["a"], v["b"], v["na"], v["deb"]; sm = (a + b) / 2; G[0] = g; w = na + d; otvor("z", na, w, a, b, 0, 2.05, ANT); [kutija(u, 0, w + .009, .06, 2.11, .020, ANT, bev=.003) for u in (a - .03, b + .03)]; kutija(sm, 2.05, w + .009, b - a + .12, .06, .020, ANT, bev=.003); kutija(sm, 0, na + d / 2, b - a, .012, d, CEL, bev=.002)
    q = "vrata_" + n; w0 = w - .045; kutija(sm, .014, w0, b - a - .012, 2.03, .046, ANT, bev=.003, g=q); [B(sm, y, w0 - .0235, b - a - .02, .010, .003, CEL, q) for y in (.42, .84, 1.26, 1.68)]; h = b - .075
    for s in (-1, 1): kutija(h, .94, w0 + s * .026, .042, .22, .008, CEL, g=q); kutija(h, 1.045, w0 + s * .048, .016, .016, .04, CEL, g=q); kutija(h - .055, 1.045, w0 + s * .066, .125, .018, .016, CEL, g=q, bev=.005)
    kutija(h, 1.30, w0 + .032, .06, .05, .02, CEL, g=q); valj(sm, 1.53, w0 + .026, .016, .008, CEL, rot=(PI / 2, 0, 0), g=q); POKRETNO[q] = C(a, 0, w0)
    z = na - 1.4; rv([(a - .5, 0, z), (b + .5, 0, z), (b + .5, 2.5, z), (a - .5, 2.5, z)], (0, 0, 1), ZIDB, 1.6); pod_(a - .5, z, b + .5, na, 0, PLOB, 1.2); pod_(a - .5, z, b + .5, na, 2.5, PLAFON, 1, gore=False); [rv([(u, 0, z), (u, 0, na), (u, 2.5, na), (u, 2.5, z)], (s, 0, 0), ZIDB, 1.6) for u, s in ((a - .5, 1), (b + .5, -1))]
    for p, q_ in ((a - .5, a), (b, b + .5)): rv([(p, 0, na), (q_, 0, na), (q_, 2.5, na), (p, 2.5, na)], (0, 0, -1), ZIDB, 1.6)
    rv([(a, 2.05, na), (b, 2.05, na), (b, 2.5, na), (a, 2.5, na)], (0, 0, -1), ZIDB, 1.6)


def letvice(x, za, zb, vis, m, korak=.088, s=.036, d=.05):      # pregrada od uspravnih letvica, duz z
    n = int((zb - za) / korak); [kutija(x, .03, za + s / 2 + i * (zb - za - s) / n, d, vis - .06, s, m, bev=.003) for i in range(n + 1)]; [kutija(x, y, (za + zb) / 2, d + .012, .035, zb - za + .02, m, bev=.003) for y in (0, vis - .035)]


def stan_g2():
    V = SP.G2_V; P2 = PI / 2; POD = mat("g2_pod", tex=f"{PH}/laminate_floor_02/boja.jpg", nor=f"{PH}/laminate_floor_02/normala.jpg", rough=.40, jac=.35, tint=(1.18, 1.12, 1.02)); BZ, MAS, TOPL = Z2("bijeli", (1.03, 1.02, 1.0)), Z2("maslina", (.50, .56, .47)), Z2("pijesak", (.92, .85, .75))
    PLS = mat("g2_plocice", rough=.22, tex=plocice("svijet/slike/plocice_g2.jpg", 2, (.80, .81, .80), .72, 8)); PLT = mat("g2_plocice_t", rough=.24, tex=plocice("svijet/slike/plocice_g2t.jpg", 4, (.20, .29, .28), .42, 9)); FRO = mat("g2_front", (.16, .20, .19), .42); a, b, t = SP.G2_OTVOR
    R1 = soba3("g2_soba", POD, {"z0": MAS, "z1": BZ, "x0": TOPL, "x1": BZ}, V, {"z1": SP.G2_PROZORI, "z0": [(a, b, 0, t)]}, 1.25); R2 = soba3("g2_kuh", POD, BZ, V, {"z1": [(a, b, 0, t)]}, 1.25); soba2("g2_kup", PLOB, PLS, V, {}, 1.0, laj=None, gore=BZ, visu=2.1, uvd=.9)
    # soba: prozor, prolaz ka kuhinji, lajsne
    G[0] = "g2_soba"; x0, z0, x1, z1 = SOBE["g2_soba"]; lajsne(list(R1.values()), .07, BP, .014); [prozor_stana(*p, SP.FP, OKT, False) for p in SP.G2_PROZORI]; otvor("z", 95.48, 95.60, a, b, 0, t, ORA); [[kutija(u, 0, w, .05, t + .05, .016, ORA, bev=.003) for u in (a - .025, b + .025)] + [kutija((a + b) / 2, t, w, b - a + .10, .05, .016, ORA, bev=.003)] for w in (95.608, 95.472)]; B((a + b) / 2, 0, 95.54, b - a, .004, .12, POD)
    [komad(k, x, z, math.radians(r)) for k, x, z, r in SP.G2_KOM]
    stavi(lampica, 162.00, 95.80, 0, y=.54); uvezi("alarm_clock_01", 162.12, .54, 95.92, .3, vis=.08); slika_na_zidu(160.62, 1.62, z0, .50, .70, "svijet/slike/plakat_brda2.jpg", 0, ORA, .018); slika_na_zidu(161.26, 1.62, z0, .50, .70, "svijet/slike/plakat_oblici2.jpg", 0, ORA, .018)
    x, za, zb = SP.G2_LET; letvice(x - .02, za, zb, 2.30, ORA); zs = (za + zb) / 2; stavi(tv, x + .008, zs, P2, 1, 1.20, y=.98); kutija(x + .17, .28, zs, .32, .26, 1.40, BP, bev=.005); [B(x + .333, .30, zs + s * .35, .004, .22, .68, CELI) for s in ()]; [kutija(x + .333, .295, zs + s * .35, .012, .23, .692, FRO, bev=.003) for s in (-1, 1)]; stavi(zvucnik, x + .17, zs - .52, P2, .13, .20, .14, y=.54); uvezi("potted_plant_04", x + .17, .54, zs + .54, 2, vis=.24); [B(x + .15, .54 + i * .024, zs + .22, .20, .022, .28, KNJ[k], ry=.06 * i) for i, k in enumerate((1, 6, 4))]
    slika_na_zidu(x1, 1.62, 98.50, .46, .64, "svijet/slike/plakat_list2.jpg", -P2, CRP, .012); slika_na_zidu(x1, 1.62, 99.10, .46, .64, plakat("plakat_mapa.jpg", "mapa"), -P2, CRP, .012); uvezi("ceramic_vase_03", 163.28, .42, 98.80, .4, vis=.22); B(163.05, .421, 99.02, .20, .016, .27, KNJ[3], ry=.4)
    p, q, c, d = SP.G2_PROZORI[0]; stavi(radijator_, (p + q) / 2, z1, PI, 1.20, .34, .10); stavi(zavjese, (p + q) / 2, z1, PI, q - p, 2.42, krpa("g2_zavjesa", (.62, .66, .64), .5), .10, .20, y=2.50)
    # trpezarijski dio: laptop, zdjela, polica sa knjigama i lampa
    stavi(laptop, 164.92, 96.66, -P2 + .2, 1.9, "svijet/slike/ekran_posao.jpg", y=.751) if 0 else stavi(laptop, 164.92, 96.72, -P2 + .15, y=.751); valjak(164.62, .751, 96.40, .036, .09, KER, r2=.040, bev=.004); uvezi("wooden_bowl_02", 164.95, .75, 96.36, .3, sir=.20); uvezi("food_apple_01", 164.93, .772, 96.37, 0, sir=.07); uvezi("lemon", 164.98, .772, 96.33, 1, sir=.065)
    stavi(polica_zid, x1, 96.62, -P2, 1.10, y=1.52); stavi(lambda: knjige(-.42, .10, 0, .10, 7), x1, 96.62, -P2, y=1.55); uvezi("potted_plant_04", x1 - .12, 1.55, 97.02, 1, vis=.20); stavi(visilica, 164.70, 96.62, 0, V, 1.62, .15, CRP, "zvono"); stavi(plafonjera, 163.32, 98.30, 0, V, .62, .62)
    # kuhinja i predsoblje
    G[0] = "g2_kuh"; lajsne(list(R2.values()), .07, BP, .014); stavi(kuhinja_, 165.2, 93.82, -P2, 1.80, FRO, ORA, True, "g2_kuhinja"); rv([(165.196, .9, 92.9), (165.196, .9, 94.72), (165.196, 1.47, 94.72), (165.196, 1.47, 92.9)], (-1, 0, 0), PLT, .7); rv([(165.2, .9, 92.904), (164.6, .9, 92.904), (164.6, 1.47, 92.904), (165.2, 1.47, 92.904)], (0, 0, 1), PLT, .7); stavi(frizider, 165.2, 95.04, -P2, 1.82, .60, "g2_frizider")
    vrata_iz_hodnika_b("g2_ulaz", "g2_kuh"); G[0] = "g2_kuh"; stavi(cipelarnik, 163.95, 92.9, 0, .88, .28, 1.02, ORA); stavi(vjesalica, 163.95, 92.9, 0, .88, ((-.24, (.15, .19, .23), .86), (.08, (.52, .44, .32), .78)), y=1.86); B(162.85, .002, 93.45, .70, .012, .45, mat("z_otirac2", (.10, .10, .11), 1)); stavi(plafonjera, 163.30, 94.20, 0, V, .50, .50); kutija(163.72, 1.02, 93.04, .16, .03, .12, ORA, bev=.006)
    # kupatilo: tamne plocice iza tusa
    G[0] = "g2_kup"; unutrasnja_vrata("g2_kup", "g2_kuh", BD, ANT); G[0] = "g2_kup"; X, Z_ = 160.0, 92.9; rv([(X, .1, Z_ + .004), (X + .92, .1, Z_ + .004), (X + .92, 2.1, Z_ + .004), (X, 2.1, Z_ + .004)], (0, 0, 1), PLT, .8); rv([(X + .004, .1, Z_), (X + .004, .1, Z_ + .90), (X + .004, 2.1, Z_ + .90), (X + .004, 2.1, Z_)], (1, 0, 0), PLT, .8)
    stavi(tus_, 160.46, 92.9, 0, .92, .90, "g2_tus"); stavi(lavabo_, 160.0, 94.25, P2, .52, .44, ORA); stavi(solja_, 160.0, 95.0, P2); stavi(ves, 161.65, 95.48, PI, "g2_ves"); stavi(peskir_na_sipki, 161.52, 92.9, 0, .44, krpa("g2_peskir", (.72, .50, .34)), y=1.42); B(161.65, .875, 95.30, .30, .012, .20, BP); [valjak(161.52 + i * .10, .887, 95.33, .034, .20 - .03 * i, m, bev=.006) for i, m in enumerate((PLA, KNJ[4], CRV))]; uvezi("wicker_basket_01", 161.80, 0, 93.16, 0, sir=.42) if "wicker_basket_01" in os.listdir(PH) else None; stavi(lampa_ploca, 161.05, 94.2, 0, V, .16)
    for o in [o for o in bpy.data.objects if o.type == "MESH" and o.data.materials and o.data.materials[0] and re.match("n_kaput", o.data.materials[0].name) and len(o.data.polygons) > 600]: o.data = o.data.copy(); q = o.modifiers.new("d", "DECIMATE"); q.ratio = .5; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="d")
    istresi(); bez_stakla(); return dict(PECE={"g2_soba": 2048, "g2_kuh": 1024, "g2_kup": 1024})
