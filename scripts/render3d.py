"""Rendu logiciel 3D fidèle à l'inventaire Minecraft 1.12 (TransformType.GUI).

Projection orthographique, z-buffer par pixel, peinture par quad texturé (échantillonnage
au plus proche), ombrage par normale façon éclairage GUI vanilla (dessus 1.0, dessous 0.5,
côtés 0.8 à gauche / 0.6 à droite), gestion de l'alpha. Les modèles "cross" (2 faces
opposées, shade=false) sont rendus double face.
"""

import math

from PIL import Image

from mc_model import mat_mul, mat_vec, rot_matrix


def _shade_factor(normal):
    """Ombrage selon la normale dans l'espace de vue (éclairage GUI vanilla)."""
    ax = max(range(3), key=lambda i: abs(normal[i]))
    if ax == 1:
        return 1.0 if normal[1] > 0 else 0.5
    if ax == 0:
        return 0.8 if normal[0] < 0 else 0.6
    return 0.8 if normal[2] < 0 else 0.6


def render_quads(quads, display, size, ss=1):
    """Rasterise les quads (espace modèle 0..16) en une image RGBA carrée de `size` px.

    display : {'rotation': [x,y,z], 'translation': [x,y,z], 'scale': [x,y,z]} (display.gui).
    1 unité de modèle = size/16 pixels. ss = facteur de sur-échantillonnage (rendu
    interne à size*ss puis réduction LANCZOS) pour des arêtes plus propres.
    """
    rsize = size * ss
    ppu = rsize / 16.0
    cx = cy = rsize / 2.0
    rot = display.get("rotation", [30, 225, 0])
    r_gui = mat_mul(rot_matrix("x", rot[0]), mat_mul(rot_matrix("y", rot[1]), rot_matrix("z", rot[2])))
    scale = display.get("scale", [0.625, 0.625, 0.625])
    trans = display.get("translation", [0, 0, 0])

    img = Image.new("RGBA", (rsize, rsize), (0, 0, 0, 0))
    px = img.load()
    zbuf = [float("-inf")] * (rsize * rsize)

    for q in quads:
        pts = []
        for (x, y, z) in q["pts"]:
            v = mat_vec(r_gui, (x - 8.0, y - 8.0, z - 8.0))
            v = (v[0] * scale[0] + trans[0], v[1] * scale[1] + trans[1], v[2] * scale[2] + trans[2])
            pts.append((cx + v[0] * ppu, cy - v[1] * ppu, v[2]))
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) = pts
        uvs = q["uvs"]
        (u0, v0), (u1, v1), (u2, v2), (u3, v3) = uvs

        shade = 1.0 if q.get("shade") is False else _shade_factor(mat_vec(r_gui, q["normal"]))

        bax, bay = x1 - x0, y1 - y0
        bcx, bcy = x3 - x0, y3 - y0
        det = bax * bcy - bcx * bay
        if abs(det) < 1e-9:
            continue
        xs = (x0, x1, x2, x3)
        ys = (y0, y1, y2, y3)
        minx = max(0, int(math.floor(min(xs))))
        maxx = min(rsize - 1, int(math.ceil(max(xs))))
        miny = max(0, int(math.floor(min(ys))))
        maxy = min(rsize - 1, int(math.ceil(max(ys))))
        if minx > maxx or miny > maxy:
            continue

        tex = q["img"]
        tw, th = tex.size
        tp = tex.load()

        for py in range(miny, maxy + 1):
            dy = py + 0.5 - y0
            row = py * rsize
            for pxx in range(minx, maxx + 1):
                dx = pxx + 0.5 - x0
                a = (dx * bcy - dy * bcx) / det
                if a < 0.0 or a > 1.0:
                    continue
                b = (bax * dy - bay * dx) / det
                if b < 0.0 or b > 1.0:
                    continue
                z = z0 + (z1 - z0) * a + (z3 - z0) * b
                idx = row + pxx
                if z <= zbuf[idx]:
                    continue
                un = u0 + (u1 - u0) * a + (u3 - u0) * b
                vn = v0 + (v1 - v0) * a + (v3 - v0) * b
                tx = int(un * tw)
                ty = int(vn * th)
                if tx < 0:
                    tx = 0
                elif tx >= tw:
                    tx = tw - 1
                if ty < 0:
                    ty = 0
                elif ty >= th:
                    ty = th - 1
                r, g, bb, aa = tp[tx, ty]
                if aa == 0:
                    continue
                zbuf[idx] = z
                if aa == 255:
                    if shade != 1.0:
                        r = int(r * shade)
                        g = int(g * shade)
                        bb = int(bb * shade)
                    px[pxx, py] = (r, g, bb, 255)
                else:
                    dr, dg, db, da = px[pxx, py]
                    fa = aa / 255.0
                    if shade != 1.0:
                        r = int(r * shade)
                        g = int(g * shade)
                        bb = int(bb * shade)
                    px[pxx, py] = (
                        int(r * fa + dr * (1 - fa)),
                        int(g * fa + dg * (1 - fa)),
                        int(bb * fa + db * (1 - fa)),
                        int(aa + da * (1 - fa)),
                    )
    if ss > 1:
        img = img.resize((size, size), Image.LANCZOS)
    return img


def render_item_2d(tex, size):
    """Item 2D (parent item/generated) : texture layer0 à plat, rééchantillonnée au plus proche."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    t = tex.resize((size, size), Image.NEAREST)
    img.paste(t, (0, 0), t)
    return img
