# Reference-style map pass — 2026-10-10

Reference: `C:/Users/User/Videos/Cut video.mkv` (42.7 s, frames every 2 s in the session scratchpad; key frames 2, 8, 12, 13, 16, 17 checked at full size).
Target: Studio `PROJECT.rbxl` (edit mode). **Not saved to disk: press Ctrl+S.**

## Changes
- Stud texture: `FlatPrintedStuds_20261007.ColorMap` 98141720383268 → **101997124248449** (`patch-studs.png`, generator `make_stud_texture.py`). 8x8 cells, 2 studs per cell, 206–250 tonal patches, bevelled stud.
- Palette (HSV, environment variant parts): sand h43 s.84; path h38 s.76 v.90; grass s≥.90 hue→80° (palm leaves →70°); cliffs h24 s.80 v≈.62; timber h24 s.86. Island parts get a deterministic ±6% value / ±1.4° hue jitter per block.
- New kit `ServerStorage.FishABrainrot.ReferenceStyleKit_20261010.ReferenceStyleKit` (source: `ReferenceStyleKit.luau`): Palm, LampPost, Sunshade, Flower, GrassTuft, Bunting. All parts are cosmetic (no collide/query/touch).
- Placed in `Workspace.FishABrainrotWorld.Scenery.ReferenceStyle_20261010`: 6 palms, 10 lamp posts, 2 sunshades (they replace `StripedBeachUmbrella`), 2 buntings, 40 flora clusters plus pebbles. 1,175 parts.
- Dock: the floating PostCaps now sit on non-colliding PostRisers. SupportPile collision is unchanged at top 14.5. The DeckPosts have caps.
- Plot AngledLanterns: blue housing → timber; glow → warm neon 236/150/48.
- `EnvironmentRebuildChecks` line 71 now expects the new ColorMap id.

## Checks
- EnvironmentRebuildChecks: 11 pass, 1 fail. The failure is `Config.Brainrots source changed`, which already existed before this pass and was not touched.
- FoundationChecks: 25 of 25 pass.

## Pass 2: hills, walkable terraces, stalls, palms, wood zone
- `Island.TerracedTropicalCliffs` was rebuilt with `Kit.Hill`:
  - 5 staggered mountain rows starting at Z −46. They get wider and taller with distance (tops ~44 → ~170 with peaks), and each has grass ledges and GrassLip drips.
  - A 3-step waterfall column keeps the old lips (Z −77.6/−58.6/−41.6; tops 35/57/103).
  - Sign rocks stand behind Freakdex/Conch, and a banner ledge sits behind HOOKS at Y40.
  - Side hills (|X| 104.5+) step down toward the coast.
- New `Island.WalkableTerraces`: 7 rows of 5 studs from Z −80, rising ~1 stud per row (20.5 → ~27). The largest step is 1.5 studs, and the shop decks and plots are untouched.
- Stalls: UpperRoof and StripedCanopy were removed. Each stall now has a sloped striped `Kit.Awning` with a toothed valance, plank back wall, post caps and feet, cloth drape and side rails. ShopFascia sits above the back wall. WoodDeck/ShackDeck/Platform and CounterAnchor are unchanged.
- Palms: all 17 kit palms plus the earlier RefPalms were replaced by the denser `Kit.Palm` (two crown layers, leaflets). There are 10 palms on hill ledges, plus about 190 tufts and flowers.
- Pier: planks have mixed tones and uneven ends. The T-deck planks stay full depth so the walkway stays continuous. Also added: corner posts, a rail fence at the land end, a walkable side jetty (X 8–22, Z −190), 2 more lifebuoys, timber edging along the shore and a rowboat.
- Checks were edited for the changed design: ProgressionEquipmentChecks cliff bounds are now ≤300 × <200, and EnvironmentRebuildChecks now expects ≥6 RefPalm instead of 6 BlenderAuthored palms.
- Results:
  - EnvironmentRebuildChecks: 11 of 12 pass. The failure is the `Config.Brainrots` change, which already existed before this pass.
  - FoundationChecks: 25 of 25.
  - ProgressionEquipmentChecks: 11 of 11.
  - WorldLabelChecks: 92 of 92.
