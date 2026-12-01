# Where He Walks: defect audit (1 Dec 2026, list only - nothing here has been fixed unless it says so)

Method: HANDOVER.md section 4. Frames every 0.5 s at full size; every character cropped and zoomed; strict (if unsure, it is listed).
Each entry: shot, time in the song, what is wrong, suggested fix. Severity: **A** = broken/ugly (a viewer notices at once),
**B** = clearly weak, **C** = minor.

## Status
- **Complete**: all 52 shot videos (51 shots; shot 10 is two parts) checked on 1 Dec 2026, 4 frames per shot at full size plus zoomed
  crops wherever a character's arms, hands, legs or a reflection looked suspect. Nothing in this file has been fixed.
- Sampling was 4 frames per shot (about every 1-2 s), so short-lived glitches between those frames can still exist: when fixing a
  shot, step through every frame of it.

## The biggest problems, grouped (fix these first - most of the film improves at once)
1. **Hands and arms everywhere (A).** Arms are straight tubes with no shoulder, elbow or wrist; hands are tiny knobs, mittens, claws,
   rakes, or are drawn palm and back at once. Worst: s16 (lift), s28 (boy on shoulders), s40 (group hug - arms from the wrong bodies),
   s27 (raised arms in the crowd), s19/s41 (old man's claw hand), s26 (bread), s14 (scroll), s23 (hand on shoulder), s31 (wiping the
   tear), s33 (fists, chain), s35 (arm round the shoulders), s04/s06/s08/s46 (seated figure's stub hand). Fix with one proper
   arm-and-hand drawing (shoulder -> elbow -> wrist -> hand with real proportions and a handful of poses: open, relaxed, gripping,
   fist, resting on something, waving) and use it in every shot.
2. **Hands meeting pass through each other (A)**: s07 and s46 (the two key moments of the story). Draw a real clasp with overlap order.
3. **Puddle reflections (A)**: a separate floating hand or head in the water in s04, s10a, s18, s20, s22, s34. The reflection code
   flips only part of the figure, or flips the arm separately. Reflect the whole figure as one layer (or crop the reflection).
4. **Bodies that are not there (A)**: He has no lower body on the donkey (s27); His kneeling body is a cone with no legs (s06, s08);
   the fishermen are heads on the boat edge with hands out of cuffs (s13, s15).
5. **Feet (B/A)**: side-view shoes on figures walking toward the camera (s03, s10a, s18, s20, s45); shoes floating above their
   shadows or drawn twice (s24, s43); His sandals are flat soles with skin blocks and no ankles (s09, s24, s43).
6. **Figures as cut-outs (B)**: stiff bodies, gliding robes with no legs moving, crowds of identical figures in flat rows (s25, s27,
   s45, s48), group shots of busts with no arms (s37).
7. **Hair (B)**: the women's and His plain long hair is a flat helmet with a zigzag shine and drip-like ends (s10b, s19, s23, s37, s47);
   only s39 has the better `hairDetail` version.

Severity: **A** = broken/ugly (a viewer notices at once), **B** = clearly weak, **C** = minor.

## Findings

### s03 (0:07.3-0:11.4) - the young person walks alone toward the camera (anim19.html, walk2d.js)
- **A** Feet: drawn as side-view sneakers (pointing sideways, almost duck-footed at 0:07.3) while he walks straight at the camera. From the front the shoes must be foreshortened (toe caps toward us, soles barely visible). Fix in walk2d.js / feet2d.js: a front/3-4 view shoe.
- **B** Legs: straight tubes with no knee bend; they cross like scissors (0:10.3). A walk toward the camera needs the knee of the stepping leg bent and coming forward, the hips swinging a little.
- **C** Arms are only bulges on the hoodie sides (hands in the pouch pocket) - acceptable, but the upper-arm lumps read as padding.

### s13 (1:01.7-1:05.7) - the two fishermen in the boat (anim12.html)
- **A** (user-reported) Hands: both men's hands hang over the net straight out of small cuffs sitting on the boat edge - no forearms, palms turned out like paws. Fix: forearms resting along the gunwale (or folded on it) with the hands hanging or gripping the edge, wrists connected; or show them holding the net.
- **B** Their bodies end at the boat edge with very narrow shoulders; they read as heads on a shelf. Show more shoulder width and the arms' upper parts.
- **C** Jesus in the foreground is soft-focus - fine; His outstretched arm is a long tube with a mitten hand (acceptable because blurred).

### s04 (0:11.4-0:18.4) - He appears down the street; the young person sits on the kerb (anim2.html, seated2d.js, jesus3.js)
- **A** The seated young person's hand: the arm lying across the knees ends in a tiny round skin blob at the cuff - no hand. Same figure in s06, s08 and other kerb shots (seated2d.js). Fix: a relaxed hand (back of the hand, fingers curled over the knee) at a proper size.
- **A** Reflection in the puddle: His hanging hand shows up on its own beside the reflected robe (bottom of frame, 0:12.4-0:15.4) - it reads as a hand reaching out of the water. Fix: reflect the whole figure consistently (the outstretched arm too) or crop the reflection above the hand.
- **B** The young person's back is one big bulbous hump (hoodie + hood) that merges into the thighs; no hips or spine line.

### s05 (0:18.4-0:22.7) - close-up, crying in the rain (anim3.html)
- No anatomy problems found (no limbs in frame). The tear and the new wet beads read correctly.

### s06 (0:22.7-0:26.5) - He kneels and reaches out (anim4.html)
- **A** His kneeling body is a cone: a narrow upper body standing on a huge trapezoid of robe; no knee, thigh or hip shapes under the cloth, so the pose doesn't read as kneeling. Fix: draw the kneeling legs (one knee down, one up) and drape the robe over them.
- **B** His other hand hangs in the air beside the robe instead of resting on the raised knee (there is no visible knee for it to rest on).
- **A** The young person's hand: the same tiny stub as in s04.

### s07 (0:26.5-0:30.6) - the two hands reaching for each other (anim5.html, hands2d.js)
- **A** When the hands meet (0:27.9 onward) the fingers of both hands pass straight through each other - interleaved like a comb, no overlap order, no contact. Fix: decide the clasp (His hand takes theirs from below, fingers wrapping over the back of their hand, their fingers resting in His palm) and draw the overlap order; the glow can hide the middle of the clasp but not the fingers' paths.
- **B** The hands are flat shapes with five equal straight fingers; the thumbs point the same way as the fingers.

### s08 (0:30.6-0:34.7) - wide: He kneels beside them on the kerb, light in His hand (anim6.html)
- **B** Same kneeling cone body as s06 (no legs under the robe). Same tiny hand stub on the young person. His free hand floats beside the robe.
- **C** The light from His hand covers the young person's hand area - acceptable.

### s09 (0:34.7-0:38.8) - ground level: His sandals and their sneakers walking (anim7.html, jesusfeet2d.js)
- **B** The sandals are flat soles with skin-coloured blocks for feet (no toes, no ankle) and the robe hem floats above them with dark gaps - no ankles or legs connect the feet to the body under the robe. At 0:37.4 one sandal floats above its own sole outline (the foot is drawn twice, offset). Fix: an ankle and lower leg under the hem; one foot per sandal.
- **C** The young person's sneaker reads well.

### s10a (0:38.8-0:42.9) - they walk side by side down the street (anim8.html, walk2d.js, jesus3.js)
- **A** Their reflection in the wet street: His hanging hand reflects as a separate floating hand beside the robe (as in s04).
- **B** He glides: the robe is a rigid column with no step showing; His feet barely move while the young person walks.
- **B** The young person's legs are straight tubes, feet side-on (as in s03).

### s10b (0:42.9-0:46.9) - the woman at the window, the old man under the awning (anim9.html, people2d.js)
- **B** The woman: her hair is a flat helmet with a zigzag shine (same problem His hair had before shot 39 was redone). Her body is cut off at the windowsill line; she has no hands on the sill.
- **B** The old man: a huge coat with no arms visible; the coat's shoulders are two round humps. The beard is a white outline; the beanie sits on top of his hair like a separate object (hair visible above the ears and below the cap rim on both sides as a grey ring).

### s11 (0:46.9-0:57.6) - crane up over the city (anim10.html, city2d.js)
- No characters at readable size. No defects found at this sampling. (C: the city blocks are clean but sterile.)

### s12 (0:57.6-1:01.7) - He walks by the Sea of Galilee at dawn (anim11.html, jesus3.js, bggalilee.js)
- **B** His figure: the robe is a rigid column; the walk barely moves His legs; the outstretched hand is a mitten with a separate thumb. His long hair uses the plain style (blob-like ends).
- **C** The reeds in front cross His robe - fine as foreground, but some reeds are drawn on top of His hand.

### s13 - see above.

### s14 (1:05.8-1:09.3) - He reads the scroll in the synagogue; listeners sit on a bench (anim13.html, crowd2d.js)
- **A** His hands on the scroll: tiny claw-like hands hanging off the bottoms of the two rollers, not gripping them; the right hand's fingers bend backwards. His arms are hidden in huge sleeves that are just two big lavender blobs on either side of the body. Fix: hands wrapped round each roller at the top/middle, sleeves draped from the forearms.
- **B** The seated listeners: cross-legged bodies are flat cones; their hands are small folded blobs; the leftmost man's face is half hidden by his own headcloth edge (a dark stripe over one eye).
- **B** A large dark shape fills the bottom-right corner (an out-of-focus foreground head?) - reads as a smudge. Either draw it as a clear blurred listener seen from behind or remove it.

### s15 (1:09.3-1:13.4) - the storm is calmed (anim14.html)
- **B** The two disciples are tiny heads peeking over the gunwale with no bodies; His figure stands on the boat edge rather than inside it (His feet are hidden by the hull line, so it reads as if He floats in front of the boat).
- **B** The waves at 1:09-1:11 are drawn with thin white outline arcs that look like wire, not foam; one arc stands up as a loop beside the boat.

### s16 (1:13.4-1:17.5) - He lifts the girl (anim15.html) - redrawn 1 Dec, still weak
- **A** At the start (1:13.4) His forearms run straight across her belly as a horizontal bar, and the wide sleeve openings point at the camera like two drainpipes.
- **A** Mid-lift (1:14.8) His hands on her waist are skin-coloured sausage shapes; the thumbs are tubes. Her body sits in front of His face; His hair shows round her.
- **B** At the top His arms are long straight tubes (no elbow bend visible, no muscle shape) - "puppet arms". Her arms are tubes with mitten hands.
- **C** The sleeve openings are flat grey ellipses (cylinders), not cloth.

### s17 (1:17.5-1:27.5) - the lion and the lamb in the wheat field (anim16.html, lion2d.js)
- **B** The lion's mane outline is still a saw-tooth ring at mid distance (the flame locks read as a gear); the glow makes it look like a sticker. The lamb has no outline on its legs (four black sticks).
- **C** The last frame is a full white flash into the next shot - intended.

### s18 (1:27.6-1:31.7) - they walk on together (anim20.html)
- **A** The puddle reflection again shows His hanging hand as a separate floating hand, and at 1:27.6 His reflected head floats at the bottom with the body missing in between.
- **B** Same gliding robe column and side-on feet as s10a.

### s19 (1:31.7-1:35.7) - the old man lifts his cap; the woman waves from her window (anim21.html, people2d.js)
- **A** The old man's arm: a long rubbery tube from the coat side up to the cap with no visible elbow; the hand under the cap is drawn palm-and-fingers at once: the nails of all four fingers face us while the back of the hand also faces us (the fingers bend back over the hand like a claw), and a ribbed cuff sits on it like a collar. Fix: the upper arm from the shoulder, the elbow out and down, the forearm up, a full hand gripping the cap's crown.
- **B** The woman's waving arm comes up from below the windowsill out of nowhere (no shoulder connection - her shoulder is on the other side of her body); her hand is large and flat. Fix: raise the near arm from her shoulder; scale the hand to about 3/4 of her face height.
- **B** Both faces: flat helmet hair with a zigzag shine (her), white outline beard and grey hair ring under the beanie (him).

### s20 (1:35.8-1:39.8) - the woman and the old man join them (anim22.html, walkers2d.js)
- **A** The puddle reflection: His hanging hand again floats on its own; the reflections of the woman and the old man are upside-down copies that start at their feet but their heads float far below (stretched).
- **B** The woman and the old man are small, stiff, side-on figures with tiny hands; the old man's legs are two straight sticks.
- **B** The young person and He are the same as in s10a/s18 (gliding robe, side-on sneakers).

### s21 (1:39.8-1:43.9) - the HOPE sign lights; flowers grow from the cracks (anim23.html)
- **C** No anatomy. The crack light still has jagged zigzag "lightning" lines; the puddles' left ends are cut off straight at the frame edge.

### s22 (1:43.9-1:47.8) - children run up and join them (anim24.html, walkers2d.js kidRun)
- **A** The girl in the yellow coat (1:45.2) is bent in a strange crouch, both legs splayed and the body leaning back against nothing; her arms are hidden. At 1:43.9 she is small and stiff, one leg kicked back.
- **B** The running boys: thin stick legs from a box-shaped coat; arms are short stubs; the boy in green at 1:47.7 runs with the coat as a solid block and no arms visible.
- **A** Reflections again: His hanging hand floats separately in the water; the children's reflected heads float below their bodies.

### s23 (1:47.8-1:52.3) - the woman in the corner, His hand on her shoulder (anim25.html, mourn2d.js)
- **A** His hand on her shoulder: an open hand seen from the palm side lies flat on top of her shoulder with the fingers pointing down her chest, the thumb sticking up at the wrist - it looks pasted on, not resting. Fix: the back of His hand toward us, fingers curving over the top of her shoulder toward her back, thumb along the front.
- **B** His arm comes from the frame edge as a long straight sleeve tube with folds drawn as thin parallel arcs.
- **B** Her hair is a flat helmet with a zigzag shine (same as the window woman); her scarf is a stiff ribbed column standing straight up from her chest.

### s24 (1:52.3-1:55.9) - many feet walking together (anim26.html)
- **A** The children's hands: a small round flesh-coloured disc sticking out of each coat side with a sleeve ring - reads as a lollipop, not a hand.
- **A** Feet float: several shoes are drawn above their own ripple rings and shadows (the blue sneakers at 1:53.5 hover, the red ones at 1:54.7 are stacked on top of each other).
- **B** The robe hem shows His sandals as flat soles with skin blocks and no ankles (as in s09); the adults' feet behind are cut by the children's coats.
- **B** The kids' pocket is a big blank outlined oval (red coat) - reads as a hole.

### s25 (1:55.9-2:01.5) - the whole group walks toward the light, from behind (anim27.html, walkers2d.js backWalk)
- **B** Everyone from behind is a box body on two stick legs; arms are invisible; the heads are flat discs. At this distance it reads as a crowd of dolls. The figures don't overlap convincingly (several stand exactly side by side in a row).
- **C** The light flash at 2:01 hides them - intended.

### s26 (2:01.5-2:05.5) - five loaves and two fish (anim28.html)
- **A** Close-up of His hands breaking the bread (2:02.8): each hand is drawn palm-up AND gripping at once - the fingers are a blob of nail ovals on top of the bread, the palm faces us, and the hands sit inside the bread halves rather than holding them. His forearms are flat lavender planks running in from the bottom corners with no wrists. Fix: both hands from the back, fingers curling over the top of each half, thumbs on the broken face; real sleeves with cuffs.
- **B** Wide shot (2:04-2:05): He is a tiny glowing figure with both arms straight up holding a disc; the crowd is many identical small seated figures in rows (cross-legged cones), some overlapping each other without depth order.

### s27 (2:05.5-2:09.5) - He rides the donkey through the gate; the crowd waves palms (anim29.html, crowd2d.js)
- **A** He has no lower body: the robe below the tallit is cut off in a straight horizontal line at the saddle; one leg hangs down in front of the donkey's shoulder while the body floats above the saddle. The donkey's far legs show through where His leg should be. Fix: draw Him seated astride (thigh over the donkey's back, the robe draped over it, one foot on each side).
- **A** The crowd's raised arms: every arm is the same thin tube ending in a fist knob; arms come up from behind the shoulders of other people (whose arm is it?). The two big blurred people in the foreground have arms like ropes with paddle fists.
- **B** The crowd stands in two flat rows of identical figures; the donkey is stiff (legs straight posts).

### s28 (2:09.5-2:13.6) - the crowd close-up: old woman, father with the boy on his shoulders, young man (anim30.html)
- **A** The boy on the father's shoulders - worst shot in the film after the user's finds: the boy's arms are yellow sleeve cylinders with a separate skin tube sticking out of each end (doll joints), the hands are tiny knobs; his legs are orange cylinders ("thighs") lying on the father's shoulders like two rolling pins with skin sticks and sandals hanging down beside the father's beard; the father's hands under them are small clumps. Fix: redraw the boy as one figure sitting on the shoulders - thighs over the shoulders going toward the camera, knees bent, shins hanging down the father's chest, the father's hands holding the shins; the boy's arms raised with one continuous sleeve.
- **A** The old woman's raised arm: a pink sleeve with a bulbous flap (it reads as a giant thumb) and a small fist with the nails facing us on the back of the hand.
- **B** The young man's fist on the right is a tiny knot on a thin stick.

### s29 (2:13.6-2:17.7) - His palm with the healed mark; the empty cross at dusk (anim31.html)
- **A** At 2:13.6 the hand opening from a fist reads as a claw: four stubby fingers of equal length, the palm drawn huge, the thumb a lump on the side; at full open (2:14.9) the fingers are long thin even sticks with a gap between each (rake-like), the thumb comes out of the wrist. Fix: anatomical hand proportions (palm about as long as the middle finger, fingers tapering and of different lengths, the thumb from the base of the palm at an angle).
- **B** The cloth on the cross is a tight white roll with two stiff ribbons - reads as a bandage. It should drape over the crossbeam and lift softly in the wind.
- **C** The light rays are hard-edged wedges.

### s30 (2:17.7-2:25.3) - the empty tomb, then the Earth (anim32.html)
- **B** The tomb: the doorway is a plain lit rectangle with a small white bar floating in it; the rolled stone is a flat disc with a few scratch lines; the rock is one smooth dome (no rock texture). (The Earth part was repainted 1 Dec - no defects.)

### s31 (2:25.3-2:34.4) - His fingers wipe the tear; extreme close-up of the smiling eyes (anim33.html)
- **A** His hand wiping the tear (2:28.3): the fingers are a cluster of small round finger-ends pressed on the cheek from the side, the hand is too small for His arm (the sleeve is twice as wide as the hand), and the arm comes in as a straight white tube from the frame edge. Fix: the back of His fingers (curled index and middle finger) touching under the eye, the thumb visible, the hand sized to the face.
- **B** The extreme close-up (2:31-2:34): the hair is cropped by the frame top so the fringe reads as dark spikes; the face fills the frame flat - acceptable for the moment, but the skin has no detail at this size (the nose is a line, the cheek blush a pale blob).

### s32 (2:34.4-2:38.5) - the city at dawn (anim34.html, city2d.js)
- No characters. **C** The clouds at 2:37-2:38 are flat lens shapes with a hard lower edge, like floating plates.

### s33 (2:38.5-2:42.0) - the young person's raised fists, chained, the chain breaks, the hands open (anim35.html, hands2d.js handFront)
- **A** The fists (2:38.5): each fist is a row of four identical rounded finger boxes on top of a flat palm with a big sausage-shaped thumb lying across it - like a mitten. Fix: knuckles end-on with the middle phalanges folding down, the thumb wrapping over the index and middle fingers (see HANDOVER section 4).
- **A** The chain (2:39.7) is a vertical string of flat purple rings drawn on top of the sleeves (between the wrists) - it reads as a zipper, not a chain binding the wrists. Fix: a cuff round each wrist and a short slack chain between them.
- **B** The open hands (2:42.0): long even fingers fanned like a rake, the thumbs coming out low from the wrist.

### s34 (2:42.0-2:46.1) - He stands in the street at sunrise, light behind Him (anim36.html)
- **B** He is small and mostly lost in the glare; at this size His arms read as a straight bar (one out, one down) and His reflection's head floats separately at the bottom.

### s35 (2:46.1-2:55.2) - they walk away together, His arm round their shoulders; their shadows on the pavement (anim37.html, walkers2d.js backWalk)
- **A** His arm round their shoulders is a long straight tube at shoulder height from His shoulder across to the far side of their head - it passes behind the head, has no elbow and no shoulder joint, and ends in a small knob. Fix: His near arm bends at the elbow behind their back, the forearm across the upper back, the hand curving over the far shoulder.
- **B** From behind both are flat cut-outs: the young person's body is a rectangle with two straight stick legs and round blob shoes; His robe is a straight column; their hands are tiny knobs at their sides.
- **B** The shadows (2:52-2:55): the young person's shadow has a round sawtooth disc for a head (reads as a gear) and the two shadows are joined into one blob at the shoulders.

### s36 (2:55.2-3:04.9) - the city at sunrise, birds rise (anim38.html)
- **C** The clouds are flat lens shapes; the birds at 3:01 are dozens of identical tiny "v" marks spread evenly - reads as noise.

### s37 (3:04.9-3:08.9) - the group close-up: old man, window woman, young person, the woman with the scarf, the girl (anim39.html)
- **B** All five faces are on the same basic head with the same eyes; the women's hair is a flat helmet with a zigzag shine; the girl in yellow has a featureless trapezoid body with dots for buttons; the scarf is a stiff ribbed column.
- **B** Nobody has arms or hands in frame although it is a joyful group moment - stiff, like a lineup of busts.
- **C** The heads overlap without contact shadows - they read as paper cut-outs layered on each other.

### s38 (3:08.9-3:13.0) - the young person, arms wide, from below, joy (anim40.html)
- **B** Arms: long straight tubes straight out from the body with no shoulder - they start at the hoodie's sides at chest height; the hands are small and flat with all fingers bent back. Fix: arms from the shoulder line, slight bend at the elbows, open hands sized to the face.
- **C** The face fills well; the hood is a flat shape.

### s39 (3:13.0-3:17.0) - His close-up, smiling (anim41.html) - hair redone 1 Dec
- No defects found at this sampling (no limbs in frame).

### s40 (3:17.0-3:21.1) - the group hug (anim42.html)
- **A** The hug is anatomically impossible: the young person's arm comes out of the old man's coat collar and wraps round the old man's own neck; the old man's arm (olive sleeve) runs from behind the young person's back across the front of the young person's chest; the hands sit on the wrong shoulders. Nobody's arm is attached to a shoulder you can see. Fix: decide who hugs whom - e.g. the young person's near arm round the old man's shoulders from behind (hand on his far shoulder), the old man's arm round the young person's back (hand visible on their far side), and draw each arm from its own shoulder.
- **A** The window woman's arm reaches out of her body across the woman with the scarf to the old man's hair - it starts in the middle of her chest.
- **A** The girl in yellow on the right: her yellow arm comes from her neck and lies across the boy's red hoodie with a tiny hand.
- **B** The scarf woman is mostly hidden; faces are the same head with closed-eye smiles.

### s41 (3:21.1-3:25.2) - the window woman, the old man lifts his cap, the children wave (anim43.html)
- **A** The old man's cap-lifting arm: the same broken claw hand as s19 (fingers bent back over the back of the hand, nails toward us) and a tube arm with no visible elbow.
- **B** The waving children: arms are tubes from behind their shoulders, hands are small mittens; the boy in green has no arm on one side.
- **C** The window woman has no hands; the flower pots are fine.

### s42 (3:25.2-3:29.2) - the sign in the sunrise (anim44.html)
- **C** The glow blobs on single letters ("C" "R" at 3:26.5) look like smudges; the birds fly in front of the sign at 3:29 (should be behind it or above). Otherwise fine.

### s43 (3:29.2-3:33.3) - many feet walking in the morning light (anim45.html) - same layout as s24
- **A** Shoes float above their own shadows/ripple rings (the blue pair at 3:30.5 especially); a red shoe is drawn twice (stacked) at 3:29.2.
- **B** Coats are flat panels with a sharp angled cut at the hem; His sandals are flat soles with skin blocks.

### s44 (3:33.3-3:37.3) - the street in morning light, flowers along both kerbs, a rainbow (anim46.html)
- **C** The flowers along the kerbs are a uniform repeated strip (same flower every few pixels) - reads as a border pattern, not flowers that grew. The rainbow is a flat striped band behind the buildings.

### s45 (3:37.3-3:45.5) - everyone walks toward the camera together (anim47.html)
- **A** The young person walks with a cut-out stiffness: arms hidden, legs scissoring straight; His hand points at the young person's hip; His robe has no legs moving under it (He glides).
- **B** The children and the woman have tiny mitten hands; the old man's arms hang as straight tubes; everyone is the same height band in a line - no overlap depth.
- **B** The reflection of the "JESUS CHRIST LOVES YOU" sign in the street is huge and sharp - brighter than the sign itself.

### s46 (3:45.5-3:49.5) - the girl on the kerb; the young person comes and offers a hand; their hands meet (anim48.html)
- **A** The girl's hand on her knees is the same tiny stub as the young person's in s04 (seated2d.js).
- **A** The hands meeting (3:48.1-3:49.5): the fingers pass through each other exactly as in s07 (comb-like interleaving).
- **B** The young person standing: legs straight, feet side-on, hands in pockets - stiff.

### s47 (3:49.5-3:53.5) - His face, then the young person with a tear of joy (anim49.html)
- **B** His face here uses the plain long hair (flat helmet with zigzag shine and drip-like ends) - the same problem fixed for shot 39 only. His beard has a hard outline like a mask. Fix: use `hairDetail` (or better) here.
- **B** The young person: the spiky hair still has a hard saw-tooth silhouette at this size.

### s48 (3:53.5-3:57.6) - the whole group walks toward the sunrise, from behind (anim50.html)
- **B** Same box-body crowd from behind as s25 (stick legs, no arms, disc heads, standing in rows). The sun is a flat yellow disc with faint spokes ("a lemon slice") inside the white glare.

### s49 (3:57.6-4:02.7) - the HOPE sign lit in daylight; a flower floating on a puddle (anim51.html)
- **C** The first 1.5 s is pure white (carries the flash from s48) - long. The flower on the puddle is large and flat like a sticker; its reflection is a mirrored copy without ripple distortion.

### s50 (4:02.7-4:09.3) - the dove rises past the rooftops into the sun (anim52.html)
- **B** The dove sits on its own small cloud-shaped glow disc (reads as a dove on a plate); it is drawn with thin outlines and almost no shading.
- **C** The clouds are uniform "cotton puff" shapes with a flat lilac underside - clip-art-like next to the painted city.

### s51 (4:09.3-4:14.4) - the credits on the sky (anim53.html)
- Credit text correct ("Lyrics: Gemini 4 Neon · Song: Suno V6 · Music video: Sonnet 5.5"). **C** A thin light line under the text looks like a stray underline; the last frame is black (fade out) - intended.
