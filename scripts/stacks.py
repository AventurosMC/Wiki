"""Rendu d'un bloc (blockstate -> modèle -> quads 3D) ou d'un item (modèle 2D/3D)."""

import glob
import os

from PIL import Image

from mc_model import build_quads, gui_display, resolve_model, resolve_texture_ref
from render3d import render_item_2d, render_quads

# méta -> modèle vanilla pour les items multi-métas (ordres EnumDyeColor / BlockWood.EnumType)
SPECIES = ["oak", "spruce", "birch", "jungle", "acacia", "dark_oak"]
WOOL_COLORS = ["white", "orange", "magenta", "light_blue", "yellow", "lime", "pink", "gray",
               "silver", "cyan", "purple", "blue", "brown", "green", "red", "black"]
DYE_MODELS = [
    "dye_black", "dye_red", "dye_green", "dye_brown", "dye_blue", "dye_purple",
    "dye_cyan", "dye_silver", "dye_gray", "dye_pink", "dye_lime", "dye_yellow",
    "dye_light_blue", "dye_magenta", "dye_orange", "dye_white",
]
VANILLA_META_MODELS = {
    "dye": lambda d: DYE_MODELS[d % 16],
    "wool": lambda d: "%s_wool" % WOOL_COLORS[d % 16],
    "planks": lambda d: "%s_planks" % SPECIES[d % 6],
    "log": lambda d: "%s_log" % SPECIES[d % 6],
    "log2": lambda d: "%s_log" % SPECIES[(d + 4) % 6],
    "wooden_slab": lambda d: "%s_slab" % SPECIES[d % 6],
    "sapling": lambda d: "%s_sapling" % SPECIES[d % 6],
    "stone": lambda d: ["stone", "granite", "polished_granite", "diorite", "polished_diorite", "andesite", "polished_andesite"][d % 7],
}
WILDCARD = 32767


def split_id(item_id, default_ns="minecraft"):
    if ":" in item_id:
        ns, name = item_id.split(":", 1)
        return ns, name
    return default_ns, item_id


def pick_variant(blockstate):
    """Variante 'normal' si présente, sinon la première du fichier. Retourne (clé, valeur)."""
    variants = blockstate.get("variants", {})
    if not variants:
        return None
    key = "normal" if "normal" in variants else next(iter(variants))
    val = variants[key]
    if isinstance(val, list):
        val = val[0] if val else {}
    return key, val


def get_blockstate(store, block_id, ns):
    if ns == store.mod_ns:
        return store.mod_blockstate(block_id)
    return store.vanilla_blockstate(block_id)


def _selected_applies(bs):
    """Liste des {'model','x','y'} à rendre : variante normal/première, ou parties multipart."""
    if "variants" in bs:
        sel = pick_variant(bs)
        if sel is None:
            return []
        _key, val = sel
        return [val] if val.get("model") else []
    if "multipart" in bs:
        parts = bs["multipart"]
        applies = [p["apply"] for p in parts if "when" not in p]
        if not applies:
            applies = [p["apply"] for p in parts]
        out = []
        for a in applies:
            if isinstance(a, list):
                a = a[0]
            if a.get("model"):
                out.append(a)
        return out
    return []


# Fluides Forge du mod -> texture "still" utilisée par le seau (mêmes textures que les vrais fluides)
FLUID_STILL = {
    "sulfuric_water": "minecraft:blocks/water_still",
    "fake_lava": "minecraft:blocks/lava_still",
}


