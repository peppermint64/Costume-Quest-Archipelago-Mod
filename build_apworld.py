
An .apworld is a zip whose single top-level folder has the same name as the file.
Archipelago's own build step adds two packaging fields, "version" and "compatible_version"
(the apworld container format, currently 7), to the archipelago.json inside the zip.
This script does the same, and leaves costume_quest/archipelago.json untouched, so do NOT
put those two fields in the source file.

Re-run after every change, including changes to data/cq_map.json.
"""
import json
import sys
import zipfile
from pathlib import Path

CONTAINER_VERSION = 7

root = Path(__file__).resolve().parent
src = root / "costume_quest"
out = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "costume_quest.apworld"

manifest = json.loads((src / "archipelago.json").read_text(encoding="utf-8"))
manifest.update({"version": CONTAINER_VERSION, "compatible_version": CONTAINER_VERSION})

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for path in sorted(src.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        arcname = path.relative_to(root).as_posix()
        if path == src / "archipelago.json":
            z.writestr(arcname, json.dumps(manifest, indent=2))
        else:
            z.write(path, arcname)
print(f"wrote {out}")
