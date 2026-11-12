---
name: fish-brainrot-fishing
description: Build or fix Fish a Brainrot casting, hook flight, underwater interception, three-fish hauls, mouth attachment, return motion, streaming, and water-entry asset loading while preserving its accepted trajectory and server authority.
---

# Fish a Brainrot fishing

Read the project's fresh `Status.md`, relevant `Handoff.md` section and `05 - Fishing System.md` under `C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot`. The note retains older Backpack-driven throw limits; use the later chat correction and [fishing contracts](references/fishing-contracts.md). Inspect current FishingService, EncounterService, FishingMath/SurfaceFlight, FishingController/Camera and any shared pose/warmup module before editing.

## Required feel and catch behavior

- Retain the accepted lower trajectory and smooth interpolation. The user rejected a higher, slower replacement; faster flight/pull should not be achieved by changing the whole arc without a new request.
- A normal throw catches **at most three fish**, fewer when inventory room requires it. The third catch immediately triggers fast ascent and quick return. Backpack ownership/storage progression is distinct from this per-throw limit.
- Wild fish swim horizontally without homing toward bait. Catch by legal physical interception; A/D steer and W accelerates the underwater pull under existing controls.
- Anchor each captured fish's **mouth** to the hook/bait for bite, ascent, breach, return and final reveal. Use the same mouth-relative pose on server and client. Rotate about the mouth; do not add detached trails or translating haul offsets.
- Preserve complete body, appendages, material/texture references and **the same visible size immediately before and after biting**. Growth-stage scaling belongs to the aquarium, not the bite transition.
- Preserve swept collision/water ordering, physical S slam/bounce and attempt-local sparse obstacles. Open ocean stays open; no magnetic targeting or permanent course clutter.

## Fix causes across the flow

For missing/shrunken bodies, inspect completeness and streaming before changing scale. Clone only a complete model, preserve every mesh and retain the captured client model if its server original streams out. Audit pivots, attachments, animation state and repeated ScaleTo calls.

For late textures, reuse native asset preloading at startup and a readiness gate on **all** cast-start routes. Both rod click/start UI and the server prompt commit path must respect readiness. Reuse a successful preload across casts; failed content needs a clear retry state rather than an untextured reveal. Do not invent a fixed sleep or block unrelated input indefinitely.

Rarity budgets are selected before choosing uniformly among eligible species of that rarity. Adding models must not multiply a rarity's overall probability. Preserve biome/depth/distance eligibility, Hook luck and junk behavior. Read the contracts reference before changing selection.

## Verify the transition

Test third-catch ascent, fourth-catch rejection, inventory room limits, mouth separation throughout return, complete mesh retention after stream-out and size continuity. Include water-entry captures over multiple frames and a cold-cache asset-loading check when touching warmup. Frame screenshots alone do not prove continuity. Fixtures do not prove human timing/mobile feel; report that distinction.

Preserve once-only server awards and authoritative UniqueId/WeightKg/owner metadata. Keep diagnostics Studio-only. Use the existing check suites and shared pose/math where possible; avoid a second fishing controller or duplicate remote.