def _box_element(frm, to, ox, oy, tex_px=64):
    """Element JSON façon ModelRenderer : boîte (w,h,d) à l'offset de texture (ox,oy) en pixels.
    Les uv du format modèle sont dans un espace 16x16 (16 = texture complète), donc ramenées
    de l'espace pixel (tex_px) vers 16."""
    w, h, d = to[0] - frm[0], to[1] - frm[1], to[2] - frm[2]
    f = 16.0 / tex_px
    ox, oy = ox * f, oy * f
    w, h, d = w * f, h * f, d * f
    faces = {
        "up":    {"uv": [ox + d, oy, ox + d + w, oy + d], "texture": "#0"},
        "down":  {"uv": [ox + d + w, oy, ox + d + 2 * w, oy + d], "texture": "#0"},
        "west":  {"uv": [ox, oy + d, ox + d, oy + d + h], "texture": "#0"},
        "north": {"uv": [ox + d, oy + d, ox + d + w, oy + d + h], "texture": "#0"},
        "east":  {"uv": [ox + d + w, oy + d, ox + d + w + d, oy + d + h], "texture": "#0"},
        "south": {"uv": [ox + 2 * d + w, oy + d, ox + 2 * d + 2 * w, oy + d + h], "texture": "#0"},
    }
    return {"from": frm, "to": to, "faces": faces}


# Coffre vanilla (minecraft:chest) : modèle builtin/entity rendu par le TESR en jeu, rejoué ici
# en 3D avec la géométrie de ModelChest (texture entity/chest/normal, 64x64).
CHEST_MODEL = {
    "texture_size": [64, 64],
    "textures": {"0": "minecraft:entity/chest/normal"},
    "elements": [
        _box_element([1, 10, 1], [15, 14, 15], 0, 0),   # couvercle (offset texture 0,0 comme ModelChest)
        _box_element([1, 0, 1], [15, 10, 15], 0, 19),   # base (offset 0,19)
        _box_element([7, 7, 0], [9, 11, 1], 0, 0),      # loquet (offset 0,0)
    ],
}

BUILTIN_ENTITY_MODELS = {"chest": CHEST_MODEL}


def render_fluid_bucket(store, fluid, size):
    """Image de l'item seau rempli d'un fluide Forge : bucket_empty + texture still du fluide
    posée là où bucket_water diffère de bucket_empty (la zone du liquide dans le seau).
    Pour les fluides factices (FLUID_STILL), la lettre F du mod est superposée sur toute
    l'image, comme le fait en jeu ModelDynBucketMixin via ItemLayerModel."""
    still_ref = FLUID_STILL.get(fluid)
    if still_ref is None:
        still_ref = "minecraft:blocks/lava_still" if "lava" in fluid else "minecraft:blocks/water_still"
    base = store.vanilla.image("minecraft/textures/items/bucket_empty.png")
    water = store.vanilla.image("minecraft/textures/items/bucket_water.png")
    still = store.texture(still_ref)
    if base is None:
        store.warnings.append("bucket_empty introuvable dans les assets vanilla")
        return render_item_2d(store.placeholder(), size)
    base = base.convert("RGBA")
    out = base.copy()
    if water is not None and still is not None:
        still16 = still.resize((16, 16), Image.NEAREST).convert("RGBA")
        wp, bp, op, sp = water.convert("RGBA").load(), base.load(), out.load(), still16.load()
        for y in range(16):
            for x in range(16):
                if wp[x, y] != bp[x, y]:
                    op[x, y] = sp[x, y]
    final = out.resize((size, size), Image.NEAREST)
    if fluid in FLUID_STILL:
        # la texture 32x32 de la lettre F est mappée sur tout le quad du seau en jeu :
        # on la redimensionne à la taille de sortie, en NEAREST pour garder le glyphe
        letter = store.texture(store.mod_ns + ":items/bucket_f_letter").resize((size, size), Image.NEAREST)
        final.paste(letter, (0, 0), letter)
    return final


def render_block(store, block_id, size, ns=None, ss=2):
    """Rendu GUI d'un bloc, comme son item dans l'inventaire.

    Si le bloc a un modèle d'item, on passe par render_stack (ex. l'entonnoir en
    electronium a une icône 2D, pas le modèle 3D de la première variante du blockstate).
    Sinon, on rend le blockstate (variante normal ou première). Les fluides Forge
    (modèle forge:fluid) sont rendus comme leur item seau.
    """
    ns = ns or store.mod_ns
    if ns == store.mod_ns and os.path.isfile(store._mod_path("models", "item", block_id + ".json")):
        return render_stack(store, "%s:%s" % (ns, block_id), 0, size, ss)
    bs = get_blockstate(store, block_id, ns)
    if bs is None:
        store.warnings.append("blockstate introuvable: %s:%s" % (ns, block_id))
        return render_quads([], {}, size, ss=ss)
    applies = _selected_applies(bs)
    if not applies:
        store.warnings.append("blockstate sans variante applicable: %s:%s" % (ns, block_id))
        return render_quads([], {}, size, ss=ss)
    for val in applies:
        if val.get("model") == "forge:fluid":
            fluid = (val.get("custom") or {}).get("fluid", block_id)
            return render_fluid_bucket(store, fluid, size)
    quads = []
    display = {}
    for val in applies:
        model = resolve_model(store, val["model"])
        quads.extend(build_quads(store, model, (val.get("x", 0), val.get("y", 0))))
        display = gui_display(model, block_default=True)
    return render_quads(quads, display, size, ss=ss)


