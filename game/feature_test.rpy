label test_save_management:
    $ ordner = get_active_save_dir()
    $ renpy.notify("Save-Ordner: " + str(ordner))

    $ add_item("notes")
    "Nach add_item: [inventory]"

    $ remove_item("notes")
    "Nach remove_item: [inventory]"


    "Gesichert: [gesichert] Datei(en) | Gelöscht: [geloescht] Spielstand/Spielstände."

    menu:
        "Wie möchtest du weitermachen?"

        "Verlauf jetzt wiederherstellen":
            $ ok = restore_story_saves()
            if ok:
                "Spielstände wurden wiederhergestellt. Du kannst sie jetzt über 'Laden' öffnen."
            else:
                "Kein Backup-Ordner gefunden."

        "Noch warten (erst später wiederherstellen)":
            "Okay, das Backup bleibt unter 'backup_story' erhalten. Rufe später 'restore_story_saves()' auf."
            jump spaeter_wiederherstellen

label spaeter_wiederherstellen:
    "Hier könnte später die Story weitergehen, bevor du wiederherstellst."
    $ ok = restore_story_saves()
    if ok:
        "Gesicherter Verlauf wurde wiederhergestellt."
    else:
        "Kein Backup gefunden."

label test_backup_einzeln_und_alles:
    # 1. Alle Items ins Inventar legen
    $ delete_all_items(do_backup_first=False)
    $ add_item("notes")
    $ add_item("pen")
    $ add_item("cloth")
    "1. Alle Items drin: [inventory]"

    # 2. Zuerst ein einzelnes Item löschen (z. B. "pen")
    $ remove_item("pen")
    "2. Nach remove_item('pen'): [inventory]"

    # 3. Danach alle restlichen Items löschen (mit Backup vorher!)
    $ geloescht_alle = delete_all_items(do_backup_first=True)
    "3. Nach delete_all_items ([geloescht_alle] gelöscht): [inventory]"

    # 4. Backup wiederherstellen und prüfen
    $ ok = restore_inventory()
    if ok:
        "4. Nach restore_inventory() (Backup greift): [inventory]"
    else:
        "4. Backup fehlgeschlagen."
