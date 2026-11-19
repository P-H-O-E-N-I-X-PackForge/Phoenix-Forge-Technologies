# Third-party mods: deep dive

Catalogues of what the big non-Phoenix mods in the PFT 1.21.1 instance add, built from their language files and, for
GregTech, from the recipe dump (`phoenix_dumps\recipes-20261111-215134.csv`). Lists are names as the game shows them. A short note on what
each system does is mine; check it against the mod's own guide before building plans on it.

See also [pft-1211-non-phoenix-mods.md](pft-1211-non-phoenix-mods.md) for the one-line summaries of every mod.

## GregTech (`gtceu` 8.0.0, 2026-11-04 snapshot)

The tech tree the pack is built on. Everything is organised by voltage tier; a machine of a tier runs recipes up to that
tier's power, and every part (hull, motor, pump, circuit, hatch) comes in a version per tier.

### The tier ladder

| Tier | Max EU/t (1 amp) |
|---|---|
| ULV | 8 |
| LV | 32 |
| MV | 128 |
| HV | 512 |
| EV | 2048 |
| IV | 8192 |
| LuV | 32768 |
| ZPM | 131072 |
| UV | 524288 |
| UHV | 2097152 |

Each tier is four times the one before. The materials, machines and parts that define each step are in
[materials-by-tier.md](materials-by-tier.md), [machines-by-tier.md](machines-by-tier.md) and [tier-costs.md](tier-costs.md).

### Recipe types in the pack (58 with recipes)

Every machine recipe type with its recipe count and the span of power tiers it runs at, from the dump.

| Recipe type | Recipes | Tiers | Example |
|---|---|---|---|
| macerator | 7640 | ULV to HV | bio_chaff |
| arc_furnace | 4406 | LV to LV | arc_acid_hazard_sign_block |
| packer | 3314 | ULV to LV | cover_advanced_quin_naquadian_alloy_wire_gt_double |
| forge_hammer | 2680 | ULV to HV | chiseled_red_sandstone_to_red_sand |
| extractor | 2527 | ULV to HV | allium_dye |
| cutter | 1790 | ULV to LuV | acacia_button |
| assembler | 1422 | ULV to UHV | acacia_boat |
| alloy_smelter | 1058 | ULV to MV | alloy_smelt_actinium_nugget_to_ingot |
| extruder | 745 | ULV to HV | extrude_dark_concrete |
| fluid_solidifier | 626 | ULV to HV | candle |
| compressor | 623 | ULV to IV | blaze_rod |
| ore_washer | 605 | ULV to LV | wash_almandine_crushed_ore_to_purified_ore_fast |
| bender | 574 | ULV to MV | bend_aluminium_rod_to_small_spring |
| spooling | 543 | ULV to UV | cover_advanced_quin_naquadian_alloy_wire_gt_double_rubber |
| centrifuge | 465 | ULV to LuV | air_separation |
| large_chemical_reactor | 377 | ULV to LuV | antimony_trioxide |
| wiremill | 356 | ULV to MV | mill_aetherium_steel_wire |
| lathe | 295 | ULV to HV | lathe_advanced_quin_naquadian_alloy_bolt_to_screw |
| chemical_reactor | 294 | ULV to LuV | antimony_trioxide |
| vacuum_freezer | 289 | LV to UHV | ice |
| chemical_bath | 279 | ULV to EV | black_concrete |
| distillery | 253 | LV to IV | acidic_osmium_solution_separation_to_hydrochloric_acid |
| thermal_centrifuge | 242 | LV to LV | centrifuge_almandine_crushed_ore_to_refined_ore |
| mixer | 228 | ULV to UV | battery_alloy |
| electric_blast_furnace | 206 | MV to ZPM | aluminium_from_green_sapphire_dust |
| electrolyzer | 202 | LV to IV | bone_meal_electrolysis |
| welder | 175 | ULV to EV | weld_advanced_quin_naquadian_alloy_frame |
| implosion_compressor | 170 | LV to EV | implode_dust_almandine_dynamite |
| forming_press | 157 | ULV to HV | form_cobbled_deepslate_slab_into_pillar |
| laser_engraver | 154 | LV to ZPM | engrave_chiseled_dark_concrete |
| alloy_blast_smelter | 113 | LV to ZPM | battery_alloy |
| circuit_assembler | 109 | LV to UV | electronic_circuit_lv |
| brewery | 100 | ULV to IV | biomass_from_beetroot |
| assembly_line | 65 | EV to UHV | assembler_matrix_crafter |
| canner | 64 | ULV to IV | cadmium_battery_hv |
| distillation_tower | 63 | MV to LuV | acidic_osmium_solution_separation |
| sifter | 56 | ULV to LV | sift_apatite_traces |
| autoclave | 44 | LV to IV | autoclave_dust_apatite_distilled |
| polarizer | 36 | ULV to IV | magnetize_golden_carrot |
| research_station | 34 | LuV to UHV | 1x_gtceu_crystal_processor_computer |
| cracker | 31 | MV to HV | lightly_hydro_crack_heavy_fuel |
| pyrolyse_oven | 26 | LV to HV | bio_chaff_to_biomass |
| scanner | 25 | HV to IV | 1_x_gtceu_lapotronic_energy_orb |
| fusion_reactor | 24 | IV to ZPM | carbon_and_helium_3_to_oxygen_plasma |
| electromagnetic_separator | 21 | LV to EV | separate_basaltic_mineral_sand_pure_dust_to_dust |
| primitive_blast_furnace | 18 | ULV to ULV | steel_from_charcoal_block |
| gas_turbine | 18 | LV to LV | benzene |
| combustion_generator | 15 | LV to LV | biodiesel |
| rock_breaker | 11 | ULV to EV | cobblestone |
| large_boiler | 8 | ULV to ULV | gtceu_biomass |
| plasma_generator | 8 | EV to EV | americium |
| fluid_heater | 7 | ULV to IV | heat_ice_to_water |
| gas_collector | 4 | LV to HV | air |
| coke_oven | 3 | ULV to ULV | coal_to_coke |
| steam_boiler | 2 | ULV to ULV | gtceu_creosote |
| fermenter | 1 | ULV to ULV | fermented_biomass |
| air_scrubber | 1 | LV to LV | carbon_monoxide_poisoning |
| steam_turbine | 1 | LV to LV | steam |


