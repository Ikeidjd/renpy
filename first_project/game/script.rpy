define n = Character("nussbaum", color="#ffcccc")

transform holy_dodge:
    xalign 0.75
    yalign 0.25

define fast_dissolve = Dissolve(0.25)

label start:
    python:
        name = renpy.input("WHAT IS YOUR NAME?", length=8)
        name = name.strip() or "The secret name with more than 8 characters. WOW!!!!"

    define player = Character("[name]")

    scene bg store
    with fast_dissolve

    show nussbaum thinking at truecenter

    player "bro it so dark dude"
    n "yo careful bro le grues and such"

    show nussbaum thinking at holy_dodge

    n "heh dodged ya grues"

    hide nussbaum
    n "oh noes le grues got moi"

    menu:
        "wat 2 do?"

        "Show Your Respect":
            jump el_respetirijillo

        "l bozo":
            jump l_bozo

    label el_respetirijillo:
        $ respectful = True
        player "This is an utmost tragic day and there is nothing more than sadness and grief in my heart."
        jump death_response_end

    label l_bozo:
        $ respectful = False
        player "noooo u ded asl"
        player "l bozo"
        jump death_response_end

    label death_response_end:
        "THE END"
        if respectful:
            "Ending 1: top 10 respect moments."
        else:
            "Ending 2: yo speed im watching yo stream why u trying not to laugh bruh"
