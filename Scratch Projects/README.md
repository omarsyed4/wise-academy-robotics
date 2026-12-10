# Weekly Scratch projects

One project a week, kept simple: two or three sprites, about four missions, and one example script students can copy from.

**Build from Scratch's own library.** Use sprites, sounds and backdrops students can pick with Choose a Sprite and Choose a Backdrop, and don't make the game depend on the backdrop. Students should be able to build it in a blank project with nothing downloaded. Week 2's first version, Deep Sea Maze, was a maze whose walls were a custom backdrop, and Omar turned it down for exactly that reason. It's in Git history (commit f9d4eb8) if it's ever wanted.

Students follow the **Scratch** tab on the team website (https://omarsyed4.github.io/wise-academy-robotics/#scratch). Since week 3 it shows **only the current week**: the finished game to play, the Set up steps, and what each sprite does. Students don't see the code while they build. The slides for the TV are linked from the tab, and since Math Cat **the last slides are the finished code**: the whole game on one slide, then each part up close, big enough for the back of the room. The teacher puts them on the TV for the last 10 minutes and goes through them with the class.

| Week | Project | What it teaches |
|---|---|---|
| 01 | Firefly Catcher | when-key-pressed, forever, if touching, random positions, a Score variable |
| 02 | Shark Chase | if key pressed inside a forever, point towards, go to random position, a variable as a block's number (`move (Score) steps`), a countdown on the Stage. All library sprites (Fish, Shark, Starfish) |
| 03 | Math Cat | A test of the **Operators** blocks, built alone in an hour from Create. The cat asks sums: pick random, join inside a join, + and =, not, * inside -, and >. New from Sensing: ask and wait, answer. Only the cat every new project starts with, and three variables (Score, A, B) |
| 04 | Balloon Pop | Much simpler on purpose, taught first with a Clicks, Sounds and Looks deck: **when this sprite clicked**, start sound, go to random position, a Score variable, next costume, change size. One library sprite (Balloon1), two scripts, seven blocks |
| 05 | My Favourite Moment | The last class before the break, a reflection: a short, silly movie about each student's favourite moment in class, then a show and tell. say, ask and answer, join, **hide, wait, show**, **repeat**, **turn**, change color effect. The cat and one library sprite of their choice |

## What's in each week's folder

- **`<Title> - Starter.sb3`** is what students open. It has the art, sounds and sprites, plus one example script. Each sprite has a yellow note with its missions written out block by block, and the Stage's note lists the order to do them in. "Done? Try these" ideas go at the bottom of the last note.
- **`<Title> - Solution.sb3`** is the answer key: the finished game with the missions only. Leave the try-these ideas out. Week 2's first Solution had them built in (a second script, an Operators sum), and Omar found it "way too complex".
- **`build.py`** generates both files. For the website it also copies the Starter to `docs/scratch/<slug>.sb3`. A week with its own art (`pieces=True`, like week 1) is also split into `docs/scratch/<slug>/backdrop.svg` and one `.sprite3` per sprite, so students can use Upload Backdrop and Upload Sprite. Change it and rerun it instead of editing the `.sb3` files by hand. Rebuilds are byte-identical, so Git only shows real changes.
- **`art.py`**, when there is one, holds that week's own pictures and sounds. Library sprites don't need one. `Assets.library_costume()` and `library_sound()` take the file names from Scratch's library (scratch-gui's `sprites.json` and `backdrops.json`), download them once into `.library/` (not in Git), and pack them into the `.sb3`.

```bash
python3 "Scratch Projects/01 Firefly Catcher/build.py"
```

`scratchkit.py` holds what every week shares: the block helpers (named after the Scratch palette), sound synthesis, notes that size themselves to their text, sprites and packaging.

To add a new week to the website: run its `build.py`, then package the Solution as a playable page with `@turbowarp/packager` and save it as `docs/scratch/<slug>/play.html`. Replace the Scratch tab in `docs/index.html` with the new week (older weeks stay in Git history). Put the code for each sprite, as `<pre class="blocks">` scratchblocks text, in `admin/coaches.html`, then run `node scripts/build-coaches.mjs`. The Coaches tab draws the blocks after it unlocks.

