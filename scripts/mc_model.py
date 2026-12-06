"""Résolution des modèles Minecraft 1.12 : chaîne "parent" récursive, textures, éléments -> quads 3D."""

import math

# Coins normalisés (0..1) de chaque face, dans l'ordre des coins UV
# [(u1,v1), (u2,v1), (u2,v2), (u1,v2)]. Table standard du format de modèle.
FACE_CORNERS = {
    "down":  [(0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 0, 0)],
    "up":    [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
    "north": [(1, 1, 0), (0, 1, 0), (0, 0, 0), (1, 0, 0)],
    "south": [(0, 1, 1), (1, 1, 1), (1, 0, 1), (0, 0, 1)],
    "west":  [(0, 1, 0), (0, 1, 1), (0, 0, 1), (0, 0, 0)],
    "east":  [(1, 1, 1), (1, 1, 0), (1, 0, 0), (1, 0, 1)],
}
FACE_NORMALS = {
    "down": (0, -1, 0), "up": (0, 1, 0), "north": (0, 0, -1),
    "south": (0, 0, 1), "west": (-1, 0, 0), "east": (1, 0, 0),
}


def rot_matrix(axis, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    if axis == "x":
        return ((1, 0, 0), (0, c, -s), (0, s, c))
    if axis == "y":
        return ((c, 0, s), (0, 1, 0), (-s, 0, c))
    return ((c, -s, 0), (s, c, 0), (0, 0, 1))


def mat_vec(m, v):
    return (
        m[0][0] * v[0] + m[0][1] * v[1] + m[0][2] * v[2],
        m[1][0] * v[0] + m[1][1] * v[1] + m[1][2] * v[2],
        m[2][0] * v[0] + m[2][1] * v[1] + m[2][2] * v[2],
    )


def mat_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3)
    )


def resolve_model(store, ref):
    """Charge un modèle et toute sa chaîne de parents. Retourne le modèle fusionné :
    textures (héritées, fils prioritaires), elements (du premier modèle qui en définit),
    display (fusion par clé), texture_size."""
    chain = []
    chain_refs = []
    cur = ref
    seen = set()
    while cur and cur != "builtin/generated":
        if cur in seen:
            store.warnings.append("boucle de parents: %s" % cur)
            break
        seen.add(cur)
        chain_refs.append(cur)
        model = store.load_model(cur)
        if model is None:
            if not cur.startswith("builtin/"):
                store.warnings.append("modèle introuvable: %s" % cur)
            break
        chain.append(model)
        cur = model.get("parent")
    textures = {}
    display = {}
    elements = None
    texture_size = [16, 16]
    for m in reversed(chain):  # racine d'abord, le fils écrase
        textures.update(m.get("textures", {}))
        if "elements" in m:
            elements = m["elements"]
        for k, v in m.get("display", {}).items():
            display[k] = v
        if "texture_size" in m:
            texture_size = m["texture_size"]
    if not chain:
        store.warnings.append("modèle introuvable: %s" % ref)
    return {
        "ref": ref,
        "chain_refs": chain_refs,
        "textures": textures,
        "elements": elements,
        "display": display,
        "texture_size": texture_size,
    }


def resolve_texture_ref(textures, ref):
    """Résout les références '#var' en chaîne. Retourne 'ns:chemin' ou None."""
    seen = set()
    while isinstance(ref, str) and ref.startswith("#"):
        name = ref[1:]
        if name in seen or name not in textures:
            return None
        seen.add(name)
        ref = textures[name]
    return ref


def _default_uv(face, frm, to):
    x1, y1, z1 = frm
    x2, y2, z2 = to
    if face in ("down", "up"):
        return [x1, z1, x2, z2]
    if face in ("north", "south"):
        return [x1, 16 - y2, x2, 16 - y1]
    return [z1, 16 - y2, z2, 16 - y1]  # east / west


def _rotate_uv_box(u1, v1, u2, v2, rotation):
    """Rotation de la face (0/90/180/270) appliquée dans la boîte UV."""
    if rotation % 360 == 0 or (u2 - u1) == 0 or (v2 - v1) == 0:
        return (u1, v1, u2, v2)
    du, dv = u2 - u1, v2 - v1

    def rot(u, v):
        a, b = (u - u1) / du, (v - v1) / dv
        r = rotation % 360
        if r == 90:
            a, b = 1 - b, a
        elif r == 180:
            a, b = 1 - a, 1 - b
        elif r == 270:
            a, b = b, 1 - a
        return u1 + a * du, v1 + b * dv

    # les 4 coins de la boîte, puis on reprend le min/max
    pts = [rot(u1, v1), rot(u2, v1), rot(u2, v2), rot(u1, v2)]
    us = [p[0] for p in pts]
    vs = [p[1] for p in pts]
    return (min(us), min(vs), max(us), max(vs))


