# Where He Walks: handover for the next Claude

Written 1 Dec 2026 by the Claude that made this video (sessions 22 Nov - 1 Dec 2026). The user plans to continue around
20 Dec 2026 with a newer Claude. Everything needed to rebuild and continue is in this folder. Read this file first, then
**`AUDIT.md` (every known defect, shot by shot, with the worst grouped at the top - this is the to-do list)**, then `shots.csv`;
`PROGRESS.md` is the day-by-day log if you need history.

The user decided on 1 Dec: the video is not good enough to publish ("it looks too bad"), so nothing more was changed after the
audit. Start by fixing AUDIT.md's group 1 (arms and hands) - it improves most of the film at once.

## 1. What this is

A music video for the user's song "Where He Walks" (Suno V6, 254.37 s, 118 BPM; lyrics by Gemini 4 Neon). Story: Jesus walks
through a dark, rainy city; light spreads where He walks; a lonely young person in a hoodie is found and comforted; flashbacks
to Galilee and Jerusalem; the city wakes at sunrise; everyone walks together; a dove; credits. Christian and uplifting.

The look the user asked for: **professional hand-drawn 2D anime, like a Pokémon series or an anime opening. Not 3D. Not rushed.**
The current result is honest TV-anime / webcomic level, not studio quality. Never tell the user it matches studio anime.

Everything is drawn in code: each shot is an HTML page with a canvas (`animNN.html`) using the drawing kit (`*.js`),
rendered frame by frame in headless Chromium, encoded with ffmpeg, and joined to the song.

## 2. The user's rules (all still in force)

- **Never mention the user's GitHub username** anywhere (they film for YouTube). Call the repository `2026-`.
  When printing git push output, sanitize it: `| sed -E 's#github.com[:/][^/ ]+/#github.com/<owner>/#g'`.
- The end credit text must be exactly: `Lyrics: Gemini 4 Neon · Song: Suno V6 · Music video: Sonnet 5.5` (in shot 51).
- **No loose hair strands blowing in the wind** on Jesus (the user found them "disgusting" in shot 39; they were removed).
- **The only way the user can watch is files sent in the chat**, max about 30 MB each. The full 1080p video goes as four
  pieces cut **only where nobody is singing** (the user stitches them; a join glitch must never land on a sung word).
  The cut points are fixed: frame 1934 (1:20.583), 3468 (2:24.500), 4205 (2:55.208). `render_all.sh` makes the pieces.
- Commit to the branch `claude/cloud-setup-i6l9we`. No pull requests.
- Do not delete the user's files without asking.

## 3. What the user has complained about (learn from it)

| When | Where | Complaint | State |
|---|---|---|---|
| 30 Nov | shot 07 (0:26) | Jesus' thumb doubled | fixed |
| 30 Nov | shot 39 (3:13) | "Jesus hair looks disgusting here when it moves" (wind strands) | strands removed |
| 1 Dec | shot 16 (1:13) | "huge disgusting issue with arms": His arms came out of the middle of His chest as flat planks, one bent across His body, the child hung from one hand | arms redrawn 1 Dec (lift from both shoulders); hands redrawn - **still crude, see 5** |
| 1 Dec | shot 13 (1:01) | the fishermen's hands hang over the net straight out of cuffs on the boat edge - no forearms | see PROGRESS.md / section 5 |
| 1 Dec | shot 16 | "Jesus hand is messed up when holding that girl" | hands redrawn as grips with thumbs; still crude |
| 1 Dec | general | "you don't see issues like a human does, you look at it and say 'good enough'" | **true - see section 4** |

The user had never watched the whole video when they found the arm problems: assume there are more of these.

## 4. How to check a shot (do this strictly - the previous Claude did not)

The previous Claude repeatedly looked at frames, decided they were "fine", and missed broken arms that a person sees in a second.
To avoid repeating that:

1. Extract frames **every 0.5 s** (plus the first and last frame) of every shot at full 1920x1080. Look at every one with people in it.
2. **Crop every character and zoom 2-3x.** Check each limb as a chain: shoulder -> upper arm -> elbow -> forearm -> wrist -> hand.
   - Does each arm start at the shoulder (not mid-chest)? Does the elbow bend the right way? Does any arm cross the torso as a flat bar?
   - Hand size: about 3/4 of the face height. Not tiny paws, not paddles. Thumb on the correct side. Hands that hold something must touch it.
   - Hands must connect to forearms (no hands floating out of a cuff or a boat edge).
   - No "doll joints": circles at elbows/knees where two capsules overlap (stroke all segments of a limb first, then fill them).
   - Legs reach the ground; feet planted; nothing floating; no body cut off by a wrong edge; nothing in front that should be behind.
3. Watch the motion: step through consecutive frames for pops, flicker, limbs swapping sides, parts jumping.
4. **Write every problem down before deciding anything is acceptable.** If unsure, it is a defect. The user will pause on any frame.
5. Show the user crops of what you changed (before/after), not just the full frame.

