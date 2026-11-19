# Recipe dump analysis: 2026-11-11

Source: `phoenix_dumps/recipes-20261111-203357.csv` from the PFT 1.21.1 instance (50,784 recipes: 34,194 GregTech
machine recipes and 16,590 others). How the columns work is in [recipe-dump.md](recipe-dump.md).

Read this first: **the gate columns in this dump are wrong**, because of a bug I have now fixed. Details in section 2.
The tier columns are fine but have their own caveat (section 4).

---

## 1. The shape of the pack by tier

Machine recipes only, by the tier they are **first possible** and the tier they are **first needed**:

| Tier | Possible | Needed |
|---|---:|---:|
| ULV | 11,666 | 21,019 |
| LV | 17,011 | 8,314 |
| MV | 2,307 | 1,402 |
| HV | 1,761 | 544 |
| EV | 368 | 665 |
| IV | 707 | 1,095 |
| LuV | 165 | 170 |
| ZPM | 130 | 74 |
| UV | 56 | 20 |
| UHV | 23 | 7 |
| UEV and above | 0 | 0 |

What that says:

- **84% of machine recipes are possible at ULV or LV**, and most of those are item-processing spam (macerator 7,640,
  arc furnace 4,406, packer 3,314, forge hammer 2,680, extractor 2,527). The real progression lives in the other 17%.
- **EV is the thinnest tier in the early game** (368 recipes, against 1,761 at HV and 707 at IV), yet 665 recipes are
  *needed* at EV. The pack asks for more at EV than the EV tier can make, so EV needs things pulled forward from other
  tiers (or from Phoenix machines).
- **HV is the opposite**: 1,761 possible, only 544 needed. HV has lots of room.
- **Nothing exists above UHV.** UEV, UIV, UXV, OpV and MAX have no recipes at all. If Phoenix content is meant to occupy
  those tiers, none of it is there yet. The Tesla Tower's top tiers, for example, have no recipes pulling them.
- Crafting-table style recipes are 12,631 at ULV and 3,190 at LV, and only 123 have no tier (79 plain `minecraft:crafting`,
  16 stonecutting, and a few Ars Nouveau enchanting/ritual recipes, which have no power draw to tier).

## 2. The gate bug, and what the real numbers are

**5,633 recipes show a research gate. The rules intend about 750.**

Every gate rule says things like `"min_tier": "ev"` (lowercase). The code looked the tier up with GregTech's
`GTUtil.getTierByName`, which is case sensitive (its keys are `EV`, `HV`, `LuV`), so `"ev"` returned -1. Any recipe has
a tier of at least -1, so the check "tier is at least EV" was true for every recipe of the named machine type. For
example `gtceu:assembler/acacia_boat`, a ULV recipe, was gated behind Void's Stable Geometry.

Fixed in `RecipeGateApplier` (a case-insensitive lookup that also warns about a tier name it does not know). It needs a
fresh PhoenixCore jar and a new dump to show in the CSV. The numbers I expect after the fix, worked out from this dump:

| Flag | Discipline | Rule | Gated now | After the fix |
|---|---|---|---:|---:|
| `vd_settled_mass` | void | Compressor, Forge Hammer from HV | 3,303 | **3** |
| `vd_stable_geometry` | void | Assembler from EV | 1,422 | 367 |
| `px_contained_reactions` | phoenix | Chemical Reactor from HV | 294 | 61 |
| `sk_heat_tolerance` | sculk | Electric Blast Furnace from HV | 206 | 146 |
| `sa_etched_concession` | sealed_a | Laser Engraver from EV | 154 | 25 |
| `sk_sterile_assembly` | sculk | Circuit Assembler from HV | 109 | 76 |
| `px_cold_work` | phoenix | Fermenter, Brewery from MV | 101 | 71 |
| `sb_vigil_clause` | sealed_b | Autoclave from EV | 44 | 2 |
| **Total** | | | **5,633** | **751** |

Two things to decide, now that the numbers are real:

1. **`vd_settled_mass` will gate almost nothing.** The Forge Hammer and Compressor are low-voltage machines; almost none
   of their recipes draw HV or more. If the Void dispensation is meant to bite, gate by recipe id, by output item or
   tag (the rule format supports both), or change which machines it covers.
2. **`sb_vigil_clause` gates 2 recipes** and `sa_etched_concession` 25. The sealed disciplines' recipe rules are close
   to cosmetic at these tiers.

Other things the gate columns show:

- **`gate_quest` is empty on every row.** No gate flag is rewarded by a Chronicles quest in the instance's quest files,
  so a team can only unlock these gates through the research trees.
