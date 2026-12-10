init python:
    import os
    import shutil

    def get_active_save_dir():
        # Nutzt config.savedir, falls gesetzt, sonst Ren'Pys Standard-Save-Verzeichnis
        if getattr(config, "savedir", None):
            return config.savedir
        return config.save_directory

    def get_story_backup_dir():
        return os.path.join(get_active_save_dir(), "backup_story")

    def backup_story_saves(include_persistent=True):
        src_dir = get_active_save_dir()
        dst_dir = get_story_backup_dir()
        if not src_dir or not os.path.exists(src_dir):
            return 0

        os.makedirs(dst_dir, exist_ok=True)
        count = 0

        for fname in os.listdir(src_dir):
            src_path = os.path.join(src_dir, fname)
            if os.path.isfile(src_path):
                if (fname.endswith(".save") and not fname.startswith("_")) or (
                    include_persistent and fname == "persistent"
                ):
                    shutil.copy2(src_path, os.path.join(dst_dir, fname))
                    count += 1
        return count

    def delete_story_saves(do_backup_first=True):
        if do_backup_first:
            backup_story_saves(include_persistent=True)

        deleted = 0
        # Löscht alle von Ren'Py erkannten Save-Slots sauber über Ren'Py selbst
        for entry in renpy.list_saved_games(regexp=r".*"):
            slotname = entry[0]
            renpy.unlink_save(slotname)
            deleted += 1

        # Falls noch nicht-interne .save-Dateien im Ordner liegen, diese ebenfalls entfernen
        src_dir = get_active_save_dir()
        if src_dir and os.path.exists(src_dir):
            for fname in os.listdir(src_dir):
                if fname.endswith(".save") and not fname.startswith("_"):
                    fpath = os.path.join(src_dir, fname)
                    if os.path.exists(fpath):
                        os.remove(fpath)
                        deleted += 1

        return deleted


    def restore_story_saves():
        src_dir = get_story_backup_dir()
        dst_dir = get_active_save_dir()
        if not src_dir or not os.path.exists(src_dir):
            return False

        os.makedirs(dst_dir, exist_ok=True)
        restored = False
        for fname in os.listdir(src_dir):
            src_path = os.path.join(src_dir, fname)
            if os.path.isfile(src_path):
                shutil.copy2(src_path, os.path.join(dst_dir, fname))
                restored = True

        return restored


