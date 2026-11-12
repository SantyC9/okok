# Fishing contracts and evidence

## Sources and chronology

Project notes: `C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/05 - Fishing System.md`, `04 - Architecture.md`, `08 - Economy.md`, `09 - Bugs.md`, `10 - Testing.md`, Status/Handoff. Read later reports before using old capacity or motion values:

- `C:/Users/User/Documents/Codex/2026-10-06/fishing-motion-refinement/Report.md`: lower/faster flight, three-catch cap and common mouth bite point.
- `C:/Users/User/Documents/Codex/2026-10-06/bite-body-fix/REPORT.md`: complete atomic models, captured clone retention, all 306 activated and evenly budgeted.
- `C:/Users/User/Documents/Codex/2026-10-06/texture-entry-fix/REPORT.md`: native startup preload and cast readiness guards.
- `C:/Users/User/Documents/Codex/2026-10-06/lower-rarity-import/catch-size-probability/REPORT.md`: unchanged camera distance/size; its three-active roster limit is superseded by bite-body-fix.

## Accepted flow

Existing vertical power meter -> server-validated normalized power -> character windup -> actual rod-tip release -> lower physical flight -> optional physical S surface bounce or water entry -> underwater interception -> three-catch fast ascent -> physical surface breach -> fast return -> once-only authoritative award -> normal hotbar.

Preserve smooth render interpolation independently of the server path. Flight.Predict should share actual integration rather than maintain a second approximate arc. A valid surface contact must occur before water contact to bounce. No magnetic obstacle catch, forced near-range teleport/dive, artificial underwater floor or permanent course clutter.

The later refinement recorded a 2.5-second minimum flight profile, starter perfect speed about 104 studs/s instead of 62, a no-contact water entry at 2.517 seconds and apex 30.648 from Y18. One live third-catch ascent reached the surface in .900 seconds and return took .933 seconds. These describe the accepted checkpoint and feel; they are not universal travel times for every cast/rod/depth.

## Mouth/size continuity

Use the model's existing Mouth/MouthAttachment to solve mouth-relative pose at each hook CFrame. The full body fans around the common bite point and rotates about the mouth. Shared pose math keeps server/client aligned through all phases, including final local reveal. Preserve body dimensions and camera distance. Changing chase-camera zoom can look like shrinkage even when model scale stays fixed.

Clone and hide only after the complete published BasePart count is present. Keep imported encounters atomic where the existing streaming design requires it. Retain the captured local clone when the original streams out. Do not destroy the clone at breach or before player return is visibly finished. Test representative anatomy plus every affected imported model when the issue is roster-wide.

## Equal conditional odds

Compute legal species first (biome/depth/distance and current roster mappings). Choose rarity using its existing budget and Hook luck, then uniformly choose among eligible members, or distribute each rarity budget evenly: speciesWeight = rarityBudget / eligibleCount. Missing rarities should follow the existing normalization behavior. Zero/one-member pools need safe handling.

Adding 124 Common, 102 Uncommon and 80 Rare imports must not duplicate a full rarity budget per species. Imported species inherit approved rarity stats/requirements and stable IDs. Preserve junk probability/first-candidate rules. Equality applies among equally eligible species in the same rarity, not across rarities or illegal biome/depth combinations.

## Loading and tests

Use native instance ContentProvider preloading for mesh, texture and surface appearance references, beginning at client startup. Wait for verified readiness on start UI, rod click and server-prompt commit paths. A successful pass is reused. Errors expose a retryable loading state, without marking incomplete content ready. Inspect actual success statuses rather than treating PreloadAsync return alone as success.

The texture-entry fix reported 306 models and 997 distinct content references successfully loaded once; the bite-body fix tested 691 visible meshes through all imported bite/haul poses. These are report evidence, not current counts to hardcode into loading logic.

Existing suites: MotionPacingChecks, FishingRosterPresentationChecks, WorldLabelChecks, FishingCorrectionChecks, CastRangeChecks, CoursePolishChecks and foundation/progression checks where contracts overlap. Exercise empty/tight inventory room, all Backpack definitions still capped at three, third-catch transition, fourth rejection, award idempotence, stream-out retention and mouth separation at moving return poses. Clean probes after Play; leave persistent fixes in Edit sources.
