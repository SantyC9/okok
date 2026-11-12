---
name: fish-brainrot-dragon-character
description: Build, refine, polish or rebuild Fish a Brainrot aquatic Brainrot characters (Felice and the other 400+) in the approved dragon-style construction, starting from the reference character Felice volcanino v5 and saving to a new revision folder. MUST be used for any new character, any Brainrot model, any Felice or other character name, dragon style, plates, planks, studs, head, neck, belly, head-to-body transition, mouth, jaw, eyes, fins, tail, dorsal ridge, gloss/shine/premium finish, rarity shine, a character rebuild, polish or correction, or any model revision, even if the user does not say "skill".
---

**Superseded for method (2026-10-28).** The owner moved the way to model characters to the Roblox Notes vault: before modeling, grep VAULT_INDEX.md and read the notes in the bridge section Modeling, VFX and world building (Fish a Brainrot/21 - Roblox Knowledge Base Bridge.md: Modeling Fundamentals for Games, Organic and Creature Modeling, Topology and Edge Flow, Low-Poly and Stylized Modeling, Blender Workflow for Roblox Creators). Where this skill disagrees with those notes, the Roblox Notes win. Keep the owner rules and mistake logs (Fish a Brainrot notes 16 and 14), the source image identity and the finished style-2 characters as the visual reference. The plate and dragon construction below is the older method.

**Composition rule (2026-10-29).** Before any new character read Obsidian note `Fish a Brainrot/22 - Style 2 Composition and Base Effects.md`: pick the composition (Don, Whalalero, Torto Dolf, Narval or Squidtoono) from the dataset image and use the Don and Whalalero base effects.

# Fish a Brainrot: character building skill

Reference character: `brainrot_models/revisions/felice_full_v5_2026_10_11/` (blend, FBX, GLB, previews, NOTES.md, `manifests/felice_full_v5_generator.py`). Named the reference by the user on 2026-10-11 ("looks way better now"). v4 (`felice_full_v4_2026_10_10`) is unchanged history. The full mistake history is in Obsidian `Fish a Brainrot/16 - Character Construction Mistakes.md`; read it before a new build.

The user's own words win over this file if they conflict. Log every new mistake to Obsidian note 16 (`python ~/.claude/skills/mistake-watch/scripts/log_mistake.py --domain character ...`, the print must say `logged A<n>`). If the user says to stop something you keep doing, log it and add a rule to section 9 here.

## 1. Scope and approvals
- Which character to build next (user, 2026-10-17; Obsidian note 14 "Character Selection Priority — Aquatic Creatures, Animals, and Hybrids First"): never alphabetical or first filename. Look at the candidates' real images and rank P1 aquatic animals/ocean creatures, P2 animals fused with objects, P3 distinctive non-aquatic creatures, P4 objects with strong identity, P5 basic objects (all seven factors together; ties to the stronger aquatic/animal identity). It sets the ORDER only: keep the source identity and every fusion, keep all rules below, never restart finished work. Queue: `brainrot_models/revisions/identity_selection_priority_2026_10_17.json` (skip `held` names).
- One character per pass. Stop after it for visual approval. Do not touch other characters.
- If the user asks for questions first, ask only (with a recommendation per question) and wait for the answers. Never build before they say go. Their answers are then the spec.
- Do not burn usage: one build, one review sheet, at most one fix round per pass. Run a cheap diagnostic build (geometry only; the generator exits early when env `FAB_DIAG=1`) and look at renders before the full build.
- Never publish, never change economy, never import into Roblox Studio. Do not flip `human_approved` yourself; record "named reference by the user on <date>" instead.

## 2. Sources
- Start from the v5 generator for any character's torso, head, fins, tail, transition and finish. Use the character's own original image (`brainrot_dataset/images`) for colours, expression, eyes and props.
- Never use the roster design studies, an earlier rejected revision (v3f, strips, depth test, hand section) or pass-1/2 transition ideas.
- Save every pass to a new `brainrot_models/revisions/<name>_<date>/` folder (blend, fbx, glb, previews, textures, manifests, NOTES.md). Copy the generator in and edit the copy. Never overwrite another revision's files (repeating a pass inside its own new folder is fine).
- Before editing a `.blend`, check it matches the generator output (hash the vertex coordinates with `blender -b`); if it was hand-edited, stop and ask.

