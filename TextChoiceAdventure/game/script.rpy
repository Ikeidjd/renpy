define quick_fade = Fade(0.25, 0, 0.25)

transform key_transform:
    xalign 0.5
    yalign 0.69

label start:
    scene bg start

    "You wake up in an unfamiliar place."
    "It doesn't seem particularly strange at first glance; you just haven't seen it before."

    menu:
        "What do you do?"

        "Explore":
            jump explore

        "Wait for something to happen":
            jump wait

label explore:
    # I made a background of a field before seeing it was meant to be a city ._.xd
    # Guess it's a field now

    "You start exploring."
    # "The place is a city and it seems to be abandoned."

    show obj mysterious at key_transform
    with quick_fade

    "You find something on the floor."

    menu:
        "Do you want to check what it is?"

        "Check it":
            jump explore_checkFloor

        "Keep exploring":
            jump explore_keepExploring

label explore_checkFloor:
    hide obj mysterious
    show obj key at key_transform
    with quick_fade

    "The mysterious object is a key."
    "You keep it."

    hide obj key
    show obj door at key_transform
    with quick_fade

    "You keep exploring and find a door."
    "Not a building; just a door on its own."

    menu:
        "Do you try to open it with the key?"

        "Yes":
            jump explore_checkFloor_openDoor

        "No":
            jump explore_checkFloor_noOpenDoor

label explore_checkFloor_openDoor:
    play sound door_open
    show obj door open
    with quick_fade

    "Opening the door leads you to a seemingly normal room."

    menu:
        "Should you enter the room?"

        "Yes":
            jump explore_checkFloor_openDoor_enterHouse

        "No":
            jump explore_checkFloor_openDoor_noEnterHouse

label explore_checkFloor_openDoor_enterHouse:
    scene bg room
    show badguy shadow
    with quick_fade

    "The room is weird."
    "It looks like it's an incomplete part of a videogame."
    "There's also something hiding in the darkness."

    "??" "You weren't meant to see that."
    "It kills you."

    "Bad ending 1: You know too much."
    return

label explore_checkFloor_openDoor_noEnterHouse:
    "You decide not to enter the room."

    scene bg start
    show necoconeco normal at key_transform
    with quick_fade

    "You keep exploring and find a weird-looking creature."
    "It hasn't seen you... yet."

    menu:
        "What should you do?"

        "Intimidate the creature":
            jump explore_checkFloor_openDoor_noEnterHouse_intimidateCreature

        "Leave without it seeing you":
            jump explore_checkFloor_openDoor_noEnterHouse_leaveCreature

label explore_checkFloor_openDoor_noEnterHouse_intimidateCreature:
    show necoconeco angry at key_transform

    "The creature notices you \"intimidating\" it."
    "Visibly annoyed, it kills you."
    "That's what it thinks, because you're actually alive."

    scene bg start
    with quick_fade

    "In reality, you just faint and wake up in a place you've never seen before."
    "It doesn't seem particularly strange at first glance; you just haven't seen it before."
    "What do you do?"

    "Bad ending 2: The loop."
    return

label explore_checkFloor_openDoor_noEnterHouse_leaveCreature:
    scene bg start
    show obj wall at key_transform
    with quick_fade

    "You leave."

    menu:
        "What do you do now?"

        "Run into a wall":
            jump explore_checkFloor_openDoor_noEnterHouse_leaveCreature_intoWall

        "Give up and try to live here":
            jump explore_checkFloor_openDoor_noEnterHouse_leaveCreature_giveUp

label explore_checkFloor_openDoor_noEnterHouse_leaveCreature_intoWall:
    show obj wall:
        ease 0.75 zoom 8.0

    pause 0.25
    play sound wall_crash

    "You run into a wall."
    "It isn't solid."

    scene bg goodending
    with quick_fade

    "You escape and wake up in your bed."
    "Was it a dream?"

    scene bg badguylair
    show badguy normal
    with quick_fade

    "??" "He managed to escape."
    "??" "Impressive."
    "??" "Not many would risk their life by running into a wall for no reason, after all."
    "??" "I'll let him free."
    "??" "For now...."

    "Doesn't-matter ending: \"Let's just forget that, shall we?\""
    return

label explore_checkFloor_openDoor_noEnterHouse_leaveCreature_giveUp:
    "You give up."
    "He isn't happy."
    "You were very close to escape yet you gave up."
    "He'd rather kill you than watch you not being entertaining for him."

    "He teleports behind you."
    "??" "We do a little bit of trolling\"."
    "He kills you."

    "Bad ending 3: Too boring."
    return

label explore_checkFloor_noOpenDoor:
    "INCOMPLETE"
    return

label explore_keepExploring:
    "INCOMPLETE"
    return

label wait:
    "INCOMPLETE"
    return