### Multiblocks registered in the GregTech source

Active Transformer, Alloy Blast Smelter, Assembly Line, Central Monitor, Charcoal Pile Igniter, Cleanroom, Coke Oven, Connected Texture Test, Cracker, Data Bank, Distillation Tower, Electric Blast Furnace, High Performance Computation Array (HPCA), Implosion Compressor, Large Arc Smelter, Large Assembling Factory, Large Crystallization Chamber, Large Brewing Vat, Large Centrifugal Unit, Large Chemical Bath, Large Chemical Reactor, Large Circuit Assembling Facility, Large Cutting Saw, Large Fractionating Distillery, Large Electrolysis Chamber, Large Electromagnet, Large Engraving Laser, Large Extraction Machine, Large Extrusion Machine, Large Maceration Tower, Large Material Press, Large Mixing Vessel, Large Packaging Machine, Large Sifting Funnel, Large Solidification Array, Large Spooler, Large Welder, Large Wire Factory, Bulk Blast Chiller, Multi Smelter, Network Switch, Power Substation, Primitive Blast Furnace, Primitive Pump, Pyrolyse Oven, Research Station, Rotary Hearth Furnace, Steam Grinder, Steam Oven, Vacuum Freezer.

(Names from the jar; this is the list the source registers with `.multiblock(...)`. GregTech's GCYM multiblocks use a
different registration call and are mostly absent from this list.)

### Materials

The jar defines 657 materials (language keys). Which tier each is first consumed at is in
[materials-by-tier.md](materials-by-tier.md).

### Systems worth knowing

- **Ore processing:** ores are macerated, washed, thermally processed and centrifuged into dusts; ore veins are found with the
  prospecting tools; the Phoenix Earth Sieve and vein-trace items feed this.
- **Circuits:** a chain from basic electronic circuits up through integrated, processor, assembly, computer, mainframe and the
  wetware and bioware lines, built in the circuit assembler and assembly line.
- **Assembly Line and research:** late items need a research item scanned in the Research Station and then a recipe in the
  assembly line; the data bank and scanner are part of it.
- **Fusion, plasma, and nuclear:** fusion reactors turn fuels into plasma; Phoenix Fission adds fission and an alternate fusion.
- **Multiblock hatches and abilities:** energy, item, fluid, laser and data hatches define what a multiblock accepts; Phoenix and
  Tesla add Source, Conflux data, plasma and Tesla hatches.

## Applied Energistics 2 (19.2.18)

A network of ME cables carrying items and fluids, with channels, storage cells in drives, a terminal to reach everything, and
autocrafting through patterns, pattern providers and crafting units. Spatial storage and quantum bridges extend it; P2P tunnels
carry signals, power, items, fluids or light over one cable.

**Storage cells and components** (36): 128³ Spatial Storage Cell, 16k ME Fluid Storage Cell, 16k ME Item Storage Cell, 16k ME Storage Component, 16k Portable Fluid Cell, 16k Portable Item Cell, 16³ Spatial Storage Cell, 1k ME Fluid Storage Cell, 1k ME Item Storage Cell, 1k ME Storage Component, 1k Portable Fluid Cell, 1k Portable Item Cell, 256k ME Fluid Storage Cell, 256k ME Item Storage Cell, 256k ME Storage Component, 256k Portable Fluid Cell, 256k Portable Item Cell, 2³ Spatial Storage Cell, 4k ME Fluid Storage Cell, 4k ME Item Storage Cell, 4k ME Storage Component, 4k Portable Fluid Cell, 4k Portable Item Cell, 64k ME Fluid Storage Cell, 64k ME Item Storage Cell, 64k ME Storage Component, 64k Portable Fluid Cell, 64k Portable Item Cell, Cell Workbench, Creative Energy Cell, Creative ME Storage Cell, Dense Energy Cell, Energy Cell, ME Fluid Cell Housing, ME Item Cell Housing, View Cell.

**Cables and glass cables** (89): AE2 Cable and/or Bus, Black ME Covered Cable, Black ME Dense Covered Cable, Black ME Dense Smart Cable, Black ME Glass Cable, Black ME Smart Cable, Blue ME Covered Cable, Blue ME Dense Covered Cable, Blue ME Dense Smart Cable, Blue ME Glass Cable, Blue ME Smart Cable, Brown ME Covered Cable, Brown ME Dense Covered Cable, Brown ME Dense Smart Cable, Brown ME Glass Cable, Brown ME Smart Cable, Cable Anchor, Cable Facade, Cyan ME Covered Cable, Cyan ME Dense Covered Cable, Cyan ME Dense Smart Cable, Cyan ME Glass Cable, Cyan ME Smart Cable, Fluix ME Covered Cable, Fluix ME Dense Covered Cable, Fluix ME Dense Smart Cable, Fluix ME Glass Cable, Fluix ME Smart Cable, Gray ME Covered Cable, Gray ME Dense Covered Cable, Gray ME Dense Smart Cable, Gray ME Glass Cable, Gray ME Smart Cable, Green ME Covered Cable, Green ME Dense Covered Cable, Green ME Dense Smart Cable, Green ME Glass Cable, Green ME Smart Cable, Light Blue ME Covered Cable, Light Blue ME Dense Covered Cable, Light Blue ME Dense Smart Cable, Light Blue ME Glass Cable, Light Blue ME Smart Cable, Light Gray ME Covered Cable, Light Gray ME Dense Covered Cable, Light Gray ME Dense Smart Cable, Light Gray ME Glass Cable, Light Gray ME Smart Cable, Lime ME Covered Cable, Lime ME Dense Covered Cable, Lime ME Dense Smart Cable, Lime ME Glass Cable, Lime ME Smart Cable, Magenta ME Covered Cable, Magenta ME Dense Covered Cable, Magenta ME Dense Smart Cable, Magenta ME Glass Cable, Magenta ME Smart Cable, Matter Condenser, Orange ME Covered Cable, Orange ME Dense Covered Cable, Orange ME Dense Smart Cable, Orange ME Glass Cable, Orange ME Smart Cable, Pink ME Covered Cable, Pink ME Dense Covered Cable, Pink ME Dense Smart Cable, Pink ME Glass Cable, Pink ME Smart Cable, Purple ME Covered Cable, Purple ME Dense Covered Cable, Purple ME Dense Smart Cable, Purple ME Glass Cable, Purple ME Smart Cable, Red ME Covered Cable, Red ME Dense Covered Cable, Red ME Dense Smart Cable, Red ME Glass Cable, Red ME Smart Cable, White ME Covered Cable, White ME Dense Covered Cable, White ME Dense Smart Cable, White ME Glass Cable, White ME Smart Cable, Yellow ME Covered Cable, Yellow ME Dense Covered Cable, Yellow ME Dense Smart Cable, Yellow ME Glass Cable, Yellow ME Smart Cable.

