# -*- coding: utf-8 -*-
import os
import xml.etree.ElementTree as ET
import xbmc
import xbmcgui
import xbmcvfs

OLD_SKIN_ID = "skin.eminence.2"
NEW_SKIN_ID = "skin.eminence.tng"
FLAG_SETTING = "tng.migration_checked"


def log(msg, level=xbmc.LOGINFO):
    xbmc.log(f"[{NEW_SKIN_ID}.migrate] {msg}", level)


def escape_param(value):
    return value.replace("\\", "\\\\").replace('"', '\\"')


def migrate_skin_settings(src_xml):
    count = 0
    try:
        tree = ET.parse(src_xml)
        root = tree.getroot()
    except Exception as exc:
        log(f"Failed to parse {src_xml}: {exc}", xbmc.LOGERROR)
        return 0

    for setting in root.findall("setting"):
        sid = (setting.attrib.get("id") or "").strip()
        stype = (setting.attrib.get("type") or "").strip().lower()
        val = (setting.text or "").strip()
        if not sid or sid == FLAG_SETTING:
            continue

        if stype == "bool":
            if val.lower() == "true":
                xbmc.executebuiltin(f"Skin.SetBool({sid})")
                count += 1
            else:
                xbmc.executebuiltin(f"Skin.Reset({sid})")
        elif stype == "string" and val:
            safe_val = val.replace(OLD_SKIN_ID, NEW_SKIN_ID)
            xbmc.executebuiltin(f'Skin.SetString({sid},"{escape_param(safe_val)}")')
            count += 1

    return count


def migrate_skinshortcuts(shortcuts_dir):
    copied = 0
    for suffix in (".properties", ".userdata.json"):
        src = os.path.join(shortcuts_dir, f"{OLD_SKIN_ID}{suffix}")
        dst = os.path.join(shortcuts_dir, f"{NEW_SKIN_ID}{suffix}")
        if not os.path.isfile(src):
            continue
        try:
            with open(src, "r", encoding="utf-8", errors="replace") as fh:
                content = fh.read()
            content = content.replace(OLD_SKIN_ID, NEW_SKIN_ID)
            with open(dst, "w", encoding="utf-8") as fh:
                fh.write(content)
            copied += 1
        except Exception as exc:
            log(f"Failed to copy {src} -> {dst}: {exc}", xbmc.LOGERROR)
    return copied


def main():
    # Always mark checked first so a cancel/error won't loop on every Home visit
    xbmc.executebuiltin(f"Skin.SetBool({FLAG_SETTING})")

    addon_data = xbmcvfs.translatePath("special://masterprofile/addon_data/")
    old_settings = os.path.join(addon_data, OLD_SKIN_ID, "settings.xml")
    shortcuts_dir = os.path.join(addon_data, "script.skinshortcuts")
    old_props = os.path.join(shortcuts_dir, f"{OLD_SKIN_ID}.properties")

    has_old_settings = os.path.isfile(old_settings)
    has_old_shortcuts = os.path.isfile(old_props)

    if not has_old_settings and not has_old_shortcuts:
        log("No previous skin.eminence.2 settings found; skipping migration.")
        return

    confirmed = xbmcgui.Dialog().yesno(
        "Eminence TNG – Einstellungen übernehmen?",
        "Es wurden vorhandene Einstellungen von 'Eminence 2' (skin.eminence.2) gefunden.\n\n"
        "Möchtest du deine bisherigen Skin-Einstellungen und Menü-Eigenschaften (Skinshortcuts) übernehmen?",
        nolabel="Nein, neu starten",
        yeslabel="Ja, übernehmen",
    )
    if not confirmed:
        log("User declined migration from skin.eminence.2.")
        return

    migrated_settings = migrate_skin_settings(old_settings) if has_old_settings else 0
    migrated_shortcuts = migrate_skinshortcuts(shortcuts_dir) if has_old_shortcuts else 0

    log(f"Migrated {migrated_settings} skin settings and {migrated_shortcuts} skinshortcuts files.")

    if migrated_shortcuts > 0:
        xbmc.executebuiltin("RunScript(script.skinshortcuts,type=buildxml)")

    xbmcgui.Dialog().notification(
        "Eminence TNG",
        f"Einstellungen übernommen ({migrated_settings} Optionen)",
        xbmcgui.NOTIFICATION_INFO,
        4000,
    )
    xbmc.sleep(500)
    xbmc.executebuiltin("ReloadSkin()")


if __name__ == "__main__":
    main()
