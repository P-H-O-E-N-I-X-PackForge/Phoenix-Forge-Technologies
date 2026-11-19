# Every Phoenix multiblock, and what it does

A plain-language list of every multiblock from PhoenixCore, Phoenix Conflux, Phoenix's Fission, the Tesla Network and
Continuum. For the full recipe dump of each machine see [phoenix-multiblocks.md](phoenix-multiblocks.md), which is
generated from the source; this page is the short version: what each machine is, and what it is for.

A machine is a **capstone** if it is bound at the Phoenix Forge (see the capstone table below). A machine that is listed
as having a **full-screen UI** opens it when you right-click the formed controller with an empty hand.

## The capstones (the Phoenix Forge ring)

The Phoenix Forge asks for every capstone to be bound (a short puzzle at the machine, with a Rebirth Binder) and then put
into the ring in the right order. There are thirteen.

**The ring order is the order the capstones come into reach as the pack is played, lowest tier first.** It is the same for
every team, so it can be worked out from this table; the Forge's own list reads in this order too. The order lives in
`Capstone.PROGRESSION` in PhoenixCore, and the tiers below are the intended tiering.

| # | Capstone | Intended tier | Mod | Id | What it is |
| --- | --- | --- | --- | --- | --- |
| 1 | Continuum Launch Complex | HV (the start of space) | Continuum | `phoenix_continuum:continuum_launch_complex` | Launches things into the Continuum space system. |
| 2 | Aether Crucible | around EV | Core | `phoenixcore:aether_crucible` | A resource-production machine that transmutes materials through aetheric resonance. It replaces the Dimensional Anchor and the Aetherical Fabricator: still good, but not overpowered, with a slight edge from its logic. |
| 3 | Honey Crystallization Chamber | around IV | Core | `phoenixcore:honey_crystallization_chamber` | Crystallises honey into rare materials, with a lattice puzzle. |
| 4 | Tokamak Fusion Reactor | around LuV | Fission | `phoenix_fission:fusion_reactor` | The plasma-confinement fusion reactor. |
| 5 | Tesla Tower | around ZPM | Tesla Network | `phoenix_tesla_network:tesla_tower` | Wireless power network hub. |
| 6 | High-Pressure Plasma Arc Furnace | around ZPM | Core | `phoenixcore:high_pressure_plasma_arc_furnace` | Makes the custom plasmas for Phoenixware. Needs its shield up, raised by tuning a coil ring. |
| 7 | Stellar Forge | UHV+ (the late capstones) | Core | `phoenixcore:stellar_forge` | Makes a star, or a black hole, from fed gas. |
| 8 | Sculk Cortex | UHV+ | Core | `phoenixcore:sculk_cortex` | A mind of sculk that grows, remembers what it eats and thinks. |
| 9 | Null Well | UHV+ | Core | `phoenixcore:null_well` | Holds a tiny black hole and draws energy and neutronium from it. |
| 10 | Antimatter Collider | UHV+ | Core | `phoenixcore:antimatter_collider` | Makes antimatter; annihilates it for power or condenses it into items. |
| 11 | Ascension Reactor | UHV+ | Fission | `phoenix_fission:ascension_reactor` | The real fission reactor inside a fusion ring, kept up as a puzzle. |
| 12 | Phoenix Infuser | UHV+ | Core | `phoenixcore:phoenix_infuser` | Burns things to ash for energy, then renews damaged items. |
| 13 | Panoptic Engine | last | Conflux | `phoenixconflux:conflux_panoptic_engine` | The engine that sees everything; its tree gives leaves or power. |

Notes on the tiers: the Stellar Forge's controller is currently crafted at UV, and the six machines from the Stellar Forge
onward are the UHV+ capstones in the order given above. The order within that group is the intended order, not a
statement that each is a tier above the last.

## PhoenixCore

### Capstones and large machines with a full-screen UI