**Terminals and monitors** (9): Crafting Monitor, ME Conversion Monitor, ME Crafting Terminal, ME Pattern Access Terminal, ME Pattern Encoding Terminal, ME Storage Monitor, ME Terminal, Wireless Crafting Terminal, Wireless Terminal.

**Buses, interfaces and providers** (15): Annihilation Core, Formation Core, ME Annihilation Plane, ME Energy Level Emitter, ME Export Bus, ME Formation Plane, ME Import Bus, ME Interface, ME Interface, ME Inverted Toggle Bus, ME Level Emitter, ME Pattern Provider, ME Pattern Provider, ME Storage Bus, ME Toggle Bus.

**Crafting** (15): 16k Crafting Storage, 1k Crafting Storage, 256k Crafting Storage, 4k Crafting Storage, 64k Crafting Storage, Blank Pattern, Crafting Card, Crafting Co-Processing Unit, Crafting Pattern, Crafting Unit, Growth Accelerator, Molecular Assembler, Processing Pattern, Smithing Table Pattern, Stonecutting Pattern.

**Spatial and quantum** (9): 128³ Spatial Component, 16³ Spatial Component, 2³ Spatial Component, ME Quantum Link Chamber, ME Quantum Ring, Quantum Entangled Singularity, Spatial Anchor, Spatial IO Port, Spatial Pylon.

**Machines** (18): Charger, Energy Acceptor, Energy Acceptor, Inscriber, Inscriber Calculation Press, Inscriber Engineering Press, Inscriber Logic Press, Inscriber Name Press, Inscriber Silicon Press, ME Chest, ME Controller, ME Drive, ME Wireless Access Point, Sky Stone Block Chest, Sky Stone Chest, Vibration Chamber, Wireless Booster, Wireless Receiver.

**Materials** (95): Calculation Processor, Certus Quartz Axe, Certus Quartz Block, Certus Quartz Brick Slab, Certus Quartz Brick Stairs, Certus Quartz Brick Wall, Certus Quartz Bricks, Certus Quartz Cluster, Certus Quartz Crystal, Certus Quartz Cutting Knife, Certus Quartz Dust, Certus Quartz Hoe, Certus Quartz Pickaxe, Certus Quartz Pillar, Certus Quartz Pillar Slab, Certus Quartz Pillar Stairs, Certus Quartz Pillar Wall, Certus Quartz Shovel, Certus Quartz Slab, Certus Quartz Stairs, Certus Quartz Sword, Certus Quartz Wall, Certus Quartz Wrench, Charged Certus Quartz Crystal, Charged Quartz Fixture, Chipped Budding Certus Quartz, Chiseled Certus Quartz Block, Chiseled Certus Quartz Slab, Chiseled Certus Quartz Stairs, Chiseled Certus Quartz Wall, Crystal Resonance Generator, Cut Certus Quartz Block, Cut Certus Quartz Slab, Cut Certus Quartz Stairs, Cut Certus Quartz Wall, Damaged Budding Certus Quartz, Ender Dust, Engineering Processor, Flawed Budding Certus Quartz, Flawless Budding Certus Quartz, Fluix Axe, Fluix Block, Fluix Crystal, Fluix Dust, Fluix Hoe, Fluix Pearl, Fluix Pickaxe, Fluix Shovel, Fluix Slab, Fluix Stairs, Fluix Sword, Fluix Upgrade, Fluix Wall, Large Certus Quartz Bud, Logic Processor, Medium Certus Quartz Bud, Meteorite Compass, Nether Quartz Axe, Nether Quartz Cutting Knife, Nether Quartz Hoe, Nether Quartz Pickaxe, Nether Quartz Shovel, Nether Quartz Sword, Nether Quartz Wrench, Printed Calculation Circuit, Printed Engineering Circuit, Printed Logic Circuit, Printed Silicon, Quartz Fiber, Quartz Glass, Silicon, Sky Stone, Sky Stone Block, Sky Stone Block Slab, Sky Stone Block Stairs, Sky Stone Block Wall, Sky Stone Brick, Sky Stone Brick Slab, Sky Stone Brick Stairs, Sky Stone Brick Wall, Sky Stone Dust, Sky Stone Slab, Sky Stone Small Brick, Sky Stone Small Brick Slab, Sky Stone Small Brick Stairs, Sky Stone Small Brick Wall, Sky Stone Stairs, Sky Stone Tank, Sky Stone Wall, Small Certus Quartz Bud, Smooth Certus Quartz Block, Smooth Certus Quartz Slab, Smooth Certus Quartz Stairs, Smooth Certus Quartz Wall, Vibrant Quartz Glass.

**Tools** (38): Black Lumen Paint Ball, Black Paint Ball, Blue Lumen Paint Ball, Blue Paint Ball, Brown Lumen Paint Ball, Brown Paint Ball, Color Applicator, Cyan Lumen Paint Ball, Cyan Paint Ball, Entropy Manipulator, Gray Lumen Paint Ball, Gray Paint Ball, Green Lumen Paint Ball, Green Paint Ball, Light Blue Lumen Paint Ball, Light Blue Paint Ball, Light Gray Lumen Paint Ball, Light Gray Paint Ball, Lime Lumen Paint Ball, Lime Paint Ball, Magenta Lumen Paint Ball, Magenta Paint Ball, Matter Cannon, Memory Card, Network Tool, Orange Lumen Paint Ball, Orange Paint Ball, Paint, Pink Lumen Paint Ball, Pink Paint Ball, Purple Lumen Paint Ball, Purple Paint Ball, Red Lumen Paint Ball, Red Paint Ball, White Lumen Paint Ball, White Paint Ball, Yellow Lumen Paint Ball, Yellow Paint Ball.

