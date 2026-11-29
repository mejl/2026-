# Where He Walks — 2D anime version: progress log

All drawing is done in code (Canvas 2D in headless Chromium): no 3D, no image generation.

## Toolkit (built so far)
- `lib2d.js`: smooth shapes (Catmull-Rom), tapered hand-inked lines, cel shadows clipped inside shapes, glows, sparkles.
- `char2d.js`: character model rig. A landmark head that turns consistently (front, 3/4 left/right); anime eyes (thick lash line, tall iris, two highlights, blink), brows, 3/4 nose, mouth with smile/open, short beard and moustache, centre-parted long hair in clumps with pointed tips and an angel-ring shine; cel shadow on the side away from the key light.
- `body2d.js`: Jesus' tunic (V neck) and white prayer shawl with blue stripes, cel-shaded, with folds.
- `bgneon.js`: painted out-of-focus rainy neon street (bokeh, blurred sign, rain), foreground rain, colour grade.

## Stills
- `kf1.png`: first attempt, poor (head too small, eyes misaligned, blob moustache).
- `sheet1.png` / `sheet2.png`: model sheet (turnaround) v1/v2.
- `kf2b.png`: key frame v2, Jesus close-up in the rainy neon street.

## Session log
- 27 Nov, 12:20-12:45 CET: hair v3 (`hairClump` / `drawHairV3`): broad clumps from the centre part, each with a cel shadow half, soft root shade, tapered ink edges (thicker on the shadow side), a cool neon rim on the far side, hair falling over the near shoulder, loose strands and a single angel-ring shine. Removed the sawtooth highlights and the lump at the temple. Still: `kf3c.png`.

- 27 Nov, 13:20-13:50 CET: face pass: beard now grows from the sideburns along the jaw (trimmed, with strand texture and a lit band) instead of a chin strap; moustache is a shaped mass joining the beard at the mouth corners; kinder arched brows that thin outward; blush toned down for a grown man; subtle key-light highlights on forehead, cheekbone and nose bridge. Still: `kf4.png`.