## 3. Construction order (v5)
1. **Torso**: angular faceted trunk, stud lattice of 1- and 2-wide blocks, staggered rows, relief shrinking toward gill and tail root. Loaded as-is from `lego_torso_strip_v3`, with minimal attachment edits.
2. **Head**: low-poly loft, flat planes, hard creases. v5 softens it: one Chaikin pass along the stations, a 15% chamfer on the upper-head corners (cheek line and jaw top stay put), last stations tucked slightly at the neck. Eyes: small octagon sockets on the flat cheek face below the brow, never under a brow overhang. Jaw top edge on the cheek line, running back into the throat. Mouth: slight gape (0.07) at the tip only.
3. **Head-to-body transition (the v5 method; the order matters)**:
   a. Continue the REAL body planks. Read the torso's actual front pieces (islands whose front end is at y -8.5; colour from the top-face UV swatch; 12-20 faces = a plank). For every crown (dorsal/steel) and belly (light/belly) row add piece 1 with that piece's exact width (1- or 2-wide), colour, chamfer, stud scale and joint stagger. Its rear rises to the body plank's top height and it follows the head surface.
   b. Piece 2 is a small finishing piece (slightly narrower, thinner, shorter) tucked under piece 1's front edge. This is the ONLY overlap. About 2 pieces per row; do not run far up the head.
   c. Leave the purple band, the gill plates and the empty crown lane alone. Skip any spot a gill plate already covers (raycast).
   d. Only after that, sculpt the head slightly: swell the head rear and jaw halfway toward the torso underlayer radius between y -10.2 and -8.45 (smooth blend). No dramatic flare, no new silhouette.
   e. Belly: one course only, ending in the same staggered brick edge as the body. Two belly courses read as shark teeth from the front.
4. **Gill**: torso gill plates; body pieces trimmed to the plate's real outline, never removed as whole rectangles.
5. **Fins**: lofted, chamfered roots; ridged tapering blades with a web. Dorsal fin on a ridge mass with small wedge spikes.
6. **Tail**: peduncle sleeve over the torso rear end; wedge root; forked caudal blades.
7. **Side fill**: where a raycast finds bare torso, add torso-style pieces with the same rows and studs.

## 4. Surfaces, colour and finish
- Palette stays the character's own. Felice: navy back, steel grey, purple band, light belly.
- Studs: flat printed texture only (light top, 1px highlight, 1px shadow). Never geometry. One stud per piece, same scale as the body planks.
- Finish (v5): roughness 0.34, Specular IOR Level 0.65, Coat Weight 0.3, Coat Roughness 0.22. Do not go glossier: roughness 0.22 with coat 0.35/0.08 blew whole flat faces to white and read as a colour change. Export a constant roughness map (`textures/*_roughness.png`, 0.34, Non-Color) for a Roblox SurfaceAppearance; Roblox ignores Blender material values.
- Rarity shine: preview only (gloss plus a sweeping area light). Roblox equivalent is `rarity_runtime_modules_2026_10_09/RarityShine.luau`, untested.

## 5. Rig and animation
- Felice itself keeps the v7 armature and its 9 clips (15 bones). Every OTHER character gets its own original rig and swim clips built for its anatomy (legs, tentacles, wing-fins, propellers); never inherit Felice's rig (user, 2026-10-12, A24). Pieces are weighted rigidly to the bone at their centre.
- Underwater motion: legs float and trail slightly back, never planted as on flat ground; heavy characters swim slowly; engines/propellers stay and follow the swim.
- Render swim, personality and showcase frames and crop around the head joint to check for tearing before reporting. Say what was checked.

## 6. Exports and validation
- Save BLEND, FBX and GLB. Re-import FBX and GLB; compare triangles, the character's own bone and action counts, texture.
- Mesh audit: boundary edges 0, flipped faces fixed first.
- Budget: full character under 20k triangles (v5 = 19,628). If a change goes over, cut hidden torso faces first; ask before cutting visible plates.
- Previews: side, opposite side, front, rear, top, 3/4 front and rear, underside, face/mouth/eye/head close-ups, gill and transition close-ups, fin root, tail, gameplay distance, swim frames, plus a before/after sheet for whatever changed (same lights for both versions, a weak under-light so the belly is readable).

## 7. Polish workflow (what worked in the v5 pass)
1. Read the user's images, name what is wrong in one line, look at the real geometry (rings, radii, piece layout) and render the current state from the user's angles before designing.
2. Ask a few questions with recommendations when the target is vague; their answers become the spec.
3. Change one thing at a time in the generator copy; run the diagnostic build; render comparison sheets; judge against the previous version; fix; then one full build.
4. Report: what changed, checks run, what was not tested, open weak spots, one question.

## 8. Reporting
- Name the exact files saved. List checks run and not run (Studio, blink frames). List open weak spots. Ask one clear next-step question.