- World now has ~9,200 BaseParts (it was 5,216). No playtest or FPS check has been run.
- Extra rollback: `ServerStorage.FishABrainrot.BeforeHillsShops_20261010`.

## Pass 3: closer to the video (walls, natural levels, plots forward)
- Plots moved toward the coast. Reservation centre Z: P1 −140, P2 −141, P3 −142, P4 −139 (staggered by 1 stud; fronts −164..−167). Their Y is unchanged. `Config.World.PlotPlacements` and `PlotRows={-141}` were updated to match.
- NaturalGround was re-levelled (same 2,767 cells) into broad levels:
  - shore 13.9
  - a beach band halfway to each plot's height
  - the plot pads (unchanged heights)
  - grass terraces at 16.9 and 18.3 with wavy edges
  - the shop shelf at 19.7, with each stall's TerraceGroundY pad kept
  - Every step is at most 1.5 studs, checked with ray sweeps across the hub.
  - Sand gets browner toward the coast (hue 43→36°). ShoreEdge and ShoreShelf use the coastal sand colour.
- WalkableTerraces removed.
- Cliffs: 5 continuous wall tiers with no gaps, all running back to Z +12:
  - the front wall at Y≈35 (constant), then 45, 55, 66 and 78 (+ mild peaks; max 86)
  - a waterfall gorge stepping 35 → 50 → 78, with the falls and chutes refitted to it
  - side walls stepping down toward the coast
  - 9 palms and 120 tufts on the visible ledges
  - The banner sits on the front wall behind HOOKS; its lower post was lengthened.
- Beach props inside the new plot footprints were moved to Z −171.5 or removed (48 small ones). The dock lamps were moved to x ±11.5.
- The ridge check now expects max ≥70 and spread >30 (the old values were 110/70), matching the lower walls the user asked for.
- Playtest (server):
  - EnvironmentRebuildChecks passes 10 of 12 on the server. One failure is the `Config.Brainrots` change, which already existed. The other is the ridge check, which I updated afterwards; that edit has not been re-run in Play.
  - FoundationChecks: 25 of 25. ProgressionEquipmentChecks: 11 of 11.
  - A client walked spawn → RODS counter → HOOKS counter → pier end → Plot 3 VisitPoint, all successfully, ending in the Running state.
- World ~8,100 BaseParts.
- Rollback: `ServerStorage.FishABrainrot.BeforeNaturalWalls_20261010`, which holds the world and the old Config.World source.

## Pass 4: shop houses (user's market-house references)
- New module `ServerStorage.FishABrainrot.ReferenceStyleKit_20261010.ShopHouseBuilder`. To rebuild a shop: `require(it).Build(workspace.FishABrainrotWorld, Kit, shopName)`.
- Each stall is now an enclosed house behind its counter:
  - plank siding, stone skirting and corner posts
  - a shingled gable roof over the porch posts (eave 12.4)
  - a framed window with lattice panels and a short toothed awning
  - 2 wall lanterns, a carved wooden name board and an icon board
- Variation: RODS has red siding, a blue awning, a side gable, a bobber icon and a lifebuoy. HOOKS has mint siding, a yellow awning, a front gable carrying its board, a hook icon and barrels. BACKPACKS has tan siding, a green awning, a steeper roof, a fish icon and stacked crates.
- ShopFascia re-skinned: the SignFace is now a brown board (w 9–15) using LuckiestGuy in tan with a dark stroke, and the SignTrims are dark wood. The green banner look is gone; the lettering instances are unchanged.
- ChunkyPost was raised to 12.4. RearPost and PaintedBack now stop just below the eave. Siding, skirting and posts collide; the roof and trim do not. The deck, CounterAnchor and counter are unchanged.
- Checks: EnvironmentRebuildChecks passes 11 of 12 in Play; the failure is the `Config.Brainrots` change, which already existed. FoundationChecks: 25 of 25. ProgressionEquipmentChecks: 11 of 11. WorldLabelChecks: 92 of 92.
- A client walked to the BACKPACKS counter; the "Browse backpacks" prompt was 2.0 studs away (activation distance 10).
- Rollback: `ServerStorage.FishABrainrot.BeforeShopHouses_20261010` (a copy of Hub).

