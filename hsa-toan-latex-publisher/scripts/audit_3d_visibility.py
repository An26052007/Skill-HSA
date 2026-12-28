import numpy as np


def cam_dir(theta_deg, phi_deg):
    t, p = np.radians(theta_deg), np.radians(phi_deg)
    return np.array([np.cos(t) * np.sin(p), np.sin(t) * np.sin(p), np.cos(p)])


def classify(name, verts, faces, viewdir):
    c = cam_dir(*viewdir)
    center = np.mean(list(verts.values()), axis=0)
    front_faces, back_faces = [], []
    edge_faces = {}
    for f in faces:
        pts = [verts[k] for k in f]
        n = np.cross(pts[1] - pts[0], pts[2] - pts[0])
        fc = np.mean(pts, axis=0)
        if np.dot(n, fc - center) < 0:
            n = -n
        n = n / np.linalg.norm(n)
        dot = float(np.dot(n, c))
        is_front = dot > 1e-9
        label = "".join(f) + f"({dot:+.2f})"
        (front_faces if is_front else back_faces).append(label)
        for i in range(len(f)):
            e = tuple(sorted([f[i], f[(i + 1) % len(f)]]))
            edge_faces.setdefault(e, []).append(is_front)
    solid = ["-".join(e) for e, fs in sorted(edge_faces.items()) if any(fs)]
    dashed = ["-".join(e) for e, fs in sorted(edge_faces.items()) if not any(fs)]
    print(f"=== {name} viewdir={viewdir} ===")
    print(f"  FRONT : {front_faces}")
    print(f"  BACK  : {back_faces}")
    print(f"  SOLID  ({len(solid)}): {solid}")
    print(f"  DASHED ({len(dashed)}): {dashed}")


pyr_f = [["A", "B", "C", "D"], ["A", "B", "S"], ["B", "C", "S"], ["C", "D", "S"], ["D", "A", "S"]]
box_f = [
    ["A", "B", "C", "D"],
    ["A'", "B'", "C'", "D'"],
    ["A", "B", "B'", "A'"],
    ["B", "C", "C'", "B'"],
    ["C", "D", "D'", "C'"],
    ["D", "A", "A'", "D'"],
]
tet_f = [["A", "B", "C"], ["A", "B", "D"], ["B", "C", "D"], ["C", "A", "D"]]

# F01
A = np.array([0, 0, 0.0]); B = np.array([3.6, 0, 0.0]); D = np.array([-1.2, 2.8, 0.0]); C = B + D - A; S = np.array([0.6, 1.0, 3.6])
classify("F01", dict(A=A, B=B, C=C, D=D, S=S), pyr_f, (316, 78))

# F02
A = np.array([0, 0, 0.0]); B = np.array([3, 0, 0.0]); C = np.array([3, 3, 0.0]); D = np.array([0, 6, 0.0]); S = np.array([0, 0, 3 * np.sqrt(2)])
classify("F02", dict(A=A, B=B, C=C, D=D, S=S), pyr_f, (64, 72))

# F03
A = np.array([0, 0, 0.0]); B = np.array([3.6, 0, 0.0]); D = np.array([0.9, 2.4, 0.0]); C = B + D - A; h = np.array([0.55, 0.35, 3.0])
classify("F03", {"A": A, "B": B, "C": C, "D": D, "A'": A + h, "B'": B + h, "C'": C + h, "D'": D + h}, box_f, (352, 74))

# F04
a = 3.0
classify("F04", dict(A=np.array([0, 0, 0.0]), B=np.array([a, 0, 0.0]), C=np.array([a, a, 0.0]), D=np.array([0, a, 0.0]), S=np.array([0, 0, a])), pyr_f, (64, 74))

# F05
classify("F05", dict(A=np.array([0, 0, 0.0]), B=np.array([4, 0, 0.0]), C=np.array([4, 3, 0.0]), D=np.array([0, 3, 0.0]), S=np.array([0, 0, 3.0])), pyr_f, (16, 74))

# F06
k = 2.0; sq3 = np.sqrt(3)
A = np.array([0, 0, 0.0]); B = np.array([k * sq3, 0, 0.0]); C = np.array([0, k, 0.0]); D = C - (B - A); S = np.array([k * sq3 / 2, 0, k * 1.5])
classify("F06", dict(A=A, B=B, C=C, D=D, S=S), pyr_f, (296, 72))

# F07
classify("F07", dict(A=np.array([0, 0, 0.0]), B=np.array([4.4, 0, 0.0]), C=np.array([1.7, 3.6, 0.0]), D=np.array([1.9, 1.3, 3.6])), tet_f, (224, 66))

# C01
s = 0.45; sq2 = np.sqrt(2); e1 = np.array([1, 0, 0.0]); e2 = np.array([0.5, sq2 / 2, 0.5]); e3 = np.array([0, 0, 1.0])
classify("C01", dict(O=np.zeros(3), A=s * (103 / 7.5) * e1, B=s * (103 / 8.5) * e2, C=s * (103 / 6.5) * e3), [["O", "A", "B"], ["O", "B", "C"], ["O", "C", "A"], ["A", "B", "C"]], (34, 56))

# C07
s = 1 / 3
classify("C07", dict(O=np.zeros(3), A=np.array([14 * s, 0, 0.0]), B=np.array([0, 7 * s, 0.0]), C=np.array([0, 0, 14 * s / 3])), [["O", "A", "B"], ["O", "B", "C"], ["O", "C", "A"], ["A", "B", "C"]], (20, 66))
