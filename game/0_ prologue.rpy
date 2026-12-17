# Variablen
default empty_tea = False
default empty_cake = False
default start_tea_time = False
default stand_up = True

#Screen
screen witchroom:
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
        action Return("portion")

    imagebutton:
        xpos 100
        ypos 100
        idle "notes_idle"
        hover "notes_hover"
        action Return("notes")
    
    imagebutton:
        xpos 780
        ypos 700
        idle "witchdoor_idle"
        hover "witchdoor_hover"
        action Return("witchdoor")

screen tea_time_meal:
    if not empty_tea:
        imagebutton:
            xpos 100
            ypos 100
            idle "tea_idle"
            hover "tea_hover"
            action Return("tea")

    if not empty_cake:
        imagebutton:
            xpos 200
            ypos 200
            idle "cake_idle"
            hover "cake_hover"
            action Return("cake")
    
    if not start_tea_time:
        textbutton "Tee Zeit beginnen.":
            xalign 0.5
            yalign 0.8
            action Return("start_tea_time")

    if not stand_up:
        textbutton "Aufstehen":
            xalign 0.5
            yalign 0.8
            action Return("stand_up")


label prolouge_intro:
    $ renpy.movie_cutscene("video/intro.mp4")
    jump prolouge_room_dialog

label prolouge_room_dialog:
    u "Wow, so viele Kram, die ich nie gesehen habe, sicherlich kann nicht schaden sich hier anzuschauen wenn ich mal hier bin."
    u "Solange ich nichts kaputt mache, würde dier Besitzer Verständnis zeigen ... hoffe ich."

label prolouge_room_things:
    call screen witchroom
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

label meet_katrin:
    k "Endlich bist du wach? Ich habe eine Menge Frage an dich."
    k "Beruhige dich. Ich kann nicht wieder leisten, dass du wieder umkippst ... Dafür fehlt mir den Geduld."
    u "Wer bist du überhaupt?"
    k "Die gleiche Frage könnte dir stellen, da du mein Haus eingebrochen hast."
    u "Hey! Deine Tür war auf und hab dringend nach Schutz gesucht!"
    k "Du bist ja einer ... Ich bin 100 Prozent sicher, dass ich es abgesperrt habe und außerdem tretet man nicht einfach wildfremden Haus, als würde es dir gehören."
    u "Ja ja, Sorry. Wirklich Sorry von meine Seite, ich war etwas verzweifelt und hatte Angst in Regen zu erfrieren oder auch vielleicht von wilden Tieren angegriffen zu werden."
    k "Na gut. Entschuldigung angenommen. Ich kann dich schlecht weiterhin \"du\" nennen. Was ist dein Name?"
    u "Mein Name? Ich heiße Anian. Wie lautet dein Name?"
    k "Mhm ... Ein interessanter Name. Ich bin Katrin, die Hexe der Völlerei und du befindest sozusagen in mein Territorium. Solange du kein Schwachsinn hier anstellst, bist du sicher. Falls du noch Fragen hast, kannst du sie mir einfach stellen."

default katrin_question_count = 0
label question_katrin:
    menu:
        mc "(Was möchte ich Katrin fragen?)"
        
        "Warum hast du die Tür nicht die Tür abgeschlossen?":
            $ katrin_question_count += 1
            k "Weil ich hier draußen niemanden erwartet habe ..."
            mc "Und was hast du draußen getan?"
            k "Ach, war nur was kurzes. Es ist nichts erwähnungswert."
            mc "Aha, verstehe ... \n(Warum habe ich das Gefühl, dass sie was verheimlicht.)"
            jump question_katrin
        
        "Ich habe keine Fragen mehr.":
            if katrin_question_count == 0:
                k "Gar keine Fragen? Du bist ja seltsam ruhig. Oder du vertraust mich nicht?"
                mc "Kein Kommentar."
                k "Hey! Sei nicht die beleidige Leberwurst. Du bist die Person in meine Haus unerlaubt betreten hast."
                mc "Okay! Okay! Es tut mir wirklich leid!"
                k "Es soll dir leid tun, Eindringling!"
                jump tea_time
            else: 
                k "Ich hoffe, dass du mir endlich vertraust, dass ich dir nicht antue solange du brav verhälst."
                mc "Uhh, etwas. Außerdem ist es nicht meine Absicht dummes anzustellen!"
                k "Was nur etwas?! Egal ..."
                jump tea_time
label tea_time:
    k "Oh, ich sehe gerade, dass es Tee Zeit ist. Warte, ich hole schnell Tee und Gebäck."
    mc "Einen Moment! Ich habe nicht gesagt, dass ich was essen oder trinken will. Auch ich habe dein Haus eingebrochen!"
    k "Naja, ich kann dich schlecht rauskicken. Zweitens du frierst, dafür ist der Tee richtig dafür."
    mc "(Was für eine Logik ...)"
    k "Wie du schaust, denkst du wirklich dummes über mich. Wenn du besser findest, kannst du jetzt verschwinden."
    mc "Ich habe doch nichts gesagt! Ich nehme es erfreut an!"
    k "Mhm, endlich verhälst du mal vernünftigt. Ich komme gleich wieder zurück"
    mc "(Ich weiß nicht so recht ... hätte ich einfach abhauen sollen? Es ist sowieso zu spät dafür.)"
    k "Hier Apfelkuchen und Earl Grey."
    mc "Oh, das sieht köstlich aus!"
    k "Lass es dir gut schmecken!"

label tea_time_prep:
    call screen tea_time_meal
    
    if _return == "tea":
        mc "(Es hat eigenartigen Geruch. So ein Zitrus-Aroma? Ich wundere wie der Geschmack so ist.)"
        jump tea_time_prep
    elif _return == "cake":
        mc "(Wow, es glänzt wortwörtlich. Ich wundere mich, wie sie schnelll es gebacken hat? Oder hat sie es schon davor vorbereitet?)"
        jump tea_time_prep
    elif _return == "start_tea_time":
        $ start_tea_time = True
        mc "()"
        mc "Boah! Habe ich mich erschreckt! Was war das vorhin?!"
        k "Du bleibst hier und bewegst nicht von der Stelle weg! Ich bin kurz weg."
        mc "Warte! Warte! Das geht doch etwas zu schnell! Was hast du bitte vor?!"
        k "Nicht jetzt! Ich erkläre es dir später!"

label tea_time_scared:
    $ stand_up = False
    call screen tea_time_meal
    
    if _return == "tea":
        menu:
            "Trinken":
                $ empty_tea = True
                #play sound "drink"
                mc "... Schmeckt das intensiv. Nicht mein Lieblings Geschmack, aber ist auch nicht furchtbar."
                jump tea_time_scared
            "Nicht Trinken":
                mc "Was wäre, wenn sie doch den Tee vergiftet hat? Ich lasse besser die Finger weg davon ..."
                jump tea_time_scared
    elif _return == "cake":
        menu:
            "Essen":
                $ empty_cake = True
                #play sound "eat"
                mc "Mhm ... Überraschend schmeckt es. Ich habe eher gedacht, dass mehr nach süß schmeckt. Dann habe ich mich wohl geirrt."
                jump tea_time_scared
            "Nicht Essen":
                mc "Ich kann vorstellen, dass jemand Rasierklingen in Kuchen reinsteckt ... oder ich bin paranoid geworden?"
                jump tea_time_scared
    elif _return == "stand_up":
        mc "Ich mache mir langsam Sorgen. Es passiert so vielen Sachen auf einmal."