def build_quads(store, model, variant_rot=(0, 0)):
    """Construit la liste des quads 3D d'un modèle fusionné.

    Chaque quad : pts (4 coins 0..16, rotation de variante appliquée), uvs (4 coins
    normalisés 0..1 dans la texture), img (PIL RGBA), normal, shade (None = pas d'ombrage).
    """
    quads = []
    elements = model["elements"]
    ts = model["texture_size"]
    if not elements:
        # modèle sans éléments (ex. forge:fluid) : cube de secours avec la texture particle si dispo
        tex_ref = resolve_texture_ref(model["textures"], model["textures"].get("particle", ""))
        ph_img = store.texture(tex_ref) if tex_ref else None
        if ph_img is None:
            store.warnings.append("modèle sans éléments, cube de secours: %s" % model["ref"])
        elements = [{
            "from": [0, 0, 0], "to": [16, 16, 16],
            "faces": {f: {"texture": "#particle"} for f in FACE_CORNERS},
            "__img": ph_img,
        }]
    rx, ry = variant_rot
    r_var = mat_mul(rot_matrix("y", ry), rot_matrix("x", rx))
    for el in elements:
        frm = el.get("from", [0, 0, 0])
        to = el.get("to", [16, 16, 16])
        el_rot = el.get("rotation")
        el_shade = el.get("shade", True)
        for fname, face in el.get("faces", {}).items():
            img = el.get("__img")
            if img is None:
                tex_ref = resolve_texture_ref(model["textures"], face.get("texture", ""))
                if tex_ref:
                    img = store.texture(tex_ref)
                else:
                    store.warnings.append("texture de face non résolue (%s) dans %s" % (face.get("texture"), model["ref"]))
                    img = store.placeholder()
            uv = face.get("uv") or _default_uv(fname, frm, to)
            u1, v1, u2, v2 = _rotate_uv_box(uv[0], uv[1], uv[2], uv[3], face.get("rotation", 0))
            uv_corners = [(u1, v1), (u2, v1), (u2, v2), (u1, v2)]
            pts = []
            for c in FACE_CORNERS[fname]:
                p = (
                    frm[0] + c[0] * (to[0] - frm[0]),
                    frm[1] + c[1] * (to[1] - frm[1]),
                    frm[2] + c[2] * (to[2] - frm[2]),
                )
                pts.append(p)
            normal = FACE_NORMALS[fname]
            if el_rot:
                axis = el_rot.get("axis", "y")
                angle = el_rot.get("angle", 0)
                origin = el_rot.get("origin", [8, 8, 8])
                rm = rot_matrix(axis, angle)
                pts = [tuple(origin[i] + pv[i] for i in range(3)) for pv in (mat_vec(rm, tuple(p[i] - origin[i] for i in range(3))) for p in pts)]
                if el_rot.get("rescale"):
                    f = 1.0 / max(1e-6, math.cos(math.radians(abs(angle) % 180)))
                    if abs(angle) % 180 == 90:
                        f = 1.0
                    idx = {"x": (1, 2), "y": (0, 2), "z": (0, 1)}[axis]
                    pts = [
                        tuple(p[i] if i not in idx else origin[i] + (p[i] - origin[i]) * f for i in range(3))
                        for p in pts
                    ]
                normal = mat_vec(rm, normal)
            pts = [mat_vec(r_var, p) for p in pts]
            normal = mat_vec(r_var, normal)
            # Les coordonnées UV des modèles sont toujours dans un espace 16x16
            # (texture_size ne sert qu'au stitching de l'atlas), donc normalisées par 16.
            uvs = [((u / 16.0), (v / 16.0)) for (u, v) in uv_corners]
            quads.append({
                "pts": pts,
                "uvs": uvs,
                "img": img,
                "normal": normal,
                "shade": el_shade,
            })
    return quads


def gui_display(model, block_default=False):
    """Transform GUI du modèle.

    Si le modèle (ou un parent) définit display.gui, on l'utilise avec les défauts
    vanilla par champ (rotation 0, translation 0, scale 1). Sinon : pour un bloc dont
    la chaîne contient block/block, le défaut [30, 225, 0] / 0.625 ; sinon l'identité
    (c'est le cas des modèles "cross" comme les fleurs, sans parent ni display).
    """
    d = model.get("display", {}).get("gui")
    if d is not None:
        return {
            "rotation": d.get("rotation", [0, 0, 0]),
            "translation": d.get("translation", [0, 0, 0]),
            "scale": d.get("scale", [1, 1, 1]),
        }
    if block_default and any(r.split(":")[-1] == "block/block" for r in model.get("chain_refs", [])):
        return {"rotation": [30, 225, 0], "translation": [0, 0, 0], "scale": [0.625, 0.625, 0.625]}
    return {"rotation": [0, 0, 0], "translation": [0, 0, 0], "scale": [1, 1, 1]}
