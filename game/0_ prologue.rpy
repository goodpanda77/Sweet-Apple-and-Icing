screen hexeraum:
    imagebutton:
        xpos 250
        ypos 620
        idle "Zauberbuch_idle"
        hover "Zauberbuch_hover"
        action Return("zauberbuch")

    imagebutton:
        xpos 500
        ypos 400
        idle "Trank_idle"
        hover "Trank_hover"
        action Return ("trank")
    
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
    if _return == "zauberbuch":
        v "{glitch=600.0}Hallöchen!{/glitch}"
        jump prolouge_room_things
    elif _return == "trank":
        u "Hm ... Es leuchtet wortwörtlich. Ich wundere mich, wie die bitte riechen?"
        u "UGH! Das Zeug riecht zu intensiv ... Ich denke muss mich gleich übergeben! Schnell zu-"
        jump prolouge_room_things
    

