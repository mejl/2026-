# 03: David and Goliath, anime edit (46.4 s, 1080x1440, 30 fps)
Render: `node render.js out.mp4` (about 2.5 min), then `./deliver.sh out.mp4 small.mp4` for a file under 30 MB. Look at single frames: `node render.js sheet prefix_ 480,520,600 540`.

**Finished 23 Dec 2026.** The video DerekPK chose to upload was made from commit `8f31b9c`. The code after that has newer, untested changes (drop, light, hair) that are not in the uploaded video: check out `8f31b9c` to make the same video again.

## Files
- `edit.js` + `edit.html`: the edit. Shots `S.*`, order `TL` (in beats of the song), words, lens effects (blur, flash, colour split, warp), end.
- `front.js`: David from the front (`davidF`, calm or shouting) and his fist round the stone (`fistP`). `head.js`: David from the side (`david2`), clouds. `plates.js`: Goliath, eye, stream, stone, David seen whole (`davidS`), grass. `key.js`: Goliath seen whole, sunset, light edges. `fig.js`: figure layers. `card.js`: end card. `tools.js`, `face.js`, `aot.js`: pens and older parts still used.
- `voice/`: buildup spoken by the free voice "Adam" (am_adam, Kokoro-82M, Apache 2.0). `voice.py` makes the sound and `words.js` (time of every word). Needs the model files, not stored here.
- `run.js`: David running, seen from the side (`davidRun(p)`, p = place in the step cycle).
- `side.js`: Goliath from the side, roaring with the spear up (`goliathS(o,{tilt,shock,dead,hit})`: o = how open the mouth is, tilt = head thrown back, hit = helmet broken), the king's sword, shield and helmet left in the grass (`leftArms`), David from behind with the sling (`davidB(t)`), the whole giant (`goliathW`), his foot (`footG`), his spear thrust (`stabG`) and the spear in the ground (`spearHit`).
- `hand.js`: David's hand reaching into the stream (`handTake(g)`, 0 open, 1 closed). `footG` in `side.js` is the giant's foot, `S.stomp` the shot.
- `t1.html` to `t8.html`: test pages.

## Song
- Sent by the director, never stored here. The director wants it IN the finished video file: `./withsong.sh small.mp4 song.mp4 out.mp4` mixes it in from exactly 0:38 (video second 0 = song second 38.00), quieter under the voice, full from the drop, faded out under the end card. The song is not altered.
- The download has extra sound only after the song ends (last seconds of the file). The part we use holds none of it.
- 125 bpm, beat 0.48 s. Beats in the song at 0.53 + 0.48 x k (measured from the sound itself); `B0` in `edit.js` is half a frame earlier so the cut is never late. Used part 38.00 to 84.40 s of the song, one piece.
- 14.93 s last clap of the buildup, 15.91 s deep boom, 16.85 s full beat, then a strong hit every 1.92 s.
- The video must end at 46.5 s at the latest, end card included: the next verse is not allowed (prayer to "the ones up above"). Also left out: "master of my sea".

## Story
The giant waits while the sun and moon race over him (0 to 1.3, `S.forty`), words with dark glimpses of the story behind them (to 15.3 s, `PEEK`), eye opens (15.9), David under the storm (16.8), Goliath from the front (18.8) and roaring (19.7), the two at sunset (20.7), the giant's foot slams down twice (21.6), David's hand takes the stone from the stream, fist and prayer (22.6), David runs (24.5), rushes at us with his arm over his mouth (25.0, `dashB`), sling (25.5), fast cuts of eyes (26.4), the giant over the clouds (28.4), the giant thrusts his spear into the lens (29.3), the spear hits the ground, David runs up the shaft and jumps off it on the beat with the sling whirling (29.8, `S.leap`, jump poses in `JUMP` in run.js), David from behind with the sling, the giant in front (30.8), shout and throw (32.2), stone (34.1), it comes at the giant's face (35.1), hit in black and white (36.0), head thrown back and helmet breaking (36.5), close (37.5), he tips over (38.0), hits the ground at sunset (38.9), quick look back (39.9), David by the cross, "The battle is the LORD's", 1 Samuel 17:47 (41.8), end card (44.1).

## The giant's finish
`rough()` in `fig.js` (switched on with `titan:{}` in `figPlate` or `lit`) turns the clean shapes into what the real frames do: light and shadow meet in jagged brush strokes, blotchy metal and skin, thin brown lines, soft glow. `k` = length of the strokes, `mottle` = blotches, `lw` = line width. For David use `titan:dv()`: only his clothes get it (`only` = list of colours), never his face. The runner uses `RUNC`. Steam is `steam()`, breath is `breath()`, both in `edit.js`.

## The film look (lens in `edit.js`)
- `sky()` in `key.js`: brown grey on top, pale gold at the horizon, clouds lit from the real sun position (`sun`, `hard` in `cumulus`), white hot sun. `SKYSEED` picks other clouds, `SUNK` dims the sun.
- Lens values: `bl` light that bleeds out of bright parts, `gd` turns pink and purple light to gold and brown, `cn` film contrast, `pr` shade from the lower left, `br` cinema bars. Shots in `COLD` stay blue grey.
- `TILT` tilts the camera per shot, `BARS` are the beats with cinema bars, `bokeh` the blurred sparks close to the lens.
- `S.tower`: the giant from far below. `lowAngle()` squeezes a flat drawing towards the head (three point perspective). Also used in the opening.

## Next to improve
- `goliath` and `david` in `key.js` are the old figures: only used by the first test pictures.
- `S.crack`, `S.dead` and `cracks()` are not used any more.

## Where the shots live
- `edit.js`: the order of the shots (`TL`), camera, cinema bars, and most shots.
- `throw.js` (climb and throw), `hit.js` (stone in the air, the hit, the fall), `giant.js` (the giant over the clouds and behind David).
- Light: grey storm only in the first look at David and at the stream. From the run on, everything is the same low evening sun (`EVE` colours, `EVESKY`). His hair is black in every light.
- The flash on a cut is weaker on faces (`FACES`), so a face can be read from the first frame.
