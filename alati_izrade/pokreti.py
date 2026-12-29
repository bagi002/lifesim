"""Prenosi snimljene pokrete ljudi (CMU, slobodno za upotrebu) na nase likove -> pokreti/pokreti.bin i .json

  alati/venv/bin/python alati_izrade/pokreti.py           prenesi sve iz tabele SNIMCI
  alati/venv/bin/python alati_izrade/pokreti.py skini     skini snimke koji fale u alati/pokreti
"""
import json, os, re, subprocess, sys
import numpy as np
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MAPA, FPS = "alati/pokreti", 30
ADRESA = "https://raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data"

# ime: [snimak, od sekunde, do sekunde ili null, "hod" ako se ponavlja kao korak]
SNIMCI = json.load(open("pokreti/snimci.json"))

# nasa kost: (kost na snimku, roditelj kod nas, poravnaj smjer kosti)
KOSTI = {
    "pelvis": ("Hips", None, 0),
    "spine_01": ("LowerBack", "pelvis", 0), "spine_02": ("Spine", "spine_01", 0), "spine_03": ("Spine1", "spine_02", 0),
    "neck_01": ("Neck1", "spine_03", 0), "head": ("Head", "neck_01", 0),
    "clavicle_l": ("LeftShoulder", "spine_03", 0), "upperarm_l": ("LeftArm", "clavicle_l", 0),
    "lowerarm_l": ("LeftForeArm", "upperarm_l", 0), "hand_l": ("LeftHand", "lowerarm_l", 0),
    "clavicle_r": ("RightShoulder", "spine_03", 0), "upperarm_r": ("RightArm", "clavicle_r", 0),
    "lowerarm_r": ("RightForeArm", "upperarm_r", 0), "hand_r": ("RightHand", "lowerarm_r", 0),
    "thigh_l": ("LeftUpLeg", "pelvis", 1), "calf_l": ("LeftLeg", "thigh_l", 1), "foot_l": ("LeftFoot", "calf_l", 0),
    "thigh_r": ("RightUpLeg", "pelvis", 1), "calf_r": ("RightLeg", "thigh_r", 1), "foot_r": ("RightFoot", "calf_r", 0),
}
# smjer kosti kod nas dok lik miruje (iz likovi/mama.glb)
NAS_SMJER = {"thigh_l": (.035, -.371, .029), "calf_l": (.039, -.379, -.02), "thigh_r": (-.035, -.371, .029), "calf_r": (-.039, -.379, -.02)}
NASA_NOGA = np.linalg.norm(NAS_SMJER["thigh_l"]) + np.linalg.norm(NAS_SMJER["calf_l"])


def qmul(a, b):
    w, x, y, z = np.moveaxis(a, -1, 0); W, X, Y, Z = np.moveaxis(b, -1, 0)
    return np.stack([w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W], -1)


def qinv(q): return q * np.array([1, -1, -1, -1.])


def qrot(q, v):
    u = q[..., 1:]; t = 2 * np.cross(u, v); return v + q[..., :1] * t + np.cross(u, t)


def osni(osa, stepeni):
    a = np.radians(stepeni) / 2; q = np.zeros(a.shape + (4,)); q[..., 0] = np.cos(a); q[..., 1 + "XYZ".index(osa)] = np.sin(a); return q


def izmedju(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); q = np.r_[1 + a @ b, np.cross(a, b)]; return q / np.linalg.norm(q)


def ucitaj(f):
    t = open(f).read(); glava, mv = t.split("MOTION")
    kosti, stek, kan = [], [], 0
    for l in glava.split("\n"):
        r = l.split()
        if not r: continue
        if r[0] in ("ROOT", "JOINT"): kosti.append(dict(ime=r[1], rod=stek[-1] if stek else None)); stek.append(len(kosti) - 1)
        elif r[0] == "End": stek.append(None)
        elif r[0] == "OFFSET" and stek[-1] is not None: kosti[stek[-1]]["pomak"] = np.array(list(map(float, r[1:4])))
        elif r[0] == "CHANNELS": k = kosti[stek[-1]]; k["kan"] = (kan, r[2:]); kan += int(r[1])
        elif r[0] == "}": stek.pop()
    red = mv.strip().split("\n"); dt = float(red[1].split()[-1])
    return kosti, np.array([list(map(float, x.split())) for x in red[2:]]), dt


