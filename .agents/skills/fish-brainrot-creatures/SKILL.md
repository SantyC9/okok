---
name: fish-brainrot-creatures
description: Create, refine, rig, animate, export, import, or troubleshoot Fish a Brainrot characters and rarity materials using their original source identities, thick block-built anatomy, flat stud textures, sparse personality motion, and premium shine treatment.
---

# Fish a Brainrot creatures

Read `14 - Model Production and Source Labels.md`, current premium/animation sections of `Status.md`, and the active manifest under `C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/brainrot_models/`. Follow [production and runtime contracts](references/production-runtime.md) for asset paths, imports, labels and known failure modes. A completed Blender roster and an active Roblox species catalog are separate things.

## Preserve identity and accepted geometry

Open the actual source image and current accepted model. Preserve original face, eyes, expression, silhouette, accessories and aquatic composition. Source characters supply identity; reference-game screenshots supply style or motion principles. Never copy a reference character or infer source names from resemblance when the manifest supplies the mapping.

Keep original_name, fish_name, actual source-image filename/path/hash, stable ModelId and species mapping separate. Use `fish_name (actual source filename stem)` for editor/Collection/root labels; player UI uses a clean display name. Removing an unwanted word from a player-facing name must not destroy original source provenance or change specimen/species IDs.

An animation/material pass preserves geometry. When the user authorizes geometry refinement, build real volumetric torso, cheeks, fin roots, tails and source props with thick layered rectangular mass. Keep block construction and flat-shaded readability. **Stud styling is flat color texture only**: no physical studs, decorative square padding, bump/normal/displacement relief. Preserve the accepted atlas/palette unless the task requests a color change. Do not reapply historical 7x scale or 40% depth adjustments to already completed records.

## Animate and make rarity valuable

Core underwater idle/swimming loops stay persistent. Expressive actions happen occasionally and independently, with anticipation, readable chunky appendage/eye motion and recovery. Existing 32–62-second personality intervals are a checkpoint to inspect, not a universal timer to hardcode. A backflip every few seconds is rejected.

The later premium reference supersedes the old aura pass: no surrounding rings, constant particle clouds, random cubes, noisy spam, trails or silhouette-obscuring glow. Rarity should be carried by controlled highlights, shiny material response, clean luminous accents, selective metal/gold treatment, moving light sweeps and brief glints synchronized with an occasional action. Lower rarities remain polished but restrained; follow verified rarity metadata rather than assigning external reference-game values.

Use Blender for requested asset work. Inspect motion at idle, peak action, recovery and loop boundaries. Check overlap/clipping across varied families and attachment-heavy characters. Preserve linear-skinning/export constraints in the existing binding workflow. Procedural Blender shader sweeps are not automatically equivalent Roblox effects; verify the target engine rather than claiming exported parity.

## Save, import and inspect

Checkpoint each completed asset/fileset and manifest entry. Skip valid completed work after interruption. Reopen saved BLEND and reimport FBX/GLB as appropriate; check geometry/rig/UV/materials, bounds, pivots, scene isolation and animated poses. Technical verification is distinct from human likeness approval and live Roblox performance.

Keep stable species IDs/stats when replacing old visuals. Imported Common/Uncommon/Rare assets have already been authorized for full 306-model activation; do not restore the historical three-model-only limitation. Higher rarity catalog activation requires an actual mapping/task, not merely files existing. Preserve mouth sockets, complete streaming bodies and uniform bite size; use `$fish-brainrot-fishing` for those transitions.

World labels retain underwater rarity and **actual server income per second**. Aquarium revenue and growth readiness/countdown must remain readable through tank walls. Reuse the existing label service/cadence, bold outlined typography and appropriate visibility/distance settings rather than adding a per-fish frame loop. Do not replace the authoritative /s rate with an old per-minute display or use labels to change earnings.
