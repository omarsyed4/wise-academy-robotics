#!/usr/bin/env python3
"""Week 5: My Favourite Moment, the last Scratch class before the break (Fri 11 December).

A reflection, not a game. Each student makes a tiny Scratch movie about their favourite
moment in coding class this term, and it's allowed to be silly. The cat is "you": it says
hello and tells the story, the moment itself pops in (a sprite from their favourite game),
the cat asks the viewer about *their* favourite moment, and space makes the cat dance.
The last part of class is a show and tell: everyone plays three friends' projects and
answers their question.

The example is about Balloon Pop. Students write their own words and pick their own sprite.
Nearly every block is one the class has used: say, go to, start sound, go to random
position, next costume (Balloon Pop), ask and wait, answer, join (Math Cat). New today, and
all easy: hide, wait, show, repeat, turn, change color effect.

Four missions:

    1 Hello      cat, green flag: go to x y, then two say-for-2-seconds: who you are, and your moment
    2 The moment the moment's sprite: hide, wait 4 seconds, show; and when clicked, the trick from its game
    3 Ask        cat, under Mission 1: ask "What was YOUR favourite moment?", then say join "Me too! I loved " answer
    4 Dance      cat: when space key pressed, start sound Meow, repeat 36: turn 10 degrees, change color effect by 5
                 (36 turns of 10 degrees is one whole spin, about a second)

    python3 build.py

writes  My Favourite Moment - Solution.sb3   the example, and a copy at
                                             docs/scratch/favourite-moment/favourite-moment.sb3

There's no Starter: students build it in a blank project from Create.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from scratchkit import *  # noqa: E402,F403  the block helpers read like the Scratch palette

# The cat every new project starts with, Balloon1, and the Chalkboard backdrop, as Scratch's
# library has them (sprites.json and backdrops.json in scratch-gui). Chalkboard is a bitmap
# drawn at double resolution, so its centre is 480, 360 and its bitmapResolution is 2.
CAT_COSTUMES = [("cat-a", "bcf454acf82e4504149f7ffe07081dbc.svg", 48, 50),
                ("cat-b", "0fb9be3e8397c983338cb71dc84d0b25.svg", 46, 53)]
CAT_SOUNDS = [("Meow", "83c36d806dc92327b9e7049a565c6bff.wav", 44100, 37376)]
BALLOON_COSTUMES = [("balloon1-a", "d7974f9e15000c16222f94ee32d8227a.svg", 32, 94),
                    ("balloon1-b", "a2516ac2b8d7a348194908e630387ea9.svg", 31, 94),
                    ("balloon1-c", "63e5aea255610f9fdf0735e1e9a55a5c.svg", 31, 94)]
BALLOON_SOUNDS = [("Pop", "83a9787d4cb6f3b7632b4ddfebf74367.wav", 44100, 1032)]
BACKDROP = ("Chalkboard", "a8a24b5aa717bbef09dbe31368914427.png")

CAT_AT = (-140, -70)
BALLOON_AT = (120, 20)


def build():
    a = Assets()

    board = a.library_costume(BACKDROP[0], BACKDROP[1], 480, 360)
    board["bitmapResolution"] = 2
    stage = new_stage([board])
    cat = new_sprite("Sprite1", [a.library_costume(*c) for c in CAT_COSTUMES],
                     [a.library_sound(*s) for s in CAT_SOUNDS], 1, *CAT_AT)
    balloon = new_sprite("Balloon1", [a.library_costume(*c) for c in BALLOON_COSTUMES],
                         [a.library_sound(*s) for s in BALLOON_SOUNDS], 2, *BALLOON_AT, visible=False)
    stage["comments"]["note"] = note("EXAMPLE. The cat tells the story (Missions 1, 3 and 4). "
                                     "The balloon is the favourite moment (Mission 2).", 20, 20)
    cat["comments"]["note"] = note("EXAMPLE. Students write their own words in the say and ask blocks.", 20, 20)
    balloon["comments"]["note"] = note("EXAMPLE. Students pick a sprite from their own favourite game.", 20, 20)

    emit(cat["blocks"], [
        when_flag(),
        go_to_xy(*CAT_AT),                                         # Mission 1 · Hello
        say_for("Hi! I'm the cat from coding class.", 2),
        say_for("My favourite moment? Popping balloons!", 2),
        ask_and_wait("What was YOUR favourite moment?"),           # Mission 3 · Ask
        say_for(join("Me too! I loved ", answer()), 3),
    ], x=20, y=160)

    emit(cat["blocks"], [
        when_key("space"),                                         # Mission 4 · Dance
        play("Meow"),
        repeat(36, turn_right(10), change_effect("COLOR", 5)),
    ], x=20, y=440)

    emit(balloon["blocks"], [
        when_flag(),                                               # Mission 2 · The moment
        go_to_xy(*BALLOON_AT),
        hide(),
        wait(4),
        show(),
    ], x=20, y=160)

    emit(balloon["blocks"], [
        when_clicked(),                                            # Mission 2 · its trick
        play("Pop"),
        next_costume(),
        go_to_random(),
    ], x=20, y=400)

    return package([stage, cat, balloon], a, monitors=[])


if __name__ == "__main__":
    out = HERE / "My Favourite Moment - Solution.sb3"
    out.write_bytes(build())
    print(f"wrote {out.name}  ({out.stat().st_size // 1024} KB)")
    site = WEBSITE / "favourite-moment"
    site.mkdir(parents=True, exist_ok=True)
    (site / "favourite-moment.sb3").write_bytes(out.read_bytes())
    print("copied it to docs/scratch/favourite-moment/favourite-moment.sb3")