def prenesi(f, od=0, do=None):
    K, M, dt = ucitaj(f); W, idx = [], {k["ime"]: i for i, k in enumerate(K)}
    for k in K:
        a, imena = k["kan"]; q = np.tile([1., 0, 0, 0], (len(M), 1))
        for j, im in enumerate(imena):
            if im.endswith("rotation"): q = qmul(q, osni(im[0], M[:, a + j]))
        W.append(q if k["rod"] is None else qmul(W[k["rod"]], q))
    P = M[:, :3].copy()                                          # kukovi
    noga = sum(np.linalg.norm(K[idx[x]]["pomak"]) for x in ("LeftLeg", "LeftFoot")); s = NASA_NOGA / noga
    # polozaj zglobova na snimku, zbog dodira sa podom
    J = []
    for k in K: J.append(P if k["rod"] is None else J[k["rod"]] + qrot(W[k["rod"]], k["pomak"]))
    svijet = {}
    for ime, (izv, rod, ravnaj) in KOSTI.items():
        D = qmul(W[idx[izv]], qinv(W[idx[izv]][:1]))
        if ravnaj:
            dj = {"thigh_l": "LeftLeg", "calf_l": "LeftFoot", "thigh_r": "RightLeg", "calf_r": "RightFoot"}[ime]
            b0 = qrot(W[idx[izv]][:1], K[idx[dj]]["pomak"])[0]; D = qmul(D, izmedju(np.array(NAS_SMJER[ime]), b0)[None])
        svijet[ime] = D
    kor = max(1, round(1 / FPS / dt)); a = max(1, int(od / dt)); b = len(M) if do is None else min(len(M), int(do / dt)); ix = np.arange(a, b, kor)
    # okreni tako da na pocetku gleda ka +Z
    f0 = qrot(svijet["pelvis"][ix[:15]], np.array([0, 0, 1.])).mean(0); u = -np.arctan2(f0[0], f0[2]); Y = np.array([np.cos(u / 2), 0, np.sin(u / 2), 0])
    prst = np.minimum(J[idx["LeftToeBase"]][:, 1], J[idx["RightToeBase"]][:, 1])[ix]; pod = np.percentile(prst, 5)
    p = qrot(Y, (P[ix] - [P[ix[0], 0], pod, P[ix[0], 2]])) * s
    L = {}
    for ime, (_, rod, _) in KOSTI.items():
        q = svijet[ime][ix]; q = qmul(Y[None], q) if rod is None else qmul(qinv(svijet[rod][ix]), q)
        for i in range(1, len(q)):
            if q[i] @ q[i - 1] < 0: q[i] = -q[i]
        L[ime] = q / np.linalg.norm(q, axis=1, keepdims=True)
    return p, L


def korak(f, od, do):
    """Iz pravog dijela snimka vadi jedan do dva puna koraka koji se mogu ponavljati bez trzaja.

    Vraca pozu po fazi (0 do 1), sa kukovima bez napredovanja, i duzinu koju lik predje za jedan krug."""
    p, L = prenesi(f, od, do); n = len(p); d = p[-1, [0, 2]] - p[0, [0, 2]]; u = -np.arctan2(d[0], d[1])
    Y = np.array([np.cos(u / 2), 0, np.sin(u / 2), 0]); p = qrot(Y, p - [p[0, 0], 0, p[0, 2]]); L["pelvis"] = qmul(Y[None], L["pelvis"])
    kosti = [k for k in KOSTI if k != "pelvis"]; w = {k: 2.0 if k.startswith(("thigh", "calf")) else .5 for k in kosti}
    raz = lambda i, j: sum(w[k] * (1 - abs((L[k][i] * L[k][j]).sum())) for k in kosti) + .5 * (1 - abs((L["pelvis"][i] * L["pelvis"][j]).sum())) + 2 * (p[i, 1] - p[j, 1]) ** 2
    naj = min(((raz(i, j) + (.004 if j - i < 50 else 0), i, j) for i in range(0, n - 24) for j in range(i + 22, min(n, i + 90))), default=None); _, i, j = naj
    m = j - i; duz = p[j, 2] - p[i, 2]; f_ = np.linspace(0, 1, m + 1)[:, None]; q = p[i:j + 1].copy(); q[:, 2] -= q[0, 2] + f_[:, 0] * duz; q[:, 0] -= q[0, 0] + f_[:, 0] * (q[-1, 0] - q[0, 0]); q[:, 1] -= f_[:, 0] * (q[-1, 1] - q[0, 1]); q[:, 0] -= q[:, 0].mean()
    R = {}
    for k in KOSTI:                          # razlika kraja i pocetka se rasporedi preko cijelog kruga
        a = L[k][i:j + 1].copy(); e = qmul(qinv(a[-1:]), a[:1]); e = e * np.sign(e[:, :1] + 1e-9); g = f_ * f_ * (3 - 2 * f_); r = np.concatenate([1 + (e[:, :1] - 1) * g, e[:, 1:] * g], 1); a = qmul(a, r / np.linalg.norm(r, axis=1, keepdims=True)); R[k] = a / np.linalg.norm(a, axis=1, keepdims=True)
    return q, R, float(duz), m / FPS, float(naj[0])


if __name__ == "__main__":
    os.makedirs(MAPA, exist_ok=True)
    fali = sorted({v[0] for v in SNIMCI.values() if not os.path.exists(f"{MAPA}/{v[0]}.bvh")})
    for x in fali:
        subprocess.run(["curl", "-sfL", "--retry", "3", "-o", f"{MAPA}/{x}.bvh", f"{ADRESA}/{int(x.split('_')[0]):03d}/{x}.bvh"], check=True)
    if sys.argv[1:] == ["skini"]: sys.exit()
    niz, popis, n = [], {}, 0
    for ime, (sn, od, do, *vrsta) in SNIMCI.items():
        x = {}
        if vrsta: p, L, duz, tr, g = korak(f"{MAPA}/{sn}.bvh", od, do); x = dict(korak=round(duz, 3), brzina=round(duz / tr, 3)); print(ime, x, "spoj %.4f" % g)
        else: p, L = prenesi(f"{MAPA}/{sn}.bvh", od, do)
        d = np.concatenate([p] + [L[k][:, [1, 2, 3, 0]] for k in KOSTI], 1).astype("<f4")
        popis[ime] = dict(od=n, kadrova=len(d), snimak=sn, **x); niz.append(d); n += len(d)
    np.concatenate(niz).astype("<f2").tofile("pokreti/pokreti.bin")
    json.dump(dict(fps=FPS, kosti=list(KOSTI), snimci=popis), open("pokreti/pokreti.json", "w"))
    print(len(popis), "pokreta,", n, "kadrova,", os.path.getsize("pokreti/pokreti.bin") // 1024, "KB")
