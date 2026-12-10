default inventory = []
default selected_item = None
default inventory_backup = None
default selected_item_backup = None

init python:
    items_data = {
        "notes": {
            "name": "Notizen?",
            "desc": "Unlesbare Notizen, die etwas mit Schlamm befleckt sind.",
            "icon": "Item_notes"
        },
        "pen": {
            "name": "Stift",
            "desc": "Unlesbare Notizen, die etwas mit Schlamm befleckt sind.",
            "icon": "Item_pen"
        },
        "cloth": {
            "name": "Stoff",
            "desc": "Unlesbare Notizen, die etwas mit Schlamm befleckt sind.",
            "icon": "Item_cloth"
        }
    }

    def add_item(item_id):
        if item_id in items_data and item_id not in store.inventory:
            store.inventory.append(item_id)

    def remove_item(item_id):
        if item_id in store.inventory:
            store.inventory.remove(item_id)
            if store.selected_item == item_id:
                store.selected_item = None

    def has_item(item_id):
        return item_id in store.inventory

    # 1. Aktuell gesammelte Items sichern
    def backup_inventory():
        store._inventory_backup = list(store.inventory)
        store._selected_item_backup = store.selected_item
        return len(store._inventory_backup)

    # 2. Alle Items im Inventar löschen (optional vorher sichern)
    def delete_all_items(do_backup_first=True):
        if do_backup_first:
            backup_inventory()

        anzahl = len(store.inventory)
        store.inventory.clear()
        store.selected_item = None
        return anzahl

    # 3. Gesamtes gesichertes Inventar wiederherstellen
    def restore_inventory():
        if store._inventory_backup is None:
            return False

        store.inventory[:] = list(store._inventory_backup)
        store.selected_item = store._selected_item_backup
        return True

    # 4. Nur ein einzelnes Item aus dem Backup wiederherstellen
    def restore_item(item_id):
        if store._inventory_backup is None:
            return False
        if item_id in store._inventory_backup and item_id in items_data:
            if item_id not in store.inventory:
                store.inventory.append(item_id)
            return True
        return False

screen inventory():
    tag menu
    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 30
        ypadding 30
        xsize 800
        ysize 500

        hbox:
            spacing 30

            # Linke Seite: Liste der Items
            vbox:
                spacing 12
                xsize 300
                label _("Inventar")

                if inventory:
                    for item_id in inventory:
                        textbutton items_data[item_id]["name"]:
                            action SetVariable("selected_item", item_id)
                else:
                    text _("Leer")

            # Rechte Seite: Bild + Beschreibung des ausgewählten Items
            vbox:
                spacing 12
                xsize 420

                if selected_item and selected_item in items_data:
                    if items_data[selected_item].get("icon"):
                        add items_data[selected_item]["icon"]:
                            xysize (128, 128)
                    label items_data[selected_item]["name"]
                    text items_data[selected_item]["desc"]
                else:
                    text _("Wähle einen Gegenstand aus, um die Beschreibung zu sehen.")

        textbutton _("Schließen"):
            xalign 0.5
            yalign 1.0
            action Return()