**Other** (32): Acceleration Card, Advanced Card, Basic Card, Bright Illuminated Panel, Capacity Card, Charged Staff, Dark Illuminated Panel, Energy Card, Energy P2P Tunnel, Equal Distribution Card, Fluid P2P Tunnel, Fuzzy Card, Guide, Illuminated Panel, Inverter Card, Item P2P Tunnel, Light Detecting Fixture, Light P2P Tunnel, ME IO Port, ME P2P Tunnel, Matrix Frame, Matter Ball, Missing Content, Mysterious Cube, Not So Mysterious Cube, Overflow Destruction Card, Redstone Card, Redstone P2P Tunnel, Singularity, Tiny TNT, Wooden Crank, Wrapped Generic Stack.

### ExtendedAE

Bigger and smarter versions of the AE2 parts, and the Assembler Matrix: a multiblock that crafts many patterns at once with craft, speed and pattern cores.

**Storage cells and housings** (6): ME Infinity %s Cell, ME Infinity Cell, ME Mod Storage Bus, ME Precise Storage Bus, ME Tag Storage Bus, ME Void Cell.

**Crafting** (15): Assembler Matrix Craft Core, Assembler Matrix Frame, Assembler Matrix Glass, Assembler Matrix Pattern Core, Assembler Matrix Speed Core, Assembler Matrix Wall, Crystal Assembler, Extended Molecular Assembler, ME Extended Pattern Access Terminal, ME Extended Pattern Provider, ME Extended Pattern Provider, Pattern Access Terminal Upgrade, Pattern Modifier, Pattern Provider Upgrade, Wireless Extended Pattern Access Terminal.

**Parts and buses** (22): Drive Upgrade, Import/Export Bus Upgrade, Interface Upgrade, ME Extended Drive, ME Extended Export Bus, ME Extended IO Port, ME Extended Import Bus, ME Extended Interface, ME Extended Interface, ME Extended Transmutation Export Bus, ME Extended Transmutation Import Bus, ME Extended Transmutation Interface, ME Extended Transmutation Interface, ME Mod Export Bus, ME Oversize Interface, ME Oversize Interface, ME Precise Export Bus, ME Tag Export Bus, ME Threshold Export Bus, ME Vacuum Interface, Transmutation Import/Export Bus Upgrade, Transmutation Interface Upgrade.

**Cards and upgrades** (3): Concurrent Processor, Inscriber Concurrent Press, Wireless Connector Upgrade.

**Other machines** (8): Circuit Slicer, Crystal Fixer, Extended Charger, Extended Inscriber, ME Canner, ME Wireless Connector, ME Wireless Hub, ME Wireless Setup Kit.

**Other** (27): Block of Silicon, Budding Fully Entroized Fluix, Budding Half Entroized Fluix, Budding Hardly Entroized Fluix, Budding Mostly Entroized Fluix, Config Modifier, Entro Block, Entro Cluster, Entro Crystal, Entro Dust, Entro Infused Ingot, Entro Seed, Entro Shard, Extended Machine Frame, Fishbig, Large Entro Bud, MDDyue, ME Active Formation Plane, ME Ingredient Buffer, ME Packing Tape, ME Smart Annihilation Plane, ME Threshold Level Emitter, Medium Entro Bud, Packaged Device, Printed Concurrent Circuit, Quartz Blend, Small Entro Bud.

### Expanded AE

Quality-of-life parts: the expanded pattern provider and encoder, crafting co-processing units from 1x to 1M, and upgrade cards.

128K Crafting Co-Processing Unit, 128x Crafting Co-Processing Unit, 16K Crafting Co-Processing Unit, 16x Crafting Co-Processing Unit, 1K Crafting Co-Processing Unit, 1M Crafting Co-Processing Unit, 256K Crafting Co-Processing Unit, 256x Crafting Co-Processing Unit, 2K Crafting Co-Processing Unit, 2x Crafting Co-Processing Unit, 32K Crafting Co-Processing Unit, 32x Crafting Co-Processing Unit, 4K Crafting Co-Processing Unit, 4x Crafting Co-Processing Unit, 512K Crafting Co-Processing Unit, 512x Crafting Co-Processing Unit, 64K Crafting Co-Processing Unit, 64x Crafting Co-Processing Unit, 8K Crafting Co-Processing Unit, 8x Crafting Co-Processing Unit, Auto Complete Card, Expanded Crafting Unit, Expanded Pattern Encoding Terminal, Expanded Pattern Provider, Expanded Pattern Provider Upgrade, Greater Acceleration Card, ME Expanded IO Port, ME Expanded Pattern Provider, Miku, Pattern Refiller Card, Teto, Wireless Expanded Pattern Encoding Terminal.

### MEGA Cells

Storage from 1M to 256M for items, fluids, chemicals, experience, mana, source and soul, plus MEGA crafting units.

