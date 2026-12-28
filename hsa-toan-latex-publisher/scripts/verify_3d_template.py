import math
import numpy as np


def proj_luadraw(pt, theta_deg, phi_deg):
    a = math.radians(theta_deg)
    b = math.radians(phi_deg)
    ct, st = math.cos(a), math.sin(a)
    cp, sp = math.cos(b), math.sin(b)
    x, y, z = float(pt[0]), float(pt[1]), float(pt[2])
    return np.array([ct * y - st * x, -cp * ct * x - cp * st * y + sp * z])


def pt_seg_dist(p, a, b):
    ab = b - a
    denom = float(np.dot(ab, ab))
    if denom < 1e-18:
        return float(np.linalg.norm(p - a))
    t = max(0.0, min(1.0, float(np.dot(p - a, ab)) / denom))
    proj = a + t * ab
    return float(np.linalg.norm(p - proj))


def angle_deg_2d(u, v):
    nu, nv = np.linalg.norm(u), np.linalg.norm(v)
    if nu < 1e-12 or nv < 1e-12:
        return 180.0
    c = max(-1.0, min(1.0, float(np.dot(u, v)) / (nu * nv)))
    return math.degrees(math.acos(c))


def eval_view(verts, edges, base_verts, theta, phi, check_base=True, skip_pairs=None, skip_pt_edges=None, skip_ang_triples=None, want_pos_z_front=None):
    skip_pairs = {tuple(sorted(x)) for x in (skip_pairs or [])}
    skip_pt_edges = set(skip_pt_edges or [])
    skip_ang_triples = set(skip_ang_triples or [])
    pts2 = {k: proj_luadraw(v, theta, phi) for k, v in verts.items()}
    all_p = list(pts2.values())
    diam = max(float(np.linalg.norm(p - q)) for i, p in enumerate(all_p) for q in all_p[i + 1 :])

    min_vv = 1e9
    min_vv_pair = None
    keys = list(pts2.keys())
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            a, b = keys[i], keys[j]
            if tuple(sorted((a, b))) in skip_pairs:
                continue
            r = float(np.linalg.norm(pts2[a] - pts2[b])) / diam
            if r < min_vv:
                min_vv = r
                min_vv_pair = (a, b)

    min_ve = 1e9
    min_ve_info = None
    for k, p in pts2.items():
        for e1, e2 in edges:
            if k in (e1, e2):
                continue
            if (k, e1, e2) in skip_pt_edges or (k, e2, e1) in skip_pt_edges:
                continue
            d = pt_seg_dist(p, pts2[e1], pts2[e2]) / diam
            if d < min_ve:
                min_ve = d
                min_ve_info = (k, f"{e1}{e2}")

    adj = {k: [] for k in keys}
    for e1, e2 in edges:
        adj[e1].append(e2)
        adj[e2].append(e1)
    min_ang = 180.0
    min_ang_info = None
    for k, nbrs in adj.items():
        for i in range(len(nbrs)):
            for j in range(i + 1, len(nbrs)):
                a, b = nbrs[i], nbrs[j]
                if (k, a, b) in skip_ang_triples or (k, b, a) in skip_ang_triples:
                    continue
                ang = angle_deg_2d(pts2[a] - pts2[k], pts2[b] - pts2[k])
                if ang < min_ang:
                    min_ang = ang
                    min_ang_info = (k, a, b)

    base_ratio = None
    if check_base and base_verts:
        bp = np.array([proj_luadraw(verts[k], theta, phi) for k in base_verts])
        w = float(bp[:, 0].max() - bp[:, 0].min())
        h = float(bp[:, 1].max() - bp[:, 1].min())
        base_ratio = h / w if w > 1e-12 else 999.0

    ok_vv = min_vv > 0.12
    ok_ve = min_ve > 0.06
    ok_ang = min_ang > 10.0
    ok_base = (base_ratio is None) or (0.22 <= base_ratio <= 0.42)
    passed = ok_vv and ok_ve and ok_ang and ok_base

    # Scoring (prefer passing, high margins, nice base ratio ~0.32)
    score = (
        (100.0 if passed else 0.0)
        + 120.0 * min(min_vv, 0.25)
        + 180.0 * min(min_ve, 0.14)
        + 1.2 * min(min_ang, 25.0)
    )
    if base_ratio is not None:
        score -= 40.0 * abs(base_ratio - 0.32)
        if not ok_base:
            score -= 20.0
    # Slight preference for standard textbook views (theta in allowed range)
    if want_pos_z_front:
        score += 0.0
    return {
        "passed": passed,
        "score": score,
        "theta": theta,
        "phi": phi,
        "vv": min_vv,
        "vv_pair": min_vv_pair,
        "ve": min_ve,
        "ve_info": min_ve_info,
        "ang": min_ang,
        "ang_info": min_ang_info,
        "base": base_ratio,
        "pts2": pts2,
    }


