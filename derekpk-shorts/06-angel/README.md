# 06: The tired angel (realistic 3D, 16:9, 1920x1080, 30 FPS, 4:09.57)

A happy man in a Santa hat drives his white Toyota Prius, sings, and prays for an angel's protection. All the time something insane misses him by one centimetre. He never notices. In the quiet part of the song we see who stopped it all: his guardian angel. In the end the angel is completely worn out, and the man prays again for the way home.

Verse at the end: "For he shall give his angels charge over thee, to keep thee in all thy ways." Psalm 91:11 (KJV).

Song: "Your Light Still Shines", made by DerekPK with Suno V6.1 (249.57 s, 66.28 beats a minute, half beats at .5445 + .452625 n). The song file is not in the repo.

## Parts (seconds of the film)

| Time | Set | File | State |
|---|---|---|---|
| 0 - 6.0 | home: the first prayer, something crashes where the car stood | `set_home.py` | repaired and tested 27 Dec, in the render queue |
| 6.0 - 38.8 | forest: falling firs, giant snowball, pianos, sleigh | `set_forest.py` | shots inside the car done; the outside shots come once more, last in the queue |
| 38.8 - 78.1 | open road: log truck, jet, train, meteors, UFO, tornado; he prays again | `set_highway.py` | rendering since 27 Dec |
| 78.1 - 114.9 | town at blue hour: T. rex, gingerbread men, the star, the manger | `set_town.py` | repaired and tested 27 Dec, in the render queue |
| 114.9 - 152.5 | sea bridge that falls behind him: megalodon, whale, pirate ship, tentacles, submarine, duck, giant wave | `set_sea.py` | repaired and tested 27 Dec, in the render queue |
| 152.5 - 180.7 | night: the first look at the angel, slow-motion memories (they are "mem" shots inside the other sets), he shines | `set_night.py` | repaired and tested 27 Dec, in the render queue |
| 180.7 - 209 | last chorus: everything at once, angel visible | `set_final.py` | repaired and tested 27 Dec, in the render queue |
| 209 - 241.7 | church: "What a quiet drive. Thank You, Lord." The angel collapses. "And please protect me on the way home!" | `set_church.py` | repaired and tested 27 Dec, in the render queue |
| 241.7 - 249.6 | a feather sails down in front of the church; verse, fireworks on every beat with "Happy New Year 2027" (244.51 s), end card under it | `set_church.py` (last shot), `feather.py`, `firework.py`, `title.py` | tested |

## How it is made (folder `3d`)

- Blender 5.3 as a Python module (`bpy`), Cycles on the processor, real 1920x1080 (never 1280x720 enlarged: DerekPK sees it), 3 samples + denoiser (ACCURATE prefilter, BALANCED quality), motion blur 0.3 (0.5 looked soft). `kit.py` = car, people, trees, snow, smoke, camera. `cast.py` = the driver and the angel. `film.py` = song timing, shots, rendering.
- `python set_forest.py <out folder> <all or shot numbers> <step> <width> <height> <samples>`. Step -3 = only 3 pictures per shot (test). Pictures that already exist are skipped, so a stopped render just goes on.
- `all` = the normal shots, `mem` = the slow-motion memories with the angel (they belong to 159.7 - 171.7 but use the set they happened in).
- (Old way until 25 Dec, not used any more:) every second picture was rendered; `tween.py` (RIFE) makes the ones in between, and `fin.py` makes the film: 1920x1080, light glow, grain, song.
- `hard.py` finds in-between pictures that are torn because something moves too fast (`fin.py` writes a score for each one, checked against real pictures: 94% correlation, over 40 = the background looks bent or doubled). Those are rendered for real: `python set_X.py r all @r_tw/hard.txt 1920 1080 3`. `queue.sh`, `run.sh`, `post.sh` do all of this one scene after the other. `glitch.py` looks for single broken pictures. `focus.py` measures how sharp the eyes and the car are in every shot, without rendering. `lids.py` paints real eyelids into the skin pictures. `carbox.py` checks that nothing goes through the car. `pick.py` tells which object is at a place in the picture.
- `church.py` = the red church and its snow. `say_lines.py` + `mkvoice.py` = his spoken prayers (Kokoro voice "Adam").
- `sound.py` + `sound_events.py` = all sound effects on the exact crash moments, mixed with the song and his voice (samples: CC0 packs by rubberduck on opengameart.org, the rest is made with numpy). When the camera is inside the car, the world outside sounds muffled.
- The models are free ones (CC0, CC BY, MIT). They are not in the repo. The list with names for the YouTube description comes with the finished video.

**Since 25 Dec evening:** every picture is rendered for real (no in-between pictures any more), close-ups of faces with 8 light rays instead of 3 (`film.py` sees by itself what is close), and all people have real eyelashes that follow the eyelids (`lash.py`) and a real mouth with 28 teeth, gums and a tongue (`mouth.py`). The angel has new wings, built feather by feather (`wings.py`), soot on his face after a long day, and proper praying hands. The snow has no square pattern any more.

**Since 26 Dec:** one full HD picture of every shot was checked again with all the new code. New: `fine.py` (round faces and hands), one snow for road and field with an uneven ploughed edge (`kit.py`), an evening sky without an edge (`dusk`), broken bridge cables in soft curves (`sea.py`), a singing mouth that closes between the words (`cast.py`).

**Since 27 Dec:** a workbench (one program keeps a set open, pictures can be taken and code changed without building it again) and rays that measure where skin or metal really is (`touch.py`, `skinray`): the angel's palms and soles lie exactly on the plane, the T. rex and the shark. Wings with a clean front edge (`wings.py`). In the church he turns to the star and opens his wings. Sound: crossing bell and engine; the mix is exactly 249.57 s.

**Left to do:** let the queue run to its end, look at every shot in motion, join film and sound (`fin.py`), check that the length is exactly 249.57 s, cut the parts at places where nobody sings (`parts.py`), one sound file for the whole film, the private page.

**Delivery:** the chat takes files under 30 MB, so parts of about 20 seconds go there. For YouTube there is a private page (`page/index.html`, only DerekPK can open it): `3d/page.py` cuts the finished film into real MP4 pieces under 30 MB, and the page copies them into one MP4 again without losing any quality.