## 5. Known defects and weak spots (1 Dec 2026)

- Shot 16 (1:13): the lift now goes from both shoulders, but His hands are simple shapes (palm + a thumb like a sausage), and at the
  start of the lift His forearms run straight across the girl's belly like a bar. Needs a proper hand drawing and a better start pose.
- Arms and legs everywhere are capsules ("tubes") with simple shading; hands are simplified (`hands2d.js`). This is the main
  quality gap. A proper hand/arm drawing library would lift the whole video.
- Faces are clean but flat; little expression detail. His long hair is detailed only in the close-up (shot 39, `hairDetail`); all
  other shots use the plain version (round blob-like ends at the bottom), visible at mid size (e.g. shots 12, 17).
- The full audit is done: `AUDIT.md` (39 A, 54 B, 22 C findings over all 51 shots).

## 6. How to build

Requirements: python3 with `playwright` (Chromium), ffmpeg. In a Claude Code cloud session these are installed.

    cd where-he-walks-anime
    bash render_all.sh                # renders every missing shot (about 1.5-3 hours for all 52), then preview, 1080p, 4 pieces
    bash render_all.sh s16 s13        # re-render just these shots, then rebuild the videos
    bash render_all.sh --videos-only  # only rebuild the videos from inter/*.mp4

- `shots.csv`: shot id, page, **exact frame count**, start time, description. The cut must stay 6104 frames (254.37 s) in sync with
  the song: never change a shot's frame count. (`render_all.sh` checks every shot's count.)
- `renderanim.py page.html outdir N` renders frames 0..N-1 - **a single number is a frame COUNT, not a frame index**. For specific
  frames pass a comma list (`60,61`); for one frame `60,60`.
- Characters animate "on twos" (a pose held 2 frames); 24 fps; pages cache drawn characters by the held time.
- `inter/` (the shot videos, ~600 MB) is not committed; rebuild it with `render_all.sh`.
- Song and lyric timing: `audio/song.m4a`, `audio/data.json` (`LY`: every sung line with start/end and word times; `TL`: the
  shot timeline). Use the lyric timings to find instrumental pauses.
- To work on one shot: open `animNN.html` (see `shots.csv` for which page), change it, render test frames
  (`python3 renderanim.py animNN.html t 60,60`), look at them at full size, then `bash render_all.sh sNN`.
- Disk can be tight in cloud sessions: render in chunks (the script does), delete PNG folders after encoding.
- Never edit a shell script while it is running (bash reads it as it goes; editing broke a render once).

## 7. Files

| File | What it is |
|---|---|
| `animNN.html` | one page per shot (`shots.csv` maps shots to pages). `*.vN.html` are older versions kept for reference. |
| `lib2d.js` | drawing kit: smooth shapes, tapered ink lines, clipping helpers |
| `char2d.js` | the head rig: a 3D-landmark head drawn in anime style (eyes, mouth, beard, hair styles: `messy` young person, `long` Jesus/women, `hairDetail` close-up variant) |
| `jesus3.js`, `body2d.js` | Jesus full figure (3/4 walk), His robe and tallit |
| `seated2d.js`, `walk2d.js` | the young person sitting on the kerb / walking (hoodie) |
| `people2d.js`, `walkers2d.js`, `crowd2d.js`, `mourn2d.js` | townspeople (window woman, old man, crowds of Jesus' time, the woman in the corner) |
| `hands2d.js`, `feet2d.js`, `jesusfeet2d.js` | hands (palm/back/front), feet and shoes |
| `light2d.js` | character lighting: layers, rim lights, ink outline |
| `bgneon.js`, `bgstreet3.js`, `city2d.js`, `skyline2d.js`, `bggalilee.js`, `jeru2d.js` | backgrounds |
| `lion2d.js` | the lion (shot 17) |
| `render_all.sh`, `rr.sh`, `renderanim.py` | build scripts (see 6). `split4.sh`/`split1080.sh` are older single-machine versions of the split. |
| `AUDIT.md` | every known defect per shot (the to-do list) |
| `PROGRESS.md` | the full work log with honest quality notes |
| `sheet.py` | `python3 sheet.py s16 0.5` - contact sheets of a shot's frames with song times, for checking |
| `kfNN.png` | stills from along the way |
| `where-he-walks-1080p.mp4` | the last committed 1080p master (check `PROGRESS.md` for its date) |

## 8. Suggested next steps

1. Work through `AUDIT.md`, group by group (arms and hands first); re-check each fixed shot frame by frame (section 4).
2. Build a better hand and arm drawing (shoulder-to-hand chain with proper hand shapes for holding, waving, resting) and use it everywhere.
3. Apply `hairDetail` (or a better long-hair drawing) to every shot where His head is larger than ~40 px.
4. Re-render, rebuild, send the user the four pieces, and ask them to point at anything that still looks wrong.
