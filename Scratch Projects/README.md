# Scratch projects

Scratch lessons for the younger coding classes (11:00 and 12:00 on Fridays). Weeks 1 to 4 (Firefly Catcher, Shark Chase, Math Cat, Balloon Pop) are in Git history; the folder was cleared on 10 December 2026.

Students follow the **Scratch** tab on the website (https://omarsyed4.github.io/wise-academy-robotics/#scratch). It shows only the current week: the finished project to play, the Set up steps, what each part does, and a plan a substitute can run. The slides for the TV are linked from the tab, and their last slides are the finished code.

## How a week is built

- Keep it simple: one or two sprites, about four missions, a beginner finishes in about half an hour, with "try these" ideas in words for fast students. Omar has turned down weeks as "way too complex" more than once.
- **Build from Scratch's own library.** Use sprites and backdrops students can pick with Choose a Sprite and Choose a Backdrop, so they can build it in a blank project from Create with nothing downloaded. On the website, name the library sprite exactly (**Balloon1**, not Balloon).
- `<NN Title>/build.py` writes `<Title> - Solution.sb3` with `scratchkit.py` and copies it to `docs/scratch/<slug>/<slug>.sb3` for the teacher. Change it and rerun it instead of editing the `.sb3` by hand. Rebuilds are byte-identical, so Git only shows real changes.
- `scratchkit.py` holds the block helpers (named after the Scratch palette), notes that size themselves, sprites and packaging. `Assets.library_costume()` and `library_sound()` take file names from scratch-gui's `sprites.json` and `backdrops.json` and download them once into `.library/` (not in Git). A bitmap library backdrop is drawn at double resolution: set its `bitmapResolution` to 2 and its centre to 480, 360.
- Package the Solution as a playable page with `@turbowarp/packager` and save it as `docs/scratch/<slug>/play.html`. `game.png`, the title slide's picture, is a screenshot of that page.
- `slides.html` is the TV deck; its `render.js` prints it to `docs/scratch/<slug>/slides.pdf` with Playwright (set `CHROMIUM` to a Chromium path if Playwright's own browser isn't installed).
- Then replace the Scratch tab in `docs/index.html` with the new week, and delete the old week's files from `docs/scratch/`.

## Things learned

- Scratch 3 calls the block **start sound**, not "play sound". Use the exact block names.
- Library sprites are big (the Shark is 290 wide) and rotate all around by default. Have students type a size in the Size box, and fix upside-down sprites with Direction → Left/Right, rather than adding blocks.
- If a sound goes before `stop all`, it has to be `play sound until done`, because `stop all` cuts sounds off. The red stop sign also clears graphic effects.
- `join` doesn't add a space: tell students to type one at the end of the first box.
- To test a project in the browser pane, serve the packaged page on localhost and drive it with `scaffolding.greenFlag()` and `vm.postIOData('keyboard', {key: ' ', isDown: true})`.

## Week 5: My Favourite Moment (Fri 11 December)

On 10 December Omar asked for "something small in Scratch to sum up their favourite moment in class, something reflective. It can be silly." The classes had already filled in paper feedback slips, so this is the Scratch half of the end of term, the last class before the break.

- It's a movie, not a game. The cat is the student: it says hello and tells their favourite moment (Mission 1); a sprite from their favourite game hides, waits 4 seconds and pops in, with a click trick (Mission 2); the cat asks "What was YOUR favourite moment?" and answers with join (Mission 3); space makes it spin (Mission 4: repeat 36, turn 10 degrees, change color effect by 5, about a second).
- The last 15 minutes are a show and tell (slide 6): everyone plays three friends' movies and answers their question, then volunteers show theirs on the TV. That's the reflective part, so the teacher starts it on time.
- The example is about Balloon Pop, on the **Chalkboard** backdrop. No Starter: students start from Create.
