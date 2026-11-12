# Architecture, identity, aquarium and economy

Consult fresh 04 - Architecture, 06 - Aquarium and Progression, 08 - Economy, 10 - Testing and the latest Status/Handoff. The observations below combine retained invariants with later corrections; exact source/schema versions can change.

## Existing responsibility map

| Area | Current implementation to inspect |
| --- | --- |
| Initialization / player readiness | ServerScriptService.FishABrainrot.Bootstrap |
| Profile sessions and publication | Services.PlayerDataService; Data.ProfileSchema, ProfileStore, MemoryAdapter |
| Unique catch award / inventory | Services.InventoryService and ToolRegistry |
| Attempts / physical catch / return | Services.FishingService, EncounterService, SurfaceFlight, shared FishingMath / pose helpers |
| Plot identity and assignment | Services.PlotService |
| Resident lifecycle, feeding, banking | Services.AquariumService, GrowthService, AquariumBuilder |
| Gear purchases and equipped tools | ProgressionService, EquipmentService, frozen Config.Catalog and per-domain configs |
| UI and appearance | Existing StarterPlayer controllers, Shared.BrainrotVisual, BrainrotWorldLabels |
| Studio-only acceptance | StudioDebugService and Tests; inspect current suite names |
| Environment | EnvironmentArtBuilder, Services.EnvironmentSurface; editable world and BlenderCoastalKit |

Reuse existing network contracts. Historical RemoteEvent names include RequestState/PlayerState, CheckFishing/FishingStatus/FishingInput/FishingUpdate, PlaceBrainrot/RemoveBrainrot/AquariumAction, ProgressionRequest/ProgressionPanel. Verify type, arguments and server handlers before editing; names alone do not define a contract.

## Specimen and Tool invariants

SpeciesId describes a species. UniqueId identifies one catch. Preserve Id/UniqueId, owner/original catcher, server-rolled WeightKg, rarity, mutation IDs, source/provenance, distance/depth and acquisition data through capture, growth, placement, removal, saves and migrations.

ToolRegistry is keyed by the actual issued Tool instance; attributes are display hints. Backpack/Character movement must not revoke registration. Actual destruction/revocation should clean it up. Two same-species catches have independent records, slots, timers and models.

Inventory: one legitimate carried Tool, slot 0. Aquarium: same record, one resident model, logical occupied slot, zero legitimate carried Tools. Removal returns the same record and a new legitimate Tool. Prepare the replacement before committing a transition that could strand an item. Rejections preserve records, models, slot state and usable Tools. Junk stays in its separate record collection and out of the fish hotbar.

Server validation covers issued/equipped Tool, UniqueId ownership, plot ownership, location membership, distance, living character, capacity, fishing state and cooldown as relevant. Client prompt filtering improves UX but is not security. Do not create production grant remotes to make tests easier.

## Aquarium progression

Every successful placement starts Baby under the existing reset behavior, while preserving identity and specimen weight. A future rearrangement feature must not silently masquerade as remove/place if it should preserve age.

One owned READY resident E interaction costs zero and advances one age. Online/offline elapsed time grants readiness, not passive age changes or automatic feeding. Common stage deadlines last recorded 30/60/120/240/480 seconds; each valid feed starts the next timer. Ancient is terminal. Preserve sibling independence. Old Food.Shrimp and partial feeding counters are removed.

Owners pass their own tank glass via per-plot collision groups; other players' glass remains solid. This access does not grant management permissions. Current visual tanks are physically dry and retain an invisible logical water-bounds helper for fish. Bounds checks include full accessories and eight-slot spacing at the largest stage.

Upgrade beside the owned aquarium with the existing direct world interaction; no replacement full-screen tank shop or ladders. All tiers retain the same physical tank size; capacity/storage/offline limits may differ. Last recorded slots 3/5/8, prices 0/240/2640, storage 1000/2000/4500, offline income caps 1/2/3 hours.

## Money and gear

Income per second = species base rate x (WeightKg / species mean weight) x saved-age multiplier x mutation multiplier. Use GrowthService.Rate, matching AquariumService accrual, for displayed /s values. The aquarium bank holds Bucks; it is not a second currency. Do not add a blanket biome income multiplier. HookWeight is an ascent stat, never the specimen's WeightKg.

Last accepted age multipliers: Baby/Kid/Teen/Adult/Grown/Ancient = 1/1.18/1.4/1.65/1.9/2.2. At ordinary mean Common weight 1.1 kg, Grown earns 220/min per fish, three earn 660/min. Baby earns about 115.79/min. This is a mean-weight, unmutated benchmark, not a guaranteed rate for every Common. The 1–2 minute first-upgrade target is a design goal; financial fixtures are not human timing.

Last recorded gear catalog: 56 Rods, 42 Hooks, eight Backpacks with capacities 9/14/20/26/35/44/56/70 and absolute prices 0/180/360/660/1050/1650/2640/3960. These Backpack values are distinct from the later three-catch throw cap. Read current implementations before proposing their future role. Preserve ownership/equipment during schema changes.

Biomes govern eligible rarity budgets. Hook luck modifies legal probabilities after eligibility; specimen weight is rolled once and persists. Catalog/config stays the central stat source. Positive purchase fixtures with granted test funds prove validation/transactions, not natural affordability.

## Persistence and validation limits

Preserve lease/session protection, finite and range validation, copy-on-migration, valid earned money and repeated migration safety. Invalid/future/corrupt profiles must not be replaced with defaults. Offline income settles at held age under configured time/storage caps. Changes to formulas/caps need a deliberate settlement/migration plan.

StudioTemporary/MemoryAdapter proves isolated behavior, not production DataStore or real rejoin. Historical open items include total inventory/junk limits and disposal, plot/player admission, richer late-game bank pacing, Freakdex/tutorial, mobile and multiplayer. Recheck current code before calling any old audit issue unresolved. Do not implement unapproved roadmap ideas as part of unrelated work.

## Product and UI references

The product favors readable collection/progression and sessions around 30 minutes or longer, without a definitive endgame. Retention duration is a design aim, not proven telemetry. The old approximately-60-species launch idea does not limit the newer 443-asset production roster or automatically activate all those assets.

Retained UI references guide bright cyan headers, outlined white labels, toy icons, checker/stud or gradient backgrounds, green claim/buy controls, red close buttons and collection/reward panes. The requested sidebar terminology is **Playtime**. Source-game prices, currencies, monetized offers and button count are not Fish a Brainrot requirements. Preserve the normal hotbar; do not add a second inventory to imitate a screenshot. Make targeted context feedback fit existing controllers and current UX rather than restoring retired G inspection or a tank upgrade panel.

Future dex, tutorial, quests/events, regions, boats, disposal, Pearl economy and paid offers remain proposals unless adopted in a current task. Recording a proposal in Obsidian or exposing its config does not establish working implementation. Preserve discoveries/money/ownership when a future feature is actually requested.