**Storage cells and housings** (89): 16M MEGA Chemical Storage Cell, 16M MEGA Crafting Storage, 16M MEGA Experience Storage Cell, 16M MEGA Fluid Storage Cell, 16M MEGA Item Storage Cell, 16M MEGA Mana Storage Cell, 16M MEGA Soul Storage Cell, 16M MEGA Source Storage Cell, 16M MEGA Storage Component, 16M Portable Chemical Cell, 16M Portable Experience Cell, 16M Portable Fluid Cell, 16M Portable Item Cell, 16M Portable Mana Cell, 16M Portable Source Cell, 1M MEGA Chemical Storage Cell, 1M MEGA Crafting Storage, 1M MEGA Experience Storage Cell, 1M MEGA Fluid Storage Cell, 1M MEGA Item Storage Cell, 1M MEGA Mana Storage Cell, 1M MEGA Soul Storage Cell, 1M MEGA Source Storage Cell, 1M MEGA Storage Component, 1M Portable Chemical Cell, 1M Portable Experience Cell, 1M Portable Fluid Cell, 1M Portable Item Cell, 1M Portable Mana Cell, 1M Portable Source Cell, 256M MEGA Chemical Storage Cell, 256M MEGA Crafting Storage, 256M MEGA Experience Storage Cell, 256M MEGA Fluid Storage Cell, 256M MEGA Item Storage Cell, 256M MEGA Mana Storage Cell, 256M MEGA Soul Storage Cell, 256M MEGA Source Storage Cell, 256M MEGA Storage Component, 256M Portable Chemical Cell, 256M Portable Experience Cell, 256M Portable Fluid Cell, 256M Portable Item Cell, 256M Portable Mana Cell, 256M Portable Source Cell, 4M MEGA Chemical Storage Cell, 4M MEGA Crafting Storage, 4M MEGA Experience Storage Cell, 4M MEGA Fluid Storage Cell, 4M MEGA Item Storage Cell, 4M MEGA Mana Storage Cell, 4M MEGA Soul Storage Cell, 4M MEGA Source Storage Cell, 4M MEGA Storage Component, 4M Portable Chemical Cell, 4M Portable Experience Cell, 4M Portable Fluid Cell, 4M Portable Item Cell, 4M Portable Mana Cell, 4M Portable Source Cell, 64M MEGA Chemical Storage Cell, 64M MEGA Crafting Storage, 64M MEGA Experience Storage Cell, 64M MEGA Fluid Storage Cell, 64M MEGA Item Storage Cell, 64M MEGA Mana Storage Cell, 64M MEGA Soul Storage Cell, 64M MEGA Source Storage Cell, 64M MEGA Storage Component, 64M Portable Chemical Cell, 64M Portable Experience Cell, 64M Portable Fluid Cell, 64M Portable Item Cell, 64M Portable Mana Cell, 64M Portable Source Cell, ME Cell Dock, MEGA Bulk Item Storage Cell, MEGA Bulk Storage Component, MEGA Chemical Cell Housing, MEGA Experience Cell Housing, MEGA Fluid Cell Housing, MEGA Item Cell Housing, MEGA Mana Cell Housing, MEGA Radioactive Chemical Storage Cell, MEGA Radioactive Storage Component, MEGA Soul Cell Housing, MEGA Source Cell Housing, Portable Cell Workbench, Superdense Energy Cell.

**Crafting** (5): MEGA Crafting Co-Processing Unit, MEGA Crafting Monitor, MEGA Crafting Unit, MEGA Pattern Provider, MEGA Pattern Provider.

**Parts and buses** (4): MEGA Interface, MEGA Interface, MEGA Transmutation Interface, MEGA Transmutation Interface.

**Cards and upgrades** (5): Accumulation Processor, Compression Card, Greater Energy Card, Inscriber Accumulation Press, MEGA Decompression Module.

**Other** (7): Printed Accumulation Circuit, Sky Bronze Block, Sky Bronze Ingot, Sky Osmium Block, Sky Osmium Ingot, Sky Steel Block, Sky Steel Ingot.

### AE2WTLib

Wireless terminals with infinite range and a Quantum Bridge card.

Magnet Card, Quantum Bridge Card, Wireless Pattern Access Terminal, Wireless Pattern Encoding Terminal, Wireless Universal Terminal.

### ME Requester

Keeps items in stock by requesting autocrafts when the network runs low.

ME Requester, ME Requester Terminal, Wireless Requester Terminal.

### Better P2P

A tool for managing AE2 P2P tunnels.

Advanced Memory Card.

## Ars Nouveau (5.12.0)

A spellcasting mod. Spells are built from glyphs in three kinds: a **form** says how the spell is delivered (touch, projectile,
self, area), **effects** say what it does, **augments** change an effect. Source is the magic energy, stored in jars and moved
by relays and conduits. Rituals and the enchanting apparatus craft the rest; familiars and summoned creatures help.

**Glyphs** (85): AOE, Accelerate, Access Ender Inventory, Amplify, Animate Block, Blink, Bounce, Break, Bubble, Burst, Cold Snap, Conjure Mageblock, Conjure Magelight, Conjure Water, Craft, Crush, Cut, Dampen, Decelerate, Delay, Dispel, Evaporate, Exchange, Explosion, Extend Time, Extract, Fangs, Fell, Firework, Flare, Freeze, Glide, Gravity, Grow, Harm, Harvest, Heal, Hex, Ignite, Infuse, Intangible, Interact, Invisibility, Item Pickup, Knockback, Launch, Leap, Lightning, Linger, Luck, Name, Orbit, Pantomime, Pierce, Place Block, Prestidigitation, Projectile, Pull, Randomize, Redstone Signal, Reduce Time, Reset, Rewind, Rotate, Rune, Self, Sense Magic, Sensitive, Slowfall, Smelt, Snare, Split, Summon Decoy, Summon Steed, Summon Undead, Summon Vex, Summon Wolves, Toss, Touch, Underfoot, Wall, Wind Burst, Wind Shear, Wither, Wololo.

**Rituals** (24): Awakening, Binding, Burrowing, Challenge, Cloudshaping, Conjure Island: Desert, Conjure Island: Plains, Containment, Disintegration, Fertility, Flight, Flowering, Forestation, Gravity, Harvest, Moonfall, Overgrowth, Restoration, Sanctuary, Scrying, Summon Animals, Summon Wilden, Sunrise, Warping.

**Creatures and entities** (46): Alakarkinos, Amethyst Golem, Amethyst Golem Familiar, Animated Block, Animated Head, Arc Spell Projectile, Blazing Weald Walker, Bookwyrm, Bookwyrm Familiar, Bubble, Cascading Weald Walker, Chimera Spike, Drygmy, Drygmy Familiar, Dummy, Enchanted Falling Block, Familiar Jabberwog, Fangs, Flourishing Weald Walker, Flying Item, Homing Spell Projectile, Lightning, Lily, Linger, Nook, Orbit, Projectile, Ritual, Scryer Camera, Spell Arrow, Spell Projectile, Starbuncle, Starbuncle Familiar, Summoned Horse, Summoned Skeleton, Summoned Vex, Summoned Wolf, Vexing Weald Walker, Whirlisprig, Whirlisprig Familiar, Wilden Chimera, Wilden Defender, Wilden Hunter, Wilden Stalker, Wixie, Wixie Familiar.

