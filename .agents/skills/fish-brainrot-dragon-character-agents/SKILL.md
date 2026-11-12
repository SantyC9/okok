---
name: fish-brainrot-dragon-character-agents
description: Build, refine, polish or rebuild Fish a Brainrot aquatic Brainrot characters (Felice and the other 400+) in the approved dragon-style construction, starting from the reference character Felice volcanino v5 and saving to a new revision folder. MUST be used for any new character, any Brainrot model, any Felice or other character name, dragon style, plates, planks, studs, head, neck, belly, head-to-body transition, mouth, jaw, eyes, fins, tail, dorsal ridge, gloss/shine/premium finish, rarity shine, a character rebuild, polish or correction, or any model revision, even if the user does not say "skill".
---

# Fish a Brainrot: character building skill

Reference character: `brainrot_models/revisions/felice_full_v5_2026_10_11/` (blend, FBX, GLB, previews, NOTES.md, `manifests/felice_full_v5_generator.py`). Named the reference by the user on 2026-10-11 ("looks way better now"). v4 (`felice_full_v4_2026_10_10`) is unchanged history. The full mistake history is in Obsidian `Fish a Brainrot/16 - Character Construction Mistakes.md`; read it before a new build.

The user's own words win over this file if they conflict. Log every new mistake to Obsidian note 16 (`python ~/.claude/skills/mistake-watch/scripts/log_mistake.py --domain character ...`, the print must say `logged A<n>`). If the user says to stop something you keep doing, log it and add a rule to section 9 here.

## 1. Scope and approvals
- One character per pass. Stop after it for visual approval. Do not touch other characters.
- If the user asks for questions first, ask only (with a recommendation per question) and wait for the answers. Never build before they say go. Their answers are then the spec.
- Do not burn usage: one build, one review sheet, at most one fix round per pass. Run a cheap diagnostic build (geometry only; the generator exits early when env `FAB_DIAG=1`) and look at renders before the full build.
- Never publish, never change economy, never import into Roblox Studio. Do not flip `human_approved` yourself; record "named reference by the user on <date>" instead.

## 2. Sources
- Inspect the actual Felice v5 BLEND before building. Reuse its geometric construction methods and measured block profiles only. Each character's source image defines its own head, face, body, appendages, colors and props. Never reuse Felice's head, torso, fin or tail anatomy as a template.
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
- Reuse the v7 armature and all 9 clips (15 bones). Move eye and fin bones onto the new geometry, then re-skin. Pieces are weighted rigidly to the chain bone at their centre; transition pieces use `chain(y)`.
- Render swim, personality and showcase frames and crop around the head joint to check for tearing before reporting. Say what was checked.

## 6. Exports and validation
- Save BLEND, FBX and GLB. Re-import FBX and GLB; compare triangles, 15 bones, 9 actions, texture.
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
- A22: after every head change, seat eyes on the actual new face using surface rays. Check each eye group is the first visible surface along front-side rays, then inspect the final comparison. Fixed offsets from the old head are insufficient.
- Current identity/style correction (2026-10-12, A18): rough designs must demonstrate the requested block-built construction with real thick chamfered pieces and clean faces. Rough means unfinished detail, not a different smooth modeling style. Keep original character recognition first; Felice supplies construction only. Follow the current user scope for blocks/textures and keep rigs/animation behind any active approval gate.
- A19: encode base-color PNGs as sRGB once. Compare plain atlas pixels with intended colors and textured pieces with the untextured anatomy.
- Never restart from scratch. Start from the reference and change only what the user asks for. One change per pass unless the user lists several. Show previews after each pass.
- Never put a dark band or slot where a mouth or jaw joins the head. Never place an eye under a brow overhang or on a socket crease.
- Never remove whole body pieces to clear a fin or gill; trim to the real footprint.
- When continuing a plank pattern, read the neighbouring pieces' real widths, colours and joints. Do not invent uniform courses with their own joints and do not copy only row angles (A5).
- Overlap only at the very last small finishing row of a transition, never as a stacked system across the head (user, 2026-10-11).
- Under the throat use one course and check the front and under-front views for tooth shapes (A4). Planks on a curved head need sloped, not flat, tops.
- Keep gloss moderate on flat-shaded characters; compare a head 3/4 render with the previous version first (A2).
- Check a rear 3/4 view and a belly view of any transition, not only front/top (A3).
- Never claim a check that did not run. Never mark approval yourself.

## 10. Known open items on the reference (v5)
- Gill plates can cut slightly into the head's back edge.
- The tail peduncle reads as a plain grey sleeve.
- The belly planks meet the jaw dome with a visible step; the single throat course can look slightly jagged from straight in front.
- Head and fins have no studs (deliberate). Not tested in Studio.
