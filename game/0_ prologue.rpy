screen hexeraum:
    imagebutton:
        xpos 250
        ypos 620
        idle "spellbook_idle"
        hover "spellbook_hover"
        action Return("spellbook")

    imagebutton:
        xpos 500
        ypos 400
        idle "portion_idle"
        hover "portion_hover"
        action Return ("portion")

    imagebutton:
        xpos 100
        ypos 100
        idle "notes_idle"
        hover "notes_hover"
        action Return ("notes")
    
    imagebutton:
        xpos 780
        ypos 700
        idle "witchdoor_idle"
        hover "witchdoor_hover"
        action Return ("witchdoor")

label prolouge_intro:
    $ renpy.movie_cutscene("video/intro.mp4")
    jump prolouge_room_dialog

label prolouge_room_dialog:
    u "Wow, so viele Kram, die ich nie gesehen habe, sicherlich kann nicht schaden sich hier anzuschauen wenn ich mal hier bin."
    u "Solange ich nichts kaputt mache, würde dier Besitzer Verständnis zeigen ... hoffe ich."

label prolouge_room_things:
    call screen hexeraum
    if _return == "spellbook":
        v "{glitch=600.0}Hallöchen!{/glitch}"
        jump prolouge_room_things
    elif _return == "portion":
        u "Hm ... Es leuchtet wortwörtlich. Ich wundere mich, wie die bitte riechen?"
        u "UGH! Das Zeug riecht zu intensiv ... Ich denke muss mich gleich übergeben! Schnell zu-"
        jump prolouge_room_things
    elif _return == "witchdoor":
        menu:
            u "Soll ich einfach den nächsten Raum betreten?"

            "Raum betreten":
                "Ganz Sicher? Es gibt aber kein Zurück mehr."
                menu:
                    "Ja":
                        u "Solange ich hier alleine bin, schadet es nicht kurz reinzublicken ... oder?"
                        u "Hm ..."
                        jump slaughter_room
                    "Nein":
                        jump prolouge_room_things
    elif _return == "notes":
        u "Whups...bin mit mein nassen Stiefel drüber gegangen ... Och je, das wollte ich nicht! Soll ich die Blätter verstecken? ... Ich packe es einfach ein."
        "Du packst \"Notizen?\" ein!"
        $add_item("notes")


label slaughter_room:
    u "Hey jemand da?! Man sieht kaum was ... warte war nicht in der Nähe eine Öllampe?"
    u "So man sieht jetzt viel besser-"
    u "{sc=30}AAAAAHHHH!{/sc}"
    jump test_save_management




    