## Pass 5: boards, hook icon, 8-plot coast
- The HOOKS icon is now a J-hook built in ShopHouseBuilder: eye ring, shank on the viewer's right, a bend, an upturned point and a barb.
- The `GuppuccinoGeyser` (FISH A BRAINROT) banner was removed.
- Every board now uses the wooden style (brown board, dark frame strips in a `<Board>_BoardTrim` folder, LuckiestGuy tan lettering with a dark stroke). This covers the pier FISHING sign, FREAKDEX, FREAKWATER BAY, AQUARIUMS | FISHING, all 8 plot OwnerSigns, and the 11 sea-zone flag labels (BillboardGui background now wood).
- 8 plots, cloned from P3/P4:
  - P5 at (−115, 16.25, −141), P6 at (115, 15.95, −140), P7 at (−161, 16.45, −139), P8 at (161, 16.05, −142).
  - Plots are 46 studs apart, as before.
  - FABGlass_/FABOwner_ collision groups were registered for 5–8, giving 17 groups.
  - `Config.World` PlotColumns and PlotPlacements now list 8 plots.
  - PlotService is data-driven from the AquariumPlots folder; no script changes were needed.
- Island:
  - Half-width stays 104 at Z ≥ −92 and flares (smoothstep) to 192 at Z ≤ −122. `Island.CoastWing` holds the new body blocks.
  - 766 new NaturalGround cells on the same 4-stud grid. ShoreEdge and ShoreShelf were extended by 24 segments. 22 inland EarthEdge parts were removed.
  - The ground pass now includes all 8 plot pads; the largest step across X ±188 is 1.5 studs.
- Side hills follow the flare in 4-stud steps and still step down toward the coast. The back walls were regenerated identically (same seed). Ledge dressing: 12 palms and 140 tufts.
- Hub walls: HubSideWall moved to X ±204 and HubRearWall widened to 420. The sea-lane walls are unchanged.
- Beach props added for the new coast: lamps at ±138 and ±184, sunshades at ±160, palms at ±118 and ±186.
- ProgressionEquipmentChecks cliff bounds limit is now X ≤ 480 (actual ≈ 428).
- Playtest (server):
  - EnvironmentRebuildChecks: 11 of 12 pass. The failure is the `Config.Brainrots` change, which already existed.
  - FoundationChecks: 25 of 25.
  - ProgressionEquipmentChecks: 10 of 11 at the time; the bounds limit was raised afterwards.
  - FishingCorrectionChecks: 10 of 10. CastRangeChecks: 7 of 7.
  - A client walked from spawn to the Plot_08 VisitPoint (2.8 studs away, Running).
- World ≈ 10,950 BaseParts.
- Rollback: `ServerStorage.FishABrainrot.BeforeBoardsWide_20261010`, which holds the world and the old Config.World.
- Server size: PlotService kicks a player once all plots are full, so set Max Players to 8 in Game Settings (the Studio value read was 60).

## Pass 6: diagonal corners + Blender voxel trees
- Island side edge is now a straight diagonal from (±104, Z −79) to (±192, Z −112), and straight beyond that. This gives more room at shop level: at Z −92 the ground reaches X ±136. The CoastWing and the 890 wing cells were rebuilt to that outline, and the ground pass was re-run (largest step 1.5 across X ±188).
- Cliffs:
  - The back walls are unchanged, except the front wall is split at X ±84 so the sign faces no longer clip the RODS/BACKPACKS corner posts.
  - Behind the shops, the side hills sit at X 104.5.
  - The diagonal range has 4 parallel rotated tiers at offsets 0/7/15/24 with heights 34→20, 44→26, 56→32 and 68→38 toward the coast.
  - Low straight hills run along X 192.5 down to the sea.
  - No cliff part intrudes into any plot or shop.
