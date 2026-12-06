#!/usr/bin/env python3
"""Génère les images du wiki Aventuros (renduis 3D GUI des blocs, widgets de recettes 248x124).

Usage :
  python3 scripts/generate_images.py --mod <chemin MOD> block <id_bloc> [-o DIR]
  python3 scripts/generate_images.py --mod <chemin MOD> block --all [-o DIR]
  python3 scripts/generate_images.py --mod <chemin MOD> recipe <fichier.json> [-o DIR]
  python3 scripts/generate_images.py --mod <chemin MOD> recipe --item <registry> [-o DIR]
  python3 scripts/generate_images.py --mod <chemin MOD> recipe --all [-o DIR]

--mod est obligatoire (chemin racine du mod, ex. .../AventuroMod).
--mc-assets <dir> : dossier contenant assets/minecraft extrait ; sinon le jar Minecraft est
auto-détecté dans ~/.gradle/caches (transforms/**/minecraft-*.jar) et lu via zipfile.
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mc_assets import AssetStore  # noqa: E402
from recipes import parse_recipe, render_recipe, result_registry_name  # noqa: E402
from stacks import render_block, render_stack, split_id  # noqa: E402

BLOCK_SIZE = 128          # gui_<id>.png : 128x128 RGBA transparent
EXCLUDE_FROM_ALL = {"aventuroboss_portal", "light"}  # non documentés dans le wiki
CRAFTING_TYPES = ("minecraft:crafting_shaped", "minecraft:crafting_shapeless")


def cmd_block(store, args):
    if args.all:
        bs_dir = os.path.join(store.assets_dir, store.mod_ns, "blockstates")
        ids = sorted(f[:-5] for f in os.listdir(bs_dir) if f.endswith(".json"))
        ids = [i for i in ids if i not in EXCLUDE_FROM_ALL]
    elif args.block_id:
        ids = [split_id(args.block_id, store.mod_ns)[1]]
    else:
        print("erreur: indique un id de bloc ou --all", file=sys.stderr)
        return 2
    os.makedirs(args.out, exist_ok=True)
    made = 0
    for bid in ids:
        out = os.path.join(args.out, "gui_%s.png" % bid)
        img = render_block(store, bid, BLOCK_SIZE)
        img.save(out)
        made += 1
        print("block %-28s -> %s (%sx%s %s)" % (bid, out, img.width, img.height, img.mode))
    print("%d image(s) de blocs générée(s) dans %s" % (made, args.out))
    return 0


def _recipe_files(store):
    rdir = os.path.join(store.assets_dir, store.mod_ns, "recipes")
    if not os.path.isdir(rdir):
        return []
    return sorted(os.path.join(rdir, f) for f in os.listdir(rdir) if f.endswith(".json"))


def _resolve_recipe_file(store, name):
    if os.path.isfile(name):
        return name
    rdir = os.path.join(store.assets_dir, store.mod_ns, "recipes")
    for cand in (name, name + ".json", os.path.join(rdir, name), os.path.join(rdir, name + ".json")):
        if os.path.isfile(cand):
            return cand
    return None


def cmd_recipe(store, args):
    files = []
    if args.all:
        for f in _recipe_files(store):
            try:
                with open(f, encoding="utf-8") as fh:
                    d = json.load(fh)
            except (OSError, ValueError):
                continue
            if d.get("type") in CRAFTING_TYPES and str(d.get("result", {}).get("item", "")).startswith(store.mod_ns + ":"):
                files.append(f)
    elif args.item:
        target = "%s:%s" % (store.mod_ns, split_id(args.item, store.mod_ns)[1])
        for f in _recipe_files(store):
            try:
                with open(f, encoding="utf-8") as fh:
                    d = json.load(fh)
            except (OSError, ValueError):
                continue
            if d.get("type") in CRAFTING_TYPES and d.get("result", {}).get("item") == target:
                files.append(f)
    elif args.file:
        f = _resolve_recipe_file(store, args.file)
        if f is None:
            print("erreur: fichier recette introuvable: %s" % args.file, file=sys.stderr)
            return 2
        files = [f]
    else:
        print("erreur: indique un fichier.json, --item <registry> ou --all", file=sys.stderr)
        return 2

    os.makedirs(args.out, exist_ok=True)
    made = skipped = 0
    done = set()
    for f in files:
        _grid, result = parse_recipe(f)
        name = result_registry_name(result)
        if not name:
            continue
        out = os.path.join(args.out, "craft_%s.png" % name)
        if name in done:
            continue
        if os.path.isfile(out):
            print("recipe %-40s -> %s existe déjà, conservé" % (os.path.basename(f), out))
            skipped += 1
            done.add(name)
            continue
        render_recipe(store, f, out)
        done.add(name)
        made += 1
        print("recipe %-40s -> %s (248x124)" % (os.path.basename(f), out))
    print("%d recette(s) générée(s), %d conservée(s) (déjà existantes) dans %s" % (made, skipped, args.out))
    return 0


def cmd_item(store, args):
    """Rendu 3D GUI (128x128) des items à modèle 3D personnalisé (casque à cagoule, etc.)."""
    if args.all:
        idir = os.path.join(store.assets_dir, store.mod_ns, "models", "item")
        ids = []
        for f in sorted(os.listdir(idir)):
            if not f.endswith(".json"):
                continue
            name = f[:-5]
            with open(os.path.join(idir, f), encoding="utf-8") as fh:
                m = json.load(fh)
            # item 3D custom : le modèle a des elements, ou son parent est un modèle custom (ex. custom/laser_wand)
            if "elements" in m or "custom/" in str(m.get("parent", "")):
                ids.append(name)
    elif args.item_id:
        ids = [split_id(args.item_id, store.mod_ns)[1]]
    else:
        print("erreur: indique un id d'item ou --all", file=sys.stderr)
        return 2
    os.makedirs(args.out, exist_ok=True)
    made = 0
    for iid in ids:
        out = os.path.join(args.out, "gui_%s.png" % iid)
        img = render_stack(store, "%s:%s" % (store.mod_ns, iid), 0, 128, ss=2)
        img.save(out)
        made += 1
        print("item %-28s -> %s (%sx%s %s)" % (iid, out, img.width, img.height, img.mode))
    print("%d image(s) d'items 3D générée(s) dans %s" % (made, args.out))
    return 0


def main():
    p = argparse.ArgumentParser(
        prog="generate_images.py",
        description="Génère les images du wiki (blocs 3D GUI 128x128, recettes 248x124).",
    )
    p.add_argument("--mod", required=True,
                   help="chemin racine du mod (obligatoire, ex. /chemin/vers/AventuroMod)")
    p.add_argument("--mc-assets", default=None,
                   help="dossier contenant assets/minecraft extrait (sinon auto-détection du jar dans ~/.gradle/caches)")
    sub = p.add_subparsers(dest="commande", required=True)

    pb = sub.add_parser("block", help="rendu 3D GUI d'un bloc (gui_<id>.png 128x128 RGBA)")
    pb.add_argument("block_id", nargs="?", help="id du bloc (ex. crate)")
    pb.add_argument("--all", action="store_true", help="tous les blocs du mod (hors aventuroboss_portal et light)")
    pb.add_argument("-o", "--out", default="docs/images/blocks", help="dossier de sortie (défaut docs/images/blocks)")

    pr = sub.add_parser("recipe", help="widget de recette (craft_<resultat>.png 248x124, sans écraser l'existant)")
    pr.add_argument("file", nargs="?", help="fichier recette JSON (nom ou chemin)")
    pr.add_argument("--item", help="registry du résultat (ex. aventurie)")
    pr.add_argument("--all", action="store_true", help="toutes les recettes crafting du mod dont le résultat est aventuromod:*")
    pr.add_argument("-o", "--out", default="docs/images/recipes", help="dossier de sortie (défaut docs/images/recipes)")

    pi = sub.add_parser("item", help="rendu 3D GUI d'un item à modèle 3D custom (gui_<id>.png 128x128)")
    pi.add_argument("item_id", nargs="?", help="id de l'item (ex. hood_helmet)")
    pi.add_argument("--all", action="store_true", help="tous les items du mod à modèle 3D custom")
    pi.add_argument("-o", "--out", default="docs/images/items", help="dossier de sortie (défaut docs/images/items)")

    args = p.parse_args()
    if not os.path.isdir(args.mod):
        p.error("--mod n'est pas un dossier valide: %s" % args.mod)
    try:
        store = AssetStore(args.mod, args.mc_assets)
    except FileNotFoundError as e:
        print("erreur: %s" % e, file=sys.stderr)
        return 2
    print("mod: %s (namespace %s)" % (args.mod, store.mod_ns))
    if store.vanilla.dir:
        print("assets vanilla: dossier %s" % store.vanilla.dir)
    else:
        print("assets vanilla: jar %s" % store.vanilla.jar_path)

    if args.commande == "block":
        rc = cmd_block(store, args)
    elif args.commande == "item":
        rc = cmd_item(store, args)
    else:
        rc = cmd_recipe(store, args)

    if store.warnings:
        uniq = sorted(set(store.warnings))
        print("\n%d avertissement(s) (textures/modèles non résolus):" % len(uniq))
        for w in uniq:
            print("  - %s" % w)
    else:
        print("\naucun avertissement: toutes les textures et modèles ont été résolus.")
    return rc


if __name__ == "__main__":
    sys.exit(main())