- **Null Well** (`null_well`): feed it fluid and its mass grows; draw it down for energy. It condenses Hawking radiation
  into neutronium items. Stay below the horizon limit or the field slips and the hole breaks out. Does nothing until it is
  first given power.
- **Sculk Cortex** (`sculk_cortex`): eats items from its input bus, grows through levels, and remembers each kind it has
  eaten (eaten again, it is faster and gives more). What it remembers becomes energy. Starve it and it withers.
- **Phoenix Infuser** (`phoenix_infuser`): BURN mode burns any input to ash for heat and stored energy; RENEW mode spends
  heat and ash to make damaged items whole again.
- **Antimatter Collider** (`antimatter_collider`): fluid in is the matter; each collision makes antimatter in a trap. POWER
  mode annihilates the trap for energy, ITEMS mode condenses it into rare materials. Shift-click to switch mode.
- **Stellar Forge** (`stellar_forge`): grows a gas cloud into a protostar, a star or a black hole as you feed it, and gives
  plasma. You keep three settings (feed, field, spin) inside moving bands.
- **Aether Crucible** (`aether_crucible`): an assembler-type multiblock that transmutes materials through aetheric
  resonance. It has upgrade tiers: add a fluid input hatch for Aetheric, swap in an Aether Catalyst Hatch for Resonant.
- **Honey Crystallization Chamber** (`honey_crystallization_chamber`): turns honey into crystals; sneak-use for its lattice
  puzzle. A capstone.
- **High-Pressure Plasma Arc Furnace** (`high_pressure_plasma_arc_furnace`): a capstone furnace that will not run until its
  shield is up; sneak-click it to tune the containment ring.
- **Phoenix Forge** (`phoenix_forge`): the machine the capstones bind to. It is also a recipe machine (the Phoenix Forge
  recipes). Where the rebirth ritual happens.

### Bee line

- **Apis Progenitor** (`apis_progenitor`): breeds the founding bees.
- **Swarm Nurturer** (`swarm_nurturer`): raises swarms.
- **Comb Decanter** (`comb_decanter`): decants combs into their products.
- **Simulated Colony** (`simulated_colony`): runs a colony in simulation for bee products.
- **Melliferious Matrix** (`melliferious_matrix`): the high-temperature bee processing matrix.
- **Honey Crystallization Chamber**: also listed above.

### Source and Ars Nouveau

- **Source Reactor** (`source_reactor`): makes and converts Source.
- **Alchemical Imbuer** (`alchemical_imbuer`): imbues items using Source.
- **Bio Aetheric Engine** (`bio_aetheric_engine`): a generator that burns organic matter and Source for power.
- **Conflux Cascade Engine** (`conflux_cascade_engine`): builds momentum over about 25 seconds and gives Conflux data; any
  power loss resets the momentum. (Lives in Core because it needs Ars Nouveau.)
- **Astral Spinning Wheel** (`astral_spinning_wheel`) and **Astral Loom** (`astral_loom`): the two halves of astral
  weaving.
- **Sanctum Ward** (`sanctum_ward`): radiates a 50 by 50 ward that pushes out and blocks the spawns of whichever mobs its
  upkeep item targets. Needs no power.

### Steam age

- **Large Steam Compressor** (`large_steam_compressor`), **Large Steam Sieve** (`large_steam_sieve`) and **Large Steam
  Sifter** (`large_steam_sifter`): steam-powered, parallel versions of the compressor, earth sieve and sifter.
- **Steam Separator** (`steam_separator`): a steam centrifuge.
- **Steam Foundry** (`steam_foundry`): a steam alloy smelter.

### Mid-game processing

