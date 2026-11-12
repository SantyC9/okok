---
name: fish-brainrot-environment
description: Build or polish the Fish a Brainrot Roblox map, terrain elevations, coastline, shops, aquarium visuals and Blender environment assets using compact stepped block terrain, reference-led colors, flat sea-facing studs, walkable dry tanks and clear routes.
---

# Fish a Brainrot environment

Read fresh `Status.md`/`Handoff.md` under `C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot`. See [environment contracts and assets](references/environment-contracts.md) for the latest checkpoint, reusable kit and implementation constraints. Inspect existing world/builders before replacing art; preserve shop/plot identities, prompts, fishing zones and gameplay contracts.

## Interpret the references correctly

Use the user's current video/images for the requested visual roles. Study video over successive frames and viewpoints: floor color differences, elevations, foliage mass, coastline, light, water and detail density. If exhaustive frame analysis is requested, cover the full timeline with chronological contact sheets plus full-resolution details; report actual coverage. A negative example is evidence of what to remove, not the target.

## Terrain, layout and colors

- Elevate land with **blocky stepped terraces**, broad sand/tan landings and irregular grass tiers integrated into the ground. The reference's terrain steps are allowed; separate giant white architectural shop/aquarium staircases and smooth wedge ramps are not the desired solution.
- Rise more steeply toward the rear hills. Keep foreground routes walkable and the rear silhouette substantial. Verify actual shop/aquarium access rather than assuming a top-down picture proves it.
- Keep shops, aquarium plots and coast close enough that natural block approaches fit. Use slightly staggered heights/setbacks, smaller shops and a shorter front-to-back footprint; avoid large empty flat spacing or a perfectly aligned row.
- Match the reference across floor **and** props: warm sand/earth/timber, controlled green/blue tones and subtle color variation between blocks. Flat printed studs face the sea across the environment. Preserve geometry and attachment/lettering world transforms when changing texture axes; do not rotate a whole tree or store merely to turn the texture.
- A cuboid may offer only discrete equivalent texture-axis choices. Horizontal ground can align exactly; arbitrary tilted branches may require projected UVs/mesh support for exact alignment. State approximation when present rather than claiming perfect world projection.

## Props and aquarium water

Use and polish the existing Blender family when suitable: same-species palm siblings with small height/lean/crown variations, thick block fronds and trunks, grass, reeds, low bushes, little flowers, shore rocks and timber dock planks. Check overlaps, coplanar faces, floating roots, canopy joins and aquarium intrusions at player height. Use reusable assets; keep cosmetic parts noncolliding unless a physical barrier is intended.

Aquariums should be only slightly smaller than the previous accepted envelope and physically dry/walkable so owners can feed fish. Thin nonphysical water/caustic planes may provide appearance. Preserve the invisible logical fish bounds, tank slot/owner collision contracts and gameplay services. Do not fill tanks with actual swim water or alter income/growth as a water-texture shortcut. Labels must remain readable through glass.

## Verify and hand off

Check ground continuity, risers, tank/prop clearance, shop counter reach, owner tank entry and the shore-to-dock centerline. A diagonal walk off the side of the pier is not a valid dock approach test. Inspect both overview and player-height views. Keep the original bay open underwater and preserve sparse per-attempt fishing obstacles.

Profile after substantial geometry/part-count changes. Distinguish a short desktop sample from mobile, crowded-server or long-session acceptance. Save the editable Blender kit and export/source/checkpoint files. Finish in the appropriate Edit state and accurately report local place save status; a successful Studio mutation does not confirm a disk save.