- 27 Nov, 14:20-14:50 CET: lighting pass. New `light2d.js`: the character is drawn on its own layer and lit to sit in the night scene (night-colour ambient multiply, cool shade gradient on the side away from the light, warm key-light pool on the face, rim lights cut from the figure's own silhouette: cool neon on the far edge, warm on the near edge). Shawl got form shadows along the outer edges, inner-edge thickness at the neck opening and soft fold shadows falling from the shoulders. Still: `kf5.png`.

- 27 Nov, 15:20-15:45 CET: hairline + depth: the front curtains now sweep lower across the forehead (narrow centre-part V that frames the face), clumps further back are darker for depth, two stray strands across the forehead, forehead shadow follows the new curtain edge. Shoulders: rounded shoulder caps with arms going down, an arm crease and arm-side shading under the shawl. Still: `kf6.png`.

- 27 Nov, 16:20-16:50 CET: second character, the wanderer (sad young person), on the same rig: new rig options (younger shorter jaw `chinK`, bigger eyes `eyeK/eyeH`, iris colours, slimmer neck, sad brows + mouth, tear), short messy hair (`drawHairShort`: bangs to the brows with pointed tips, side clumps, crown shine, loose strands; back of the hair drawn behind the face), navy hoodie with the hood down rolled around the neck, drawstrings, seam and pocket (`hoodieBody`, slighter build). Model sheet: `sheet_wan3.png`.

- 27 Nov, 17:20-17:50 CET: first two-character key frame (`kf3.html` -> `kf7b.png`): new in-focus street background in one-point perspective (`bgstreet.js`: cel-shaded building faces with window grids, far warehouse with the neon sign, wet road with neon reflections, pavements, lamps, haze); Jesus as a full figure (`fullbody.js`: long robe, sash, shawl to the knees with blue stripes and tassels, one hand reaching out, sandals) lit warm with a soft light pool and reflection; the young person in the foreground framed from the chest up, cool light with a warm rim from His side, a tear.

- 27 Nov, 18:20-18:50 CET: Jesus full figure v2 (`fullbody.js`): sloped shoulders, shawl draped over the upper arms with rounder caps, bell sleeves, a reaching arm whose sleeve connects at the shawl edge and ends in an open hand (palm, four fingers, thumb), a relaxed far arm with its hand in the sleeve opening, A-line robe with a walking step (the front leg lifts the hem, a lit knee ridge, long folds), a hanging sash end, front foot forward. Turnaround test `fig2.png`; key frame re-rendered `kf7c.png`.

- 27 Nov, 19:20-19:50 CET: street background v2 (`bgstreet.js`): each side is now 5 buildings with different heights, colours and window styles (grids with blinds, strip windows, balconies), lit shopfronts with coloured awnings, vertical neon signs (24H, CAFE, MOTEL), rooftop water tanks and antennas, cables strung across the street. The young person's head now bows (pitch sign fixed) and the hoodie has wet highlights and raindrops. Still: `kf7d.png`.

- 29 Nov, 06:18-06:35 CET: street background v3 (`bgstreet3.js`, key frame `kf8.html` -> `kf8c.png`). Rebuilt on a real camera model (pinhole camera 1 m above the road, every receding line meets one vanishing point; the old version's buildings did not converge and had sky where tall buildings would be). Painted without ink lines, the way anime background art is done (only the characters carry line art). Buildings with floors, lit/dark windows (curtains, blinds), balconies seen from below, air conditioners, drain pipes, lit shops and closed shutters with notices, awnings, vertical signs that face the camera (fixed the bug that showed only one letter), rooftop tanks/antennas, a skyline in the gap of sky, atmospheric haze with distance, a low hall at the end of the street with a warm open door and the neon sign on its roof. Ground: kerb stones (top and side face), pavement tiles, gutter and drain grates, manholes, worn road paint, asphalt grain, a glowing vending machine. Wet road: the whole scene is re-projected with height negated to get mirror-exact reflections; blurred vertical streaks on the wet asphalt (stronger toward the horizon), sharp mirror images in puddles, real-size rain rings. Utility poles with lamps and wires converging on the vanishing point. Jesus is placed by the camera model (feet on the ground line): His light falls on the walls, kerbs and wet road, and He is mirrored in a puddle in front of Him.

- 29 Nov, 06:35-06:45 CET: the young person redrawn as a full figure (`seated2d.js`, key frame `kf9.html` -> `kf9b.png`): sitting on the kerb, knees up, arms crossed on the knees, chin on the forearms, looking down at the wet road (3/4 view facing the street, far side offset toward the vanishing point). Slim anime limbs, hoodie with the hood bunched behind the head, elbow/waist folds, jeans with knee and ankle folds, sneakers, fingertips peeking from the cuff. New wet messy hairstyle (`drawHairMessy`): the silhouette is made of pointed clumps (no smooth helmet), crown clumps sticking up, uneven bangs, nape clumps, wet strands and long thin wet highlights. Head rig: new `lightRight` option (cel shadow and highlights mirrored for light from screen-right; hair clumps shade the side away from the light). Camera moved 1.6 m toward the left kerb (`cx`) so the seated figure fits large; both characters are placed by the camera model. Lighting: cool night ambient, warm rim only on the edges facing Him, cool rim from the lamp on the hair, contact shadow, reflection. Background: broken neon sign "HOPE" with the O unlit beside Him (can light up later in the video), dark sign panels, near shop dimmed with shelves of goods and posters.

- 29 Nov, 06:45-06:50 CET: Jesus full figure v3 (`jesus3.js`, key frame `kf10.html` -> `kf10b.png`): redrawn as a 3/4 walking pose turned toward the young person (the old body was frontal under a 3/4 head and read as a box). Tapering silhouette (shoulders > sash > flaring hem), the forward knee pushes the robe out and the hem swings, a cel shadow that follows the form (under the arm, round the hip, down the trailing leg, under the sash), long folds from the sash, blousing, the inside of the back hem. Mantle round the shoulders with a rolled collar, two panels with blue stripes and fringes. The far arm reaches out toward the young person in a wide sleeve that hangs under the forearm; new `openHand` (palm, four curled fingers, thumb, creases, ink contour) for both hands. Puddle under Him enlarged so His whole reflection sits in it; the unlit O of "HOPE" now shows as a dead tube.

- 29 Nov, 06:50-07:00 CET: polish + first motion test. Heavier outer contour on both characters (`inkOuter`: thin inner lines, firm silhouette, a warm lighter line for Him), `kf11.html` -> `kf11b.png`. Jesus' walk cycle (`jesusWalk` `phase`): key A (far leg forward) and key B (near leg forward) with in-betweens blending every outline point, the planted foot sliding back while the other swings forward with a lift, body bob at the passing position, the near arm swinging against the legs (sheet `walk1.png`). Motion test `anim1.html` -> `motiontest1.mp4` (5 s, song 11.38-16.38 s): static painted background plate; characters on twos; rain and rain rings on ones; He walks slowly toward us with His light and reflection following; the young person breathes and blinks; the dead O of "HOPE" flickers on as the chorus sings "loves"; a slow camera push-in. Character reflections now keep their shape on the wet road (a puddle only sharpens them).

## Honest quality assessment (kf2b)
Reads as an anime-style illustration (webcomic / light TV-anime level). Not yet studio quality:
- hair is flat (needs more clumps, overlapping layers, light/shadow shapes, strands over the shoulder);
- face needs refinement (forehead/hairline, jaw shape, more expressive eyes, line weight variation on the silhouette);
- lighting is basic (needs a proper key/rim light pass, colour-tinted shadows, highlight shapes on hair and cloth);
- clothes are simple (folds, shawl drape, tassels).

## Honest quality assessment (kf10b, 29 Nov)
The frame reads as an anime scene with a clear story: a lonely young person on the kerb in the rain, Jesus walking toward them with His hand held out, the broken "HOPE" sign beside Him. Background: painted, correct perspective, wet reflections. Both characters now have readable anime poses. Still short of studio quality: line work is uniform (studio key animation varies the weight more), faces are simple at this distance, clothes have few folds compared with a studio drawing, the feet are blobs, the near shop's goods look like toy blocks, and nothing moves yet.

## Next
1. Motion: the walk is gentle but subtle at this size - more visible robe swing and hem motion, hair and mantle fringes swaying; the young person slowly lifting their head at the end (they notice the light).
2. Drawing polish: sandals with toes, mantle panels draped (not flat strips), the near shop's goods smaller and varied, more cel-shade contrast on the young person's clothes.
3. Then the next shots in story order (see the shot list in ../mv6/data.json).
2. Fix the far-side hair bulk of the short style in 3/4 views.
2. Model sheets for the wanderer (sad young person in a hoodie), villagers (men and women), the widow.
3. Backgrounds: street (wide), village, Sea of Galilee at night, hillside, tomb at dawn, cross on the hill, city at dawn.
4. Animation layer: limited animation (poses held on 2s/3s), blinks, mouth, hair sway, walk cycle, camera pans/zooms, FX (rain, light, sparkles, speed lines).
5. Shot-by-shot assembly to the song (51 shots, timings from ../mv6/data.json), render to video.
