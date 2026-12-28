# -*- coding: utf-8 -*-
"""בונה את bff-mark-line.png: החתימה (ה-B) כקו עט דק, לרקע של ההדר התחתון.
המקור bff-mark-ink.png הוא קו עבה; כאן מחלצים את קו האמצע שלו ומתקנים את נקודות ההצטלבות,
כך שהצורה נשארת זהה ורק העובי משתנה. להריץ שוב רק אם הלוגו הרשמי מתחלף."""
import itertools, pathlib
import numpy as np, cv2
from PIL import Image
from skimage.morphology import skeletonize
from scipy import ndimage as ndi

ROOT = pathlib.Path(__file__).resolve().parents[2]
WIDTH = 6      # עובי הקו בפיקסלים של המקור (1550 על 1690)
R = 46         # רדיוס הניקוי סביב כל הצטלבות
SS = 3         # דגימת יתר להחלקה

a = np.array(Image.open(ROOT / "bff-mark-ink.png"))[:, :, 3]
sk = skeletonize(a > 128)
nb = ndi.convolve(sk.astype(int), np.ones((3, 3), int), mode="constant") - 1
junc = sk & (nb >= 3)
lab, n = ndi.label(ndi.binary_dilation(junc, iterations=24))
centers = [np.array(c) for c in ndi.center_of_mass(junc, lab, range(1, n + 1))]
yy, xx = np.mgrid[: a.shape[0], : a.shape[1]]
# הצטלבויות צמודות (שני קווים שנוגעים זה בזה לאורך קטע) מטופלות כהצטלבות אחת רחבה יותר
merged = []
for c in centers:
    for m in merged:
        if np.linalg.norm(m[0] - c) < 90:
            m[1] = R + np.linalg.norm(m[0] - c) / 2
            m[0] = (m[0] + c) / 2
            break
    else:
        merged.append([c, R])
keep = sk.copy()
curves = []
for c, R in merged:
    d = np.hypot(yy - c[0], xx - c[1])
    keep &= d > R
    ring, k = ndi.label(sk & (d > R) & (d <= R + 3), structure=np.ones((3, 3)))
    ends = []
    for i in range(1, k + 1):
        p = np.array(ndi.center_of_mass(ring == i))
        far = sk & (d > R + 10) & (d <= R + 26) & (np.hypot(yy - p[0], xx - p[1]) < 34)
        if not far.any():
            continue
        q = np.array(ndi.center_of_mass(far))
        t = (p - q) / np.linalg.norm(p - q)     # כיוון הכניסה להצטלבות
        ends.append((p, t))
    idx = list(range(len(ends)))
    best = None
    def cost(i, j):
        return 1 + float(np.dot(ends[i][1], ends[j][1]))
    def pairings(ix):
        if len(ix) < 2:
            yield []
            return
        f = ix[0]
        for o in ix[1:]:
            rest = [x for x in ix if x not in (f, o)]
            for p in pairings(rest):
                yield [(f, o)] + p
    cands = []
    if len(idx) % 2 == 0:
        cands = list(pairings(idx))
    else:
        for skip in idx:
            for p in pairings([x for x in idx if x != skip]):
                cands.append(p + [(skip, None)])
    best = min(cands, key=lambda ps: sum(cost(i, j) for i, j in ps if j is not None))
    for i, j in best:
        p0, t0 = ends[i]
        if j is None:
            curves.append(np.array([p0, p0 + t0 * R]))
            continue
        p1, t1 = ends[j]
        L = np.linalg.norm(p1 - p0) * 0.9
        s = np.linspace(0, 1, 40)[:, None]
        h = (2*s**3 - 3*s**2 + 1) * p0 + (s**3 - 2*s**2 + s) * t0 * L + (-2*s**3 + 3*s**2) * p1 + (s**3 - s**2) * (-t1) * L
        curves.append(h)
    print("crossing at", c.round(), "branches", len(ends))

H, W = a.shape
big = cv2.resize(keep.astype(np.uint8) * 255, (W * SS, H * SS), interpolation=cv2.INTER_LINEAR)
big = cv2.GaussianBlur(big, (0, 0), SS * 1.5)
big = ((big > 40) * 255).astype(np.uint8)
big = cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (WIDTH * SS - SS, WIDTH * SS - SS)))
for h in curves:
    pts = (h[:, ::-1] * SS).round().astype(np.int32).reshape(-1, 1, 2)
    cv2.polylines(big, [pts], False, 255, WIDTH * SS, cv2.LINE_AA)
big = cv2.GaussianBlur(big, (0, 0), SS * 1.3)
big = ((big > 110) * 255).astype(np.uint8)
alpha = cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA)
out = np.zeros((H, W, 4), np.uint8)
out[..., 0], out[..., 1], out[..., 2], out[..., 3] = 0x35, 0x2D, 0x4A, alpha
Image.fromarray(out).save(ROOT / "bff-mark-line.png", optimize=True)
print("saved bff-mark-line.png")