- **Greenhouse** (`greenhouse`): grows crops and trees in bulk from saplings and water.
- **Construction Core** (`construction_core`): turns materials and construction foam into building blocks.
- **Advanced Cracking Unit** (`advanced_cracking_unit`): a coil-based cracker.
- **Emberwake Alloy Hearth** (`emberwake_alloy_hearth`): a coil-based alloy blast furnace.
- **Superheated Pyrolysing Oven** (`superheated_pyrolysing_oven`): a coil-based pyrolyse oven.
- **Phoenixware Fusion Mk1** (`phoenixware_fusion_mk1`): the Phoenixware-tier fusion machine.
- **Dimensional Anchor** (`dimensional_anchor`): runs the dimensional anchoring recipes.
- **Aetherical Fabricator** (`aetherical_fabricator`): runs the aetheric fabrication recipes.

### Utility and puzzle machines

- **Cinder Forge** (`cinder_forge`): turns a configured Cinder Core plus raw materials into a ready-to-place structure.
- **Drone Controller** (`drone_controller`): the hub of the drone network.
- **Jukeblock** (`jukeblock`): a resonant jukebox machine.
- **Harmonic Lock** (`harmonic_lock`): a sound puzzle. It listens to Resonant Jukeboxes in range and steps through a
  sequence; a wrong sound starts over.

## Phoenix Conflux

- **Panoptic Engine** (`conflux_panoptic_engine`): a capstone. It sets a puzzle for your discipline, and once complete its
  tree sheds leaves of your discipline into an output bus, or switches to vast power. Switch from its screen with 8 leaves.
- **Logic Bench** (`logic_bench`): researches by circuit instead of by computation: put a data item and the item to research
  in an input bus, and build the circuit the Bench asks for.
- **Conflux Harmonic Lens** (`conflux_harmonic_lens`): converts one Conflux data type to another, at 70% base efficiency.
- **Conflux Resonance Web** (`conflux_resonance_web`): a passive generator of all data types, scaled by the size of the
  nearby Conflux pipe network.
- (**Conflux Cascade Engine** is registered by Core; see above.)

## Phoenix's Fission

- **Pressurized Fission Reactor** (`pressurized_fission_reactor`): the standard fission reactor, built from fuel rods,
  coolers, moderators and blankets. Has heat, coolant, SCRAM hatches and stability sensors.
- **High Performance Breeder Reactor** (`high_performance_breeder_reactor`): a breeder reactor that makes new fuel.
- **Molten Salt Reactor** (`molten_salt_reactor`): a fission reactor built around a liquid-fuel core with core liners.
- **Tokamak Fusion Reactor** (`fusion_reactor`): the fusion reactor. You keep the field, pressure and contamination in
  check; it has compute racks and a quench if the plasma drifts out. A capstone.
- **Ascension Reactor** (`ascension_reactor`): the real fission core inside a fusion ring, with flux, heat and plasma to
  hold in their bands through four phases. A capstone.
- **RTG Array** (`rtg_array`): radioisotope generators in an array, running on RTG cells.
- **Thermoelectric Generator** (`thermoelectric_generator`): turns heat into power.

## Tesla Network

- **Tesla Tower** (`tesla_tower`, plus the smaller `tesla_tower_basic` and `tesla_tower_advanced`): the wireless power
  network. Machines draw from the network, and the Tower holds its charge. The top tower is a capstone.
- **Tesla Range Extender** (`tesla_relay`): a relay that extends the reach of the network.

## Continuum

- **Continuum Launch Complex** (`continuum_launch_complex`): the launch pad into the Continuum space system. A capstone.
- **Swarm Control Array** (`continuum_swarm_control_array`): controls Dyson swarms.
- **Swarm Receiver Array** (`continuum_swarm_array`): receives power from swarms.

## Notes

- Ids are written without their mod prefix in the sections above; the prefix is `phoenixcore:`, `phoenixconflux:`,
  `phoenix_fission:`, `phoenix_tesla_network:` or `phoenix_continuum:` for the sections of the same name.
- Several machines here are plain recipe machines. Their recipes are in [phoenix-multiblocks.md](phoenix-multiblocks.md).
- A few descriptions (the mid-game processing machines in particular) are written from the machine's recipe type and
  casing, not from a design note, and should be corrected by whoever designed them.
