# Du kannst das Skript für Dein Spiel in diese Datei schreiben.

# Unterhalb dieser Zeile kannst Du Bilder definieren, indem Du das Wort "image" verwendest
# z. B. image eileen happy = "eileen_happy.png"

# Erstelle hier Charaktere, die in Deinem Spiel auftauchen werden
define e = Character('Eileen', color="#c8ffc8")
define k = Character(_("Katrin"), color="#ac5c2a")
define ka = Character(_("Admin"), color="#ac5c2a")
define mc = Character(_("Anian"), color="#ac5c2a")
define tmc = Character(_("Alexis"), color="#ac5c2a")
define a = Character(_("Anian"), color="#ac5c2a")
define u = Character(_("???"), color="#ac5c2a")
define v = Character(_("Voracity"), color="#ac5c2a")

# Variabeln
default show_warning = True

screen wakeup_1():
    textbutton "Wacht auf!":
        xalign 0.5
        yalign 0.5
        text_size 45
        text_color "#66e0f5"
        text_hover_color "#d1f5fc"
        action Return("wakeup_1")
screen wakeup_2():
    textbutton "{sc=10}{size=70}{color=#f44336}Wacht auf!{/color}{/size}{/sc}":
        xalign 0.5
        yalign 0.5
        action Return("wakeup_2")
screen rain_forest():
    textbutton "Vorne sparzieren":
        xalign 0.5
        yalign 0.9
        action Return("rain_forest")
screen front_door():
    # Klickbare shovel
    imagebutton:
        xpos 250
        ypos 620
        idle "shovel_idle"
        hover "shovel_hover"
        action Return("shovel")

    # Klickbares window
    imagebutton:
        xpos 780
        ypos 340
        idle "window_idle"
        hover "window_hover"
        action Return("window")

    # Pflicht / Weiter zur Tür
    textbutton "Zur Tür gehen":
        xalign 0.5
        yalign 0.9
        action Return("door")

label splashscreen:
    if show_warning:
        scene black with dissolve
        show text "{size=70}{color=#f44336} Warnung:{/color} \nDieses Spiel enthält düstere Inhalte und Themen \nwie Suizid, Kannibalismus, Tod und weiteren.{/size}" with dissolve
        $ renpy.pause(10)  # Die Warnung wird 5 Sekunden lang angezeigt
        $ show_warning = False  # Die Warnung wird nur einmal angezeigt
    return

# Hier beginnt das Spiel.
label start:
    play music "audio/music/rain_forest.mp3" loop fadeout 1.5 fadein 1.5
    
    u "({sc=2}Brrr ...{/sc}{sc=1} Ist es kalt{/sc} ... Warum ist es so kalt und nass? ... Es riecht nach Regen und Gras.)"

    call screen wakeup_1
    if _return == "wakeup_1":
        u "Ich fühle mich so schläfrig ..."

    call screen wakeup_2
    if _return == "wakeup_2":
        scene forest with Dissolve(1.5)
        u "(Ugh ... Wie lange war ich bewusstlos? Außerdem, wo bin ich? Ein Wald? Ich habe das Gefühl, irgendetwas vergessen zu haben ...)"
        u "(Wie bitte bin ich hierher gekommen? Ich weiß nicht einmal, wie ich hier gelandet bin ...)"

    call screen rain_forest
    if _return == "rain_forest":
        play sound "audio/sound/step_mud.mp3"
        scene dark_forest with fade
        u "(Warum gehe ich überhaupt weiter, als ob ich was finde-)"
        scene light_forest with Dissolve(0.5)
        u "(Licht? In diesem Wald? Vielleicht kann ich nach Hilfe suchen.)"
        u "(Jedenfalls besser, als hier draußen im Regen zu bleiben, bis mir alles abfriert ...)"

    call screen rain_forest
    if _return == "rain_forest":
        play sound "audio/sound/step_mud.mp3"
        scene bg_hütte
        play music "audio/music/rain_forest.mp3" loop fadeout 1.5 fadein 1.5 volume 0.5
        u "(Anscheinend lebt dort jemand? Ich bräuchte wirklich unbedingt Schutz vor dem Regen, bevor ich mich zu Tode erfriere ...)"
        u "(Hoffentlich machen sie mir auf ... so nass und durchgefroren, wie ich gerade bin.)"
        u "(Ich stehe aktuelle vor der Haustür und könnte eventuell mich kurz umschauen.)"


    label front_door_lookaround:

    call screen front_door

    if _return == "shovel":
        u "(Es sieht aus, als wäre sie vorhin benutzt worden. Von hier riecht man die nasse Erde daran.)"
        u "(Mitten in der Nacht ... und bei dem Regen? Wer gräbt denn hier draußen?)"
        jump front_door_lookaround

    elif _return == "window":
        u "(Ugh ... Die Vorhänge sind im Weg. Da kann man ja schlecht reingucken. Was denke ich bitte dabei?)" 
        u "(Was würde der Besitzer dieser Hütte denken, wenn er mich sehen würde. Wie ich gruselig ins window schaue?)"
        jump front_door_lookaround

    elif _return == "door":
        menu:
            u "(Was soll ich jetzt tun?)"

            "Klopfen (Schutz vor dem Regen suchen)":
                play sound "audio/sound/knock-on-door.mp3"
                u "(Seltsam, obwohl das Licht brennt, ist keiner da?)"
                u "(Vielleicht sind sie hinten im Haus oder haben es über den Regen nicht gehört?)"
                play sound "audio/sound/open_wood_door.mp3"
                u "(Huch, die war die ganze Zeit auf?)"
                u "(Naja ... was soll's. Bitte sei mit mir nachsichtig, lieber Hausbesitzer-)"
                play sound "audio/sound/step_wood.mp3"
                jump prolouge_intro
                

            "Nicht Klopfen (Weiter Umschauen)":
                u "Ich schaue kurz mich um{sc=2} ...{/sc}{sc=3} Brr ...{/sc}"
                jump front_door_lookaround
                

    return