## 9. Standing rules (from repeated corrections)
- Never restart from scratch. Start from the reference and change only what the user asks for. One change per pass unless the user lists several. Show previews after each pass.
- Never put a dark band or slot where a mouth or jaw joins the head. Never place an eye under a brow overhang or on a socket crease.
- Never remove whole body pieces to clear a fin or gill; trim to the real footprint.
- When continuing a plank pattern, read the neighbouring pieces' real widths, colours and joints. Do not invent uniform courses with their own joints and do not copy only row angles (A5).
- Overlap only at the very last small finishing row of a transition, never as a stacked system across the head (user, 2026-10-11).
- Under the throat use one course and check the front and under-front views for tooth shapes (A4). Planks on a curved head need sloped, not flat, tops.
- Keep gloss moderate on flat-shaded characters; compare a head 3/4 render with the previous version first (A2).
- Check a rear 3/4 view and a belly view of any transition, not only front/top (A3).
- Never claim a check that did not run. Never mark approval yourself.
- Felice gives construction, not the body (A6). Each character needs its own body profile, fins, face and props from its source image, fish type and rarity. Never just scale or recolour Felice. Worked example: `revisions/chili_fragola_identity_2026_10_11/manifests/build_identity.py` (thickness-preserving body warp, per-fin pose, eyes moved onto the face, props raycast onto the surface).

- Identity first (user, 2026-10-12, A23): before modeling, read the source image and write down what the character is based on and every hybrid part. A source that is already a sea/water creature (crocodile, octopus, crab, seal, whale) keeps its own anatomy; never turn it into a fish or shark. Non-aquatic parts may become fins/tentacles/flippers, but signature parts stay (Bombardiro keeps cockpit, engines, propellers; wings become same-size fins that still read as wings). Model upper and lower jaw as separate volumes matching the source. Full list: note 16 "Identity-first rules".
- Colour and tones (user, 2026-10-12, A28): never one flat tone per colour. Make colours slightly more saturated and give each one a tone ramp. Pick each face's tone from a centred soft key light, baked AO and per-plank variation, keeping eye plates flat. Mouth, tongue, gums and body all need tonal detail. Implementation: `identity_refined_2026_10_12/manifests/kit.py` (`Kit.tones`, toned atlas).
- Teeth (A27): root teeth on the real jaw rim by raycast and grow them out of a lip/gum strip. Match the source's tooth size and spacing, with the upper row interlocking outside the lower.
- Head volume (A29): heads are never plain round lofts. Sculpt creases, ridges, cheek and jaw masses, brows and lip lines from the source (`DISP` sculpt hook in `build_refined.py`). Use enough ring sides to hold them, and add low scute plates where the animal has them.
- Limb joins (A30): limbs come out of the body through a real transition, such as a flared root, a fitted cuff or fold seated at the exit point, and fat rolls. Feet get a heel, ball and shaped toes. Weight blends must be wide enough that knees and ankles fold without pinching (check `inspect_motion.py`).
- Necks (pass 3, Avocadini Antilopini): when a body runs into a neck, build body + neck as one loft on a curved spine (`Spine`/`csection` in `build_refined.py`). Halve the plank rows on the neck, with each neck row sitting on two body rows and the merge on a staggered brick edge. End each neck row exactly at the head seam (inside-head test) with one thinner tucked finishing piece. Keep the head a separate clean loft.
- Style reference (user, 2026-10-13): the 4 characters in `identity_refined_2026_10_12/blend` and the way they were built are the style reference for every new character. Follow `identity_refined_2026_10_12/STYLE_REFERENCE.md` and start from its `manifests/kit.py` + `build_refined.py`.


### Latest Group15 r2 correction (user, 2026-10-19 follow-up)

These direct owner preferences supersede conflicting earlier generic art rules. Full source-backed instructions: `output/pdf/group15_followup_review_2026_10_19/CLAUDE_BRIEF.md` and Obsidian note 16, "Group15 r2 rejection and approved blink/fur standards". Modelling scope is the ten Group15 r2 characters only; future principles do not authorize retroactive other-batch edits.

