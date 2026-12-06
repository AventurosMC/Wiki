---
description: Scripts de génération des images du wiki (renduis 3D des blocs et widgets de recettes).
---

# Scripts de génération d'images

Ce dossier contient les scripts Python qui produisent les images du wiki : les rendus 3D des blocs (`docs/images/blocks/gui_<id>.png`, 128x128 RGBA transparent) et les widgets de recettes (`docs/images/recipes/craft_<resultat>.png`, 248x124).

## Installation

Installer la seule dépendance (Pillow) avec `pip install -r scripts/requirements.txt` (ou dans le `.venv` du dépôt : `.venv/bin/pip install -r scripts/requirements.txt`).

## Usage

Toujours lancer depuis la racine du wiki, avec le chemin du mod passé explicitement via `--mod` (obligatoire, aucune valeur par défaut) : `python3 scripts/generate_images.py --mod "/chemin/vers/AventuroMod" <commande>`.

La commande `block` génère le rendu façon inventaire d'un bloc : `block <id_bloc>` pour un seul bloc (sortie `gui_<id_bloc>.png`), ou `block --all` pour tous les blocs du mod sauf `aventuroboss_portal` et `light` qui ne sont pas documentés. Un bloc qui a un modèle d'item est rendu comme son item (comme dans l'inventaire : l'entonnoir en electronium a ainsi son icône 2D, pas le modèle 3D de la première variante du blockstate) ; les fluides Forge (`forge:fluid`) sont rendus comme leur item seau (seau vanilla + texture still du fluide, et pour les fluides factices — eau sulfurique, fausse lave — la lettre F du mod est superposée sur tout le seau, comme en jeu).

La commande `item` génère le rendu 3D des items à modèle 3D personnalisé (casque à cagoule, baguette laser, Mjöllnir) : `item <id_item>` ou `item --all` (sortie `gui_<id>.png` dans `docs/images/items`).

La commande `recipe` génère un widget de recette 248x124 : `recipe <fichier.json>`, `recipe --item <registry>` (recettes dont le résultat est ce registry), ou `recipe --all` pour toutes les recettes `crafting_shaped`/`crafting_shapeless` du mod dont le résultat est `aventuromod:*`. Le widget est dessiné directement en 248x124 (échelle GUI 2) : les blocs de la grille y sont rendus en 3D comme dans l'inventaire (sur-échantillonnés), les items 2D à plat en pixelated, et les motifs qui n'occupent qu'une partie de la grille sont centrés.

Les trois commandes acceptent `-o <dir>` pour le dossier de sortie (défaut `docs/images/blocks`, `docs/images/items` et `docs/images/recipes`).

Les widgets de recette existants ne sont jamais écrasés : si `craft_<resultat>.png` existe déjà, il est conservé tel quel.

## Assets Minecraft vanilla

Par défaut, les textures et modèles vanilla sont lus directement depuis un jar Minecraft trouvé automatiquement dans `~/.gradle/caches` (motifs `transforms/**/minecraft-*.jar`, puis `minecraft-*-client.jar` et `client.jar`), via `zipfile` avec un cache temporaire.

On peut au contraire passer `--mc-assets <dir>` pointant vers un dossier contenant `assets/minecraft/...` extrait du jar.

Si une texture ou un modèle est introuvable, un damier magenta/noir (missing texture) est utilisé et un avertissement est listé en fin d'exécution.

## Fonctionnement interne

Le point d'entrée `generate_images.py` orchestre cinq modules : `mc_assets.py` lit les assets du mod (lecture seule) et du jar vanilla (blockstates, modèles, textures, `.mcmeta` pour la première frame) ; `mc_model.py` résout récursivement la chaîne `parent` des modèles (y compris les parents custom du mod) et construit les quads 3D des `elements` (from/to, uv, cullface ignoré en GUI, rotations d'élément et de variante) — les coordonnées UV des modèles sont dans un espace 16x16 (16 = texture complète), quel que soit `texture_size` ; `render3d.py` effectue le rendu logiciel en projection orthographique avec z-buffer et sur-échantillonnage optionnel, suivi du `display.gui` du modèle (hérité de `block/block` : rotation [30, 225, 0], scale 0.625 ; modèles sans display comme `block/cross` : identité), avec ombrage par normale façon éclairage GUI vanilla (dessus 1.0, dessous 0.5, côtés 0.8/0.6) ; `stacks.py` choisit quoi rendre (modèle d'item d'abord, blockstate sinon, seau pour les fluides, modèle 3D rejoué pour le coffre `builtin/entity`) ; `recipes.py` dessine le widget 248x124 (fond GUI vanilla, grille 3x3, flèche, case résultat avec count).

Exemple complet : `python3 scripts/generate_images.py --mod "/chemin/vers/AventuroMod" block --all -o docs/images/blocks` puis `python3 scripts/generate_images.py --mod "/chemin/vers/AventuroMod" item --all -o docs/images/items` puis `python3 scripts/generate_images.py --mod "/chemin/vers/AventuroMod" recipe --all -o docs/images/recipes`.
