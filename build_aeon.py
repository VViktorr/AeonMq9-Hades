#!/usr/bin/env python3
"""Build a Hades skin from a user-supplied upstream archive; optionally index ZIPs for Kodi."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import tempfile
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
import zipfile

HERE = Path(__file__).resolve().parent
SKINS = {"aeon": ("skin.aeonmq9.piers.mod", "1.4.5", "1.4.5+hades.3", "aeon-mq9.patch")}

def package(variant, archive, out):
    aid, original, version, patch = SKINS[variant]
    out = out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    target = out / f"{aid}-{version}.zip"
    if target.exists():
        raise FileExistsError(target)
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        with zipfile.ZipFile(archive) as z:
            seen = set()
            for item in z.infolist():
                p = PurePosixPath(item.filename)
                if (p.is_absolute() or ".." in p.parts or "\\" in item.filename
                    or any(":" in x for x in p.parts)
                    or stat.S_ISLNK(item.external_attr >> 16)
                    or item.filename in seen):
                    raise ValueError(f"Unsafe or duplicate ZIP entry: {item.filename}")
                seen.add(item.filename)
            z.extractall(folder)
        roots = [p for p in folder.iterdir() if (p / "addon.xml").is_file()]
        if len(roots) != 1:
            raise ValueError("Archive must contain exactly one skin folder.")
        root = roots[0]
        addon = ET.parse(root / "addon.xml").getroot()
        if (addon.get("id"), addon.get("version")) != (aid, original):
            raise ValueError(f"Expected {aid} {original}")
        patchfile = HERE / "patches" / patch
        subprocess.run(["git", "apply", "--check", str(patchfile)], cwd=root, check=True)
        subprocess.run(["git", "apply", str(patchfile)], cwd=root, check=True)
        if variant in ("icu", "martian"):
            compat = HERE / "patches" / f"arctic-{variant}-skininfo.patch"
            subprocess.run(["git", "apply", "--check", str(compat)], cwd=root, check=True)
            subprocess.run(["git", "apply", str(compat)], cwd=root, check=True)
        menu = HERE / "patches" / f"{variant}-menu.patch"
        subprocess.run(["git", "apply", "--check", str(menu)], cwd=root, check=True)
        subprocess.run(["git", "apply", str(menu)], cwd=root, check=True)
        addon = ET.parse(root / "addon.xml").getroot()
        if (addon.get("id"), addon.get("version")) != (aid, version):
            raise ValueError("Unexpected addon metadata after patch")
        for path in root.glob("*/Includes_HadesOSD.xml"):
            ET.parse(path)
        # Keep the original assets and licenses intact; no remote code execution.
        with zipfile.ZipFile(target, "x", zipfile.ZIP_DEFLATED, compresslevel=5) as z:
            for path in sorted(root.rglob("*")):
                if path.is_file():
                    z.write(path, PurePosixPath(aid) / path.relative_to(root).as_posix())
    with zipfile.ZipFile(target) as z:
        if z.testzip() is not None:
            raise ValueError("Damaged output ZIP")
    return target

def main():
    parser = argparse.ArgumentParser(description="Build Aeon MQ9 Hades from your original local archive")
    parser.add_argument("archive", type=Path)
    parser.add_argument("--out", type=Path, default=Path("dist"))
    args = parser.parse_args()
    print(package("aeon", args.archive, args.out))

if __name__ == "__main__":
    main()