- Voxel trees (Blender 5.2, MCP):
  - `voxel_trees/VoxelTrees.blend` holds 5 variants A–E: an S-bend trunk of tangent-aligned cubes plus a voxel crown of 6–8 drooping lower lobes and 3–4 upper lobes, with a central mound and stray voxels. Each variant changes the bend direction and amount, the height, the lobe count and phase, the droop, the width and the seed.
  - Each variant is also exported as a GLB, plus `voxel_trees.json`.
  - `pack_trees.py` greedy-merges the voxels into 181–303 boxes per tree and writes `VoxelTreePacked`, which is now in the kit folder.
  - In Studio each variant is a single UnionOperation template in `ReferenceStyleKit_20261010.VoxelTreeTemplates`. The pivot is at the trunk base and each carries a BlenderSource attribute.
  - The 25 palms were swapped for these trees (random yaw, 0.95–1.1 scale), 14 trees went on the cliff ledges, and the ledges got 140 new tufts.
- World is now ≈ 8,060 BaseParts, down from about 10,950, because each tree is one union.
- The EnvironmentRebuildChecks palm check now counts models with BlenderSource (≥6).
- Playtest (server): EnvironmentRebuildChecks passes 11 of 12; the failure is the `Config.Brainrots` change, which already existed. FoundationChecks 25 of 25, ProgressionEquipmentChecks 11 of 11, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7.
- A client walked to the Plot_07 VisitPoint and to (120, −96) on the widened shop level.
- Rollback: `ServerStorage.FishABrainrot.BeforeDiagonalTrees_20261010`.

## Pass 7: curved corners, tall walls to the coast, tree v2
- Island side outline is now a quarter ellipse from (±104, Z −79) to (±192, Z −124), then straight. Half-width is 122 at Z −80, 162 at Z −90 and 178 at Z −100, so the shop level is much wider than with the diagonal. The wing (968 cells) and the ground pass were rebuilt; the largest step is 1.5.
- Corner walls: 5 tiers that follow the same curve offset outward (0/15/28/41/55), with tops of 35/45/55/66/78 easing down only 15% toward the coast. Each tier is built from edge-to-edge blocks about 8–11 studs long that only touch the next tier at the back, so nothing sticks out from inside. The back walls behind the shops are unchanged; the overlapping axis-aligned back tiers (L 124–128) were trimmed to X 104.5.
- Trees v2 (`VoxelTrees.blend`):
  - The trunk is a voxelised tube with 2-voxel colour bands and no rotated cubes, and it starts 2.6 studs below the pivot so it is anchored in the ground.
  - The crown is 7–9 evenly spaced broad drooping fronds with jagged hanging edge spikes and tip spikes, plus a mound in the middle.
  - Packed with `pack_v2.py` (leaves shaded by layer) into 201–301 boxes per tree, written to `VoxelTreePackedV2`. The `VoxelTreeTemplates` were rebuilt as unions.
  - 25 ground trees were replaced in place (base found by raycast), and 20 trees and 180 tufts were placed on the new ledges.
- The ProgressionEquipmentChecks cliff-bounds limit is now X ≤ 600 (actual 542).
- Playtest (before that limit change): EnvironmentRebuildChecks 11 of 12 (the failure is the `Config.Brainrots` change, which already existed), FoundationChecks 25 of 25, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7. A client walked to (−140, −92) on the widened shop level.
- World ≈ 8,410 BaseParts.
- Rollback: `ServerStorage.FishABrainrot.BeforeCurvedCorners_20261010`.

