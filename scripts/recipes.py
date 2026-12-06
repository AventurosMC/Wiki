"""Widget de recette 248x124 fidèle aux captures existantes (panneau GUI vanilla 124x62 à l'échelle 2).

Grille 3x3 à gauche (slots 36 px à l'échelle 2), flèche vanilla au centre, case résultat 52 px à droite.
Le widget est dessiné directement en 248x124 (échelle GUI 2) : les blocs de la grille sont rendus
en 3D comme dans l'inventaire (display.gui, sur-échantillonné), les items 2D à plat en pixelated.
Les recettes qui n'occupent qu'une partie de la grille (une seule ligne et/ou colonne) sont centrées.
"""

import json

from PIL import Image

from stacks import render_stack, split_id

# Flèche vanilla (container/crafting_table.png), 22x15, couleur 139 sur fond 198.
ARROW = [
    "..............#.....",
    "..............##....",
    "..............###...",
    "..............####..",
    "..............#####.",
    "..............######",
    "#####################.",
    "######################",
    "#####################.",
    "..............######",
    "..............#####.",
    "..............####..",
    "..............###...",
    "..............##....",
    "..............#.....",
]

DIGITS = {
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
}

C_BG = (198, 198, 198, 255)      # fond du panneau
C_OUT = (153, 153, 153, 255)     # anneau externe
C_HI = (216, 216, 216, 255)      # reflet haut/gauche
C_LO = (179, 179, 179, 255)      # ombre bas/droite
C_DARK = (55, 55, 55, 255)       # bord haut/gauche des slots
C_WHITE = (255, 255, 255, 255)   # bord bas/droit des slots
C_SLOT = (139, 139, 139, 255)    # intérieur des slots / flèche
C_SHADOW = (63, 63, 63, 255)     # ombre du texte de count

W1, H1 = 124, 62  # taille 1x ; le widget final est dessiné directement en 2x (248x124)
S = 2             # échelle GUI


def draw_panel(img, s):
    """Panneau GUI vanilla : anneaux externe/intérieur et coins arrondis font 1 unité GUI
    d'épaisseur, soit s px image (les coordonnées des listes ci-dessous sont en unités 1x)."""
    w, h = W1 * s, H1 * s
    px = img.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = C_BG

    def fill(x, y, color):
        """Remplit le bloc s×s de la case GUI (x, y) (coordonnées 1x)."""
        for dy in range(s):
            for dx in range(s):
                px[x * s + dx, y * s + dy] = color

    # anneau externe C_OUT d'épaisseur 1 unité GUI sur les 4 bords
    for x in range(W1):
        fill(x, 0, C_OUT)
        fill(x, H1 - 1, C_OUT)
    for y in range(H1):
        fill(0, y, C_OUT)
        fill(W1 - 1, y, C_OUT)
    # coins arrondis de l'anneau externe : blocs s×s de C_BG aux mêmes coins logiques
    for (x, y) in [(0, 0), (1, 0), (0, 1), (W1 - 1, 0), (W1 - 2, 0), (W1 - 1, 1),
                   (0, H1 - 1), (1, H1 - 1), (0, H1 - 2),
                   (W1 - 1, H1 - 1), (W1 - 2, H1 - 1), (W1 - 1, H1 - 2)]:
        fill(x, y, C_BG)
    # anneau interne (haut/gauche clair, bas/droite sombre), 1 unité GUI d'épaisseur
    for x in range(2, W1 - 2):
        fill(x, 1, C_HI)
        fill(x, H1 - 2, C_LO)
    for y in range(2, H1 - 2):
        fill(1, y, C_HI)
        fill(W1 - 2, y, C_LO)
    for (x, y) in [(1, 1), (W1 - 2, 1), (1, H1 - 2), (W1 - 2, H1 - 2)]:
        fill(x, y, C_OUT)
    return px


def draw_slot(px, x, y, slot, s):
    """Slot façon GUI vanilla : bords haut/gauche sombre, bas/droit blanc, intérieur 139.
    Les bords font 1 unité GUI d'épaisseur, soit s px image."""
    x, y, slot = x * s, y * s, slot * s
    for i in range(slot):
        for j in range(s):
            px[x + i, y + j] = C_DARK
            px[x + j, y + i] = C_DARK
            px[x + i, y + slot - 1 - j] = C_WHITE
            px[x + slot - 1 - j, y + i] = C_WHITE
    for yy in range(y + s, y + slot - s):
        for xx in range(x + s, x + slot - s):
            px[xx, yy] = C_SLOT