def search_best_view(verts, edges, base_verts, check_base=True, theta_range=range(0, 360, 4), phi_range=range(56, 80, 2), **kwargs):
    best = None
    for th in theta_range:
        for ph in phi_range:
            res = eval_view(verts, edges, base_verts, th, ph, check_base=check_base, **kwargs)
            if best is None or res["score"] > best["score"]:
                best = res
    return best


def assert_perp(u, v, msg):
    val = abs(float(np.dot(u, v)))
    assert val < 1e-9, f"PERP FAIL {msg}: dot={val}"


def assert_close(a, b, msg, tol=1e-9):
    assert abs(a - b) < tol, f"CLOSE FAIL {msg}: {a} vs {b}"


def fmt_res(name, r):
    st = "PASS" if r["passed"] else "WARN"
    xs = [p[0] for p in r["pts2"].values()]
    ys = [p[1] for p in r["pts2"].values()]
    bstr = f"{r['base']:.3f}" if r["base"] is not None else "n/a"
    print(
        f"{name:8s} [{st}] view=({r['theta']:3d},{r['phi']:2d}) | "
        f"vv={r['vv']*100:4.1f}%{r['vv_pair']} | "
        f"ve={r['ve']*100:4.1f}%{r['ve_info']} | "
        f"ang={r['ang']:4.1f}deg{r['ang_info']} | "
        f"base={bstr} | "
        f"bbox=[{min(xs):.2f},{max(xs):.2f}]x[{min(ys):.2f},{max(ys):.2f}]"
    )