def render_stack(store, item_id, data=0, size=16, ss=4):
    """Rendu d'un item : modèle item (2D layer0, ou 3D si le modèle a des elements,
    ex. casque à cagoule), sinon blockstate du bloc, sinon texture."""
    ns, name = split_id(item_id, store.mod_ns)
    if data == WILDCARD:
        data = 0

    model_ref = None
    if ns == store.mod_ns:
        if os.path.isfile(store._mod_path("models", "item", name + ".json")):
            model_ref = "%s:item/%s" % (ns, name)
        else:
            # variantes enregistrées par méta (ex. access_card -> access_card_lv1..5, access_card_personal)
            cands = sorted(os.path.basename(p)[:-5] for p in glob.glob(store._mod_path("models", "item", name + "_*.json")))
            if cands and 0 <= data < len(cands):
                model_ref = "%s:item/%s" % (ns, cands[data])
    else:
        if name in VANILLA_META_MODELS:
            cand = "minecraft:item/%s" % VANILLA_META_MODELS[name](data)
            if store.vanilla.has("minecraft/models/%s.json" % cand.split(":", 1)[1]):
                model_ref = cand
        if model_ref is None and store.vanilla.has("minecraft/models/item/%s.json" % name):
            model_ref = "minecraft:item/%s" % name

    if model_ref:
        model = resolve_model(store, model_ref)
        builtin = BUILTIN_ENTITY_MODELS.get(name) if ns == "minecraft" else None
        if builtin:
            # item à modèle builtin/entity (ex. coffre) : rendu 3D avec le modèle rejoué
            m2 = dict(model)
            m2["elements"] = builtin["elements"]
            m2["textures"] = dict(model["textures"])
            m2["textures"].update(builtin["textures"])
            m2["texture_size"] = builtin["texture_size"]
            quads = build_quads(store, m2, (0, 0))
            # rotation GUI [30, 225, 0] (comme un bloc) : le loquet du coffre est sur la face
            # nord (z 0..1), que la rotation [30, 45, 0] du display.gui de minecraft:item/chest cache
            disp = gui_display(model, block_default=False)
            disp = dict(disp, rotation=[30, 225, 0])
            return render_quads(quads, disp, size, ss=ss)
        if model["elements"]:
            quads = build_quads(store, model, (0, 0))
            return render_quads(quads, gui_display(model, block_default=False), size, ss=ss)
        tex_ref = resolve_texture_ref(model["textures"], model["textures"].get("layer0", ""))
        if tex_ref:
            return render_item_2d(store.texture(tex_ref), size)
        # modèle builtin/entity (ex. coffre) : icône 2D depuis la texture d'entité
        if ns == "minecraft":
            ent = "minecraft:entity/%s/normal" % name
            if store.vanilla.has("minecraft/textures/entity/%s/normal.png" % name):
                return render_item_2d(store.texture(ent), size)
        store.warnings.append("layer0 non résolue pour %s (data=%s)" % (item_id, data))
    elif ns == store.mod_ns and store.mod_has_blockstate(name):
        return render_block(store, name, size, ns, ss=ss)
    elif ns == "minecraft" and store.has_vanilla_blockstate(name):
        return render_block(store, name, size, ns, ss=ss)
    # repli : texture brute items/<name>.png
    return render_item_2d(store.texture("%s:items/%s" % (ns, name)), size)
