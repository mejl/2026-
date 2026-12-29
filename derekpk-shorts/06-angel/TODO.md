# where I am (25 Dec 19:20 UTC)
- queue.sh runs as task b886v6x39 since 18:33 UTC, stops by itself ~20:33 UTC (2 h limit) -> start again: cd D && exec ./queue.sh >> queue.log 2>&1 (first check that no set_*.py r runs)
- order: set_forest 0,1,2 / set_home 0 (new hands) / post home / forest 3-12 / post forest / highway / town / sea / night / mem / final / church
- NO tests next to it when possible: 16 s per picture alone, 28 s with tests
- forest done -> check (flick.py, glitch.py, hard.py, look in motion) -> fin.py r out/p1_forest.mp4 0 1165 25 -> send first 39 s
- old pictures aside: r_old12 (home shot 0 old lids), r_old13 (new lids, old hands)
- new tools: focus.py (sharp eyes?), crossz.py (is the hanging cross cut off?), lids.py
# 25 Dec 20:25 UTC
- queue task bfbs1bbc3 started 20:16 UTC (stops ~22:16 UTC) -> restart it in the 22:15 session (starts then line up with every second hourly session)
- in-betweens: sharpness now matched to neighbours (tween.py); all old r_tw moved to r_old14_tw, fin.py makes them again. hard.py limit 40 (was 48)
- later, when the whole film has been delivered: second round with limit 35
# 25 Dec 21:00 UTC - NEW PLAN (user: "Take your time don't rush, most important is a good job, but goal is get done before New Year" + "add Happy New Year 2027 in the end")
- EVERY picture is rendered for real (step 1), queue.txt rewritten; no tween/post/hard any more. Close-ups (focus <2.7 m) get 8 rays by themselves (film.py NEAR)
- real eyelashes: lash.py (called in kit.Man). Old face pictures of home 0-70 and forest 355-425 are in r_old15 -> queue makes them new
- ending: fireworks on every beat from 244.51 s, "Happy New Year 2027", credits under it (title.py -> tt3, fin.py reads tt3), sound done (mix.wav is new)
- measured: 3 rays ~25 s, 8 rays ~49 s per picture -> about 70 h -> 28/29 Dec. Every test next to it slows it down
- when set_home 0 + forest 0-12 are done: look in motion, zoomed in on the eyes (lashes flickering?), then send 0-39 s
# 25 Dec 21:45 UTC
- mouth.py: 28 real teeth, gums, tongue (Man.__init__, before lash). Tested on driver + angel + home shot 0. home 0-18 with the old mouth are in r_old16
- queue now: church 9 (ending, fireworks) -> home 0 -> forest 2 ... ; queue task bfbs1bbc3 stops ~22:16 UTC -> restart
- next: fireworks in motion (7335-7486), eyes+mouth in motion in home 0 (flicker of the lashes/teeth?)
# 25 Dec 23:40 UTC
- NEW WINGS wings.py (built from code, no model, shape keys half/open/flex/r1/r2; Angel.act wing=(fold: minus=back, plus=forward; minus=raised; open 0..1)); flat praying hands for the angel (act flat=); face darker + soot; halo pushed in front of raised wings
- kit.pbr: world-space normals (snow had square blocks in full HD!), SNOW=3 relief, no sun self-shadow of the ground -> all daylight pictures made before are in r_old17 (277: home 71-179, forest 180-676) and come again
- church shot 9 (7251-7486) was finished with the OLD code on purpose (looks fine there), do not mix
- tested in full HD: night 0,1; church 0-8; final all shots; mem highway/forest/sea/town. All good
- ending 7251-7486 finished + checked, sent as out/ending_1080p.mp4 (fin.py: last number is not included, use 7487; crf 18 for short clips, 15 gave 31.8 MB = too big for the chat). queue task bf1cc2nju since 23:43 UTC (stops 01:43 UTC -> restart)
- still to check: home 0 in motion (lashes, teeth); town/highway/sea normal shots with the new snow (one picture each)
- first 39 s: about midday 26 Dec Swedish time
# 26 Dec 01:45 UTC
- all shots previewed with new code (forest, highway, town, sea: t/pre2). Fixed: snow on road = snow beside, dusk sky edge, red wall, town shot 5 camera inside, bridge cable curves, happy mouth. All committed
- home 0 (0-70) is made with the older mouth on purpose (he prays there, no difference); everything after uses the new code
- queue task btzr51jjh stops ~02:46 UTC -> restart. NO MORE TESTS next to the queue unless something is wrong (home pictures 45 s alone, 95-140 s next to tests)
- when home + forest are done: fin.py r out/p1.mp4 0 1166 25 -> look in motion -> send first 39 s
- check in motion when done: wings in full size (night), cable fall (sea 3572-3652)
# 26 Dec 02:30 UTC
- opening shot: eyes snapped open in one picture + old grin at 63-70 -> eyes=.015+.985*e(t,2.04,2.31), whole shot 0 again with the new mouth (old in r_old20; 44,64,66,68,70 already new)
- queue task bvtzd86da since 02:16 UTC (stops ~04:16) -> restart in the 04:15 session
- next look: home 71-179 in motion, home 0 again when done (~03:30 UTC), then forest
# 26 Dec 03:20 UTC
- home 71-179 checked spread out + the anvil hit picture by picture: good (light patch on the falling anvil = sun, no flaw). home 0 at picture 43 of 71
- 04:15 session: restart the queue task (stops ~04:16), check home 0 picks 56-70 (eyes, smile), make fin.py clip 0 180 crf 18 and look at it with sound
# 26 Dec 04:30 UTC
- home 0-179 finished (new shot 0 checked: eyes + smile good). out/t0.mp4 = 0-317 with sound, checked. Forest ~17-18 s per picture. queue task bown1nncd since 04:17 UTC (stops ~06:17) -> restart in the 06:15 session
- DELIVERY: crf 18 = 25 Mbit/s (32 MB per 10.5 s). Never squeeze 39 s into 30 MB (user saw "not 1080p" before). Send in parts of ~20 s (crf ~23, < 30 MB), cut at shot cuts: 0-578, 578-1166, ...
- ONE FILE for YouTube: private claude.ai page (claude-artifacts publish_files, chunks <= 32 MiB each, 64 MiB per call, republish adds more; downloads capability: declare {downloads:true}, downloads.save({filename,data:Blob}) has no size limit in browser/iOS, 200 MiB in the Android app -> also offer a smaller version < 200 MiB). Build + test it with the first 39 s
# 26 Dec 05:22 UTC
- shots 0-5 fine; shot 355-425 (first singing close-up) checked to 406: very good (blink, mouth, skin steady). 50 s per picture there
- PRIVATE PAGE works: slug 3b836c96-dd51-41b2-a95b-3c63e1004d25, url https://claude.ai/artifact/8MEvKyxNALL84jxfB3AyLp, downloads declared, folder page2/ (index.html also in repo 06-angel/page). Now: test with 0-317
  new film: `page.py <film.mp4> <new folder> angel-car-film.mp4 "<text>" <poster.jpg>` (copy index.html in), publish_files with slug + base_version (get_artifact first), max 64 MiB per call -> several calls, last call = index.html + film.json; remove old picture-*/sound-* files. Tested: joined file = original, picture + sound MD5 equal
  NOT tested inside claude.ai itself (no login here): user has to try it