## Pass 8: video-style cliff masses
- Built from the reference frames (16.5 s, 19 s, 31.8 s, 33 s): cliffs are axis-aligned blocky masses of varied widths, with joints staggered between rows, uneven fronts and strongly varying neighbour heights. They are not concentric rings.
- Back: 5 rows, each with its own random joints (block width 8–26). Fronts jitter ±3–4 and tops ±6–9, with peaks behind the shops. The front row is unchanged (−77.6 / −70.5 behind HOOKS / −79.5 at the side signs, top ≈35). The waterfall gorge is unchanged.
- Sides: 5 layers stacked outward from the curved ground outline, each with its own random Z joints (segments 7–16 long), extra offset jitter and depth 14–22. Heights have bases of 30/42/54/66/76 with ±5–9 variation, scaled by 0.42–1.0 so they shrink toward the coast (minimum 16.5).
- 974 cliff parts. No intrusion into plots or shops. The 4 ground cells at the curve edge that sat under cliffs were removed. Ledge dressing: 22 trees and 130 tufts, placed only on visible cap tops (checked by raycast).
- Playtest: EnvironmentRebuildChecks 11 of 12 (the failure is the `Config.Brainrots` change, which already existed), FoundationChecks 25 of 25, ProgressionEquipmentChecks 11 of 11, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7. A client walked to the Plot_08 VisitPoint and to (−139, −92), both in the Running state.
- Rollback: `ServerStorage.FishABrainrot.BeforeNaturalMasses_20261010`.

## Pass 9: gaps filled, cliff flora
- `Island.TerracedTropicalCliffs.GapFill` adds a continuous lower base step under the staggered side masses:
  - One slice per 4-stud ground row, plus 6–10-stud slices along the straight back strip.
  - Each slice's inner face sits exactly at that row's outermost ground cell, and it reaches at least outline + 64. The back-strip slices go to X 184 (200 at Z −73).
  - Height is 3–7 studs below the mass behind it and scales down toward the coast (minimum 16.5).
  - The back walls are unchanged.
- Checks:
  - Top-down raycasts on a 0.5-stud grid find 0 sea holes in the cliff zones (a hole is a spot with no island under it but cliff further out).
  - 0 ground cells are covered (strict 60% box).
  - No plot or shop intrusions.
- Flora: 929 grass tufts and 835 flowers (clusters of 2–3 in one colour plus a tuft) placed by raycast only on visible HillGrass tops. They are merged into 67 non-colliding unions (`ReferenceStyle_20261010.CliffFloraMerged`, one per 40-stud area). World ≈ 9,160 BaseParts.
- Playtest: EnvironmentRebuildChecks 11 of 12 (the failure is the `Config.Brainrots` change, which already existed), FoundationChecks 25 of 25, ProgressionEquipmentChecks 11 of 11, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7. A client walked to (−139, −92) in the Running state.
- Screenshots of this pass were not possible: the Studio viewport returned black frames (hidden or minimised window), so the visual check is still to do.
- Rollback: `ServerStorage.FishABrainrot.BeforeGapFill_20261010`.

## Pass 10: valleys/trenches filled, fewer trees, small grass
- `ValleyFill` (374 blocks): each cliff-zone cell (2-stud grid) is raised to its tallest inward neighbour (within ±6 studs along the edge) minus 2.5, using 4-stud height bands and greedy rectangles of up to 16×16 studs. After this, the deepest remaining step is 6.2 studs.
- `TrenchFill` (106 blocks over 3 passes, 636 → 150 → 8 cells): any cell that is more than 4 studs below both of its opposite sides (looking up to 14 studs along X or Z) is raised to the lower of those two sides minus 2.5 (3-stud bands). A follow-up scan finds 0 trench samples left. This closes the narrow channels running toward the sea that the user stood in.
- Both fills only use cells outside each row's ground edge, stay out of the waterfall gorge and stay behind the shop front lines. Result: 0 ground cells covered, no plot or shop intrusions, no waterfall overlap.
- Trees:
  - 16 ground trees were removed from the walkway (Z −166 to −78), and the rest thinned to 7 at least 34 studs apart.
  - The old ledge dressing was replaced by 12 cliff trees at least 40 studs apart, placed at random.
