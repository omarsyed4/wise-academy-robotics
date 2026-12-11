# WISE Academy coding and robotics

Coaching repo for WISE Academy's robotics team, **Ctrl+Alt+Defeat** (Grades 4–8), and the younger
Friday coding classes. The FIRST LEGO League BIOGLOW season is over; its material was removed on
10 December 2026 and is in Git history.

> **This repo is public, and so is the site.** Anything coach-only goes in `admin/`, which is
> gitignored and only reaches the site encrypted. See *The coaches' tab* below.

## What lives here

| | |
|---|---|
| `docs/index.html` | The website: **Feedback**, **Scratch** and **Coaches** tabs |
| `docs/scratch/` | The current Scratch week: playable project, TV slides, the `.sb3` |
| `Scratch Projects/` | How each Scratch week is built (see its README) |
| `scripts/build-coaches.mjs` | Encrypts `admin/coaches.html` into the site's Coaches tab |
| `admin/` (local only) | Coaches' notes and the password. Gitignored, never pushed |

## The website

Live at https://omarsyed4.github.io/wise-academy-robotics/, served by GitHub Pages from `/docs` on
`main`. Push to `main` and it updates within a minute or two. If the Pages run fails with a 500 at
"Deploy to GitHub Pages", that's GitHub's side: re-run it.

- **Feedback** opens first: the robotics team's end-of-season survey, then their say on the Spring
  2027 vibe coding plan. Answers go to the Google Form "Ctrl+Alt+Defeat quiz results" in Omar's Drive,
  which feeds the Sheet "Ctrl+Alt+Defeat quiz results (Responses)": one row per answered question,
  with Quiz set to "Feedback · <question>", Score to the options picked and Details to what the
  student wrote. The form's entry IDs and the questions are in the feedback script in `docs/index.html`.
- **Scratch** shows the current week only, for the 11:00 and 12:00 classes.
- **Coaches** is password-locked.

```bash
# turns the public site off
gh api -X DELETE repos/omarsyed4/wise-academy-robotics/pages

# and back on
gh api -X POST repos/omarsyed4/wise-academy-robotics/pages \
  -f 'source[branch]=main' -f 'source[path]=/docs'
```

## The coaches' tab

The Coaches tab is for Coach Omar, Coach Shazia and Coach Aamir. Its content is AES-GCM encrypted
with a key derived from a password (PBKDF2-SHA256), so the public page holds only ciphertext.

1. Edit `admin/coaches.html`, an HTML fragment that uses the site's own classes.
2. Run `node scripts/build-coaches.mjs`. It reads the password from `admin/.password` (or
   `$COACHES_PASSWORD`) and rewrites the blob between the `COACHES` markers in `docs/index.html`.
3. Push.

To change the password, put a new one in `admin/.password` and rebuild. Anyone who chose "stay
signed in" is signed out automatically. `admin/` exists only on Omar's Mac, so back it up.
