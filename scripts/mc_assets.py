"""Accès aux assets du mod (fichiers) et de Minecraft vanilla (jar ou dossier extrait).

Le mod est lu en lecture seule depuis le chemin passé avec --mod.
Les assets vanilla sont lus soit depuis un dossier extrait (--mc-assets <dir>
contenant assets/minecraft/...), soit depuis un jar Minecraft trouvé dans
~/.gradle/caches (lus via zipfile, avec extraction dans un cache temporaire).
"""

import glob
import io
import json
import os
import tempfile
import zipfile

from PIL import Image


def _split_ref(ref, default_ns="minecraft"):
    if ":" in ref:
        ns, path = ref.split(":", 1)
        return ns, path
    return default_ns, ref


def placeholder_texture():
    """Damier magenta/noir, comme le "missing texture" de Minecraft."""
    img = Image.new("RGBA", (16, 16))
    px = img.load()
    for y in range(16):
        for x in range(16):
            px[x, y] = (255, 0, 255, 255) if (x // 8 + y // 8) % 2 == 0 else (0, 0, 0, 255)
    return img


class VanillaStore:
    """Lecture des assets vanilla : dossier extrait, ou jar via zipfile + cache temporaire."""

    def __init__(self, mc_assets_dir=None):
        self.dir = None
        self.jar = None
        self.tmp = None
        self._cache = {}
        if mc_assets_dir:
            cand = mc_assets_dir
            if os.path.isdir(os.path.join(cand, "assets", "minecraft")):
                self.dir = os.path.join(cand, "assets", "minecraft")
            elif os.path.isdir(os.path.join(cand, "minecraft")):
                self.dir = os.path.join(cand, "minecraft")
            elif os.path.isdir(cand):
                self.dir = cand
            if self.dir is None:
                raise FileNotFoundError("dossier --mc-assets invalide: %s" % mc_assets_dir)
        else:
            self.jar_path = self._find_jar()
            if self.jar_path is None:
                raise FileNotFoundError(
                    "aucun jar Minecraft trouvé dans ~/.gradle/caches (transforms/**/minecraft-*.jar) ; "
                    "passe --mc-assets <dir assets extraits>"
                )
            self.jar = zipfile.ZipFile(self.jar_path)
            self.tmp = tempfile.TemporaryDirectory(prefix="mc_assets_")

    @staticmethod
    def _find_jar():
        home = os.path.expanduser("~")
        patterns = [
            os.path.join(home, ".gradle/caches/**/transforms/**/minecraft-*.jar"),
            os.path.join(home, ".gradle/caches/**/minecraft-*-client.jar"),
            os.path.join(home, ".gradle/caches/**/client.jar"),
        ]
        seen = set()
        for pat in patterns:
            for path in glob.glob(pat, recursive=True):
                if path in seen:
                    continue
                seen.add(path)
                try:
                    with zipfile.ZipFile(path) as z:
                        names = z.namelist()
                    if "assets/minecraft/models/block/block.json" in names and any(
                        n.startswith("assets/minecraft/textures/") for n in names
                    ):
                        return path
                except (zipfile.BadZipFile, OSError):
                    continue
        return None

    def _read(self, inner_path):
        """inner_path relatif à assets/, ex. minecraft/models/block/cube.json."""
        if inner_path in self._cache:
            return self._cache[inner_path]
        data = None
        if self.dir is not None:
            full = os.path.join(self.dir, inner_path[len("minecraft/"):]) if inner_path.startswith("minecraft/") else os.path.join(self.dir, inner_path)
            if os.path.isfile(full):
                with open(full, "rb") as f:
                    data = f.read()
        else:
            name = "assets/" + inner_path
            try:
                data = self.jar.read(name)
            except KeyError:
                data = None
            if data is None and self.tmp is not None:
                # cache temporaire sur disque pour les grosses textures
                dest = os.path.join(self.tmp.name, inner_path)
                if not os.path.isfile(dest):
                    try:
                        with self.jar.open(name) as src, open(dest, "wb") as out:
                            out.write(src.read())
                    except KeyError:
                        data = None
                if data is None and os.path.isfile(dest):
                    with open(dest, "rb") as f:
                        data = f.read()
        self._cache[inner_path] = data
        return data

    def json(self, inner_path):
        data = self._read(inner_path)
        if data is None:
            return None
        return json.loads(data.decode("utf-8"))

    def has(self, inner_path):
        return self._read(inner_path) is not None

    def image(self, inner_path):
        data = self._read(inner_path)
        if data is None:
            return None
        return Image.open(io.BytesIO(data)).convert("RGBA")


class AssetStore:
    """Assets du mod (namespace détecté automatiquement) + assets vanilla."""

    def __init__(self, mod_path, mc_assets_dir=None):
        assets = None
        for cand in (
            os.path.join(mod_path, "src/main/resources/assets"),
            os.path.join(mod_path, "assets"),
            mod_path,
        ):
            if os.path.isdir(cand) and any(
                os.path.isdir(os.path.join(cand, d, "blockstates")) for d in os.listdir(cand) if os.path.isdir(os.path.join(cand, d))
            ):
                assets = cand
                break
        if assets is None:
            raise FileNotFoundError(
                "chemin --mod invalide (pas de src/main/resources/assets/<ns>/blockstates) : %s" % mod_path
            )
        self.assets_dir = assets
        self.mod_ns = None
        for d in sorted(os.listdir(assets)):
            if os.path.isdir(os.path.join(assets, d, "blockstates")):
                self.mod_ns = d
                break
        if self.mod_ns is None:
            raise FileNotFoundError("namespace du mod introuvable dans %s" % assets)
        self.vanilla = VanillaStore(mc_assets_dir)
        self._tex_cache = {}
        self._model_cache = {}
        self._placeholder = None
        self.warnings = []

    def placeholder(self):
        """Texture damier magenta/noir (mise en cache)."""
        if self._placeholder is None:
            self._placeholder = placeholder_texture()
        return self._placeholder

    # ---------- modèles / blockstates ----------

    def _mod_path(self, *parts):
        return os.path.join(self.assets_dir, self.mod_ns, *parts)

    def mod_blockstate(self, name):
        path = self._mod_path("blockstates", name + ".json")
        if not os.path.isfile(path):
            return None
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    def mod_has_blockstate(self, name):
        return os.path.isfile(self._mod_path("blockstates", name + ".json"))

    def mod_model_path(self, ref):
        ns, p = _split_ref(ref, self.mod_ns)
        if ns != self.mod_ns:
            return None
        return self._mod_path("models", p + ".json")

    def load_model(self, ref):
        """Charge un modèle JSON (ref 'ns:path' ou 'path' vanilla). None si absent."""
        if ref in self._model_cache:
            return self._model_cache[ref]
        ns, p = _split_ref(ref, "minecraft")
        model = None
        if ns == self.mod_ns:
            # les refs de blockstates visent models/block/ ; les refs de modèles peuvent viser
            # n'importe quel sous-dossier (block/, item/, custom/)
            for rel in ("models/%s.json" % p, "models/block/%s.json" % p):
                path = self._mod_path(*rel.split("/"))
                if os.path.isfile(path):
                    with open(path, encoding="utf-8") as f:
                        model = json.load(f)
                    break
        else:
            model = self.vanilla.json("minecraft/models/%s.json" % p)
            if model is None:
                model = self.vanilla.json("minecraft/models/block/%s.json" % p)
        self._model_cache[ref] = model
        return model

    def has_vanilla_blockstate(self, name):
        return self.vanilla.has("minecraft/blockstates/%s.json" % name)

    def vanilla_blockstate(self, name):
        return self.vanilla.json("minecraft/blockstates/%s.json" % name)

    # ---------- textures ----------

    def _texture_candidates(self, ns, path):
        """Chemins internes possibles pour 'ns:path' (ex. blocks/crate, item/iron_ingot)."""
        base = "textures/%s.png" % path
        cands = [base]
        for singular, plural in (("block/", "blocks/"), ("item/", "items/")):
            if path.startswith(singular):
                cands.append("textures/%s%s.png" % (plural, path[len(singular):]))
        out = []
        for c in cands:
            if ns == self.mod_ns:
                out.append(("mod", os.path.join(self.assets_dir, ns, c)))
            else:
                out.append(("vanilla", "minecraft/%s" % c))
        return out

    def texture(self, ref):
        """Charge une texture 'ns:chemin' (sans .png) en RGBA. Damier si absente."""
        if ref in self._tex_cache:
            return self._tex_cache[ref]
        ns, path = _split_ref(ref, "minecraft")
        img = None
        for kind, loc in self._texture_candidates(ns, path):
            if kind == "mod":
                if os.path.isfile(loc):
                    img = Image.open(loc).convert("RGBA")
                    break
            else:
                img = self.vanilla.image(loc)
                if img is not None:
                    break
        if img is None:
            self.warnings.append("texture introuvable: %s:%s" % (ns, path))
            img = placeholder_texture()
        else:
            # première frame si animé (.mcmeta)
            mcmeta = None
            for kind, loc in self._texture_candidates(ns, path):
                if kind == "mod":
                    if os.path.isfile(loc + ".mcmeta"):
                        mcmeta = True
                        break
                else:
                    if self.vanilla.has("minecraft/%s.mcmeta" % loc[len("minecraft/"):]):
                        mcmeta = True
                        break
            if mcmeta and img.height > img.width:
                img = img.crop((0, 0, img.width, img.width))
        self._tex_cache[ref] = img
        return img