Week 1 also has a `Full version/` folder with a harder game built from the same art. It has a 30-second timer, a bat to dodge and a TIME'S UP banner, and takes students about an hour. Use it as a follow-up week if the class is ready.

## Week 3: Math Cat

Week 3 was first **Space Dodge** (fly a rocket, grab stars, dodge a bouncing planet, 30-second countdown). Omar turned it down the night before: it was the same lesson as Shark Chase. He asked for a new test of the Operators section instead, and kept the format: the game to play, Set up, what each part does, and slides for the TV. Space Dodge's files are in Git history (commit e82a01b).

- `build.py` writes `Math Cat - Solution.sb3` and copies it to `docs/scratch/math-cat/math-cat.sb3`, the "finished game" download for the teacher. There's no Starter: it's a test, built from Create.
- `slides.html` is the Math Cat TV deck. `node "Scratch Projects/03 Math Cat/render.js"` prints it to `docs/scratch/math-cat/slides.pdf`, and the lesson deck below to `lesson.pdf` (Playwright). Slides 3 to 5 are the missions with the blocks each one needs, slides 6 to 9 are the finished code, and the code slide sizes the script to fill its box.
- `game.png` is the title slide's picture, taken from the packaged game.
- `lesson.html` is a second, shorter TV deck, **Asking and Operators**, taught for the first 15 minutes, before Math Cat. Before the 13 November class, Omar said the class understands moving sprites but not asking or the Operators blocks. It covers ask and wait, answer, the round and pointy green blocks, the math blocks, pick random, join, = > not, and ask-then-check, with two Try its (say your name; a one-question quiz, 3 + 4). Its last slide shows how that quiz becomes Math Cat. `render.js` prints it to `docs/scratch/math-cat/lesson.pdf` alongside the Math Cat slides. `cat.svg` is the default cat, taken from the `.sb3`, for the drawn stage.
- Math Cat was planned for 6 November but not taught that day, so it runs on 13 November instead. The tracking sheet for the class is page 2 of `docs/print/2026-11-13-tracking.pdf`.

## Week 4: Balloon Pop

On 19 November Omar asked for a lesson "way simpler than last week's", then for it to run "the same way as the last one with the slide deck and everything". So the game is much smaller than Math Cat (four missions, seven blocks, one library sprite), and the lesson has Math Cat's shape: a teaching deck first, students build alone from the mission slides, and the finished code on the last slides.

- `build.py` writes `Balloon Pop - Solution.sb3` and copies it to `docs/scratch/balloon-pop/balloon-pop.sb3`. No Starter: students build it from Create, delete the cat and pick **Balloon1** from Choose a Sprite. Balloon1 already has three colours (blue, yellow, purple) and the Pop sound. Blue Sky is the backdrop, and it's optional.
- `lesson.html` is the teaching deck, **Clicks, Sounds and Looks**, 15 minutes before the game: when this sprite clicked, start sound, next costume, set and change size, and a Score recap. Its two Try its are on the cat (click it to meow and jump; click it to change costume and shrink). Its last slide maps each block to Balloon Pop. `cat-a.svg`, `cat-b.svg` and the three `balloon-*.svg` files are the library costumes, for the drawn slides.
- `slides.html` is the Balloon Pop deck: title, Set up (delete the cat, add Balloon1, make Score), Missions 1 and 2, Missions 3 and 4 with try-these, then **slides 5 to 7 the finished code** (the whole game, then each part up close) and Save.
- `node "Scratch Projects/04 Balloon Pop/render.js"` prints both decks to `docs/scratch/balloon-pop/lesson.pdf` and `slides.pdf`. `game.png` is the title slide's picture, taken from the packaged game.
- The tracking sheet for the class is page 3 of `docs/print/2026-11-20-tracking.pdf`.
- `change size by -5`: ten pops leave the balloon at half size. Scratch won't shrink a sprite below a few pixels, and the green flag's `set size to 100 %` puts it back.

