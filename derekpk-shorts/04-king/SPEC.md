# 04: "I used to rule the world" - King Nebuchadnezzar (Daniel 4), anime edit

Story: the king of Babylon stands on his palace roof and says "Is not this great Babylon, that I have built?" A voice from heaven takes the kingdom from him.
He is driven out and lives like an animal: eats grass, wet with dew, hair like eagles' feathers, nails like birds' claws. After seven times he lifts his eyes to
heaven, his mind returns, he honours God and gets his kingdom back. "Those that walk in pride he is able to abase" (Daniel 4:37, KJV).
Never draw God as a figure: only light, clouds opening. No idols, no pagan gods, no dragons on the walls (lions and flowers only).

Look: Attack on Titan (WIT Studio). Read ../STYLE.md. Real frames are for study only: never trace, never copy a character, never put them in the repo.

## 1. DEPTH - the director's most important note: "his face seems flatter than the Attack on Titan one"
Seen when our old face stands next to real frames:
1. The head is really TURNED (30 to 45 degrees) and tipped, never square to the camera. The nose breaks past the far cheek or covers the inner corner of the far eye;
   the far eye is about 60 % as wide; the far outline goes in at the eye socket, out at the cheekbone, in at the mouth, out at the chin.
2. ONE big shadow shape covers a third to half of the face and follows the form: temple, round the cheekbone, down to the jaw. Not a thin strip along the edge.
   The far side of the nose, the eye sockets and the space under the lower lip belong to it or to the same logic.
3. On top of the flat colours lies a soft airbrush: skin darker and redder towards the edges and the hair, a little lighter where the face comes nearest (nose, near cheek).
4. The nose is a solid thing: lit bridge with one small hard highlight, dark side plane, shadow on the cheek, nostril as a small wedge.
5. Shadows have their own hue (redder, more saturated in warm light; bluer in cold light), and a slim lighter reflected light near the jaw edge in the dark part.
6. Things throw shadows on each other: hair and crown on the forehead, nose on the cheek, beard and jaw on the neck, head on the shoulder.
7. The eyeball is a ball in a dark socket: lid shadow on top of the white, iris curved with the ball, dark top, light bowl at the bottom, one big and one small light.
8. Near things are bigger (wide lens): in a close shot from below the jaw is broad and the forehead goes back, from above the other way round.
9. The ear has a dark inner shape. The neck is a cylinder with a big cast shadow.
10. Lines: thin and almost black, thicker in the outline and where two things meet, thinner inside. Never the same thickness everywhere.
Test: turn the picture to grey and blur it. The head must still read as a solid ball with a nose sticking out.