- **`machine_gated_by` is empty on every row**: no recipe type is behind a machine-level gate.
- **The Continuum recipes are gated by a second set of flags** I had missed in my earlier doc: `space_rocketry`,
  `space_hull`, `space_launch`, `space_propulsion`, `space_stellar_shield`, `space_singularity_shield`, all from the
  Deep Space research tree (section 6). Because of the bug above, those same recipes also picked up
  `vd_stable_geometry` and showed as Void-only; they will not after the fix.

## 3. Where the pack has room, and where it does not

**Slack** is `needed_tier - possible_tier`: how much earlier a recipe could be made than anything needs it. Across
the whole dump:

| Slack | Recipes |
|---:|---:|
| 0 | 23,031 |
| +1 | 6,283 |
| +2 | 455 |
| +3 | 637 |
| +4 | 1,219 |
| +5 to +7 | 385 |
| negative | 16,254 (see section 4) |
| no value | 2,520 |

For the machines that carry the progression (EBF, circuit assembler, chemical reactors, centrifuge, mixer, autoclave,
distillation, cracker, pyrolyse oven, alloy blast smelter, assembly line, fusion, laser engraver), only **47 recipes**
have slack of 3 or more once recycling is ignored. They fall into a few clear clusters, which is where the pack gives
you something early that it only uses much later:

| Cluster | Possible, needed | Why |
|---|---|---|
| Circuit boards: advanced, extreme, elite, wetware PCB chemistry | LV or MV or HV, needed EV, LuV, ZPM | the board chemicals can be made 3 or 4 tiers before the circuits that use them |
| Epoxy and fiber board | LV, needed EV | same chain |
| Crystal chips (autoclave, EBF) | HV, needed LuV | only crystal CPUs ask for them |
| Deuterium, tritium and helium-3 separation | LV or MV, needed IV | only fusion consumes them |
| Rocket fuel mixing | LV, needed IV | only a PhoenixCore Nether Star chemical reactor recipe asks for it |
| Drilling fluid mixing | LV, needed EV | only a Source Reactor recipe asks for it |
| Decomposition centrifuging (samarium, osmiridium, ruridit) | LV, needed EV | feeds a late alloy blast recipe |
| **Mob essence canisters** (PhoenixCore mixer) | **ULV, needed IV** | five tiers of room: the canisters and the capsule that needs them |

The mob essence canisters are the biggest single gap in the Phoenix content: a ULV mixer recipe whose result is only
used by an IV assembler recipe. Either the early recipe should cost more, or something earlier should want it.

> **Update (later the same day).** I tried to fix this noise by computing an effective tier that follows ingredients and
> machines. It could not be made to work on this data (see [recipe-dump.md](recipe-dump.md)), and the code is gone. Use
> the new tables instead: [materials-by-tier.md](materials-by-tier.md), [machines-by-tier.md](machines-by-tier.md) and
> [tier-costs.md](tier-costs.md). The advice below (filter out recycling consumers) still applies to the raw slack columns.

## 4. A caveat on negative slack (do not treat it as a list of holes)

16,254 recipes (32%) show negative slack ("something asks for this before it can exist"). Most of that is noise from how
the dump works, not holes in the pack:

- A machine recipe's tier is the voltage it draws. It does **not** inherit the tier of its ingredients, so a ULV recipe
  that consumes an item made at HV still counts as a ULV consumer, and drags that item's "needed" tier down to ULV.
- The earliest consumer wins, so any low-tier recipe that eats a high-tier item (recycling in the macerator, arc furnace
  and extractor, shaped crafting, fluid solidifier, alloy smelter) makes the item look needed far too early.
- The largest groups of negatives are asked for by shaped crafting (3,706), the macerator (2,368), the fluid
  solidifier (1,332), the alloy smelter (951), vanilla smelting (894) and the arc furnace (844).

Two negatives are worth a look because they look like real data problems:

- **`phoenixcore:construction_core`: all 62 of its recipes are tier ULV**, and they are the "asking recipe" for 391
  negative-slack rows. A construction recipe that consumes late items at ULV makes those items look needed at ULV.
  Giving the construction core recipes a realistic power draw would clean that up.
- **`extendedae:ex_interface_upgrade`** is the asking recipe for 615 negatives. It is one recipe whose ingredients pull
  in a huge range of items; it probably needs excluding from the analysis rather than fixing in the pack.

A better way to read the dump is to filter `needed_by` to exclude `gtceu:macerator`, `gtceu:arc_furnace` and
`gtceu:extractor`, and to ignore shaped crafting as an asker, before looking at negatives. I left the analysis logic as
it is because the unit tests deliberately treat "an LV recipe asks for something that cannot exist before HV" as a
bottleneck signal. If you would rather the dump ignore recycling consumers itself, say so and I will change it.

## 5. Phoenix machines by tier

Machine recipe types from PhoenixCore, Fission and Continuum, by the tier their recipes are first possible at:

