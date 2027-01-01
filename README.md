# Aeon MQ9 Piers Mod – Hades

Adaptation for LibreELEC Hades / Kodi 22 (Piers), based on the original Aeon MQ9 Piers Mod 1.4.5 by MarcosQui and other upstream contributors.

## Version 1.4.5+hades.2
- Native Hades player information button in the video OSD, inside the original control group.
- Native Dolby Vision output button where the Hades player exposes the choice.
- Original pad navigation, keymaps and playback controls preserved.
- No separate overlay or extra polling service.

The Hades API reference is [upstream Hades skin documentation](https://github.com/hadesdevls/LibreELEC-Hades/blob/main/docs/skins.md).
Dependencies are available from [Hades Repository](https://github.com/VViktorr/Hades-Repository-).
The Hades Native OSD Installer is also available there for the supported unmodified original skin.

## Build a private installable ZIP
This repository contains the complete Hades modification patch, not a mirror of the original skin's third-party assets. Obtain the original 1.4.5 ZIP from your authorized copy, then use Python 3 and Git:

```sh
python build_aeon.py /path/to/skin.aeonmq9.piers.mod-1.4.5.zip
```

The build validates the original add-on ID/version and exact patch applicability, then produces dist/skin.aeonmq9.piers.mod-1.4.5+hades.2.zip. Install that ZIP in Kodi after enabling the dependency repository. The prebuilt private ZIP previously delivered to the owner is also usable.

Original authorship, credits, and licenses are preserved. The original manifest identifies CC BY-SA 4.0 and GPL-2.0; the bundled upstream LICENSE file contains CC BY-SA 3.0 terms. These upstream notices are not replaced. The Hades patch is offered under the corresponding upstream terms. No soundtrack recordings, original compressed textures or font assets are published here.
The installation and actual OSD rendering still need a live Hades test.
