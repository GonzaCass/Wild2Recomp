#!/usr/bin/env python3
"""Make the app that people install: the runtime without any game code or game data, as dist/release/PPSA99330.zip.

    python3 -B scripts/app_zip.py [--test]

The game's code comes from Mochi Builder on the player's own PS5 (https://github.com/MochiKernel/MochiBuilder). This needs a finished
build on this computer (builder/build.py), because the names that connect the two parts are read from its objects, and MochiBuilder
beside this folder (or MOCHI_BUILDER) with its Builder built. --test makes a second app, PPSA99331, with saves of its own.
"""
import glob
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILDER = os.path.abspath(os.environ.get("MOCHI_BUILDER") or os.path.join(ROOT, "..", "MochiBuilder"))
sys.path[:0] = [os.path.join(ROOT, "scripts"), os.path.join(BUILDER, "game")]
import runtime_patch  # noqa: E402
import split  # noqa: E402
from settings import GAME_OPT, settings  # noqa: E402

GAME = "botw"   # its folder in MochiBuilder/builder/games
TEST = "--test" in sys.argv
TITLE_ID, NAME = ("PPSA99331", "wild2recomp-test") if TEST else ("PPSA99330", "wild2recomp")   # (not app_name.py: that can be your own)
DATA, WORK = "/data/" + NAME, os.path.join(ROOT, "work")
OUT = os.path.join(WORK, "split-test" if TEST else "split")
NATIVE = os.environ.get("PS5_NATIVE_TOOL") or os.path.join(ROOT, "tools", "bin", "ps5-native-tool")
own = lambda *name: os.path.join(ROOT, *name)

# ---- 1. Our part of the runtime once more, with the radar data in a file
with open(os.path.join(split.KIT, "kit.json")) as f:
    info = json.load(f)
info["game_flags"] = [GAME_OPT.get(a, a) for a in info["game_flags"]]
runtime = os.path.join(OUT, "runtime")
replaced, _ = runtime_patch.build(ROOT, split.KIT, info, WORK, os.path.join(WORK, "lift", "sa", "gen"), split.tool("clang"), runtime, NAME, split=True)
made = [os.path.join(runtime, n) for n in sorted(os.listdir(runtime)) if n.endswith(".o")]
instead = {os.path.join(WORK, "runtime", os.path.basename(p)): p for p in made}
with open(os.path.join(WORK, "link", "link.rsp")) as f:
    linked = {line.strip().strip('"') for line in f if "/work/runtime/" in line}
if linked != set(instead):
    sys.exit("STOP: the last build had other files, build again: " + " ".join(sorted(os.path.basename(p) for p in linked ^ set(instead))))

# ---- 2. The runtime alone, and the app
split.split(WORK, OUT, GAME, TITLE_ID, DATA, GAME_OPT, instead, [own("src", "split", "prepare.c")])
app = own("dist", "release", TITLE_ID)
split.app(OUT, app, NATIVE)
with open(own("title", "sce_sys", "param.json")) as f:
    param = json.load(f)
if TEST:
    param = json.loads(json.dumps(param).replace("PPSA99330", TITLE_ID).replace("99330", TITLE_ID[4:]))
    param["localizedParameters"]["en-US"]["titleName"] = "Wild2Recomp test"
with open(os.path.join(app, "sce_sys", "param.json"), "w") as f:
    json.dump(param, f, indent=2)
for source, to in (("icon0.png", "icon0.png"), ("pic0.dds", "pic0.dds"), ("pic0.dds", "pic1.dds")):
    shutil.copyfile(own("title", "sce_sys", source), os.path.join(app, "sce_sys", to))
shutil.copyfile(own("LICENSE"), os.path.join(app, "LICENSE"))
with open(os.path.join(app, "README.txt"), "w") as f:
    f.write("Wild2Recomp by MochiKernel, GPL-3.0. Source and credits: https://github.com/MochiKernel/Wild2Recomp\n"
            "This app holds no game code and no game files. Mochi Builder makes the game's code from your own copy, on your PS5.\n")
profile = os.path.join(WORK, "out", "PPSA99330", "longshot_env.txt")   # the kit's own, from the last build
shutil.copyfile(profile, os.path.join(app, "longshot_env.txt"))
with open(profile) as f, open(os.path.join(app, "hookshot_test_env.txt"), "w") as to:
    to.write(settings(f.read(), DATA))

# ---- 3. What Mochi Builder needs. tables.txt: the branches whose jump tables the lifter cuts short, only their addresses
with open(os.path.join(WORK, "jump_tables.json")) as f, open(os.path.join(OUT, "tables.txt"), "w") as to:
    to.writelines("%08x\n" % br for br in sorted(map(int, json.load(f))))
split.recipe(ROOT, OUT, GAME, app, [own("scripts", "mochi", "game.py"), os.path.join(OUT, "tables.txt")] +
             [own("scripts", n) for n in ("jump_tables.py", "merge_rstb.py", "radar_data.py", "splice.py")], GAME_OPT)

# ---- 4. Nothing of the game: some of the flag names and places that a build on a computer has in it
with open(os.path.join(WORK, "radar.json"), encoding="utf-8") as f:
    never = [name[0].encode() + b"\0" for _, _, *name in json.load(f)["shrines"].values() if name and len(name[0]) > 6]
split.pack(app, never)
