# 03: David and Goliath, anime edit (46.1 s, 1080x1440, 30 fps)
Render: `node render.js out.mp4` (about 2.5 min), then `./deliver.sh out.mp4 small.mp4` for a file under 30 MB. Look at single frames: `node render.js sheet prefix_ 480,520,600 540`.

## Files
- `edit.js` + `edit.html`: the edit. Shots `S.*`, order `TL` (in beats of the song), words, lens effects (blur, flash, colour split, warp), end.
- `front.js`: David from the front (`davidF`, calm or shouting) and his fist round the stone (`fistP`). `head.js`: David from the side (`david2`), clouds. `plates.js`: Goliath, eye, stream, stone, David seen whole (`davidS`), grass. `key.js`: Goliath seen whole, sunset, light edges. `fig.js`: figure layers. `card.js`: end card. `tools.js`, `face.js`, `aot.js`: pens and older parts still used.
- `voice/`: buildup spoken by the free voice "Adam" (am_adam, Kokoro-82M, Apache 2.0). `voice.py` makes the sound and `words.js` (time of every word). Needs the model files, not stored here.
- `run.js`: David running, seen from the side (`davidRun(p)`, p = place in the step cycle).
- `side.js`: Goliath from the side, roaring with the spear up (`goliathS(o)`, o = how open the mouth is), the king's sword, shield and helmet left in the grass (`leftArms`), David from behind with the sling (`davidB(t)`).
- `t1.html` to `t6.html`: test pages.

## Song
- Sent by the director, not stored here and not in the video file. The director adds it in the app, starting at 0:38.
- 125 bpm, beat 0.48 s. Beats in the video at 0.11 + 0.48 x k. Used part 38.42 to 84.54 s of the song, one piece.
- 14.51 s last clap of the buildup, 15.49 s deep boom, 16.43 s full beat, then a strong hit every 1.92 s.
- The video must end at 46.1 s, end card included: the next verse is not allowed (prayer to "the ones up above"). Also left out: "master of my sea".

## Story
Words with dark glimpses of the story behind them (0 to 14.9 s, `PEEK`), eye opens (15.5), David under the storm (16.4), Goliath from the front (18.4) and roaring (19.3), the two at sunset (20.3), stone in the stream, fist and prayer (22.2), David runs (24.1), sling (25.1), fast cuts of eyes (26.0), the giant over the clouds (28.0), running closer (28.9), David from behind with the sling, the giant in front (29.9), shout and throw (31.8), stone (33.7), hit in black and white (35.6), helmet cracks (36.1), giant falls (37.6), quick look back (39.5), David by the cross, "The battle is the LORD's", 1 Samuel 17:47 (41.4), end card (43.8).

## Next to improve
- Picking up the stone: his hand going into the water.
- More folds and shadow shapes on the clothes of the standing figure (`davidS`), like on the running one.
- Goliath throwing or striking with the spear, and his whole body moving (he only stands and falls).
- The front helmet is taller and narrower than the side one: make them match.
