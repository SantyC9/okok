---
name: fish-brainrot-map-style-agents
description: Build, restyle or fix the Fish a Brainrot Roblox map in Studio (island terrain, hills/mountains/cliffs, walkable ground levels, aquarium plots, shops and stalls, wooden sign boards, palm/voxel trees, grass and flowers, dock, lamps, sunshades, stud texture, coast shape, waterfall) in the video-reference blocky style, via the Roblox Studio and Blender MCP tools. MUST be used for any map, terrain, hill, mountain, cliff, tree, palm, shop, sign, board, plot, island, coast, dock, grass, flower, stud-colour or "make the map look like the video" request about Fish a Brainrot, and whenever Studio MCP tools are used on `Workspace.FishABrainrotWorld`, even if the user does not say "skill".
---

# Fish a Brainrot: map style skill

Source of truth for the history and every mistake: Obsidian `Fish a Brainrot/18 - Map Building Session and Mistakes (2026-10-10).md` (37 mistakes, 14 passes). Read its section 6 before a map pass. The user's own words always win over this file. When you make a new map mistake, add it to note 18 (new numbered entry with the fix) and to section 9 here. Reference video: `C:\Users\User\Videos\Cut video.mkv`. Reusable files: `C:\Users\User\Documents\Codex\2026-10-10\reference-style\` (Report.md per pass, `ReferenceStyleKit.luau`, `voxel_trees\VoxelTrees.blend`, `pack_v2.py`, `VoxelTreePackedV2.luau`). Copies of the kit scripts are in this skill's `assets/`. Code/report graph (outside the vault, query with the Graphify CLI): `C:\Users\User\Documents\Codex\Graphify-MapStyle` (see its README.md).

## 0. Ground rules (read first)
- Do not change gameplay or economy. Keep shop `CounterAnchor` decks, plot `Reservation`/`VisitPoint`/`OwnerSign`/`Aquarium`, `FishingZones`, `PierZone`, `ReadinessPoint`, collision groups (`FABGlass_*`, `FABOwner_*`) and `Config.World` consistent. Decks differ per shop: find with `shop:FindFirstChild("CounterAnchor", true).Parent` (WoodDeck / ShackDeck / Platform).
- Never write to the Obsidian vault except the note updates the user asked for; never touch `.obsidian`. Never upload assets, publish, or save the place without asking. Tell the user to press Ctrl+S (Studio edits are not on disk).
- If an instruction is ambiguous (terrain = walkable ground vs scenery; "revert"), state your reading in the first line before building. The newest instruction wins when the user changes their mind (hill size rules changed several times).
- Keep it simple: smallest change that fully solves the request; no extra systems. Report what you verified and what you did not (screenshots black, walk tests timed out, mobile performance, art approval).

## 1. Workflow for every pass
1. `list_roblox_studios` (ids change after restarts); confirm the place has `FishABrainrotWorld`; compare `FishingZones` with `ServerStorage.FishABrainrot.BeforeNaturalGround_20261007` after any reconnect.
2. Back up: clone the world into `ServerStorage.FishABrainrot.Before<Name>_<YYYYMMDD>` (only if it does not exist). Use `ChangeHistoryService:TryBeginRecording`.
3. Build with the kit (`ServerStorage.FishABrainrot.ReferenceStyleKit_20261010.ReferenceStyleKit`, `ShopHouseBuilder`, `VoxelTreeTemplates`). Every textured part: `Material.Plastic`, `MaterialVariant = "FlatPrintedStuds_20261007"`, TopSurface/BottomSurface Smooth, then `EnvironmentSurface.Apply`. Decoration is non-colliding.
4. Measure (section 6). 5. Run suites in a **fresh playtest** (`start_stop_play`, then Server `require(Tests.X).Run()`). 6. Screenshots (`screen_capture` with camera_position/look_at). If black or timed out, say so. 7. Append a section to `reference-style\Report.md`. 8. Final message: what changed, what was checked, what was not, the backup name, "press Ctrl+S".

