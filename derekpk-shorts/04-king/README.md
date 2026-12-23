# 04: King Nebuchadnezzar, anime edit (Daniel 4)
Started 23 Dec 2026. `SPEC.md`: design of the king, the depth rules, units and function names. `STORY.md`: storyboard on the beats of the song.
- `bench.js` draws single pictures. `engine.js`: camera, lens, light, weather (from 03-david). `fig.js`, `front.js`, `head.js`, `hand.js`: drawing base with the better faces and hands made after the David video.
- `voice/`: the spoken opening line. `song.py` cuts the song (never stored here), `withsong.sh` mixes it in, `deliver.sh` makes the small file.
- `king3d.js`, `kingbody.js`, `world.js`: the king's head, his whole body and hands, and Babylon. `design.js`: the four look pictures the user approved (`look/`).
- `shots.js`: all shots. `edit.js`: their order on the beats, camera, cuts, words, verse and end card. `edit.html` + `render.js`: the film. A stopped render goes on where it was: run the same command again. `REDO=784,1240 node render.js out.mp4` draws only the parts that start at those frames again. Run nothing heavy beside a render: 4 pages already use most of the memory.
- `fx.js`: impact frames, smoke, stone chips, light shafts, lightning, rain. `tree.js`: the great tree (Daniel 4) and its fall.
- `actor.js`: the acting engine: key poses, then a skeleton, cloth and hair that follow late, one new drawing for every frame. `live.js`: every performance (standing, walking, crawling, the seven years) and the living faces. `eagle.js`: the eagle over Babylon, feather by feather.
- `frames.js`: `node frames.js dir from-to[,from-to] [workers] [redo]` draws single full-size frames, so one scene can be checked and drawn again without the rest.
- State 23 Dec, night: version 5. Version 3 was too still; version 4 animated the whole film again so that nobody freezes (rules in `../STYLE.md`); version 5 has a new opening, sunrise and ending.