**Armor and spell books** (35): Adjustable Spell Turret, Arcanist's Robes, Archmage Spell Book, Basic Spell Turret, Battlemage's Boots, Battlemage's Gambeson, Battlemage's Hood, Battlemage's Legguards, Blue Magebloom Bed, Bookwyrm, Bookwyrm Charm, Bookwyrm Lectern, Creative Spell Book, Enchanted Spell Turret, Green Magebloom Bed, Mage Block, Mage Fire, Mage's Spell Book, Magebloom, Magebloom Block, Magebloom Fiber, Magebloom Seed, Magelight, Magelight Torch, Novice Spell Book, Orange Magebloom Bed, Purple Magebloom Bed, Red Magebloom Bed, Spell Parchment, Spell Power, Spell Prism, Spell Sensor, Temporary Magelight, Timer Spell Turret, Yellow Magebloom Bed.

**Source blocks** (105): Agronomic Sourcelink, Alchemical Sourcelink, Conjure Island: Desert, Conjure Island: Plains, Containment Jar, Creative Source Jar, Gilded Sourcestone: Alternating, Gilded Sourcestone: Alternating Slab, Gilded Sourcestone: Alternating Stairs, Gilded Sourcestone: Basketweave, Gilded Sourcestone: Basketweave Slab, Gilded Sourcestone: Basketweave Stairs, Gilded Sourcestone: Large Bricks, Gilded Sourcestone: Large Bricks Slab, Gilded Sourcestone: Large Bricks Stairs, Gilded Sourcestone: Mosaic, Gilded Sourcestone: Mosaic Slab, Gilded Sourcestone: Mosaic Stairs, Gilded Sourcestone: Small Bricks, Gilded Sourcestone: Small Bricks Slab, Gilded Sourcestone: Small Bricks Stairs, Jar of Light, Jar of Voiding, Mycelial Sourcelink, Polished Sourcestone Sconce, Potion Jar, Redstone Relay, Ritual Brazier Relay, Smooth Gilded Sourcestone: Alternating, Smooth Gilded Sourcestone: Alternating Slab, Smooth Gilded Sourcestone: Alternating Stairs, Smooth Gilded Sourcestone: Basketweave, Smooth Gilded Sourcestone: Basketweave Slab, Smooth Gilded Sourcestone: Basketweave Stairs, Smooth Gilded Sourcestone: Large Bricks, Smooth Gilded Sourcestone: Large Bricks Slab, Smooth Gilded Sourcestone: Large Bricks Stairs, Smooth Gilded Sourcestone: Mosaic, Smooth Gilded Sourcestone: Mosaic Slab, Smooth Gilded Sourcestone: Mosaic Stairs, Smooth Gilded Sourcestone: Small Bricks, Smooth Gilded Sourcestone: Small Bricks Slab, Smooth Gilded Sourcestone: Small Bricks Stairs, Smooth Sourcestone, Smooth Sourcestone Grate, Smooth Sourcestone Slab, Smooth Sourcestone Stairs, Smooth Sourcestone: Alternating, Smooth Sourcestone: Alternating Slab, Smooth Sourcestone: Alternating Stairs, Smooth Sourcestone: Basketweave, Smooth Sourcestone: Basketweave Slab, Smooth Sourcestone: Basketweave Stairs, Smooth Sourcestone: Large Bricks, Smooth Sourcestone: Large Bricks Slab, Smooth Sourcestone: Large Bricks Stairs, Smooth Sourcestone: Mosaic, Smooth Sourcestone: Mosaic Slab, Smooth Sourcestone: Mosaic Stairs, Smooth Sourcestone: Small Bricks, Smooth Sourcestone: Small Bricks Slab, Smooth Sourcestone: Small Bricks Stairs, Source Berry Pie, Source Berry Roll, Source Gem, Source Gem Block, Source Gem Lamp, Source Jar, Source Relay, Source Relay: Collector, Source Relay: Depositor, Source Relay: Splitter, Source Relay: Warper, Sourceberry, Sourceberry Sack, Sourcestone, Sourcestone Grate, Sourcestone Sconce, Sourcestone Slab, Sourcestone Stairs, Sourcestone: Alternating, Sourcestone: Alternating Slab, Sourcestone: Alternating Stairs, Sourcestone: Basketweave, Sourcestone: Basketweave Slab, Sourcestone: Basketweave Stairs, Sourcestone: Large Bricks, Sourcestone: Large Bricks Slab, Sourcestone: Large Bricks Stairs, Sourcestone: Mosaic, Sourcestone: Mosaic Slab, Sourcestone: Mosaic Stairs, Sourcestone: Small Bricks, Sourcestone: Small Bricks Slab, Sourcestone: Small Bricks Stairs, Summon Wilden, Vitalic Sourcelink, Volcanic Sourcelink, Wilden Guardian Spawn Egg, Wilden Horn, Wilden Hunter Spawn Egg, Wilden Spike, Wilden Stalker Spawn Egg, Wilden Tribute, Wilden Wing.

**Crafting** (16): Alteration Table, Arcane Pedestal, Belt of Unstable Gifts, Enchanter's Bow, Enchanter's Crossbow, Enchanter's Eye, Enchanter's Fishing Rod, Enchanter's Gauntlet, Enchanter's Mirror, Enchanter's Shield, Enchanter's Sword, Enchanter's Wand, Enchanting Apparatus, Imbuement Chamber, Ritual Brazier, Scribe's Table.

**Familiars and charms** (28): Alakarkinos Charm, Amethyst Golem Charm, Drygmy, Drygmy Charm, Drygmy Henge, Drygmy Spawn Egg, Drygmy Token, Starbuncle, Starbuncle Charm, Starbuncle Gift, Starbuncle Plush, Starbuncle Shades, Starbuncle Spawn Egg, Starbuncle Token, The Drygmy, The Starbuncle, The Whirlisprig, The Wixie, Whirlisprig, Whirlisprig Blossom, Whirlisprig Charm, Whirlisprig Spawn Egg, Whirlisprig Token, Wixie, Wixie Cauldron, Wixie Charm, Wixie Hat, Wixie Token.