## 2. Style rules from the reference video
Chunky blocky forms; flat grass tops with a slight overhang and short grass drips; warm cliff faces; micro colour variation per block (deterministic hash jitter +-6% value, +-1.4 deg hue); controlled prop density (large / medium / small layers); strong silhouettes; everything one family. Palette (sampled): sand (248,200,38) -> coast sand browner (238,158,7), hue 43 -> 36 toward the sea; grass (128,190,12); cliff earth (158,85,32); timber (150,70,24) / dark (104,50,18); lantern glow (236,150,48) as Neon; red umbrella (234,40,14); leaves (236,218,6)-(255,240,22); trunk (234,146,48)/(210,122,38). Studs are a flat texture only (asset 101997124248449 patch texture, 16 studs per tile).

## 3. Ground, plots, coast
- Broad natural levels, never row-by-row stairs: shore ~13.9, beach band, plot pads (use each plot's `TerrainGroundY`), terraces 16.9 / 18.3, shop shelf 19.7; wavy edges; **max step 1.5 studs** (sweep rays on a 0.5 grid along X and Z). Keep pads around plots, shops (their `TerraceGroundY`) and the spawn.
- Eight plots in one row at X -161,-115,-69,-23,23,69,115,161, Z -139..-142 (staggered by 1 stud: a check needs 4 distinct Z), Y from `Config.World.PlotPlacements`. New plots: clone, set `PlotIndex`, register collision groups, extend `Config.World`; PlotService is data driven. Tell the user Max Players should be 8.
- Island outline: half-width 104 behind the shops; quarter ellipse (ZT -79, ZC -124, A 88, B 45) out to 192; straight beyond. Cells on a 4-stud grid (`NaturalGround`), `CoastWing` body under them.

## 4. Hills and mountains (the part that took 12 passes)
Do:
- Back: 3-5 staggered axis-aligned rows of wide blocks (8-42 studs), joints independent per row, uneven fronts (+-3), tops about 35 / 46 / 57 / 68 / 80 with jitter; front row behind shops unchanged (front Z -77.6, -70.5 behind HOOKS, -79.5 at the side signs, split at X +-84); waterfall gorge steps 35 / 50 / 78 with channel earth between side walls.
- Sides: layers that all extend to the island's outer limit (no gaps possible), heights scaled 0.42-1.0 toward the coast (min ~16.5); block depth 14-22; blocks >= 8-10 studs wide.
- Cleanup loop after any edit: (1) remove blocks >= 50% covered by taller blocks (buried slivers); (2) refill holes with medium blocks (10-14 studs, a little lower than neighbours, clipped away from ground/plots/shops/waterfall); (3) delete grass lips not touching a `HillGrass` cap and lips clipping into taller blocks; (4) trench scan along outward lines (dip > 5 studs below both sides); (5) re-seat trees by raycast.
- Texture hills: only on walls rising > 18 studs above what is in front, width 10-22, depth 8-11, height ~half the wall, only if all footprint corners stand on cliff tops.

Don't (each cost a correction): concentric ring tiers; sharp straight diagonals; floating mid-face ledges; many tiny overlapping blocks; bare tall walls with no neighbouring step; covering any `NaturalGround` cell; relying on a top-down scan only.

## 5. Props
- Shops: `ShopHouseBuilder.Build(world, Kit, name)`; siding colours RODS red/blue awning, HOOKS mint/yellow awning, BACKPACKS tan/green awning; icon boards (bobber, J-hook, fish); eave 12.4; keep ShopFascia text objects and `CounterAnchor`.
- Signs: all boards brown (116,64,30) with dark frame, LuckiestGuy tan (228,190,124) with dark stroke; includes pier, Freakdex, Freakwater Bay, guide, OwnerSigns, sea flags. The FISH A BRAINROT banner (`GuppuccinoGeyser`) was removed at the user's request; do not re-add.
- Trees: Blender `VoxelTrees.blend` variants A-E (voxelised tube trunk with 2-voxel bands, broad drooping fronds with jagged hanging blocks, trunk sunk 2.6 studs), packed with `pack_v2.py` (shade per layer, greedy boxes), union templates with `PivotOffset` at the trunk base and `ScaleTo`. Never a bounding-box-centre pivot.
- Density: <= 12 ledge trees >= 42 studs apart, 7-12 ground trees >= 34 apart, **none** between the plot fronts and shops (Z -166..-78); grass is mostly small 2-3 blade clumps, flowers about 10%. Merge flora into unions per 40-48 stud bucket (`UnionAsync`, `UsePartColor=false`). Keep the world near 8-10k parts.
- Lamps: warm orange Neon glow (236,150,48); dock-entrance lamps at X +-11.5 so they clear rail posts.

## 6. Verification checklist (run all that apply)
- Ground: max step <= 1.5; cells covered by cliffs = 0 (60% inner box).
- Clearance: overlap boxes against each plot `Reservation`, each shop bounding box, `CliffWaterfall.FallingWater` = 0.
- Holes: top-down grid scan for "no island under it but cliff further out" = 0; plus the outward valley / trench scan.
- Trees: raycast footing within 0.3; none in the walkway.
- Suites in Play: EnvironmentRebuildChecks (expected 11/12; the failure `Config.Brainrots` source change pre-dates the session), FoundationChecks 25, ProgressionEquipmentChecks 11, FishingCorrectionChecks 10, CastRangeChecks 7, WorldLabelChecks 92. If a check encodes an old design, edit it deliberately and report it.
- Reach test: server-side teleport to a counter / the farthest plot, check Humanoid state Running (pathfinder navigation often times out).

## 7. Tooling notes
- Studio HttpService is off and local `http.server` ports can be blocked; send data as compact text with `multi_edit` into ModuleScripts. Do not read huge generated files through tools; pack first (about 10 KB).
- Edit-mode `require` caches modules; test in Play. Use `FindFirstChild`; `GetBoundingBox` only on Models.
- Blender MCP: check `get_addon_status` first; export JSON + GLB beside the .blend; build trees with `execute_blender_code`.
- Images may be unavailable ("request limit"): rely on colour sampling and say so.

## 8. Do not
Change economy, rarity or income; import characters; publish; create accounts; overwrite a backup; claim art approval; claim a visual check you could not capture; leave a test failing silently.

## 9. Mistake rules added from the user's corrections (extend this list)
- "Terrain elevated" means the walkable ground unless told otherwise.
- No stairs; no rings; no floating grass; no tiny blocks; fill every valley the player can stand in; fewer trees (none on the path); small grass over flowers; trees grow out of the ground (sunk trunk).
- Hills must not look too small or too overlapped: find the middle ground with medium blocks and a clean cleanup loop.

### Biome expansion corrections (2026-10-17)
- Long fishing cameras need an additional server replication focus on the moving lure, plus removal on cancellation, reset and normal cleanup. Edit screenshots alone cannot verify streaming.
- Physical biome labels use world position. Preserve native cast-origin travel distance for existing rarity and spawn requirements unless the user explicitly requests an economy change.
- Side-waterfall sheets must sit outside the actual raycast shore face; a fixed X offset can bury them in the hill.
- New fishing presentation fields must tolerate missing positions in cleanup fixtures. Use fresh Play after source edits, and project rotated part bounds into world axes for grounding checks.
- Build one region and inspect it before repeating the recipe. Stagger medium hill masses independently and add level grounded foundations under wide landmarks.
- Inspect side-bank roots from actual dive depth. Extend new land to the native ocean bottom; never leave a floating underside, and never fill the central corridor with an undersea floor.

### Shop and shrimp implementation corrections (2026-10-20/21)
- After moving or cloning a shop, test every roof overhang and body part against collidable cliff geometry. Check the outdoor counter approach on a 0.5-stud grid and keep the actual steps at or below 1.5 studs; a shallow shelf must start on supported ground, not across an earlier lower terrace.
- Duplicate sibling names are common in Roblox models. Protected-geometry comparisons must use stable identities or complete geometry-signature multisets, not FindFirstChild paths alone.
- MCP command-context module caches may differ from the running services. Use a temporary ordinary server/client script for live singleton integration probes, then remove it from Edit. Readiness must include the character, Backpack and restored Tools.
- Verify responsive UI opening and closing, including where a toggle returns after leaving an expanded panel. Keep touch targets at least 44 pixels and reconnect inventory listeners when respawn replaces the Backpack.
- Do not begin a new Luau statement with a parenthesized receiver after an assignment; assign the receiver to a local first. Rerun in a fresh Play session after source fixes.