## Week 5: My Favourite Moment

On 10 December Omar asked for "something small in Scratch to sum up their favourite moment in class, something reflective. It can be silly." The younger classes had already filled in the paper feedback slips, so this is the Scratch half of the end of term, for Friday 11 December, the last class before the break.

- It's a movie, not a game. The cat is the student: it says hello and tells their favourite moment (Mission 1), a sprite from their favourite game hides, waits 4 seconds and pops in, with a click trick (Mission 2), the cat asks the viewer "What was YOUR favourite moment?" and answers with join (Mission 3), and space makes it spin (Mission 4: repeat 36, turn 10 degrees, change color effect by 5, about a second).
- The last 15 minutes are a show and tell, on slide 6: everyone plays three friends' movies and answers their question, then volunteers show theirs on the TV. That's the reflective part, so the teacher starts it on time.
- `build.py` writes `My Favourite Moment - Solution.sb3`, the example (about Balloon Pop, on the **Chalkboard** backdrop), and copies it to `docs/scratch/favourite-moment/favourite-moment.sb3`. No Starter: students start from Create.
- `slides.html` is the TV deck; `node "Scratch Projects/05 My Favourite Moment/render.js"` prints it to `docs/scratch/favourite-moment/slides.pdf`. Set `CHROMIUM` to a Chromium path if Playwright's own browser isn't installed. `game.png` is the title slide's picture, taken from the packaged example.
- Chalkboard is a bitmap backdrop at double resolution, so `build.py` sets its `bitmapResolution` to 2. `scratchkit.py` gained `turn_right()` and `clear_effects()`.
- The red stop sign clears graphic effects, so a cat left a funny colour by the dance resets on stop.

## Things learned building week 1

- The first version (six missions, four sprites, broadcasts) was too much. Aim for something a beginner finishes in about half an hour, with extras for fast students.
- Scratch notes don't grow, and students won't scroll inside one. `note()` sizes itself from its text and leaves room for Chromebook fonts.
- Scratch 3 calls the block **start sound**, not "play sound". Use the exact block names in the notes.
- `touching edge?` is easier for students than `y position < -170`. Start falling sprites low enough that they aren't already touching the top edge (y: 150 for a 44-unit-tall sprite).

## Things learned building week 2

- The first cut had five missions, a countdown, sounds, and `set size` and `set rotation style` blocks in every script. Omar said "way too complex". The simpler version was four missions of five to seven blocks each, with the extras as try-these ideas in words, not block pictures. Omar then asked for the timer back and "the most minimal" way to speed the shark up, which became Missions 5 and 6: drop Score into `move 2 steps`, and the Stage countdown. The shark sits still until the first starfish, which reads as a feature. On a restart it takes one step at the old score before the Starfish resets it, too small to notice.
- Library sprites are big (the Shark is 290 wide). Set up has students type 50 in each sprite's Size box instead of adding a `set size` block. On the website, say which library sprite to pick by its exact name: **Shark**, not Shark 2.
- Library sprites rotate all around by default, so a shark that points towards something on its left swims upside down. The fix is a tip on the website (Direction box → Left/Right), not a block. `build.py` sets it on the sprite for the Starter and Solution.
- Put a game-over check inside the moving sprite's own forever loop. If a sound goes before `stop all`, it has to be `play sound until done`, because `stop all` cuts sounds off.
- Sprites with no `go to` in their scripts can land somewhere else when uploaded into a blank project, so every sprite that matters to the game gets a starting position under its green flag.
- To test a game in the browser pane, package it with `@turbowarp/packager`, serve it on localhost, and press keys with `scaffolding.vm.postIOData('keyboard', {key: 'ArrowRight', isDown: true})`. Headless `scratch-vm` runs loops much faster than real time, because nothing is drawing frames.