def draw_arrow(px, x, y, s):
    for j, row in enumerate(ARROW):
        for i, ch in enumerate(row):
            if ch == "#":
                for dy in range(s):
                    for dx in range(s):
                        px[(x + i) * s + dx, (y + j) * s + dy] = C_SLOT


def draw_count(px, x, y, count, s):
    txt = str(count)
    w = 6 * len(txt) - 1
    x0 = x - w
    for k, ch in enumerate(txt):
        glyph = DIGITS.get(ch)
        if not glyph:
            continue
        gx = x0 + 6 * k
        for j, row in enumerate(glyph):
            for i, bit in enumerate(row):
                if bit == "1":
                    for dy in range(s):
                        for dx in range(s):
                            px[(gx + i + 1) * s + dx, (y + j + 1) * s + dy] = C_SHADOW
                            px[(gx + i) * s + dx, (y + j) * s + dy] = C_WHITE


def normalize_ingredient(ing):
    if isinstance(ing, list):
        ing = ing[0] if ing else None
    if not isinstance(ing, dict):
        return None
    item = ing.get("item")
    if not item:
        return None
    return (item, ing.get("data", 0))


def parse_recipe(path):
    """Retourne (grille 3x3 d'ingrédients (item, data), résultat {'item','data','count'})."""
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    rtype = d.get("type", "")
    grid = [[None] * 3 for _ in range(3)]
    if rtype.endswith("crafting_shaped"):
        pattern = d.get("pattern", [])
        key = d.get("key", {})
        for r, row in enumerate(pattern[:3]):
            for c, ch in enumerate(row[:3]):
                if ch == " ":
                    continue
                grid[r][c] = normalize_ingredient(key.get(ch))
    elif rtype.endswith("crafting_shapeless"):
        for i, ing in enumerate(d.get("ingredients", [])[:9]):
            grid[i // 3][i % 3] = normalize_ingredient(ing)
    result = d.get("result", {})
    if isinstance(result, dict):
        result = {
            "item": result.get("item"),
            "data": result.get("data", 0),
            "count": result.get("count", 1),
        }
    return grid, result


def center_grid(grid):
    """Centre le motif utilisé de la grille 3x3 (recettes sur une seule ligne/colonne centrées)."""
    cells = [(r, c) for r in range(3) for c in range(3) if grid[r][c]]
    if not cells:
        return grid
    r0 = min(r for r, _ in cells)
    r1 = max(r for r, _ in cells)
    c0 = min(c for _, c in cells)
    c1 = max(c for _, c in cells)
    dr = (3 - (r1 - r0 + 1)) // 2 - r0
    dc = (3 - (c1 - c0 + 1)) // 2 - c0
    if dr == 0 and dc == 0:
        return grid
    out = [[None] * 3 for _ in range(3)]
    for r in range(3):
        for c in range(3):
            if grid[r][c] and 0 <= r + dr < 3 and 0 <= c + dc < 3:
                out[r + dr][c + dc] = grid[r][c]
    return out


def result_registry_name(result):
    item = result.get("item") or ""
    _ns, name = split_id(item, "")
    return name


def render_recipe(store, recipe_path, out_path):
    """Dessine le widget 248x124 pour une recette et l'écrit dans out_path."""
    grid, result = parse_recipe(recipe_path)
    grid = center_grid(grid)
    img = Image.new("RGBA", (W1 * S, H1 * S), C_BG)
    px = draw_panel(img, S)
    for r in range(3):
        for c in range(3):
            draw_slot(px, 4 + 18 * c, 4 + 18 * r, 18, S)
            ing = grid[r][c]
            if ing:
                s = render_stack(store, ing[0], ing[1], 16 * S, ss=4)
                img.paste(s, ((5 + 18 * c) * S, (5 + 18 * r) * S), s)
    draw_arrow(px, 65, 23, S)
    draw_slot(px, 94, 18, 26, S)
    if result.get("item"):
        s = render_stack(store, result["item"], result.get("data", 0), 16 * S, ss=4)
        img.paste(s, (99 * S, 23 * S), s)
        count = result.get("count", 1) or 1
        if count > 1:
            draw_count(px, 116, 32, count, S)
    img.save(out_path)
    return out_path
