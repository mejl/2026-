# 06: The tired angel (realistic 3D, 16:9, 30 FPS, 4:30)

A happy man in a Santa hat drives his white Toyota Prius, sings, and prays for an angel's protection. All the time something insane misses him by one centimetre. He never notices. In the bridge of the song we see who stopped it all: his guardian angel. In the end the angel is completely worn out, and the man prays again for the way home.

Verse at the end: "For he shall give his angels charge over thee, to keep thee in all thy ways." Psalm 91:11 (KJV).

Song: "Wintertime Wonder", made by DerekPK with Suno (269.93 s, 114.02 beats a minute). The song file is not in the repo.

## Parts

| Time | Set | File |
|---|---|---|
| 0 - 19.5 | home: the first prayer | `set_home.py` |
| 19.5 - 53.3 | forest: falling firs, giant snowball, pianos, sleigh | `set_forest.py` |
| 53.3 - 86.3 | open road: log truck, jet, train, meteors, UFO | `set_highway.py` |
| 86.3 - 120.6 | town at blue hour: T. rex, manger | `set_town.py` |
| 120.6 - 171 | sea bridge that falls down behind him | `set_bridge.py` |
| 171 - 198 | slow motion: the angel did it all | `set_replay.py` |
| 198 - 250 | last chorus: everything at once, angel visible | `set_final.py` |
| 250 - 270 | church, verse, end card | `set_church.py` |

## How it is made (folder `3d`)

- Blender 5.3 as a Python module (`bpy`), Cycles on the processor, 1280x720, 6 samples + denoiser. `kit.py` = car, people, trees, snow, smoke, camera. `cast.py` = the driver and the angel. `film.py` = song timing, shots, rendering.
- `python set_forest.py <out folder> <all or shot numbers> <step> <width> <height> <samples>`. Step -3 = only 3 pictures per shot (test). Pictures that already exist are skipped, so a stopped render just goes on.
- Every second picture is rendered; `tween.py` (RIFE) makes the ones in between.
- The models are free ones (CC0, CC BY, MIT). They are not in the repo. The list with names for the YouTube description comes with the finished video.
