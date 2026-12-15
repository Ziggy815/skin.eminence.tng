# Eminence TNG (`skin.eminence.tng`)

**Eminence: The Next Generation** – a clean, minimalist, and modern skin for **Kodi 22 „Piers“** with a strong focus on Live TV / PVR usability.

> **Attribution:** This repository is an independent **fork** of the original **[skin.eminence.2](https://github.com/jurialmunkey/skin.eminence.2)** by **[jurialmunkey](https://github.com/jurialmunkey)**, extensively modernized and extended for **Kodi 22 (Piers)** (`xbmc.gui` 5.18.0).

---

## Key Features & Enhancements

* **Full Kodi 22 „Piers“ Compatibility:**
  * Targets `xbmc.gui` `5.18.0` with deprecated InfoBools and legacy functions cleaned up.
  * Native support for Kodi 21+/22 Video Versions, Extras (`DialogVideoManager.xml`), Color Picker (`DialogColorPicker.xml`), and RetroPlayer / Game OSD.
* **Enhanced PVR / Live TV Experience:**
  * **Redesigned OSD Channel Guide (`DialogPVRChannelGuide.xml`):** Wide `1230 px` panel with full program titles, start–end times, season/episode labels, channel logo, LIVE/REC/TIMER badges, and dynamic day-boundary highlighting.
  * **Centered Channel Number Input (`DialogSeekBar.xml`):** Clean centered overlay displaying `PVR.ChannelNumberInput` while zapping by channel number.
  * **Direct TMDb Info from PVR EPG:** Built-in *„TMDb Info“* button in `DialogPVRInfo.xml` integrating with **[script.eminence.tng.tvdata](https://github.com/Ziggy815/script.eminence.tng.tvdata)** (clean video info view without cluttering library buttons).
  * **Upcoming Broadcasts & Redesigned PVR Channel Views:** Integrated `pvr_upcoming.py` helper and clean channel/EPG layouts.
* **First-Run Migration from `skin.eminence.2`:**
  * On first launch, if existing `skin.eminence.2` settings or `script.skinshortcuts` properties are detected, Eminence TNG offers a one-click dialog to import them automatically.
* **Continuous Integration:** Automated XML syntax validation (`tests/validate_xml.py`).

For the full Kodi 22 migration history, see [**CHANGELOG_KODI22.md**](CHANGELOG_KODI22.md).

---

## Dependencies & Recommended Addons

* **Required:**
  * `script.skinshortcuts`
  * `script.image.resource.select`
  * `resource.images.weathericons.white`
* **Optional / Recommended:**
  * [`script.eminence.tng.tvdata`](https://github.com/Ziggy815/script.eminence.tng.tvdata) – full TMDb movie/TV/episode & guest-star info directly from PVR EPG
  * `plugin.program.autocompletion`

---

## Credits & License

* Original skin design and creation by **[jurialmunkey](https://github.com/jurialmunkey)**.
* Kodi 22 modernization, PVR/EPG overhaul, and Eminence TNG maintenance by **[Ziggy815](https://github.com/Ziggy815)**.
* Licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported License (CC BY-NC-SA 3.0)** – see [LICENSE.txt](LICENSE.txt).