- Blink: use the visual family from Group09 repair (2026-10-15) for most larger eyes or old Group15 (2026-10-17) for tiny eyes such as Don; roughly 1.5 times Don's eye size guides the choice. Never resize eyes to fit a blink tool. Do not introduce the rejected eye19 mask or apply an old action to its unchanged shell. Preserve the chosen approved appearance and verify actual Roblox realization; Group09's scale-driven Blender implementation is not by itself runtime proof.
- Fur: never use sparse tiny hair/strand geometry as a coat. Analyze source length, flow, density and silhouette per zone. Use baked colour/tangent normals, optional roughness, a few broad tapered silhouette clumps and only selectively tested alpha cards. Keep the high-detail bake source out of export. Apply to Gorillini now, preserving bare face/ear openings and banana fibres; adapt the method rather than repeating identical fur on future species. Aim for 8-12k evaluated triangles total where feasible without destroying identity; no splitting to evade total cost.
- Shape: Octopussi loses only the unwanted added crown point; preserve Gorillini's source banana apex. Puffaball's smaller root is fixed to Body, with only its fan moving. Singa's muzzle is short/broad and shaped in profile, never an extended cylinder. Tralalero's legs are shorter but stay bulky; its lower jaw is raised/reseated into both cheek/skull corners with a modest open angle.
- Before any detail, state its source region, target location, representation and acceptance view. Validate the surface named in the complaint: a fan-root containment test cannot prove a stationary peduncle, and tongue clearance cannot prove jaw-to-skull attachment.

- Appeal and finish (owner, 2026-10-26, Jedar A147-A150):
  - Every fin grows out of the body: buried root of at least 0.4 m, dense root stations, a tangent fillet onto the skin, and tone and normals blended at the join. The skin's colour boundary meets the fin's colour.
  - Use a saturated, appealing palette even when the source is grey.
  - An open mouth needs a domed palate, a trough floor, a throat that recedes into darkness, and a real lofted tongue (tapered, rounded tip, central groove, root sunk in the floor).
  - Bake the source's surface detail (scratches, grime, worn edges, skin grain) and keep it out of the mouth.
  - Example: `revisions/jedar_style2_2026_10_26/manifests/build_jedar.py` (`fin`, `ZUx`/`ZLx`, tongue loft) and `jedar_skin.py`.
- Teeth, fins and props (owner, 2026-10-26, Jedar A151-A155):
  - Fin tips keep a half-thickness of at least 0.035 m.
  - Teeth sit on the real lip edge loop, walked once and resampled evenly. Every tooth is inside the lip line, never visible from the top view; gate this with an upward ray test and a spacing check.
  - Shark mouths: pink gum ridges with big blade teeth emerging from them, and a ringed throat that fades to dark.
  - Props such as weapons get their own baked panel lines, bands, soot and wear.
  - Example: `build_jedar.py` (`chain`, `resample`, `inward`, `teeth`).
- Mouth follow-ups (owner, 2026-10-26, Jedar A156-A162):
  - No lip or gum tubes.
  - Keep a liked tooth design and fix only its placement.
  - About 14-16 teeth per row, with the corners free.
  - The cavity is a rounded bowl with a floor ridge, funnelling into a ringed throat that stays flesh red (never black, no flat end disc). No tongue.
  - Decks and top surfaces end in a finished outline.
  - Build only from `final_style2_2026_10_25` sources.
- Collision gate (2026-10-26, A166): moving rigid parts (turrets, props, fins) get a per-frame BVH face-overlap check against their neighbours in every clip, including the rest pose. Vertex distance alone cannot prove that two surfaces don't cross. Example: Jedar `check_export.py`.
- Keep what the owner likes (2026-10-26, A165): fix only the flagged items on a liked version and never rebuild a liked part wholesale. Jedar's approved mouth is pass 2 without the tongue, with teeth on the rim loop leaning slightly inward.
- Reference match (owner, 2026-10-26, A163): before calling a mouth "like the reference", compare it point by point in the same front view and list every difference:
  - opening shape and gape (a shark grin is a tall rounded U)
  - tooth size, shape and count (big flat blades)
  - wall smoothness and colour gradient (smooth, with the gradient baked)
  - gum tissue wrapping each tooth base (overlapping mounds)

- Match the source silhouette (owner, 2026-10-25, A127/A128): trace the body/head profile from the source image (top and belly edge per pixel station, perspective ground line) instead of a generic shape; measure visible leg length belly-to-shoe per leg against the source; render at the source's own angle and compare side by side before showing any pass. Example: `revisions/whalalero_style2_2026_10_25/manifests/wh_model.py` (`PROFILE`, `GY`, jaw step).

## 10. Known open items on the reference (v5)
- Gill plates can cut slightly into the head's back edge.
- The tail peduncle reads as a plain grey sleeve.
- The belly planks meet the jaw dome with a visible step; the single throat course can look slightly jagged from straight in front.
- Head and fins have no studs (deliberate). Not tested in Studio.
