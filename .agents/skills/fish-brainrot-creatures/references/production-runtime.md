# Creature production and runtime

## Find the actual source

Project root: `C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot`.

- `brainrot_dataset/brainrots.json`, CSV and `images/` preserve original normal-form references. The audit recorded 844 metadata records, 443 accepted images, 391 unresolved and 10 excluded listing artifacts. Do not invent missing identities or turn excluded game variants into accepted sources.
- `brainrot_models/manifests/active_revision.json` identifies the active revision. The last recorded revision is `revisions/anatomy_v7_volume_surface/` with `manifests/models_manifest.json`, review_models.json and animation/full-scale checkpoints. Verify before using paths.
- `14 - Model Production and Source Labels.md`, `07 - Brainrots and Rarities.md`, `13 - Work Log and Art Direction.md` explain provenance and past changes. Old five/ten-model holds, unrigged status and raised studs are historical.
- Current premium and animation reports live under the active revision's manifests. Their exact validation counts are evidence for that pass, not fresh acceptance for subsequent changes.

## Identity and recovery

Original source filename stem is the editor label suffix, not a guessed character name. Keep original_name and source hashes intact even if fish_name or visible game text is cleaned. Match ModelId/species mapping to the same source before replacing an asset. Stable keys ToastinoFinino, CocoBubblino and PeppinoPuffer have replacement visuals Tonno Tung Tung Sahur, Polpo Octopussi Coconussi and Aguglia Chillin Chili respectively.

A saved roster contains 443 assets with allocations C124/U102/R80/E58/Mythic40/Legendary26/Secret13. An asset's rarity is independent of geometric effort: Common must be fully polished. Do not derive in-game rarity from a reference game's rarity or money label.

Resume with the active manifest and file/hash checkpoints. Reopen/verify and skip good files. Preserve archived predecessors. Historical full-scale 7x and premium +40% depth changes have already been applied; applying them repeatedly is not a retry. Character saves should be individually recoverable; an interrupted batch is not a reason to regenerate everything.

## Art and animation specifics

Use real aquatic body mass and source-specific faces/props. Flat color studs do not substitute for dimensional anatomy. Do not introduce photoreal fur/scales/slime/cloth, smooth inflated generic fish or decorative cube/stud noise. Reference proportions, chunky appendages and expressive eyes should remain legible from gameplay distance.

Persistent swim/idle plus sparse personality has separate clips/layers and clear recovery. The existing pipeline records 15 motion families, binding v3 and linear skinning. Check transforms, bone weights, rigid accessory bindings and authored angular limits; avoid changing geometry/atlas just to rig. Check both native and target-export poses, seams, bounds and transitions. Imported scale/weight animation channel limitations require deliberate engine handling.

Premium rarity response relies on material/glint changes localized to the character. The earlier aura document is superseded. Preserve flat atlas pixels while altering selected roughness/coat/metal response where appropriate. Shader-only light sweeps need equivalent Roblox support; GLB export is not proof they execute in Roblox. No current live performance/appearance claim should be copied from a Blender report.

## Runtime repository and mapping

Last recorded lower-rarity repository: `ReplicatedStorage.Assets.Brainrots` grouped Common/Uncommon/Rare. All 306 were explicitly activated later, replacing the original “three active, 303 for later” scope. Existing higher-rarity gameplay records remain; authored Epic+ files are not automatically imported/activated.

Key source reports: `C:/Users/User/Documents/Codex/2026-10-06/lower-rarity-import/REPORT.md`, mapping CSV and roster-import-manifest.json; later `bite-body-fix/REPORT.md` supersedes activation. Inspect BrainrotVisual, species/biome configs, model metadata, native rig, Mouth marker and streaming completeness when replacing visuals. Preserve income, growth and spawn contracts. Parent imported visuals under the existing runtime control pivot without dropping body or bone descendants.

Uniform in-game repository fitting is separate from bite size continuity. The import checkpoint used a six-stud repository envelope with Grown max extent 4.5 and Ancient 4.95 to fit eight slots; verify current actual bounds before using these values. After a bite, the visible fish should keep its immediately pre-bite size.

## Labels and display names

Use existing BrainrotWorldLabels plus AquariumService/GrowthService rates. Bold outlined FredokaOne labels: green income /s, rarity with its catalog color, clean name and growth readiness/countdown. Underwater income/rarity must stay shown; tank income and timer must be visible through glass. Apply scoped BillboardGui visibility/AlwaysOnTop/adornee handling as required and check real wall occlusion; preserve reasonable distance/readability and avoid per-fish RenderStepped text loops.

An old import report's AlwaysOnTop=false, three runtime species and old growth/stock labels were subsequently corrected. Read live services/tests before restoring anything. A requested display-name cleanup changes presentation, not saved source provenance, model identity or gameplay stats.
