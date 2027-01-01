# Aeon MQ9 Piers Mod – Hades

Adaptation for LibreELEC Hades / Kodi 22 (Piers), based on the original Aeon MQ9 Piers Mod 1.4.5 by MarcosQui and other upstream contributors.

## Version 1.4.5+hades.5
- One native right-hand Hades icon, using the existing Aeon OSD template.
- Hades functions in the active skin's standard selection dialog, via Hades Native OSD 1.2.1.
- Optional original Hades PPI Window; no additional controller mapping.
- Install or update the OSD directly from the add-on in Hades Repository, or build the full skin from your supplied source archive.

## Updated dependencies
- Metadata Editor 3.0.3 replaces Library Editor in the context menu and both video info layouts, using explicit database ID and item type.
- Metadata and Artwork module 1.30.7, Disc Art Maker 1.5.3, Skin Helper Service 1.30.2.
- Artwork Helper remains required for multiimage routes. Skin Helper Service remains necessary for legacy properties; modern Skin Info Service is not a drop-in replacement.
- The Hades Repository 1.3.6 offers Hades – Aeon MQ9 Dependencies 1.1.0, which installs dependencies and can patch known existing .2/.3/.4 skins with a backup after Native OSD 1.2.1 is applied.

## Build a private installable ZIP
This repository contains the complete Hades modification patch, not a mirror of the original skin's third-party assets. Obtain the original 1.4.5 ZIP from your authorized copy, then use Python 3 and Git:

```sh
python build_aeon.py /path/to/skin.aeonmq9.piers.mod-1.4.5.zip
```

The build validates the original add-on ID/version and exact patch applicability, then produces dist/skin.aeonmq9.piers.mod-1.4.5+hades.5.zip. Install that ZIP in Kodi after enabling the dependency repository. The prebuilt private ZIP previously delivered to the owner is also usable.

Original authorship, credits, and licenses are preserved. The original manifest identifies CC BY-SA 4.0 and GPL-2.0; the bundled upstream LICENSE file contains CC BY-SA 3.0 terms. These upstream notices are not replaced. The Hades patch is offered under the corresponding upstream terms. No soundtrack recordings, original compressed textures or font assets are published here.
The installation and actual OSD rendering still need a live Hades test.