| Recipe type | Recipes | Tiers |
|---|---:|---|
| `simulated_colony` | 159 | HV 19, IV 140 |
| `greenhouse` | 104 | LV 76, MV 28 |
| `lapidary` | 72 | LV 72 |
| `comb_decanting` | 71 | IV 71 |
| `construction_core` | 62 | ULV 62 |
| `apis_progenitor` | 27 | IV 24, LuV 3 |
| `phoenixware_fusion_mk1` | 11 | IV 3, LuV 6, ZPM 2 |
| `source_extraction` | 10 | HV 10 |
| `fusion_reactor` (Fission mod) | 24 | LuV 9, ZPM 10, UV 5 |
| `source_reactor` | 4 | EV 4 |
| `source_imbuement` | 5 | HV 4, EV 1 |
| `dimensional_anchoring` | 4 | EV 4 |
| `astral_weaving` | 5 | IV 2, LuV, ZPM, UV |
| `sanctum_ward` | 4 | ULV 4 |
| `earth_sieve` | 5 | LV 5 |
| `honey_chamber` | 1 | LuV |
| `aetherial_fabrication` | 2 | EV 2 |
| `swarm_control_uplink` (Continuum) | 1 | EV 1 |
| `botanical_growth`, `growth`, `vine_growth` | 4 to 5 each | LV to HV |

Observations:

- **Every comb decanting and nearly every simulated colony recipe sits at IV.** The bee line has no ramp: it starts
  at IV and stays there.
- **Construction Core is all ULV** (see section 4).
- **Greenhouse and Lapidary are flat at LV and MV**, so they are early-game by recipe tier whatever their multiblock
  tier says.
- **The Honey Chamber has one recipe (LuV)** and the Phoenix Forge has none. The capstone multiblocks are the thinnest
  content in the pack, which fits with them being mostly puzzle machines, but it means there is nothing to gate with
  recipes yet.
- **Dyson and swarm content has one recipe type with one EV recipe**; the rest of the space chain is crafting-table
  recipes.

Non-machine Phoenix recipes: 544 stonecutting (the casing and decorative block families), 264 crafting, 33 smelting and
12 Equipment Foundry recipes.

## 6. The Deep Space research tree and its recipe gates

My earlier gatable-content doc missed these because they live in the `phoenix_continuum` data namespace inside PhoenixCore.
**Six recipe rules** gate Continuum items by output item (not by recipe type), each needing a research flag:

| Flag | Gates the recipe for | Granted by |
|---|---|---|
| `space_rocketry` | Continuum Rocket, Extraction Probe, Rocket Repair Kit | Rocketry |
| `space_hull` | Reinforced Hull Plating, Hull Interlock Module | Hull Engineering |
| `space_propulsion` | Overdrive Module | Advanced Propulsion |
| `space_launch` | Continuum Launch Complex | Launch Complex Design |
| `space_stellar_shield` | Stellar Shielding Module | Stellar Shielding |
| `space_singularity_shield` | Singularity Shielding Module | Singularity Shielding |

The **Deep Space** tree (`continuum.json`, group "Space") has 39 nodes: Orbital Mechanics (root), the six above, a
Deep Survey branch (Cold, Aurelian, Tenebrae and Thalassa signal detection; surveys of Rime, Ember, Glasswind, Kindle,
Umbra, Hollow, Event, Spore, Marrow, Meridian, Pelagia, Steamreach and Carbonado), and signal and decode pairs for
Orrery, Kaleid, Pharos, Vesper, Carousel, Reliquary, Trove and Tandem. The survey, detect and decode flags gate
Continuum map features rather than recipes. Costs run from 300 computational to 9,000 computational plus 6,000 arcane.

Because the output-item rules have no tier threshold, they were never hit by the case bug. They are the cleanest
examples in the pack of gating a specific item rather than a whole machine type.

## 7. What I would do next

In rough priority order:

1. **Rebuild PhoenixCore and re-run the dump** to get correct gate columns. Everything in section 2 should then match.
2. **Decide the Void/sealed gates.** As written, `vd_settled_mass` and `sb_vigil_clause` gate almost nothing. Pick
   specific recipes or items to gate instead.
3. **Fill EV.** 665 recipes are needed at EV but only 368 can be made there. Pull early-game recipes forward, or put
   Phoenix machines (Source Reactor, Dimensional Anchor, Aetherial Fabricator) in that gap with real content.
4. **Put a ramp under the bee line.** Comb decanting and simulated colony are all IV.
5. **Fix the construction core tiers** and the mob essence canister chain (ULV to IV).
6. **Write recipes for the capstones** (Phoenix Forge: none; Honey Chamber: one) if you want recipe gates to mean
   anything there.
7. **Wire quests to gate flags.** No gate flag is rewarded by a quest today, so the Chronicles side of "unlocked by a
   quest" is empty.
8. **Decide what lives above UHV**: nothing has recipes there.
