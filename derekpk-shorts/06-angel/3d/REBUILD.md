# If the work computer was cleared: how to rebuild the workplace

Work folder `D` = `<scratchpad>/3d` (the paths in the scripts point there; search and replace the session number if it changed).

1. **Python**: `uv venv v` (3.13), then `bpy==5.3.1 numpy scipy pillow opencv-python-headless onnxruntime soundfile zstandard requests`.
2. **Models** (never commit them): `tools/rebuild/glb_list.json` has id -> path. Download
   `https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/<path>.glb` to `glb/<id>.glb`. Not `d22d36e8` (never use it). Credits: `credits.json`.
3. **People**: repository `microsoft/microsoft-rocketbox` (add_repo) in `/home/user/microsoft/microsoft-rocketbox`; dinosaur moves: `/home/user/una-dinosauria`.
4. **Skies, ground, trees** (Poly Haven, CC0): `tools/rebuild/ph.py hdri|tex|model <size> <name>...`
   - hdri 4k: belfast_sunset_puresky horn-koppe_snow industrial_sunset_puresky kloppenheim_06_puresky stierberg_sunrise
   - hdri 2k: belvedere evening_road_01_puresky fire_sky night_sky overcast_soil_puresky qwantani_dusk_2_puresky qwantani_night_puresky rural_winter_roadside snowy_field snowy_hillside_02 the_sky_is_on_fire winter_evening
   - tex: asphalt_02 asphalt_snow bark gravel snow_02 snow_03 soil; model: fir_tree_01 pine_tree_01 fire_hydrant rubber_duck_toy street_lamp_01 street_lamp_02
5. **Prepared files in `lib/`**: prep_prius.py, prep_seat.py, prep_town.py, prep_tree.py, prep_jet.py, lids.py.
   `clean_zone.npy` (save the array `a` of the npz), `flame0-5.png`, `plate.png`, `suitc_*.png` come from the private safety copy (folder lib, base64 text).
6. **Finished pictures and sound**: private claude.ai page "Angel film safety copy" (link in the chat of 29 Dec 2026), only for the owner.
   Read back with read_file `paths` (at most 4 MiB a call, saved as files). `clips/p_<first>_<last>.mp4` -> `ffmpeg -i clip -start_number <first> -q:v 1 r/%05d.jpg`.
   The sound of the whole film: `angel_sound_4m09s.m4a.base64.txt`. The song itself is DerekPK's own file (ask for it again only if the sound must change).
7. **Drawing**: `3d/queue_state.txt` -> `D/queue.txt`, `tools/queue2.sh` -> `D/queue2.sh`.

Refresh the safety copy: `t/safe.py` (makes only new clips), then add the new clips and `clips.json` to the page.
