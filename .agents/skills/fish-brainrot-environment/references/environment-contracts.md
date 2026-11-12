# Environment checkpoint and reusable assets

## Sources

Latest report: `C:/Users/User/Documents/Codex/2026-10-07/map-natural-ground/Report.md`; source snapshots and machine-readable checks in final/. Earlier map-rebuild and map-refinement folders are predecessors. Relevant Obsidian notes are Status/Handoff, 11 - Decisions, 13 - Work Log and Art Direction, 06 - Aquarium and Progression, 09 - Bugs and 10 - Testing. Older “preserve all 167 original cliff parts” and “art inspiration never changes terrain” instructions were scoped to historical passes; the later user expressly authorized terrain/layout reconstruction.

Last reviewed video: `C:/Users/User/Videos/2026-10-07 11-05-38-00.00.02.617-00.00.36.316.mkv`; decoded chronological frames/contact sheets and full-resolution details are under map-natural-ground/references. The later terrain screenshot supplies stepped ground landings, not a request for separate white stairs. Reopen original/current user references when needed; frame extraction records alone do not mean a new agent has visually reviewed them.

## Last implemented layout — verify before edits

Main island base 208 x 26 x 128 centered at (0,0,-112), top Y13. Foreground rising land uses 2,767 cuboid blocks with about .75-stud terraces and exact plot/shop pads; smaller cells occur where grading changes. No ground WedgeParts. Nine irregular rear columns rise to peak Y112. Do not increase block count as a quality metric.

| Place | Ground height | X/Z |
| --- | ---: | --- |
| RodWorkshop (RODS) | 19.5 | -66 / -91 |
| BaitKitchen (HOOKS) | 20.3 | 0 / -83 |
| AquariumUpgrades (BACKPACKS) | 19.1 | 65 / -90 |
| Plot 1 | 15.4 | -23 / -135 |
| Plot 2 | 16.1 | 23 / -142 |
| Plot 3 | 16.6 | -69 / -132 |
| Plot 4 | 15.7 | 69 / -137 |

Internal shop names preserve existing bindings despite changed visible signage. Original deck/CounterAnchor, plot/reservation identity, ReadinessPoint and fishing-zone contracts should remain intact. Last fishing prompt at (0,16.5,-222); follow the dock centerline to shore before turning toward shops. The coastal decorative marker is separate from legal zone geometry.

## Blender family and palette

`C:/Users/User/Documents/Codex/2026-10-07/map-natural-ground/assets/CoastalKitPolished.blend` contains 14 assets / 278 cuboid components:

PalmTall, PalmCurved, PalmSmall, PalmWide, PalmYoung, PalmWindBent; GrassTuft, GrassPatch, CoastalReeds; FlowerBlue/Pink/Gold; BushLow/BushWide. Matching centered GLBs, geometry review and sea-aligned export roundtrip JSON are beside it. Native editable Part templates are in ServerStorage.FishABrainrot.BlenderCoastalKit. Native reconstruction is not a claim of MeshPart import or automatic Blender UV transfer.

Palette checkpoint (sRGB): sand 229/181/65, cream 228/209/153, earth 150/95/42, lighter earth 178/116/49, timber 128/78/37, planks 173/113/51, grass 144/187/20, lime 166/202/29, deeper green 65/142/30, blue 39/137/220. This is an existing starting point, not a ban on reference-led color corrections. Convert sRGB values properly when assigning linear Blender shader colors.

Native EnvironmentSurface uses color-only MaterialVariant FlatPrintedStuds_20261007 with asset 98141720383268, Regular pattern, tile 16, empty normal/roughness/metalness maps and smooth physical surfaces. It canonicalizes equivalent cuboid axes toward Roblox sea -Z while preserving dimensions, attachment world frames and lettering-face normals. Terrain is exactly shore aligned; tilted cuboids use the closest equivalent axes. Blender uses projected flat UVs toward +Y, corresponding to Roblox -Z. Arbitrary-angle exact world alignment needs suitable UVs/support; do not call the native nearest-axis mapping exact.

## Dry aquarium appearance

Last tank exterior 26.5 x 8 x 22.75; invisible logical TankWater 25.5 x 7 x 21.75, Transparency1, no collision/touch/query. It is retained for fish placement and bounds checks. WaterSurface .04 thick and WaterBed .035 thick are cosmetic, also nonphysical. The blue bed is opaque to prevent glass transparency sorting from erasing it; the upper sheen is faint. Original caustic image asset 74863790475639 is tiled/animated by AquariumWaterShimmer, not terrain swimming water.

Keep aquarium capacity/prices, resident identity/motion, owner-specific glass collision and feeding authority unchanged in a visual pass. Ground/apron blocks must not protrude into tank floor. Sign/grass/fence parts must not accidentally obstruct access. Income and readiness labels need real through-wall checks.

## Repeatable verification

Inspect player-height market approaches, near tank floors/glass, foliage joints and coastline as well as the overall skyline. Ray checks can prove ground coverage but not humanoid traversal; walk actual routes to owned tank, all counters, shore and dock. Check that actual tank entry remains Running, not Swimming. Protect intended non-owner glass behavior in separate ownership checks.

Reusable existing suites include EnvironmentRebuildChecks, FoundationChecks and ProgressionEquipmentChecks, with fishing/labels checks if their contracts are touched. Latest desktop scene was 5,216 BaseParts at about 59.97 FPS in a two-second sample; this is not a mobile or multiplayer performance guarantee.

Recovery: ServerStorage.FishABrainrot.BeforeNaturalGround_20261007 includes world/source/material/kit/old-art checkpoints. Stage previews in ServerStorage; preserve working gameplay objects when committing replacements. Edit-mode sources and an open Studio world do not imply LOL.rbxl was saved locally. Last reported save remained pending Ctrl+S.
