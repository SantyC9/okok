---
name: fish-brainrot-rarity-balance
description: Re-sort or rebalance the rarities of the 443 Fish a Brainrot models (even split per rarity, heavier-looking fish rarer, small fish commoner, higher rarity feels more special). MUST be used for any request to change, rebalance, re-sort, count or audit model rarities, rarity allocation, or rarity targets for the Brainrot roster, even if the user does not say "skill".
---

# Fish a Brainrot: rarity balance

Rarity here means the **model roster** rarity (`brainrot_models/revisions/anatomy_v7_volume_surface/manifests/models_manifest.json`, field `rarity`; the original game's rarity is kept in `source_rarity`). It is not the live game's drop table or economy; do not touch those.

## Rules the user set (2026-10-11)
- The heavier a fish LOOKS, the higher its rarity; a very small fish is more common.
- Every rarity gets a very similar number of fish: 443 / 7 = 64, 64, 63, 63, 63, 63, 63 (the two extra go to the two commonest).
- Weight is only a guide for sorting. Higher rarity must also feel more special (see Obsidian `07`, `13`, and `claude-handoff/CHARACTER_REBUILD_BRIEF.txt` parts 25-31: stronger material quality, more sophisticated shine, more distinctive premium presentation). So original-game prestige (`source_rarity`: Secret, Brainrot God, OG, Legendary, Mythic ...) is a second sorting signal.
- Do not build or rebuild characters as part of a rarity change.

## Method (scripts live in `brainrot_models/manifests/`)
1. `rarity_rebalance_measure.py <manifest> <out.json>`: reads each GLB (rest pose, VFX/glint meshes excluded) and records solid volume, convex-hull volume and extent. Validated against the manifest's `dimensions`. About 5 seconds for 443 models.
2. `rarity_rebalance_plan.py <manifest> <measurements.json> <outdir> --order mythic-first|legendary-first`: score = 0.7 x heaviness percentile (mean of solid and hull volume percentiles) + 0.3 x prestige (unknown source = 0.35, Common .05, Rare .3, Epic .5, Mythic .7, Legendary .75, Brainrot God/OG .85, Secret 1.0); sort ascending; cut into the even tiers. Writes `proposal.json/.csv/_summary.md` only.
3. Show the user the summary (counts, median and smallest/largest per tier, moved up/down) before applying. Applying = back up the manifest, store the old value as `previous_rarity`, set the new `rarity` and `rarity_effect_level`, and update the counts in Obsidian `07`/`17`. Write the result to a new folder under `brainrot_models/revisions/`.

## Tier order (decided by the user, 2026-10-11)
- Common < Uncommon < Rare < Epic < **Legendary < Mythic** < Secret (the Obsidian master design / live game ladder). `rarity_effect_level` follows that order, 0-6. The older model plan had Mythic below Legendary; that order is retired.

## Applied so far
- 2026-10-11: applied to `models_manifest.json` (backup `revisions/rarity_rebalance_2026_10_11/models_manifest.before_rarity_rebalance.json`; each record keeps `previous_rarity`). 369 of 443 changed. Per-model JSONs, `vfx_profile`, blend custom properties and baked shine were NOT updated.

## Consequences to tell the user
- Each model has rarity-based shine baked in (premium material level, glints, animation family, `rarity_effect_level`). A rarity change needs that treatment re-applied to the changed models; this is a model step, not done by the data change.
- Changing the roster does not change the live game catalogue or spawn rates.
- Log any mistake to Obsidian note 19 (general) with `log_mistake.py --domain general`.
