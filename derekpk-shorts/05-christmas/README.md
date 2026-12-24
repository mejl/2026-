# Christmas video (24 Dec 2026)
Finished 24 Dec 2026: the director took version 2.
Stick figures: Merry Christmas, Happy Hanukkah, and a Christian who gets far too excited about a globe. 42.6 s, 1080x1440, 30 fps.
- `make_map.js` writes `map.json` from Natural Earth shapes (public domain, npm packages world-atlas and topojson-client).
- `film.js` draws any moment with `frame(X,t)`; `T` holds the times, `HIST` and `CAP` the texts, `POP` the animals on the globe.
- `draw.js <folder> <first> <last>` draws frames, `draw.js <folder> at 1.2 3.4` single moments. The song is not in the repo.

## Version 2

- `voice.py <out folder>` speaks the lines (run it in a folder with `say.py` and the voice models; they are not stored here) and writes `voice.wav` and `voice.js`. `voice.js` holds the loudness on every frame, for the mouths.
- `voice.py <out folder> <clip>` takes the woman's three lines from a recording (in order, with a pause between them) instead of the free voice.
- `mix.py <song.wav> <voice.wav> <out.wav>` lowers the song while somebody speaks. A fourth file, `voice_him.wav`, leaves the woman's lines out but keeps the room for them.
- Order: 1948 to 2026 with real borders, 2027 pray, 2028 the 1967 land is back, the year turns into ???? when the Messiah comes, then 2029 to 2040.
- The end: the excited Christian painted the globe himself.
