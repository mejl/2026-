# Short videos: the rules for every video in this folder

Set by the director on 22 Dec 2026.

- **Format:** TikTok style but 3:4 - 1080x1440, 30 fps, H.264 + AAC (changed from 720x960 on 22 Dec 2026).
- **Delivery:** the finished file is sent in the chat (max about 30 MB). That is the only way the director can watch it.
- **Never** show or mention the GitHub username anywhere.
- **End card, the same every time:** black, "Created with <model>" / "Effort: <level>" / line with a diamond / "Directed by DerekPK".
  Use `endcard/card.html`: `draw('Claude Opus 5.6','Extra', alpha)`. Name the model and effort that really made the video. From 23 Dec 2026 the director uses Extra with Ultracode: from 24 Dec 2026 write `Effort: Extra + Ultracode` (the director's wording, with the plus sign; finished videos keep what they have).
- Most earlier videos show a Bible verse on black (serif, small gold reference) just before the end card.

## Motion: never freeze (the director, 23 Dec 2026)

"It's too simple so far like AI slop where you flip it like an manga book not moving every frame." and "Remember this for next time also to not freeze this much." This rule stands above looks: a plainer drawing that moves beats a beautiful one that stands still.

- **Every living thing in the picture gets a new drawing on every frame (30 a second).** No held pose with only the camera, cloth, rain or light moving on top. No loops of 4 to 12 drawings.
- **In every shot someone does something with a beginning and an end:** he walks, turns, reaches, falls to his knees, stands up, looks up. Anticipation, action, follow-through; cloth and hair react late.
- Even in a still moment he breathes, blinks, his eyes move, hair and cloth live, the head shifts a little.
- The camera moves in real 3D around the figure (arc, follow, rise), not only zoom and slide on a flat picture. Backgrounds live too: clouds, crowds, fire, grass, water.
- Only planned stillness: impact frames, a held breath of at most 1/3 second, the end card.
- **Check it with numbers before sending:** measure how much the figure itself changes from frame to frame with the camera taken away. A shot where he does not change on most frames goes back to work.

## One frame at a time, like the pros (the director, 23 Dec 2026)

"To master this one and make it look like pro anime, I think you need to work super hard one frame at a time, isn't that what pros do?" Yes. The order for every scene:

1. **Key poses first:** where does he start, what does he do, how does it end. The big moment lands on a beat or on a word.
2. **In-betweens:** a new drawing for every frame between the keys. Body leads, then arms, then hands; cloak, sleeves and hair come late and swing on.
3. **Go through the finished frames in a row,** next to each other and zoomed in: hands, feet, edges where cloth is cut off, jumps between two frames, frames where nothing changes. Fix, draw those frames again, look again.
4. **Show it early:** send the director a short clip of the first good scenes instead of waiting for the whole film.

Tools in `04-king/`: `actor.js` (key poses, body, simulated cloak, robe and hair), `live.js` (the performances, living faces with blinks and hair that lags behind), `frames.js` (draws film frames one by one and keeps the finished ones).

## How to work (learned from "Where He Walks")

- **Ask the director as little as possible** (23 Dec 2026: "Stop asking me too much, if I don't answer after 2 hours you decide"). Make the small choices yourself and say what you chose. Ask only when it is really the director's choice, one question at a time. No answer after 2 hours: decide yourself and carry on. Never repeat the question.
- Usage (the director, 23 Dec 2026): one work session an hour. When the 5-hour limit resets in 1 hour or less, go all in with big helper rounds. Otherwise work alone and save usage.
- Show finished test pictures first, with zoomed crops of hands, arms, faces and feet. Build the rest only after the director says yes.
- Look for faults the way a viewer does: every arm goes shoulder - elbow - wrist - hand, hands touch what they hold, feet stand on the ground.
- Simple shapes drawn well beat detailed anatomy drawn badly.
- Animals and people stand on the ground, never on trees or water. Check every scene at full size before sending, also the background.

## Anime look (checked against real frames from Attack on Titan, Death Note, Fullmetal Alchemist: Brotherhood, One Punch Man, Demon Slayer and Pokémon)
- Lines: thin, almost black, even. Never thick or brown.
- Eyes: flat colours, dark top, one white spot. No glitter, no stars, little white around the iris.
- Face: soft cheeks and chin, ear showing, tiny nose. Skin has one shadow tone.
- Hair: a few big uneven clumps. No comb-like strips, no row of shine marks.
- Background: painted (cloud volumes, leaf dabs, slight blur). Never flat shapes.
- Our own characters only. Real frames are for study and never go in the repo or a video.
- Show one still next to real anime and get a yes before animating.

## Songs the director sends
- Cut off the TikTok end jingle and silence, even out the volume, keep pitch and speed. Send back a clean m4a and time the animation to it.
- The song goes in the video file (the director's choice from 23 Dec 2026).

## Chosen anime style: Attack on Titan (22 Dec 2026)
- Liked by the director: the black-haired woman under the grey clouds and the man with closed eyes in firelight. Disliked: the Demon Slayer boy with the sword, the round cartoon boy, the first glittery boy.
- Dusty colours, thin dark lines, a slightly heavier outline round the figure, one big sharp shadow shape on the face, a thin bright edge towards the light, jagged shine in the hair, hair that falls naturally.
- Learned from zoomed real frames: hair is one big dark shape with long spikes, one jagged shine band and thin lines only near the tips. Skin is flat with straight, angular lines and very few marks. Eyes are small and dull, half covered by a heavy black upper lid. Dark hatch bands under the jaw. The head is turned slightly so the far eye just shows.
- Dust and clouds: lumpy noise-shaped banks in four flat tones, never round balls.
- Use side views and strong light. Keep comparing with real frames until the director says yes.
- Christian content only: skip song lines that go against it.

## Edit style (from the reference clip the director loves)
- First 12 to 15 s: one glowing word at a time on black, timed to a deep voice; each word stretches and squeezes. Key words bigger and coloured.
- Short black, then the first picture bursts out of a zoom blur on the drop.
- On every strong hit: white flash, smear and colour split for about 5 frames, then clean. Slow zoom and light shake all the time, a jump closer in long shots.
- Cuts are fast pans or zooms with blur. The blur mirrors at the edges so no picture edge ever shows.
- Light burns out to white, never yellow-green. No strobing: at most two flips in the black-and-white hit.
- Zoom in on small figures too: they need a face, hands and clean arms.
- The first frame is never plain black: glowing eyes or something moving from frame 0.
- Behind key words, a dark glimpse (about half bright) of the story. Never let a word cover eyes or a head.

## Faces and hands from the front (checked against real frames)
- Head turned a little, so the far half of the face is narrower. Brows press down on the eyes, one long lock falls between the eyes, the nose is almost only a small shadow, one flat shadow on the far cheek. No bags or cheek lines: they make him old.
- Hair is not a helmet: uneven top, tufts sticking out at the sides, spikes behind the neck.
- Hands are bony: straight edges, hard knuckles, tendons. Never round sausage fingers.
- Full figures use the same detailed head as the close-ups (`head2`), also when small. Never a simplified face.
- Show size like Attack on Titan: the giant hazy and half hidden by clouds, people tiny and black in front.
- Whole-body movement: draw the poses (contact, down, passing, push-off, flight), lean forward, cloth streaming behind, on twos to 24 drawings a second.
- The villain needs a face that moves: jaw in at least 4 steps, teeth, tongue, deep creases, eye glowing under the helmet.
- Light in hair: thin, broken up in 2 or 3 pieces, only a little lighter than the hair. Never one even zigzag (looks like a paper crown).
- Backlight shots: figure dark, thin bright edge all the way round, haze between near and far.
- A scream: eyes wide open with white under the iris, brows pressed down on the eyes (angry, not scared), thin shadow lines between the brows, big round mouth with teeth and tongue, creases round it.
- The big hit: one continuous angle. Eye opens wide as it comes, black and white frame, head thrown back, pieces flying almost still in the air, close-up, he tips out of the picture.
- Cracks: sharp corners, dark line with a thin bright one inside. Never curved, never like lightning.
- Eyes: ink ring, dark top, light amber bowl at the bottom, thin spokes, one big and two small lights. Brows press down on the lids when he is ready to fight. Mouth straight: corners up is a smirk, corners down looks worried. No short lines on the cheeks (reads as blushing).
- Hair: tufts on the crown from every angle, never a smooth dome.
- What he holds must meet the hand: check where cords and shafts start.
- Something stuck in the ground must still show its shape: only the point is buried, or a spear looks like a shovel.
- Dust and cloud pictures need ragged sides, not just a ragged bottom, or a straight cut shows. Feet need grass over the sole.
- Look at new shots at full size in the finished file, not only in small pictures.
- Big, scary figures get the rough finish (`rough()`): jagged strokes where light meets shadow, blotches, thin brown lines, heat steam. Clean polygons with thick black lines look like a Western cartoon.
- Lightning: one thick jagged main bolt that thins out, with branches that start on it. Never loose straight sticks.
- David: hair shine in two tones, a big soft band with long teeth and a bright one inside it. Worn, blotchy cloth with small groups of short strokes at the folds. The face stays clean.
- Best kind of shot: eyes over a sleeve or cloak, close and tilted, wind and rain across. Hide the mouth completely or show all of it.
- No drawn hoops or loose curved strokes as shock waves: they look like rings or feathers. Flying pieces, light and rays are enough.
- Look at small marks (cracks, scars) on their own: does the shape accidentally look like something else?
- Never put the word on top of the thing it names: move the picture so both can be seen.
- Show why: soldiers who are afraid need the giant in the same picture.
- Loose hair: uneven sizes and gaps, lying in the direction of the hair. Even spikes look like a gear wheel.
- Time everything from a whole second of the song: the director can only pick 0:38, not 0:38.42. Measure the finished video against the song before sending.
- The first frame is the cover and the hook: a full, strong picture, never black.
- Hair close to the head: about 1.5 times as wide as the face, not twice. No small marks beside the mouth (old man), no short upright strokes on the cheeks (blushing).
- Check movement as a strip of 12 frames in a row: a figure that keeps one pose for half a second looks frozen.
- A cross must show more stem below the bar than above it, also when a figure stands in front of it: otherwise it reads as upside down.
- Capes always move in the wind (`windy(n,fn)`), also when the figure stands still.
- When the camera follows a jump, check the bottom and side edges of every frame: painted skies end at 1310.
- David's hair: round smooth dome, one lock lying flat, long locks falling down along the face, parted fringe with one long strand between the eyes. Never two tufts on top (horns), never spikes standing out sideways or down the back (saw teeth).
- Nobody stands like a statue: standing giants breathe, eyes flare on the beat.
- Goliath's crest is a brush of thick horsehair (`plumeP`): smooth arc, thin uneven bristles, a lit band. Never a row of triangles. His beard ends in thin curved locks.
- The stone in his forehead is angular and fills the hole: a round one in a dark hole looks like a third eye.
- A screaming mouth moves (`op` in headF/head2, `YELL` in edit.js).
- Faces act: eyes shut and snap open ON a beat, the head tips back in a roar, Goliath's eyes narrow. No face shot is one frozen drawing with only the camera moving.
- Small round metal (rivets) is skipped in the ink-free pass (`if(!NOINK)`), or the shading filter smears it into dots.
- No steam over a close-up face: it reads as smudges.
- Clenched teeth (`mouth:'grit'`): small, angular, square with the corners slightly DOWN (a raised corner reads as a grin on a phone, a big arch as crying), 4 tooth lines at most. Big round teeth look like dentures, folds from nose to mouth make him old.
- A giant hand is a heavy fist (`fistP` with Goliath's colours), never thin spread fingers. It lands on a beat, with clouds in front of the wrist and the same rim light as the head.
- Text part: David has his eyes shut (`S.vow`) and lifts his head into the light. His eyes open for the first time at the drop, never before.
- Broken lens (`glass`): straight radial cracks from the point that hit, inside the frame, few cross cracks, crushed bits at the centre. Curvy lines with many cross links look like a spider web.

### Film look (23 Dec, after comparing with real frames again)
- Evening light is gold, cream and brown. No pink or purple skies, no lime yellow. The sun is white hot in the middle.
- Clouds: bright hard edge towards the sun, dark underside. Mist at the giant's legs is soft, or it reads as rocks.
- A giant is shown from far below: big legs, small head, mist at the knees, birds at the chest, David tiny and black in front.
- Tense shots are tilted. Cinema bars in calm shots, and they snap open when the action starts.
- Blurred sparks only near the sides and only warm: discs over a face look like dirt.

## The same character in every shot (from the finished David edit)
Seen by a viewer (Gemini): David's hair and shading shift between running from the side and the close-ups from the front. Two causes: the hair turned from black to rust brown in warm light, and the side and front hair were drawn separately with different shapes.
- Before any shot is built, make one character sheet: front, side, behind and full figure next to each other, in every light the video uses. Fix the differences there.
- Hair keeps its own colour in every light. Light may only change the shine, the edge and a slight tint of the skin. Shadow shapes on the face follow the same rule from every angle.
- The same locks in every view: one long lock between the eyes, the same tufts on the crown, the same length at the neck. Count them.
- One light per scene, so two shots next to each other never look like two different times of day.
- Before the final render, put one still from every shot of him side by side and ask: is this the same boy?

### Drama without disgust (the director, 23 Dec)
- "Make it much more dramatic and less disgusting": suffering is shown with posture, light, weather and distance, not with ugly bodies. No veins, ribs, claws, dirt, sweat, tongues or strings of wet hair, in any video.
- 23 Dec 2026, night, the director: "It's not dramatic enough or emotional, right now it's just strange to watch, the animation is like unnatural, make look more realistic". So: **bodies move from recordings of real people** (`04-king/real.js`), never by sliding between made-up poses. Weight, hesitation, breath. Cloth hangs and drags; it does not fly like a board without a storm. Fewer things at once, so that one feeling at a time reads. A moving body is not enough: compare it with a real person before calling it good.
- A recording alone is not acting. Ask of every shot: what does he feel here, and does this movement show it? A stumble that spins a man round looks like dancing in a robe. Measure before drawing (`04-king/human.js`): hands stay under about 6 m/s, feet that carry him do not slide, and nobody moves so little that he looks frozen.
- The face carries the feeling. If he is big enough for the viewer to look at his face, use the detailed head (`live.mount`), never the small rough one, and place the camera where the face can be seen, not behind his back.
- Look at the small things at full size before sending: a cloak edge that lies flat looks like a sword or a stick (let it sink into the grass or end at the floor), a thumb that points sideways looks like a spike, birds with scalloped wings look like bats, and a body must never be cut by a zigzag line: draw real blades of grass in front (`blades` in `04-king/shots.js`).
- When he bows, his hair hangs down (`hang`), but never in long wet strings.
- Clothes must look like cloth from the front too: folds pulled from the shoulders, a belt that gathers them, creases at the elbows, a light and a dark side. A smooth dark shape looks like a sack, however good the face is.
- After adding anything to a costume (belt, trim, knot), look at it at full size in every pose it appears in: standing, bowed, crawling, from the side and from behind. A belt that is right standing up can poke through the cloak when he crawls.
- **Always show the face.** When a character bows, crawls, falls or lies down, aim the head so that we still see the eyes (three-quarter view, cheek on the ground). A head that hangs straight down is only hair, and hair has no feelings.
- **Give the hands one clear action per shot** (reach, grab, let go, cover the face, pray) and let one shot answer another: he grabs at his city, later the same hand reaches to heaven. Arms held low and wide look like a shrug.
- **Keep the thing that matters in the last picture** (here: the crown on the ground) and never push the camera so close that it falls out of the frame.
- **One heavy gesture beats two quick ones.** Pumping a fist twice is cheering; preparing, closing the hand and lifting it once with the whole weight is power. Two raised arms in a calm scene look like dancing.
- **Hands that carry weight must touch the ground**, and the chest sinks over the arm that carries.
- **For the biggest moments go close**: hips to crown, detailed face, and one change of feeling (blinded, awe, terror) inside the shot.
- Two hands never do the same thing at the same time: one leads, the other comes late and lower. When something is taken from him, he looks at what is left.
- When something huge happens to him, show it wide first, then cut to his face on the half beat, then show the result.
- Hands get lines: palm, joints, wrist. A bare hand looks like a glove.
- Fear in a close-up: small mouth, trembling lips, eyes a little open. Round eyes and a wide mouth look funny.
- Face, neck and hands are always in the same light: a grey face with a brown hand looks glued together.
- Clothes are never a smooth tube: folds start where the body pulls (armpit, elbow, belt), and they change when the pose changes. A few uneven, slanted folds, never even stripes.
- Folds only show in light from the side. Light from behind or straight on makes the cloth flat.

## Stick-figure comedy (from the Christmas video, 24 Dec 2026)
- The director wants trolling and absurd logic: every year or beat gets its own small joke drawn in the picture, not only written.
- Countries that are taken show the real flag, never a plain colour.
- Never put a year on the coming of the Messiah: nobody knows the day or the hour (Matthew 24:36). The year turns into ???? while he comes, then the count goes on.
- Nothing is drawn in front of him: no snow, no props, no numbers.
- Characters speak: the Christian man has the voice "Adam American" (am_adam), the Jewish friend who talks is a woman. Her voice must be TikTok's real "Jessie"; the director heard at once that af_jessica is not her. The real one is in TikTok and in CapCut (free there). Musely only advertises her (not in its voice list), SayVocal's is a lookalike. Put a recording of her in with `voice.py <out folder> <clip>`. Mouths follow the real loudness of the voice.
- The song goes down softly under every spoken line. A speech recogniser must understand every line over the song.
- Every caption joke must be visible in the picture at the same moment, beside the flag's star, not on it.
- The joke is on the over-excited narrator, never on a people. Real history on a map stays correct and is checked against today's news.
- Jesus is shown with respect: calm, smiling, open arms, nothing flies in front of him, no joke at his expense.
- Raised hands go out wide, or they disappear behind the big round head. Speech bubbles never cover a face.
- Someone acts in every shot here too: the guide on the map points, cheers and sulks; while others walk in, he waves.

## Realistic 3D film (from the angel car video, 25 Dec 2026)
- The director wants it "super realistic like it's real life" and filmed "super cinematic and cool angles", 16:9 widescreen, a white Toyota Prius, and something insane going on all the time. Christian, no bad stuff; nobody is hurt.
- The video is exactly as long as his own song; crashes land on the half beats of the song.
- Look at the finished clip, not only at the rendered pictures: the first clip came out purple because the glow was blended in YUV. Force RGB (`format=gbrp`) before every blend, and compare the average colour before and after.
- Nothing hangs or passes in front of his face when he sings, not even the cross on the mirror.
- Many soft smoke or snow cards behind each other turn black when the renderer stops counting see-through layers: keep `transparent_max_bounces` at 64.
- The angel is white, the snow is white: put sky, trees or dark road behind him, and go close enough to see his strained face.
- A joke needs one clear picture: wide first, then push in on the face.

## Sharpness (25 Dec 2026)

- DerekPK: "The quality doesn't look 1080p." Pictures must be **made** in real full HD (1920 wide), not made smaller and enlarged. Never call an enlarged picture 1080p.
- Little motion blur (0.3 of a frame), and in-between pictures as sharp as the real ones: check with zoomed pictures side by side.
- The camera focuses exactly on the eyes of the person the shot is about. Guessed distances were 8 to 14 cm wrong and made every face soft; `focus.py` measures it for every shot before rendering.
- Look at the skin, closed eyelids and lashes in full size before rendering a close-up. People need real eyelashes (`06-angel/3d/lash.py`): without them closed eyes look like empty ovals. Look into the open mouth too: single teeth and a tongue (`06-angel/3d/mouth.py`), never one white band.
- Look at the hands zoomed in: fingers must never go through each other. Praying hands: palms flat together, fingers straight and side by side.
- Nothing half cut off at the edge that the viewer cannot recognise (the hanging cross is whole or not there).
- Wings are made feather by feather in the order of a real wing (`06-angel/3d/wings.py`): long feathers at the hand and arm, rows of smaller and smaller cover feathers on both sides. They fan out when he opens them, the tips stay behind when he flaps, and wind moves them in every picture. Never cut-out picture cards: zoomed in they look like torn paper.
- Wings must never hide his face, cut through the halo or go through the car. Lying on the roof: wings folded back, streaming with the wind.
- A surface pattern on snow needs a fixed direction. Without it every little square of the ground got its own and the snow looked like a chessboard in full HD.
- Give people a skin tone and side light that show the shape of the face; a strong light from the front makes it white and flat.
- Look at every scene again in full HD after each change to shared code, also the scenes that were fine before.

## Before a long render (26 Dec 2026)

- Render one full HD picture of **every** shot first and look at each one zoomed in. This found a cheap red brick wall, a pink spot with an edge in the sky, a camera that looked over the roof of its own car, and zigzag bridge cables, all in scenes that had passed as small pictures.
- Straight lines give 3D away: snow meets the road in an uneven ploughed edge, with exactly the same snow on the road and beside it. Ropes and cables hang in soft curves.
- People need round lips, fingers and eyelids (`06-angel/3d/fine.py`), a flesh-coloured inside of the mouth, and lower teeth that show when they sing.
- A happy face is made in small steps. A strong smile looks like a grimace. Between the words the mouth closes; half open, the lower lip goes down and never lies over the teeth.
- Animals hold their necks like the real animal when they run: reindeer stretch them forward.
- Skies: the evening glow lies flat along the horizon and fades softly upwards.
- Eyes never snap open from one picture to the next: closing or opening takes about a quarter of a second (7 to 8 pictures). Look at the last ten pictures of every shot too, not only the middle.
- Clouds, smoke and fire are flat pictures: where a big one goes through the road or the snow you see a hard straight line. The lower it hangs, the smaller it must be (size up to about 1 x its height over the ground). Zoom in where a cloud touches the ground.
- Giant waves are dark grey-green, never turquoise: white water tumbling from the crest, a marbled web of foam on the face, spray and mist blowing off. Even stripes look like a curtain or like hair.
- Giant animals must be recognised at once: face towards the camera, eyes wide open and following something, real markings, no thick hair over the face. Look at the bare model first; a good face may be hidden under added hair.
- Models with a self-lit surface (glTF 'unlit') look like cardboard cut-outs: kit.lit() gives them a real one. Animals need fur, dark shiny eyes without cartoon whites, and proper harness when they pull something.
- Backgrounds count too: no smooth clay-like mountains. Ridges and gullies in the shape, layered rock, snow on ledges and in gullies, more haze with distance.
- If carved or painted details look blurred on one side of an object, it is usually sky reflection, not blur: lower the shine (Specular IOR Level) of wood, cloth and fur.

## After the critics' round (26 Dec 2026)

Four critics looked at every unfinished shot and found 55 things. The same causes came back again and again:

- **Contact.** Whatever somebody carries, pushes or stands on must really touch the hands and feet. Measure the underside of the object (`06-angel/3d/touch.py`) and put the palms there, never guess a height. Trees stand on the ground of the scene they are in.
- **Nothing hangs in the air or stops in the air.** Strings of lights hang on two poles, wires on real power poles, a hanging cross on a cord that reaches it. A road ends in snow, a parked car has tyre tracks behind it.
- **Broken things look broken:** closed, torn edges. Never a straight cut through an empty box.
- **No real shop names, brands or beer signs** on photographed houses. Cover them with fir branches and lights.
- A near miss needs time: the viewer must see the danger and the car at the same moment, racing towards each other, before it happens. The camera waits at the place where it will nearly go wrong.
- Animals and people keep their faces in the light and towards the camera. A big dark animal from behind is only a lump.
- No arm or steering wheel in front of a singing face.
- Mountains: no single thin pointed cones on the ridge.
- After every change to shared code, let a script look for names that no longer exist before starting a render (`names.py` idea: import every scene and compare).