def main():
    print("=== LAYER 1: EXACT 3D ASSERTIONS ===")

    # 1. C01: Non-orthogonal trihedral Oxyz
    e1 = np.array([1.0, 0.0, 0.0])
    e2 = np.array([0.5, math.sqrt(2) / 2, 0.5])
    e3 = np.array([0.0, 0.0, 1.0])
    assert_close(np.linalg.norm(e2), 1.0, "C01 |e2|")
    assert_close(np.dot(e1, e2), 0.5, "C01 cos(xOy)=60")
    assert_close(np.dot(e2, e3), 0.5, "C01 cos(yOz)=60")
    assert_perp(e1, e3, "C01 xOz=90")
    K_raw = 6 * e1 + 3 * e2 + 5 * e3
    assert_close(float(np.dot(K_raw, K_raw)), 103.0, "C01 |OK|^2=103")
    oa = 103.0 / float(np.dot(K_raw, e1))
    ob = 103.0 / float(np.dot(K_raw, e2))
    oc = 103.0 / float(np.dot(K_raw, e3))
    assert_close(6 / oa + 3 / ob + 5 / oc, 1.0, "C01 constraint")
    assert_perp(K_raw, oa * e1 - K_raw, "C01 OK perp KA")
    assert_perp(K_raw, ob * e2 - K_raw, "C01 OK perp KB")
    assert_perp(K_raw, oc * e3 - K_raw, "C01 OK perp KC")
    s1 = 0.45
    c01_v = {"O": np.zeros(3), "A": s1 * oa * e1, "B": s1 * ob * e2, "C": s1 * oc * e3, "K": s1 * K_raw}
    print(f"C01 OK: OA={oa:.3f}, OB={ob:.3f}, OC={oc:.3f}, |OK|=sqrt(103)={math.sqrt(103):.3f}")

    # 2. C02: Plane x+2y-2z+3=0, G(0,1,1), M(-1/3,1/3,5/3)
    A2 = np.array([-10.0, -5.0, 8.0])
    B2 = np.array([2.0, 1.0, -1.0])
    C2 = np.array([2.0, 3.0, 0.0])
    G2 = (A2 + 2 * B2 + 3 * C2) / 6.0
    n2 = np.array([1.0, 2.0, -2.0])
    assert_close(np.linalg.norm(G2 - np.array([0, 1, 1])), 0.0, "C02 G=(0,1,1)")
    t2 = -(np.dot(n2, G2) + 3.0) / np.dot(n2, n2)
    M2 = G2 + t2 * n2
    assert_close(np.dot(n2, M2) + 3.0, 0.0, "C02 M in P")
    assert_close(np.linalg.norm(G2 - M2), 1.0, "C02 |GM|=1")
    u2 = np.array([2.0, -1.0, 0.0]); u2 /= np.linalg.norm(u2)
    v2 = np.cross(n2 / np.linalg.norm(n2), u2)
    assert_perp(n2, u2, "C02 n perp u")
    assert_perp(n2, v2, "C02 n perp v")
    # Place normal arrow at corner anchor on plane so it doesn't overlap GM
    Q_n = M2 + 1.5 * u2 - 0.6 * v2
    N_tip = Q_n - 1.35 * (n2 / np.linalg.norm(n2))  # point toward G side of plane!
    # Also note GM is along -n = (-1,-2,2)/3; keep G label clear by viewing plane tilted nicely
    # Stretch GM? No, use exact coordinates! Scale visual plane size nicely.
    c02_v = {
        "G": G2,
        "M": M2,
        "Qn": Q_n,
        "Nt": N_tip,
        "P1": M2 + 2.3 * u2 + 1.6 * v2,
        "P2": M2 - 2.3 * u2 + 1.6 * v2,
        "P3": M2 - 2.3 * u2 - 1.6 * v2,
        "P4": M2 + 2.3 * u2 - 1.6 * v2,
    }
    print(f"C02 OK: G={G2}, M={M2.round(4)}, |GM|=1.000, n={n2}")

    # 3. C04: A(1,1,3), B(0,3,0), d through E(1,0,-1) dir (1,2,1)
    A4 = np.array([1.0, 1.0, 3.0])
    B4 = np.array([0.0, 3.0, 0.0])
    E4 = np.array([1.0, 0.0, -1.0])
    u4 = np.array([1.0, 2.0, 1.0])
    assert_perp(B4 - A4, u4, "C04 Delta perp d")
    assert_close(B4[0], 0.0, "C04 B on Oy x=0")
    assert_close(B4[2], 0.0, "C04 B on Oy z=0")
    c04_v = {
        "O": np.zeros(3),
        "A": A4,
        "B": B4,
        "E": E4,
        "D1": E4 - 0.8 * u4,
        "D2": E4 + 1.6 * u4,
    }
    print("C04 OK: AB=(-1,2,-3) perp u=(1,2,1)")

    # 4. C07: Right trihedral OABC scaled 1/3
    s7 = 1.0 / 3.0
    A7 = s7 * np.array([14.0, 0.0, 0.0])
    B7 = s7 * np.array([0.0, 7.0, 0.0])
    C7 = s7 * np.array([0.0, 0.0, 14.0 / 3.0])
    M7 = s7 * np.array([1.0, 2.0, 3.0])
    assert_perp(M7, B7 - A7, "C07 OM perp AB")
    assert_perp(M7, C7 - B7, "C07 OM perp BC")
    assert_perp(M7, A7 - C7, "C07 OM perp CA")
    assert_perp(M7 - A7, C7 - B7, "C07 AM perp BC")
    assert_perp(M7 - B7, A7 - C7, "C07 BM perp CA")
    assert_perp(M7 - C7, B7 - A7, "C07 CM perp AB")
    c07_v = {"O": np.zeros(3), "A": A7, "B": B7, "C": C7, "M": M7}
    print(f"C07 OK: scaled A={A7.round(3)}, B={B7.round(3)}, C={C7.round(3)}, M={M7.round(3)}")

    # 5. F01: Pyramid S.ABCD parallelogram base, M mid SC, N mid SD
    Af1 = np.array([0.0, 0.0, 0.0])
    Bf1 = np.array([3.6, 0.0, 0.0])
    Df1 = np.array([-1.2, 2.8, 0.0])
    Cf1 = Bf1 + Df1 - Af1
    Sf1 = np.array([0.6, 1.0, 3.6])
    Mf1 = 0.5 * (Sf1 + Cf1)
    Nf1 = 0.5 * (Sf1 + Df1)
    assert_close(np.linalg.norm(np.cross(Mf1 - Nf1, Bf1 - Af1)), 0.0, "F01 MN || AB")
    f01_v = {"S": Sf1, "A": Af1, "B": Bf1, "C": Cf1, "D": Df1, "M": Mf1, "N": Nf1}
    print("F01 OK: MN || CD || AB, SC/SM=2")

    # 6. F02: Right trapezoid AB=3, AD=6, BC=3, SA=3*sqrt(2) perp base, E foot of A on SB
    Af2 = np.array([0.0, 0.0, 0.0])
    Bf2 = np.array([3.0, 0.0, 0.0])
    Cf2 = np.array([3.0, 3.0, 0.0])
    Df2 = np.array([0.0, 6.0, 0.0])
    Sf2 = np.array([0.0, 0.0, 3.0 * math.sqrt(2)])
    Ef2 = Sf2 + (2.0 / 3.0) * (Bf2 - Sf2)
    assert_perp(Af2 - Bf2, Cf2 - Bf2, "F02 AB perp BC")
    assert_perp(Af2 - Bf2, Df2 - Af2, "F02 AB perp AD")
    assert_perp(Sf2 - Af2, Bf2 - Af2, "F02 SA perp AB")
    assert_perp(Sf2 - Af2, Df2 - Af2, "F02 SA perp AD")
    assert_perp(Ef2 - Af2, Bf2 - Sf2, "F02 AE perp SB")
    f02_v = {"S": Sf2, "A": Af2, "B": Bf2, "C": Cf2, "D": Df2, "E": Ef2}
    print("F02 OK: E=(2,0,sqrt2), SE/SB=2/3")

    # 7. F03: Parallelepiped ABCD.A'B'C'D', cutting plane (AB'D')
    Af3 = np.array([0.0, 0.0, 0.0])
    Bf3 = np.array([3.6, 0.0, 0.0])
    Df3 = np.array([0.9, 2.4, 0.0])
    Cf3 = Bf3 + Df3 - Af3
    v_h = np.array([0.55, 0.35, 3.0])
    f03_v = {
        "A": Af3, "B": Bf3, "C": Cf3, "D": Df3,
        "A1": Af3 + v_h, "B1": Bf3 + v_h, "C1": Cf3 + v_h, "D1": Df3 + v_h,
    }
    V_box = abs(float(np.dot(Bf3 - Af3, np.cross(Df3 - Af3, v_h))))
    V_tet = abs(float(np.dot(f03_v["A"] - f03_v["A1"], np.cross(f03_v["B1"] - f03_v["A1"], f03_v["D1"] - f03_v["A1"])))) / 6.0
    assert_close(V_tet / V_box, 1.0 / 6.0, "F03 V1/V=1/6")
    print("F03 OK: V1/V2 = 1/5")

    # 8. F04: Square base side 3, SA=3 perp base, (AMNP) perp SC
    Af4 = np.array([0.0, 0.0, 0.0])
    Bf4 = np.array([3.0, 0.0, 0.0])
    Cf4 = np.array([3.0, 3.0, 0.0])
    Df4 = np.array([0.0, 3.0, 0.0])
    Sf4 = np.array([0.0, 0.0, 3.0])
    Mf4 = 0.5 * (Sf4 + Bf4)
    Nf4 = Sf4 + (1.0 / 3.0) * (Cf4 - Sf4)
    Pf4 = 0.5 * (Sf4 + Df4)
    assert_perp(Mf4 - Af4, Cf4 - Sf4, "F04 AM perp SC")
    assert_perp(Nf4 - Af4, Cf4 - Sf4, "F04 AN perp SC")
    assert_perp(Pf4 - Af4, Cf4 - Sf4, "F04 AP perp SC")
    f04_v = {"S": Sf4, "A": Af4, "B": Bf4, "C": Cf4, "D": Df4, "M": Mf4, "N": Nf4, "P": Pf4}
    print("F04 OK: AM,AN,AP perp SC")

    # 9. F05: Rect base AB=4, AD=3 (scaled 0.5), SA=3, O=AC cap BD, (AMNP) perp SC
    Af5 = np.array([0.0, 0.0, 0.0])
    Bf5 = np.array([4.0, 0.0, 0.0])
    Cf5 = np.array([4.0, 3.0, 0.0])
    Df5 = np.array([0.0, 3.0, 0.0])
    Sf5 = np.array([0.0, 0.0, 3.0])
    Of5 = 0.5 * (Af5 + Cf5)
    Mf5 = Sf5 + (9.0 / 25.0) * (Bf5 - Sf5)
    Nf5 = Sf5 + (9.0 / 34.0) * (Cf5 - Sf5)
    Pf5 = Sf5 + (9.0 / 18.0) * (Df5 - Sf5)
    assert_perp(Mf5 - Af5, Cf5 - Sf5, "F05 AM perp SC")
    assert_perp(Nf5 - Af5, Cf5 - Sf5, "F05 AN perp SC")
    assert_perp(Pf5 - Af5, Cf5 - Sf5, "F05 AP perp SC")
    for lbl, pt in [("A", Af5), ("M", Mf5), ("N", Nf5), ("P", Pf5)]:
        assert_close(np.linalg.norm(Of5 - pt), 2.5, f"F05 |O{lbl}|=2.5")
    f05_v = {"S": Sf5, "A": Af5, "B": Bf5, "C": Cf5, "D": Df5, "O": Of5, "M": Mf5, "N": Nf5, "P": Pf5}
    print("F05 OK: OA=OM=ON=OP=2.5")

    # 10. F06: Parallelogram base, SAB equilateral side sqrt(3), ABC right at A, AC=1, angle(AD,(SAB))=30
    k6 = 2.0
    Af6 = np.array([0.0, 0.0, 0.0])
    Bf6 = np.array([k6 * math.sqrt(3), 0.0, 0.0])
    Cf6 = np.array([0.0, k6 * 1.0, 0.0])
    Df6 = Cf6 - (Bf6 - Af6)
    Sf6 = np.array([k6 * math.sqrt(3) / 2.0, 0.0, k6 * 1.5])
    assert_perp(Bf6 - Af6, Cf6 - Af6, "F06 AB perp AC")
    n_sab = np.cross(Bf6 - Af6, Sf6 - Af6)
    assert_close(abs(np.dot(Cf6 - Bf6, n_sab)) / (np.linalg.norm(Cf6 - Bf6) * np.linalg.norm(n_sab)), 0.5, "F06 sin(BC,(SAB))=1/2")
    assert_close(abs(np.dot(Df6 - Af6, n_sab)) / (np.linalg.norm(Df6 - Af6) * np.linalg.norm(n_sab)), 0.5, "F06 sin(AD,(SAB))=1/2")
    f06_v = {"S": Sf6, "A": Af6, "B": Bf6, "C": Cf6, "D": Df6}
    print("F06 OK: angle(AD,(SAB))=angle(BC,(SAB))=30 deg")

    # 11. F07: Tetrahedron ABCD + 4 centroids M,N,P,Q
    Af7 = np.array([0.0, 0.0, 0.0])
    Bf7 = np.array([4.4, 0.0, 0.0])
    Cf7 = np.array([1.7, 3.6, 0.0])
    Df7 = np.array([1.9, 1.3, 3.6])
    Mf7 = (Af7 + Bf7 + Cf7) / 3.0
    Nf7 = (Af7 + Bf7 + Df7) / 3.0
    Pf7 = (Af7 + Cf7 + Df7) / 3.0
    Qf7 = (Bf7 + Cf7 + Df7) / 3.0
    V_out = abs(float(np.dot(Bf7 - Af7, np.cross(Cf7 - Af7, Df7 - Af7)))) / 6.0
    V_in = abs(float(np.dot(Nf7 - Mf7, np.cross(Pf7 - Mf7, Qf7 - Mf7)))) / 6.0
    assert_close(V_in / V_out, 1.0 / 27.0, "F07 V_MNPQ/V=1/27")
    f07_v = {"A": Af7, "B": Bf7, "C": Cf7, "D": Df7, "M": Mf7, "N": Nf7, "P": Pf7, "Q": Qf7}
    print("F07 OK: V_MNPQ/V=1/27")

    print("\n=== LAYER 3: OPTIMIZED VIEWDIR & ANTI-DEGENERACY ===")
    # Note: for Oxyz problems (C01, C07), standard textbook has x coming front-left, y front-right, z up => theta in [15, 65] or [100,150]
    r_c01 = search_best_view(c01_v, [("O","A"),("O","B"),("O","C"),("A","B"),("B","C"),("C","A"),("O","K")], None, check_base=False, theta_range=range(16, 76, 2), phi_range=range(56, 76, 2))
    fmt_res("cau_C01", r_c01)

    r_c02 = search_best_view(c02_v, [("G","M"),("Qn","Nt"),("P1","P2"),("P2","P3"),("P3","P4"),("P4","P1")], None, check_base=False, theta_range=range(0, 360, 4), phi_range=range(56, 78, 2))
    fmt_res("cau_C02", r_c02)

    r_c04 = search_best_view(c04_v, [("A","B"),("D1","D2"),("O","B")], None, check_base=False, theta_range=range(10, 75, 2), phi_range=range(58, 78, 2), skip_pt_edges=[("E","D1","D2")])
    fmt_res("cau_C04", r_c04)

    r_c07 = search_best_view(c07_v, [("O","A"),("O","B"),("O","C"),("A","B"),("B","C"),("C","A"),("O","M")], None, check_base=False, theta_range=range(16, 76, 2), phi_range=range(54, 74, 2))
    fmt_res("cau_C07", r_c07)

    r_f01 = search_best_view(f01_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","N"),("B","M"),("M","N")], ["A","B","C","D"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(66, 80, 2), skip_pt_edges=[("M","S","C"),("N","S","D")])
    fmt_res("cau_F01", r_f01)

    r_f02 = search_best_view(f02_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","E"),("E","C"),("A","C")], ["A","B","C","D"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(64, 80, 2), skip_pt_edges=[("E","S","B")])
    fmt_res("cau_F02", r_f02)

    r_f03 = search_best_view(f03_v, [("A","B"),("B","C"),("C","D"),("D","A"),("A1","B1"),("B1","C1"),("C1","D1"),("D1","A1"),("A","A1"),("B","B1"),("C","C1"),("D","D1"),("A","B1"),("B1","D1"),("D1","A")], ["A","B","C","D"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(66, 80, 2))
    fmt_res("cau_F03", r_f03)

    r_f04 = search_best_view(f04_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","M"),("M","N"),("N","P"),("P","A")], ["A","B","C","D"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(64, 80, 2), skip_pt_edges=[("M","S","B"),("N","S","C"),("P","S","D")])
    fmt_res("cau_F04", r_f04)

    r_f05 = search_best_view(f05_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","M"),("M","N"),("N","P"),("P","A"),("O","A"),("O","M"),("O","N"),("O","P")], ["A","B","C","D"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(64, 80, 2), skip_pt_edges=[("M","S","B"),("N","S","C"),("P","S","D")])
    fmt_res("cau_F05", r_f05)

    r_f06 = search_best_view(f06_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","C")], ["A","B","C","D"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(62, 80, 2))
    fmt_res("cau_F06", r_f06)

    r_f07 = search_best_view(f07_v, [("A","B"),("B","C"),("C","A"),("D","A"),("D","B"),("D","C"),("M","N"),("N","P"),("P","M"),("Q","M"),("Q","N"),("Q","P")], ["A","B","C"], check_base=True, theta_range=range(0, 360, 4), phi_range=range(64, 80, 2))
    fmt_res("cau_F07", r_f07)

    # Also test a clean textbook front-facing view for F04, F05, F01, F02, F06 where S is on top and SA is vertical on left/back
    print("\n--- Checking textbook-friendly views (SA on left/back, front face clear) ---")
    for label, v, e, b, th_r, ph_r, sk in [
        ("F01_std", f01_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","N"),("B","M"),("M","N")], ["A","B","C","D"], range(200, 320, 4), range(68, 80, 2), [("M","S","C"),("N","S","D")]),
        ("F02_std", f02_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","E"),("E","C"),("A","C")], ["A","B","C","D"], range(10, 80, 2), range(68, 80, 2), [("E","S","B")]),
        ("F04_std", f04_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","M"),("M","N"),("N","P"),("P","A")], ["A","B","C","D"], range(15, 75, 2), range(66, 80, 2), [("M","S","B"),("N","S","C"),("P","S","D")]),
        ("F05_std", f05_v, [("S","A"),("S","B"),("S","C"),("S","D"),("A","B"),("B","C"),("C","D"),("D","A"),("A","M"),("M","N"),("N","P"),("P","A"),("O","A"),("O","M"),("O","N"),("O","P")], ["A","B","C","D"], range(15, 75, 2), range(66, 80, 2), [("M","S","B"),("N","S","C"),("P","S","D")]),
    ]:
        fmt_res(label, search_best_view(v, e, b, True, th_r, ph_r, skip_pt_edges=sk))


if __name__ == "__main__":
    main()