- Flora: about 2,250 small 2–3-blade grass clumps plus 275 flowers (about 10%) on visible cliff tops, and about 1,530 more spots on the new fill tops, all merged into unions. World ≈ 10,010 BaseParts.
- Playtest:
  - EnvironmentRebuildChecks 11 of 12 (the failure is the `Config.Brainrots` change, which already existed), FoundationChecks 25 of 25, ProgressionEquipmentChecks 11 of 11, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7.
  - At the BACKPACKS counter the player was Running on Plastic.
  - The automated pathfinder wandered onto the climbable low cliff steps and timed out; the hills are still climbable.
- Rollbacks: `ServerStorage.FishABrainrot.BeforeValleyFill_20261010` and `BeforeTrenchFill_20261010`.

## Pass 11: simple video hill structure
- Reference frames reviewed: a 3-second contact sheet of the whole video, plus 10.5 s, 16.5 s, 18 s, 31.8 s and 36.5 s. In the video the cliffs are a few big, wide rectangular masses in 2–3 tiers. Each has a flat grass top with an overhang, short grass drips on the face and often a thin grass ledge partway down the face. There is no fine block clutter.
- `TerracedTropicalCliffs` was rebuilt (624 parts, down from about 1,500):
  - Back: 3 tiers with tops of 35, 54 and 74. Blocks are 22–42 wide, fronts jitter ±3, and the front line at the shops is unchanged. The waterfall gorge steps 35 → 54 → 74.
  - Sides: 3 tiers. Tier 1 follows the ground edge row by row (top ≈34, scaled down to 45% toward the coast). Tiers 2 and 3 are long masses (22–40 along Z) set back 14 and 30 studs (tops 52 and 70, scaled the same way).
  - Every side mass runs out to X ±262, so no gaps or channels can open between tiers.
  - The ValleyFill, TrenchFill and GapFill layers were removed.
- Checks: 0 sea holes, 0 outward valleys deeper than 3 studs, 0 ground cells covered, no plot or shop intrusions.
- Dressing: 12 trees at least 42 studs apart, 3,002 small grass clumps and 342 flowers (about 10%), merged into 65 unions. World ≈ 7,430 BaseParts.
- Playtest: EnvironmentRebuildChecks 11 of 12 (the failure is the `Config.Brainrots` change, which already existed), FoundationChecks 25 of 25, ProgressionEquipmentChecks 11 of 11, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7.
- Rollback: `ServerStorage.FishABrainrot.BeforeSimpleHills_20261010`.

## Pass 12: reverted to pass-10 hills, restyled
- `TerracedTropicalCliffs` and `Scenery.ReferenceStyle_20261010` were restored from `BeforeSimpleHills_20261010`. The simple version is kept in `ServerStorage.FishABrainrot.SimpleHills_20261010`.
- 282 of 292 thin earth blocks (under 6 studs) were widened to at least 8 studs. Each grew away from the island where possible, otherwise in another direction that doesn't touch ground cells, plots, shops or the waterfall channel. The 10 with no safe direction were left as they were, and the grass caps resized with their blocks.
- Video style: `StyleBands` adds 822 top drips and 22 mid-face grass ledges, placed only on exposed island-facing faces.
- Checks: 0 ground cells covered, no plot, shop or waterfall overlap, 0 sea holes. 8 small trench samples remain (scan detects 5 to 6-stud dips).
- Playtest: EnvironmentRebuildChecks 11 of 12 (the failure is the `Config.Brainrots` change, which already existed), FoundationChecks 25 of 25, ProgressionEquipmentChecks 11 of 11, FishingCorrectionChecks 10 of 10, CastRangeChecks 7 of 7. World ≈ 10,880 BaseParts.

## Rollback
`ServerStorage.FishABrainrot.BeforeReferenceStyle_20261010` holds the world clone and the `OldColorMap` attribute.