**Terrain and plants** (45): Archwood Boat, Archwood Button, Archwood Chest, Archwood Door, Archwood Fence, Archwood Fence Gate, Archwood Grate, Archwood Hanging Sign, Archwood Hanging Sign, Archwood Planks, Archwood Pressure Plate, Archwood Sconce, Archwood Sign, Archwood Sign, Archwood Slab, Archwood Stairs, Archwood Trapdoor, Bastion Fruit, Blazing Archwood Leaves, Blazing Archwood Log, Blazing Archwood Sapling, Blazing Archwood Wood, Cascading Archwood Leaves, Cascading Archwood Log, Cascading Archwood Sapling, Cascading Archwood Wood, Decor Blossom, Flourishing Archwood Leaves, Flourishing Archwood Log, Flourishing Archwood Sapling, Flourishing Archwood Wood, Mendosteen, Repository Catalog, Stripped Blazing Archwood Log, Stripped Blazing Archwood Wood, Stripped Cascading Archwood Log, Stripped Cascading Archwood Wood, Stripped Flourishing Archwood Log, Stripped Flourishing Archwood Wood, Stripped Vexing Archwood Log, Stripped Vexing Archwood Wood, Vexing Archwood Leaves, Vexing Archwood Log, Vexing Archwood Sapling, Vexing Archwood Wood.

**Other** (129): Abjuration Essence, Air Essence, Alakarkinos Hat, Alakarkinos Spawn Egg, Alakarkinos Token, Alchemist's Crown, Amethyst Golem, Amulet of Mana Boost, Amulet of Mana Regen, Annotated Codex, Arcane Core, Arcane Platform, Arcanist's Hat, Arcanist's Pants, Arcanist's Treads, Ars Nouveau Debugger, Augment Arrow: Amplify, Augment Arrow: Pierce, Augment Arrow: Split, Awakening, Banner Pattern, Belt of Levitation, Binding, Blank Glyph, Blank Parchment, Blank Thread, Blaze Fiber, Bombegranate, Burrowing, Caster Tome, Challenge, Chilling, Cloudshaping, Conjuration Essence, Containment, Depths, Dimension Boundary, Disintegration, Display Case, Dominion Wand, Dowsing Rod, Dull Trinket, Earth Essence, End Fiber, Experience Gem, Falseweave, Feather, Fertility, Fire Essence, Flight, Flowering, Focus of Block Shaping, Focus of Summoning, Forestation, Frostaya, Ghostweave, Gliding, Gold Grate, Gold Sconce, Gravity, Greater Experience Gem, Harvest, Heights, High Step, Immolation, Intangible Air, Item Scroll: Allow, Item Scroll: Deny, Kindling, Life Drain, Lingering Flask Cannon, Magic Capacity, Magic Clay, Manipulation Essence, Marvelous Clay, Mimic Scroll, Mirrorweave, Moonfall, Mundane Belt, Music Disc, Music Disc, Music Disc, Mythical Clay, Overgrowth, Planarium, Potion Diffuser, Potion Flask, Potion Flask: Amplify, Potion Flask: Extend Time, Potion Melder, Prestidigitation Block, Redstone Air, Repairing, Repository, Restoration, Ring of Amplify, Ring of Greater Discount, Ring of Greater Discount, Ring of Jumping, Ring of Lesser Discount, Ring of Lesser Discount, Ring of Potential, Rune, Runic Chalk, Sanctuary, Scry Crystal, Scryer's Oculus, Scryer's Scroll, Scrying, Skyweave, Sorceror's Collar, Sorceror's Footpads, Sorceror's Leggings, Sorceror's Wrap, Splash Flask Cannon, Stabilized Warp Scroll, Storage Lectern, Summon Animals, Sunrise, Tattered Tome, The Amethyst Golem, Undying, Void Prism, Warding, Warding Stone, Warp Portal, Warp Scroll, Warping, Water Essence.

Source machines that Phoenix adds on top (Source Reactor, Alchemical Imbuer, Bio Aetheric Engine, Source hatches) are in
[phoenix-multiblocks.md](phoenix-multiblocks.md).

## Smaller mods, by content

### Functional Storage 1.5.8

Drawers that hold lots of one item each, with upgrades, plus fluid, ender and compacting drawers and a controller that gathers them into one inventory.

66 items and blocks: Acacia Drawer (1x1), Acacia Drawer (1x2), Acacia Drawer (2x2), Armory Cabinet, Birch Drawer (1x1), Birch Drawer (1x2), Birch Drawer (2x2), Cherry Drawer (1x1), Cherry Drawer (1x2), Cherry Drawer (2x2), Collector Upgrade, Compacting Drawer, Configuration Tool, Controller Access Point, Copper Upgrade, Creative Vending Upgrade, Crimson Drawer (1x1), Crimson Drawer (1x2), Crimson Drawer (2x2), Dark Oak Drawer (1x1), Dark Oak Drawer (1x2), Dark Oak Drawer (2x2), Diamond Upgrade, Dripping Upgrade, Ender Drawer, Fluid Drawer (1x1), Fluid Drawer (1x2), Fluid Drawer (2x2), Framed Compacting Drawer, Framed Controller Access Point, Framed Drawer (1x1), Framed Drawer (1x2), Framed Drawer (2x2), Framed Fluid Drawer (1x1), Framed Fluid Drawer (1x2), Framed Fluid Drawer (2x2), Framed Simple Compacting Drawer, Framed Storage Controller, Gold Upgrade, Iron Downgrade, Jungle Drawer (1x1), Jungle Drawer (1x2), Jungle Drawer (2x2), Linking Tool, Mangrove Drawer (1x1), Mangrove Drawer (1x2), Mangrove Drawer (2x2), Max Storage Upgrade, Netherite Upgrade, Oak Drawer (1x1), Oak Drawer (1x2), Oak Drawer (2x2), Obsidian Generator Upgrade, Puller Upgrade, Pusher Upgrade, Redstone Upgrade, Simple Compacting Drawer, Spruce Drawer (1x1), Spruce Drawer (1x2), Spruce Drawer (2x2), Storage Controller, Void Upgrade, Warped Drawer (1x1), Warped Drawer (1x2), Warped Drawer (2x2), Water Generator Upgrade.

### Iron Furnaces 4.3.2

Furnaces in tiers from iron up, upgraded in place, with augments for speed, blasting, smoking, fuel efficiency, generating power and a factory mode.