- next session 06:15: fin.py r out/p1.mp4 0 578 23 (< 30 MB?), look, SEND, put a crf 18 version on the page; restart the queue task (bown1nncd stops ~06:17)
# 26 Dec 06:50 UTC
- PART 1 SENT in the chat (0-578, 28 MB, crf 23 from the crf 18 master out/m1.mp4) and put on the private page (page3/). fin.py now has -g 60
- queue task by3yfbccr since 06:16 UTC (stops ~08:16) -> restart in the 08:15 session
- next: part 2 = 578-1166 (forest rest), about 10:30-11:30 UTC. Then highway 1166-1663-..., parts of ~20 s at shot cuts
- page texts: change "This is the file for YouTube" only true for the whole film
# 26 Dec 07:30 UTC
- snowball burst: hard cloud edge on the road fixed in set_forest boom() (small low clouds). Pictures 641-686 moved to r_old_burst, rendered again by queue job "set_forest 5,6" (second in the queue)
- Blast (explosions) in kit.py: big flames rest on the ground + 10 small tongues. Tested on the highway (tfire1), good
- look at hard cloud edges when highway 1 (truck snow), 9 (from above), sea and final are rendered
- queue task by3yfbccr stops ~08:16 UTC -> restart in the 08:15 session
# 26 Dec 08:45 UTC
- giant wave (sea.py material: cap/web/pat, b2 relief; set_sea.py: mist from 143.5, finer drops) looks real now: twave2/, motion twmo/. Sea is rendered tonight with it
- queue task be6odur2k since 08:16 UTC (stops ~10:16) -> restart in the 10:15 session
- checked and good: 641-831
# 26 Dec 10:00 UTC
- user asked "Can I see whole video so far now?": sent first 31 s in 1080p (0-919) + whole film 720p with t/whole2.sh -> out/whole_now2.mp4 (r/ for finished parts, middle from out/angel_whole_film_so_far.mp4; so/ is broken, do not use)
- giant cat rebuilt: catpaint.py, set_final.fur/catlook, set_church catlook. Tests tcat3-5 good
- next: part 2 (578-1165) when 1165 is done; fin.py takes ~7 min for 920 pictures next to the queue
- 10:13 UTC: page updated with the first 31 s (page4/, tag 8eb91c, crf 18 = 24.5 Mbit/s). User: "quality seem to go down when you make them longer" + "what is max length to keep the good quality?" -> chat = ~30 s per file; whole film ONLY on the page in full quality. crf 18 for all = ~765 MB, too much for a browser: use ~12 Mbit/s two-pass (~375 MB) for the page
# 26 Dec 10:25 UTC: how the finished film is delivered
- user: wants the finished film also as shorter chat files that they stitch together themselves; joins must be in spots nobody notices (their app mutes the sound for a moment at each join). Then: "But it doesn't seem done anyways so no point doing it now" -> NO part files until the WHOLE film is done; do not spend render time on tests/part videos
- when done: parts.py <longest seconds> gives the cut list (never while he sings/talks, quiet spot, at a scene change). 45 -> 7 parts: 0,676,1941,3266,4499,5277,6519,7487. 35 -> 10 parts
- also send ONE sound file (whole mix, m4a ~8 MB): laid under the stitched parts there is no mute gap at all
- length per 30 MB file: NOT measured. t/lenq.sh compared shifted pictures (ssim .83 at both 20 and 30 s = wrong pictures side by side). Fix the start times (-vf setpts=PTS-STARTPTS on both, compare by picture number) before using it, when the render is finished
# 26 Dec 10:30 UTC
- reindeer rebuilt (deer.py: fur, eyes, horn, harness, traces). OLD pictures 920-1047 in r_old_deer -> forest 10,11,12 (920-1165) must be rendered again: put "set_forest 10 1" and "set_forest 11,12 1" back in queue.txt when the test tdeer1 is good
- kit.lit(): self-lit models (piano 5a0d2e4d in the tornado, nativity 72094b10 in town) now take light -> LOOK at the nativity (may need a lamp) and the tornado piano before they are rendered
- queue task since 10:19 UTC: b7mdvmcgz (stops ~12:19)
- 10:35 UTC: queue order now forest 10, forest 11,12 (new reindeer), then highway 0,1 again (new mountains, old 1166-1197 in r_old_mount), highway 2 ...
- kit.mountains() rebuilt (ridges, gullies, snow). Used in highway, town, night, church -> look at each set once
# 26 Dec 10:46 UTC - done: reindeer, mountains, manger all tested in the real shots and good (tdeer2, thigh1, tmang3). All committed
- queue b7mdvmcgz runs forest 10 (new reindeer), then forest 11,12, highway 0,1 ... -> RESTART about 12:20 UTC (2 h limit)
- next to look at: reindeer in motion 940-1165 (reins/straps steady? fur flicker?), then night + church with the new mountains (one test picture each before they are rendered), piano in the tornado (lit now)
- no test renders that are not needed: each one makes the queue twice as slow
# 26 Dec 11:15 UTC
- reindeer in motion checked (944-1001): good
- 4 critics (workflow angel-film-critics) look at t/crit/*.jpg = 2 pictures of every shot not rendered yet -> check their findings myself, fix, test one picture each
# 26 Dec 11:25 UTC - CRITICS (t/critics.json, readable: /root/.claude/projects/-home-user-2026-/5931cad5-a3b8-5fc3-8a5f-fc256652b892/tool-results/be31tqgev.txt)
- about 55 findings. Fix them set by set before each set is rendered; shots without findings are rendered first
- queue is now queue2.sh (task bv1tin513, since 11:18, stops 13:18): a line only disappears when the set says "nothing to do". ONLY ONE test next to it (memory!)
# 26 Dec 11:50 UTC
- committed 27961c4 (all repairs up to church). Since then: sea repairs (t/edit_sea.py), town repairs (t/edit_tn2.py: covered shop signs, garland poles, star glow, T. rex lighter, wing of brace), highway close-up camera, finer snow lumps, no thorn peaks (kit.mountains) -> NOT TESTED in pictures yet except the signs
- highway test thw2 good (crossing, UFO, meteors). thwm = memory shots with hands (running)
- then: town t/tn1.txt, mem town 5111 5138; sea 3478 3879 4088 4157 4187 4217 4273 4353 4371 4472 4518; night 4629 4737; final; church
- ONLY ONE Blender beside the queue (11:44 the queue job was killed because of a third one). t/names.py = check for missing names (loads bpy, run it when no test runs)
# 26 Dec 12:17 UTC
- highway: tested + ready (thw1-3, thwm). town: tested (ttn1), small fixes tested with ttn2. sea: tested (tse1); second test tse2 = submarine windows, duck eyes, small waves, animals on the lip of the giant wave
- memory shots: hands on truck/jet/shark measured with touch.py: truck perfect; jet wings changed -> thwj; shark -> tsem
- church tch2, final tfi2, night tni2 tests are waiting (t/next.sh lines them up, one at a time)
- sound: crossing bell + engine puffs added in sound_events.py -> run sound.py again before the final film (mix.wav not yet new)

# 27 Dec 07:30 UTC
- ALL sets repaired + tested + committed (fc162c7): highway mem (exact hands/feet by rays), town, sea, night, final, church, forest mem. No more tests next to the queue unless something is wrong
- queue.txt goes to the very end now: highway 2.. -> town -> sea -> night -> mem -> final -> church -> forest 10,11 12 7,8 3,4 5,6 0,1 -> STOP. Old forest pictures 180-1165 (without inside shots) are in r_oldforest27
- queue task bsqu12zzu stops ~07:43 UTC -> restart (cd D && exec ./queue2.sh >> queue.log 2>&1)
- mix.wav is new (crossing bell, engine), 249.57 s. Old one: mix_25dec.wav
- to look at when their film pictures come: sea foam/drops (3447..), deer nose/eyes (1093..), town 2343..
- when all is rendered: count r/ = 7487, look in motion, fin.py r out/film.mp4 0 7487 18, length check, parts.py, one sound file m4a, page
# 27 Dec 09:25 UTC: queue restarted 09:22 (stops ~11:22) -> restart. Highway checked in motion up to 1743 (plane, train, meteors: very good)


## 27 Dec 14:00 UTC: all of the critics' findings are repaired (T. rex, night, finale, church, last picture, forest, memories). Commits 35dbaa2, 2c57a9b, 6a13d60 and the forest commit after them.
- queue.txt now ends with: church 9 (last shot), forest 2, forest 9, home all. Old pictures of these: r_old27b/ (fallback).
- title.py has new heights for the words (fits the new last picture). After rendering: run title.py again for all pictures 7188-7486 before fin.py.
- Only look at new pictures in motion from now on; use the workbench only for real mistakes (it makes the render slower).

## 27 Dec 14:30 UTC: seat belt rebuilt (commit fe222c3): old in-car pictures 1744-1776 are in r_belt27/. t/jump.py [first last] checks finished pictures for jumps/blinks/empty ones (scene cuts show up as "jump").
- Queue runs as background task b9tz1udp8, started 14:22 UTC -> restart before 16:20 UTC.

## 27 Dec 15:45 UTC: 4 helpers checked the finished highway pictures (t/crit2/result.json: 40 findings, 13 visible in motion). Repaired in commit 5eeafb3; the scenes stand at the END of queue.txt as "aside a b" (moves the old pictures to r_hw27/) + set_highway lines.
- After they are drawn: look at 1166-1743, 1823-1984, 2035-2213 in motion.
- Working copy for tests: t/w/ with t/repl_w.py (never "from film import *" in the bench without the _re line in t/hw_re.txt).

## 27 Dec 17:35 UTC
- Tornado paths tested in pictures: nothing collides. Memory scenes (plane, truck, train, meteors) tested with the new parts: good. When drawn, look at 5015-5030 in motion (is his right hand hidden behind the log for long?). t/handlog.py measures hand against log.
- highway 10 looked at (1985-2034): good.
- 18:20 UTC: highway 14 looked at up to 2292 (praying, hands come together 2256-2262): good. Queue task b9u74l6bq started 17:34, restart before 19:30 UTC.
- 20:15 UTC: queue had stopped 19:34 (2 h limit) and the computer restarted; no files lost, 40 pictures checked. New queue task b9fcmrtgx started 20:12, limit 22:12 UTC. Looked at 2293-2426 (rest of highway 14, town 0, start of town 1): good.
- 21:15 UTC: town 1 looked at 2427-2495: good. Queue b9fcmrtgx reaches its 2 h limit 22:12 UTC, then start it again.
- 22:25 UTC: town 2 (2501-2578): the camera drove through Christmas trees (2573-2575 black). New path in set_town.py, old pictures go to r_hw27/ and the shot is drawn again (queue: aside 2501 2578 + set_town 2). t/block.txt = search for things right in front of the camera (_block(first,last,step,seconds) in a bench): town all clean. Still to do for sea, final, church, night (or just t/jump.py after they are drawn).
- Queue task bqg49ihby started 22:12, limit 00:12 UTC.
- 22:30 UTC: obstacle search for the sea scenes (3447-4575): clean. Still to do: final, church, night. Jaws scene (town 4) looked at 2693-2717: good.
- 23:30 UTC: obstacle search finale (5423-6290): clean (6073 = shield bursts over the camera, 6184 = his wing, both meant). Left: church, night.
- (DONE 28 Dec 00:16, originals in r_tip27) 23:50 UTC: belt: a black tip stuck up behind his shoulder (seen from the front left, town 5). Fixed in cast.py (body part starts at row 4). For the finished pictures 2768-2842 only the spot was redrawn (t/tip/, all 75). TO DO when r/02842.jpg exists: `./v/bin/python t/tip2.py 2843 t/tipout2`, look, then mv r/02768..02842 to r_tip27/ and cp t/tipout2/* to r/ (ONCE only).
- Same view (from front left) in older finished shots? check forest/highway in-car shots only from the front: no tip visible.
- 28 Dec 00:16 UTC: town 2 redrawn (2501-2578) and looked at: good. Queue task b3mncgrci started 00:13, limit 02:13 UTC.
- 28 Dec 00:30 UTC: obstacle search church (6290-7487): clean. Left: night.
- 28 Dec 01:35 UTC: obstacle search night (4575-4790, 5152-5422): clean -> the whole film is searched now. Teeth at 4640 are fine in full size.
- Reveal (night 0): key light lower and more from the front (energy 9+66*k), his face and wings are clear now (test 04735_P). NOTE: shoot() in the bench uses exposure 0 -> give look=dict(exposure=.9) for the night set to see it like in the film!
- Town 6, 7, 8 (2843-3077) looked at in motion and in full size: good.
- 28 Dec 02:15 UTC: town 8 and 9 (3035-3265, manger with the falling feather) looked at: very good. Queue task bg6nvnrzx started 02:13, limit 04:13 UTC.
- 28 Dec 02:50 UTC: the bench (t/repl.py) now takes the brightness (LOOK) from the set's own code. Before that it used exposure 0 and showed sea/final/church/night darker than the film. All shots of these four sets looked at with the real brightness (t/mids.txt + t/lk.py): sea, night fine; final outside .75 -> .48 (inside .85, last shot .75); church group picture .85 -> .55.
- t/close.sh <set> closes a bench and waits.
- 28 Dec 03:20 UTC: town 10, 11, 12 (3266-3429) looked at in motion and zoomed in: very good. Town ends at 3447, then sea. Look at the sea with t/crit2/strip.py.
- 28 Dec 04:45 UTC: sea shot 0 (3447-3571): the sun mirrored in the water flickered in patches (soft flicker p95 12 -> 4 with a limit). set_sea.build(): sample_clamp_direct=12 (after reset()!). More samples do NOT help. Shot 0 is drawn again: queue has `aside 3447 3571` + `set_sea 0` after set_sea 1. Then look at it with t/m5/wat.jpg-like crops.
- t/flick.py <first> <last>: searches finished pictures for soft flicker (still scenes 0.06 %, high values = fast driving). Queue task bsh1msehc started 04:12, limit 06:12 UTC.
- 28 Dec 04:35 UTC: picture 1822 was in no job (moved aside once) -> highway 7 added to the queue; at the end all sets run once more as a safety net (all + mem, only missing pictures). aside for the sea now 3447-3571. eta.py counts every picture once.

## 28 Dec 07:38 UTC
- Checked in benches with the newest code, ready to render: night, sea (all), forest (all), final (all), church (all), home (all).
- Fixed: angel body cut only in the MIDDLE of the cabin (fingers at the roof edge stay), headlights 9000 only from 177.58 s, grey concrete, soft steam 6200-6290.
- NOT yet checked: memory shots (4791-4869, 4991-5098 highway; 4869-4920 forest; 4920-4991 sea; 5098-5152 town).
- Town still open: grey steering-wheel lump 2768-2842; feet without contact shadow; tail over gingerbread face 3418-3423; cut 2842/2843 and 2954-3142 in motion; obstacle search 2843-2953; child/straw 3240/3262.
- Queue task bvv2578at stops about 08:43 UTC (2 h limit) -> start again.
- eta 07:37 UTC: 58.6 h -> 30 Dec about 19:15 Swedish without benches.

## 28 Dec 08:20 UTC
- ALL scenes now checked in benches with the newest code (town, memories too). Nothing open that must be fixed before drawing.
- New: kit.nearfade (flakes nearer than .55-1.15 m of the lens invisible), town shot 5 aim higher (no wheel lump), jaws memory clip .8.
- Now only: keep the queue alive, watch new pictures in motion each hour, no more long benches (they halve the speed).
- 28 Dec 09:20 UTC: 4714,4715 moved to r_flake28 (snowflake near the lens, old code) -> the safety net "set_night all" at the end draws them again. t/blob.py <a> <b> finds such pictures. Eta 57.8 h (30 Dec about 20:00 Swedish).

## 28 Dec 11:45 UTC: all repairs after the four critics are in the code
- Done: mirrors, plates, belt slot, cuffs, hair strips (hairtone), roof stand, shark, duck spray, whale window, bat with handle, sailcloth on the ship in the finale (canvas now in kit), green fridge (fridge(h) in kit, only finale), safe moved, angel turns with the camera inside the shield, small sparks, hands on thighs, ring firework, opening: real spruces + light down to the roof, town: child's face, spruces before the wall at the end of the lane, head less bent, night: clear light on his face.
- NOT YET SEEN: fridge facing the camera 5585-5610 and the safe at 6030-6072 -> look at the first pictures of set_final 1,2 and 7 when they are drawn.
- Real speeds (s per picture): town 15, highway 22, forest 28, sea 26, night 32, final 36?, church 32-40, close-ups 56. Forecast 11:36: 69 h -> 31 Dec about 09-10 UTC. NO MORE BENCHES beside the queue unless a drawn picture shows a real mistake. The finale bench needs 6 GB: never beside a forest job (renderer was killed twice by the memory limit).
- Safety: old real-1080p pictures of town and highway stay in r/ until their "aside" lines. When only those are left (about 30 Dec afternoon) a complete film can already be put together as a safety copy.

## 28 Dec 15:50 Swedish time: new plan from DerekPK
- DerekPK: usage runs out on Tue 29 Dec and resets on Sun 3 Jan 2027; DerekPK uploads the film after New Year. No deadline -> NO shortcuts (no half pictures, no in-between pictures), order of queue.txt stays.
- On Sunday: check that r/ still holds the pictures, start queue2.sh again (it goes on where it stopped), about 66 h of drawing were left on 28 Dec 14:34 UTC. After that: motion check of every shot, title.py 7188-7486, fin.py, parts.py, page, youtube.txt (new end date).
- If the work folder is gone: the code is in 3d/, the drawing order in 3d/queue_state.txt, the models are listed in 3d/credits.json.
- 28 Dec 15:50 Swedish time: fridge 5584-5608 and safe/shield 6034-6060 tested in the finale: both clear, nothing to change. Sea shot 1 (3572-3652) checked in motion: good.
- 28 Dec 17:22 Swedish time: kit.py turnhub(): the airbag cover in the steering wheel turns with the wheel (a black slit had opened behind it). Sea shot 3 (3789-3856) was drawn before that: it is drawn again (aside + set_sea 3 in the queue after sea 14).
- 28 Dec 18:30 Swedish time: set_sea.py ships(): the pirate ship popped up in the middle of sea shot 4 (3894); now it is there from the start of the shot. 3857-3894 are drawn again (queue: aside 3789 3894, set_sea 3,4). New tool t/pops_core.py + t/pops.py + t/popsall.sh: finds things that pop up / vanish / jump in view without drawing; results in t/pops/. Read them for every scene before that scene is drawn.
- 28 Dec 19:40 Swedish time, found by the detector t/pops.py and fixed in the code: (1) octopus arms: their movement did not fit end to beginning, they jumped 50 m (kit.play pong=, turn=); the arm grew through the road at 4010. (2) 4434-4435: everything of the big wave stood in the picture two frames before the cut (WIN). (3) duck popped in at the edge at 4152. (4) an arm stuck through the duck in the last wave shot. Wrong pictures are in r_arm28/ (4009-4035); sea 5,6 are drawn again. Still to look at: t/pops/*.txt (SNAP = pose jump) of all scenes, church 6655 (part of the church vanishes?).
- 28 Dec 20:55 Swedish time: detector looked at night, memories, finale, church: no real jumps left (SNAP of angel 0.1-0.2 m = fast hand, giant cat 0.57 m = lifts its paw, elephant = blinks; finale 6092/6095/6126 = things burst into fireworks; church 6655, highway memory 5063/5091 = behind the camera). Fixed: shark in the finale (5443) now changes place deep under the snow; big wave 4499-4575: octopus arms at measured places (ARMX/ARMY, tool tools/findx.py) - none in front of the car, none through duck/whale/shark/ship. Still running: forest, highway, town (t/pops/).

## 28 Dec 22:20 Swedish time: what the critics found in finished pictures and in the last chorus, and what was done
- Suit: brush-like dirt replaced by wiped soot (soot.py). Wings: brown glow was self-light, now cool white. Hat fur calmer. No fangs. Night shot 4575-4674 is drawn again (aside in the queue).
- Sea 1 darker face, sea 2 shark with spray and mist: both drawn again (aside 3572 3788, set_sea 1,2).
- Last chorus rewritten: bat swings back properly; he waves at the elephant (wing folds away, elephant has its own lamp); stone and moon with a heave and a breath; golden shield, he is pushed by every blow, gathers and throws his arms open; every thing flies into the sky and bursts exactly where it is (FAN, MORE, flight()); train with headlamp and puffs.
- 22:55: church looked at in 55 small pictures: face was too dark (lighter now, fewer smudges), loose feathers looked like black flakes (real white feathers now), firework glow softer. Forest 11 snow dust looked at: soft, good; drawn again (aside 1008 1092, set_forest 11).
- STILL TO DO: detector for highway 1166:2343 and town 2343:3447 (started again 22:56 Swedish time), picture check of night, finale and church when they are drawn.
- IDEA for the end: a YouTube thumbnail (1280x720) from the last chorus (golden shield with T. rex and shark, about picture 6062) or shot A (5474), drawn in good quality without motion blur.
- 23:25 Swedish time (28 Dec): octopus shot 4026-4108 looked at in motion: great. But the submarine (shots 6-7) slid up through the road like through paper: now the road bursts open where it comes up (O['rim'] = ring of broken plates, pieces and dust start at SUBT = picture 4101.4, hole under the hull, plates stay away from the car). 4102-4114 moved to r_sub28; queue: set_sea 9, then set_sea 6,7,8. Test pictures: t/repl/p/*_y2.jpg.
- Highway detector 1166-1826 read: truck logs swap without a visible jump, puffs near the camera fade, 1750 and 1810 (inside the car) nothing to see. Rest 1820-2343 and town 2343-3447 is running (t/pops/set_highway_0.txt, set_town_0.txt).
- Duck shot 4232-4286: first pictures good (car comes out behind the pillar while the duck slides down).
- 00:05 Swedish time (29 Dec): jump check highway + town finished: no real pops (icicles break on the beat, trees and houses pass the lens, dust behind the glass). Duck shot 4232-4286 finished and good. Town shot 2 (2501): broken ice lay right in front of the lens and hid the car: icicles(..., away=83.35) moves what fell before the cut onto the road. Overview of the whole town with the new code: t/repl/p/*_t4.jpg.
- 00:20 Swedish time (29 Dec): whole town looked at in 104 small pictures with the new code: good. Fixed: 3266-3316 the camera cut the left mirror open (clip .8, mirror .8 m away: black hole), now clip=.4. Same overview for highway (t/repl/p/*_h4.jpg) and forest (*_f4.jpg): running / next.
- 00:55 Swedish time (29 Dec): the cut 4172/4173 (submarine -> duck) showed almost the same view on both sides (91 % alike) and looked like a hiccup: now one smooth take (camera of sea shot 8 starts where shot 7 ends, nocab=-1 in both). 4173-4185 moved to r_duck28. New tool t/cuts.py finds such cuts (run it on the finished film).
- Highway 1599-2342 and forest 585-1165 looked at in small pictures (*_h4, *_f4): good. First halves: *_h5, *_f5 (t/overview.sh).
- 01:12 Swedish time (29 Dec): forest and highway completely looked at in small pictures with the new code (*_f4 *_f5 *_h4 *_h5): all good, nothing to change before they are drawn.
- 01:27 Swedish time (29 Dec): sea shots 4026-4286 (octopus, submarine, duck) finished and looked at in motion: all good. Join 4172/4173: one take, same motion blur (Shot key join=1 in film.py).
- 02:25 Swedish time (29 Dec): sea shot 10: the falling tower now hits the road with a wall of dust, snow, sparks (burn out: Chunks.set burn=) and pieces over the whole width; 4334-4368 moved to r_tow29/ and drawn again by the same queue line. TOWX = front of the fallen tower.
- 03:27 Swedish time (29 Dec): sea shots 10 and 11 (4287-4435: falling tower with crash, jump, whale) finished, looked at, no jumps in between. Whale's back fin passes 25 cm beside the car (y -3.05 against -2.8): not through it.
- SAFETY COPY (files of this computer were GONE after the 3-week pause in December; the next pause is 5 days): private page "Angel film safety copy", slug 8905de50-aa61-43a4-a97a-04afc8f50c13, version 1798511053-520f, 37 clips = 827 pictures + sound + small own textures. Refresh before the pause: t/safe.py, new clips.json, publish_files (64 MiB a call). If r/ is empty after the pause: 3d/REBUILD.md.
- 04:26 Swedish time (29 Dec): sea shots 12 (inside the car, giant wave behind) and 13 (4464-4481, chase) looked at zoomed: good, no jumps. Speed checked with stat.log (film.py writes the steps of pictures 2 and 3 of every job): preparing 6 s, 3 rays 44 s (water, foam) -> nothing to save without losing quality. eta.py: sea 44 s, inside at sea 90 s. Forecast 67 h of drawing.
- 05:17 Swedish time (29 Dec): sea shots 13 and 14 up to 4549 looked at zoomed: great, no jumps. Queue restarted 05:16 (stops 07:16 at its 2 h limit). Safety copy refreshed: version 1798517804-7249, 941 pictures.
- 06:30 Swedish time (29 Dec): sea shots 1 (3572-3638) and 14 looked at: good. New: gulp() in set_sea.py = foam where duck, shark and whale go under when the last wave breaks (the duck was gone from one picture to the next); 4555-4574 moved to r_gulp29/, drawn again by the queue line "set_sea 14 1".
- 07:20 Swedish time (29 Dec): sea shots 1 and 2 (3572-3788) finished and looked at, zoomed and with the jump test: good (3668 and 3704 = planned bump on the beat). New splash seen in 4555-4559: good. Safety copy refreshed: 1168 pictures (version 1798525016-1df3). Queue restarted 06:15 UTC, stops by itself at 08:15 UTC -> restart before that.
- 08:35 Swedish time (29 Dec): looked at the end of the wave and the first 64 pictures of the big night shot (0). Three real mistakes found and repaired:
  1. mist cards of the wave passed the car and cut the road with a straight edge (4573/4574): `past()` in mist() keeps them behind the car. 4561-4574 -> r_mist29/, drawn again by "set_sea 14 1".
  2. teeth: with the head up the back upper teeth hung down like fangs (my note of 28 Dec "teeth at 4640 are fine" was wrong). mouth.py: RISE lifts them further back (gum too), darker tones, blunter canines. All sets drawn from now on get it.
  3. windscreen: the glass (alpha .06, almost white) lay over his face like fog at night. kit.GLASS = colour of the glass, set before Car() in every set: night/final/church (.10,.12,.125), day sets (.24,.28,.27), sea keeps the old one (drawn already, must not change inside a shot). Night shot 0 also has +80 % light inside the car.
  Old night pictures 4575-4638 -> r_teeth29/. Queue order now: sea 3,4 / sea 14 / night 0-3 / memories / ...
- 09:20 Swedish time (29 Dec): bridge shot 3 (whale's eye beside the car) looked at 3789-3831: good, no jump at the restart. It is finished with the old teeth (mouth_a.py, only for "set_sea 3"), everything else gets the new ones. Safety copy refreshed: 1211 pictures (version 1798532258-f49b). Queue restarted 08:15 UTC, stops at 10:15 UTC -> restart before that.
- 10:20 Swedish time (29 Dec): bridge shots 3 and 4 (3789-3947) finished and looked at, zoomed and with the jump test: good (3915/3916 = planned shake when the whale lands; join 3894/3895 clean). The whole bridge scene is then done except 4568-4574 (running). Next: night 0-3.
- 11:20 Swedish time (29 Dec): the bridge scene is COMPLETE (3447-4574, all looked at). Night shot 0: 4575-4648 drawn with clear glass and new teeth, looked at zoomed and with the jump test: good. Safety copy refreshed: 1362 pictures (version 1798539388-c916). Queue restarted 10:15 UTC, stops at 12:15 UTC -> restart before that.
- 29 Dec 12:24: night shot 0 taken OUT of the queue (4575-4790) while the angel's body is repaired: put 'set_night 0 1' back as first line, move r/04575..04758 to r_half29/ first
- 29 Dec 12:55 (Swedish time): FOUR CRITICS looked at 3447-4745 (45 findings, full list: workflow wf_fac0301e-af0). Checked the worst ones myself and repaired:
  * night 0 + 1: the angel looked like half a man growing out of the roof -> cling(lie=1, kick): lies flat, legs in the wind, really wipes his forehead; camera a bit higher; focus was 100 m away (joint positions are measured from the angel himself, not from the road) -> face sharp; road at night duller (looked like black water)
  * sea 7: 4th octopus arm was switched off in full view -> sinks; sea 8, 9: seam down the duck's wave -> one pattern; sea 11: foam like carpet (one 44 m ring) -> lace, spray where the wave runs over the road; sea 12: driver stiff -> head back, eyes shut for a moment, body on the song's clock; sea 13: arm went through the duck -> 12 m further out; whale was missing until 4531 -> rides in the wave from the start
  * all old pictures of these shots: r_crit29/ (4109-4286, 4369-4531), r_half29/ (4575-4758), r_n1_29/. Queue: night 1,0,2,3 then sea 7,8,9,11,12,13,14 (4499-4531 only), then as before
  * LOOK WHEN DRAWN: join 4531/4532 (new/old), the whole of night 0 and 1 in motion, 4418-4435, 4157-4171
  * known and left: main cable through the pirate ship's sail, cables stay up when the tower falls (4326-4360), whale through hangers (3858-3896), hanger through the shark (3692-3697), no tail visible on the shark in the spray, nobody on the pirate ship, brown broken bridge pieces, end of the wave (4558-4574)
  * safety copy: refresh when the new bridge pictures exist (it still holds the old ones)
- 29 Dec 13:30 (Swedish time): the HALO was only a glowing stick when the camera was level with it. New helper cast.halofix (runs inside kit.mirror, as soon as the camera is known): a shot with halo=1 / halo=-1 tips the ring towards the camera (upper / lower side), never less open than ~17 degrees. Set in night 0,1 (1), final A,B,C,E,G,H (-1), church 3 (-1), 6, 8 (1). Measured all shots of night, final and church (t/hm.py). Not measured: the memories (look when drawn).
  * night 1 is drawn again from the start (old: r_stick29/), order in the queue now: night 0, 1, 2, 3, then sea repairs
  * new window glass checked in final and church: good
- 29 Dec 14:35: the two big CABLES came down with the falling tower (before: they stayed up in the air with nothing holding them, 4287-4368). sea.py Bridge.tfall + dropped(), set_sea.py topple(t) = angle of the tower. Old pictures: r_cable29/ (82), set_sea 10 is in the queue again. Bench looked at: 4295 4318 4328 4334 4340 4352 4366 (cables stay on the tower, rush over the camera, lie beside the railing), 4371 4400 4430 4470 4495 (fine), 4531 against old 4532 (join invisible).
  * halo measured in the memories of bridge (.62-.75) and highway (.29-.86): fine, no change
  * decided: thin hanger cables in front of shark/whale/octopus stay as they are (hardly seen in motion)
  * halo in the memories of town (.29-.37) and forest (.43-.58): fine too. All scenes measured now.
- 29 Dec 14:38: queue restarted (stops at 16:38 Swedish time at the latest)
- 29 Dec 15:35: reveal (night 0) looked at 4576-4722: very good, but his LEG stood straight up behind his head inside the halo like a pipe (4676-4722). cast.cling lie: legs wide apart now (.50), bench 4668 4690 4708 4715 4745 4775 and 5152 5158 5164 fine. Old pictures 4655-4722: r_pipe29/ (68); join at 4654/4655 checked. 4575-4654 stay.
  * order now: night 2, 3, then rest of 0 (4655-4790), then 1
  * the whole last chorus looked at in 32 small tests (shots A-E, 5425-5881): everything clear, no mistakes
  * safety copy refreshed 15:17 (version 1798553811-600d): new 4560-4709 (4655-4709 are the ones with the pipe leg); 4109-4531 and 4287-4368 in it are still the OLD ones
- 29 Dec 16:30: rest of the last chorus looked at in 29 small tests (shots F-I, 5884-6286): fine. Night 2 (5247-5288) looked at zoomed in and in motion: sharp, alive, smooth. Queue restarted 16:18 (stops at 18:18 at the latest).
  * next: small tests of the church shots 0-9 before they are drawn; look at night 3, rest of night 0 (4655-4790), night 1