## 2. The king: the same man in all three stages (about 42 years old)
Never changes: long hard face, strong straight nose with a small bump, heavy straight brows, an old scar that cuts through the brow over HIS LEFT EYE (the eye on the
right in the picture when he faces us), high cheekbones, black hair swept back from the forehead, black full beard with moustache (mouth stays visible).
Hair and beard are near black in EVERY light (#1d1a1f base, #100e13 shadow, shine only a bit lighter). Only shine, edges and a slight tint follow the light.
- `glory`: eyes cold grey-green (#8fa39a, dark ring #2a3432). Hair to the shoulders in a few big heavy waves. Beard to the collar bone, squared at the bottom, big flat curls hinted
  with a few shapes (never rows of comb lines). Gold crown: a band with eight-petal flowers and one blue stone (#2456a8) in front, and tall stepped battlement points like the walls of
  Babylon. Lapis blue robe (#1f3564, shadow #131f40) with heavy gold fringe laid over one shoulder, broad gold collar, gold lion-head clasp, one gold ring in the ear he shows.
- `beast` (changed 23 Dec, 17:55, see "More drama, nothing disgusting"): no crown. The same strong man, thinner cheeks, CLEAN skin. Long dark hair in broad clean shapes that flow in the wind, long beard. Eyes amber (#d8a63a). A man's hands with nails only a little long. Wrapped in the long torn rest of his blue royal cloak with pieces of the gold hem.
- `humble`: long hair with a few grey locks, beard combed by the wind, face lifted to the light, eyes grey-green again and full of tears. Simple rag or robe, no crown (or the crown held down, given away).
Skin, golden light: #c98a58, shadow #7d4634, deep #45242a. Skin, storm light: #b3a59a, shadow #7f7478, deep #4e4a58. Skin, dawn (humble): #d9ae86, shadow #97675a, deep #5b3f4a.

## 3. Units and functions (so that parts from different hands fit together)
Head units, same as front.js/head.js: centre x=530, top of the skull y=100, eyes y=578, tip of the nose about y=735, mouth y=810, chin y=940 (beard goes further), neck foot about y=1080.
Head functions draw in head units: `(X, m, o)`, m true = only a white silhouette (needed for outline and edge light), m false = colours and ink.
o = { stage:'glory'|'beast'|'humble', light:'gold'|'storm'|'dawn', eye:'calm'|'angry'|'closed'|'wild'|'tears', mouth:'shut'|'grit'|'shout', op:0..1.2 (how open), t:0..1 (loop phase), wind:0..2, dusk:0..1 (fury shadow over the eyes), jx, jy (look direction) }
Wrappers for figPlate, placed on the 1080x1440 frame: `kingTQ({x,y,s,rot,...o})` three-quarter view, `kingSide({...})` profile facing right, `kingBack({...})` from behind. s = scale from head units.
Everything new gets the prefix `k`/`king`/`K_` or lives in its own const object, so that files never clash.

## 4. Engine
`bench.js` draws single pictures (example inside the file). `engine.js`: `still(fn,{t,cold,raw,w,...lens})`, `S`, `layer(X,plate,cam,parallax,alpha)`, `inCam`, `loop(n,fn)`, `pick(list,t,fps)`, `paint(fn)`, `CAM`.
`fig.js`: `figPlate(draw,{grade,rims,ink,iw,titan})` turns a draw function into a plate with outline and edge light. `rims`: [dx,dy,alpha,softness,colour], the light comes from the side opposite to dx,dy.
`head.js`: clouds (`cumulus`), `clump`/`clumps`, `shine`, `irisP`, `dusk`. `tools.js`: `pen` (tapered line), `lineP`, `fillP`, `within`, `cr` (smooth curve through points, in core.js).


## Which file draws him (decided 23 Dec, session after the helpers)
- `king3d.js` is THE king: a sculpted head, so depth and likeness are the same from every angle. `k3Head({x,y,s,yaw,pitch,stage,light,eye,mouth,op,t,wind})` gives a plate for `layer()`. Light comes from the side he faces (so the near cheek falls into shadow round the cheekbone); give `L` only when a shot needs it.
- Best angles: yaw 20-70 either way, pitch -12 to +17. Not yaw 90 (the eye breaks up); for a strict side view use `kingSide` from `king.js`.
- `kingbody.js`: `kRoof()` (from behind, broad warrior's back, cloth is simulated) and `kBeastWalk(p)`. `world.js`: `K_babylon` (its own lens: `K_babylon.lens`).
- `design.js`: the four look pictures (APPROVED by the user 23 Dec 14:54: "Yes, animate the king") (`KD.roof/glory/beast/humble`) with grass, rain, skies and glow to reuse in shots. Pictures in `look/`.
- Colour grade: use `gd:.22-.30` with the king; the full film grade turns his blue robe green.

## The edit (built 23 Dec, afternoon)
- `shots.js`: every shot `S.name`. Drawings are kept with `dr('shot|key',f)`; `$|key` is kept for the whole film. New drawing 8 to 15 times a second, the camera moves every frame.
- `edit.js`: `TL` = [from beat, to beat, shot, options]. Beat b is frame `.9 + 13.04*b`. Cuts, whips, shake on the beat, words, verse and end card live here.
- `kingbody.js`: `kKneel(o)` (same man kneeling), `kHands({c,claws,beast,back,one,gold,cam})` (c = how far the fingers bend). `king3d.js`: `only:'crown'` (crown alone, spins round its middle), `lift` (crown that comes down on his head), `amber` 0..1 (eye colour), `nocrown` gives him loose hair.
- `node render.js sheet prefix_ 60,95 480` draws single frames, `node render.js out.mp4` the film (about 4 pages at once), then `withsong.sh` and `deliver.sh`.

## Pen work on the face (23 Dec, 17:25, after putting him next to real frames again)
- Shocked or screaming: pen hatching on the forehead, under the brows and under the eyes, a dark airbrushed shadow round the eyes, small sweat drops.
- Angry or beast: short hatching under the eyes and the dark shadow, no sweat. Tears and humble: faint warm hatching on the cheeks.
- Pen strokes are uneven (length, gap, height). Evenly spaced strokes look like a comb.
- Hair: near black with a slightly lighter lit side and long thin strands. No shiny band across hair or beard.
- After the crown comes back: open soft lids, inner brows up, no crease between the brows, chin level.

## More drama, nothing disgusting (the director, 23 Dec 17:55: "Make it much more dramatic and less disgusting"). This stands above every older line
- He is a FALLEN KING, a tragedy, never a creature. Never again: ribs or spine, naked thin limbs, claws, blotches and dirt on the skin, wet strings of hair, tongue or throat, sweat, a body crawling at the camera, chewing.
- The drama comes from light and size: a black shape against ONE strong light (sun, lightning, gate, moon), a small man under a huge sky, rays, rain, wind in cloth and hair, a held breath before the hit, two frames of pure white or black on the hit.
- Every sky has one source of light and big clouds (`bigSky`), dark at the top. Dawn is dark blue above and only the sun is white.
- Never the same framing twice in a row. The calm part goes: first light in the dark field, he looks up, the eye turns from amber to green, the tear against the sun, the endless field, he stands up, he gives the crown back, he kneels.
- Signs that tell the story without words: Babylon mirrored in his eye until the lightning, its lights going out while he lies in the grass, the gate closing behind him, the crown held up to God.
- The first picture is there at frame 0 (no fade), close on the crown.