44 items and blocks: Allthemodium Furnace, Allthemodium to Vibranium Furnace Upgrade, Augment: Blasting, Augment: Factory, Augment: Fuel Efficiency, Augment: Generator, Augment: Inventory Config, Augment: Smoking, Augment: Speed, Copper Furnace, Copper to Iron Furnace Upgrade, Copper to Silver Furnace Upgrade, Crystal Furnace, Crystal to Obsidian Furnace Upgrade, Diamond Furnace, Diamond to Crystal Furnace Upgrade, Diamond to Emerald Furnace Upgrade, Emerald Furnace, Emerald to Obsidian Furnace Upgrade, Furnace Settings Linker, Furnace Spooka-lator, Furnace Wrapping Papers, Gold to Diamond Furnace Upgrade, Golden Furnace, Iron Furnace, Iron to Gold Furnace Upgrade, Iron to Silver Furnace Upgrade, Netherite Furnace, Netherite to Allthemodium Furnace Upgrade, Obsidian Furnace, Obsidian to Netherite Furnace Upgrade, Rainbow Coal, Rainbow Core, Rainbow Furnace, Rainbow Plating, Silver Furnace, Silver to Gold Furnace Upgrade, Stone to Copper Furnace Upgrade, Stone to Iron Furnace Upgrade, Unobtainium Furnace, Vibranium Furnace, Vibranium to Unobtainium Furnace Upgrade, Wireless Heat Receiver, Wireless Heat Transmitter.

### Waystones 21.1.46

Teleport between activated waystones; scrolls, warp stones, warp plates, portstones and sharestones.

58 items and blocks: Attuned Shard, Black Portstone, Black Sharestone, Black Waystone, Blank Scroll, Blue Portstone, Blue Sharestone, Bound Scroll, Brown Portstone, Brown Sharestone, Crumbling Attuned Shard, Cyan Portstone, Cyan Sharestone, Deepslate Shard, Deepslate Waystone, Dormant Shard, Ender Waystone, Epitaph, Fleeting Memorial, Gray Portstone, Gray Sharestone, Green Portstone, Green Sharestone, Light Blue Portstone, Light Blue Sharestone, Light Gray Portstone, Light Gray Sharestone, Lime Portstone, Lime Sharestone, Magenta Portstone, Magenta Sharestone, Mossy Waystone, Muddy Waystone, Nether Waystone, Orange Portstone, Orange Sharestone, Pink Portstone, Pink Sharestone, Portal Scroll, Portstone, Prismarine Waystone, Purple Portstone, Purple Sharestone, Purpur Waystone, Red Portstone, Red Sharestone, Return Scroll, Sandy Waystone, Twinbound Feather, Warp Dust, Warp Plate, Warp Portal, Warp Scroll, Warp Scroll (Bound), Warp Stone, Waystone, Yellow Portstone, Yellow Sharestone.

### Utilitarian 0.19.2

Assorted utility blocks and items.

57 items and blocks: Angel Block, Black Trader Carpet, Black Trapped Trader Carpet, Block Magnet, Blue Trader Carpet, Blue Trapped Trader Carpet, Brown Trader Carpet, Brown Trapped Trader Carpet, Cursed Grrass Block, Cyan Trader Carpet, Cyan Trapped Trader Carpet, Drit, Fluid Hopper, Gray Trader Carpet, Gray Trapped Trader Carpet, Green Trader Carpet, Green Trapped Trader Carpet, Grrass Block, Inverted Lapis Lamp, Inverted Redstone Lamp, Lapis Lamp, Light Blue Trader Carpet, Light Blue Trapped Trader Carpet, Light Gray Trader Carpet, Light Gray Trapped Trader Carpet, Lime Trader Carpet, Lime Trapped Trader Carpet, Magenta Trader Carpet, Magenta Trapped Trader Carpet, No Soliciting Banner, Orange Trader Carpet, Orange Trapped Trader Carpet, Outputs a redstone signal based on the dimensions TPS, Pink Trader Carpet, Pink Trapped Trader Carpet, Purple Trader Carpet, Purple Trapped Trader Carpet, Raider Outpost Claim Block, Red Snad, Red Trader Carpet, Red Trapped Trader Carpet, Redstone Clock, Restraining Order, Slime Bucket, Snad, Soul Snad, Sound Muffler, TPS Meter, Tiny Charcoal, Tiny Coal, Trowel, Un-Name Tag, Well Behaved Dropper, White Trader Carpet, White Trapped Trader Carpet, Yellow Trader Carpet, Yellow Trapped Trader Carpet.

### Construction Wands Revived 4.0.10

Wands that place, exchange or destroy many blocks at once, in durability tiers up to an Infinity wand.

11 items and blocks: Angel Wand Core, Destruction Wand Core, Diamond Wand, Exchange Wand Core, Golden Wand, Infinity Wand, Iron Wand, Netherite Wand, Stone Wand, Void Sack, Wooden Wand.

### Torchmaster 21.1.13

Mega torch, dread lamp and other devices that stop mob spawns in an area.

5 items and blocks: Dread Lamp, Feral Flare Lantern, Frozen Pearl, Invisible Light, Mega Torch.

### Angel Ring 3

Rings that give creative-style flight.

2 items and blocks: Angel Ring, Diamond Ring.

### Elevator Mod 1.11.4

Elevator blocks in all dye colours.

16 items and blocks: Black Elevator, Blue Elevator, Brown Elevator, Cyan Elevator, Gray Elevator, Green Elevator, Light Blue Elevator, Light Gray Elevator, Lime Elevator, Magenta Elevator, Orange Elevator, Pink Elevator, Purple Elevator, Red Elevator, White Elevator, Yellow Elevator.

### Ender Chests 1.0

Linked chests and bags that share an inventory (public, personal or team).

1 items and blocks: Ender Pouch.

### Travel Anchors 1.1.1

Anchor blocks and a staff for point-to-point teleporting.

2 items and blocks: Travel Anchor, Travel Staff.

### Gravestone 1.0.40

A grave that keeps your items when you die.

2 items and blocks: Grave, Obituary.

### Crafting on a Stick 1.21.0.6

Portable workbenches as items.

1 items and blocks: %1$s%2$s%3$s.

### Tool Belt 2.2.10

A belt and pouch that hold tools.

2 items and blocks: Belt Pouch, Tool Belt.

### PeanutCraft 6.0.1

Peanuts and what you can make of them.

7 items and blocks: Peanut, Peanut Bread, Peanut Crop, Peanut Pie, Peanut Seeds, Peanutbutter, Peanutbutter Bread.
