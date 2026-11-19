# What the key parts ask for at each tier

Generated from `recipes-20261111-215134.csv` by `tools/dump_report.py`.

For each key part and tier, the crafting recipe with the fewest distinct ingredients, with the ingredient names
(tools and programmed circuits left out).

## machine_hull

| Tier | Made in | Ingredients |
|---|---|---|
| ULV | assembler | ulv_machine_casing, red_alloy_single_cable, polyethylene |
| LV | assembler | lv_machine_casing, tin_single_cable, polyethylene |
| MV | assembler | mv_machine_casing, copper_single_cable, polyethylene |
| HV | assembler | hv_machine_casing, gold_single_cable, polyethylene |
| EV | assembler | ev_machine_casing, aluminium_single_cable, polyethylene |
| IV | assembler | iv_machine_casing, platinum_single_cable, polytetrafluoroethylene |
| LuV | assembler | luv_machine_casing, niobium_titanium_single_cable, polytetrafluoroethylene |
| ZPM | assembler | zpm_machine_casing, vanadium_gallium_single_cable, polybenzimidazole |
| UV | assembler | uv_machine_casing, yttrium_barium_cuprate_single_cable, polybenzimidazole |
| UHV | assembler | uhv_machine_casing, europium_single_cable, polybenzimidazole |


## machine_casing

| Tier | Made in | Ingredients |
|---|---|---|
| ULV | welder | wrought_iron_plate |
| LV | assembler | aurum_steel_plate |
| MV | assembler | aluminfrost_plate |
| HV | assembler | frost_reinforced_stained_steel_plate |
| EV | assembler | source_imbued_titanium_plate |
| IV | assembler | void_touched_tungsten_steel_plate |
| LuV | assembler | resonant_rhodium_alloy_plate |
| ZPM | welder | naquadah_alloy_plate |
| UV | welder | darmstadtium_plate |
| UHV | welder | neutronium_plate |


## electric_motor

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | tin_single_cable, steel_rod, magnetic_steel_rod, copper_single_wire |
| MV | assembler | copper_single_cable, aluminium_rod, magnetic_steel_rod, cupronickel_double_wire |
| HV | assembler | silver_double_cable, stainless_steel_rod, magnetic_steel_rod, electrum_double_wire |
| EV | assembler | aluminium_double_cable, titanium_rod, magnetic_neodymium_rod, kanthal_double_wire |
| IV | assembler | tungsten_double_cable, tungsten_steel_rod, magnetic_neodymium_rod, graphene_double_wire |
| LuV | assembly_line | long_magnetic_samarium_rod, long_hsss_rod, hsss_ring, hsss_round, fine_ruridit_wire, niobium_titanium_single_cable, soldering_alloy, lubricant |
| ZPM | assembly_line | long_magnetic_samarium_rod, long_osmiridium_rod, osmiridium_ring, osmiridium_round, fine_europium_wire, vanadium_gallium_single_cable, soldering_alloy, lubricant |
| UV | assembly_line | long_magnetic_samarium_rod, long_tritanium_rod, tritanium_ring, tritanium_round, fine_americium_wire, yttrium_barium_cuprate_single_cable, soldering_alloy, lubricant |


## electric_piston

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | steel_rod, tin_single_cable, steel_plate, small_steel_gear, lv_electric_motor |
| MV | assembler | aluminium_rod, copper_single_cable, aluminium_plate, small_aluminium_gear, mv_electric_motor |
| HV | assembler | stainless_steel_rod, gold_single_cable, stainless_steel_plate, small_stainless_steel_gear, hv_electric_motor |
| EV | assembler | titanium_rod, aluminium_single_cable, titanium_plate, small_titanium_gear, ev_electric_motor |
| IV | assembler | tungsten_steel_rod, tungsten_single_cable, tungsten_steel_plate, small_tungsten_steel_gear, iv_electric_motor |
| LuV | assembly_line | luv_electric_motor, hsss_plate, hsss_ring, hsss_round, hsss_rod, hsss_gear, small_hsss_gear, niobium_titanium_single_cable |
| ZPM | assembly_line | zpm_electric_motor, osmiridium_plate, osmiridium_ring, osmiridium_round, osmiridium_rod, osmiridium_gear, small_osmiridium_gear, vanadium_gallium_single_cable |
| UV | assembly_line | uv_electric_motor, tritanium_plate, tritanium_ring, tritanium_round, tritanium_rod, naquadah_alloy_gear, small_naquadah_alloy_gear, yttrium_barium_cuprate_single_cable |


## electric_pump

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | tin_single_cable, bronze_normal_fluid_pipe, tin_screw, tin_rotor, rubber_ring, lv_electric_motor |
| MV | assembler | copper_single_cable, steel_normal_fluid_pipe, bronze_screw, bronze_rotor, rubber_ring, mv_electric_motor |
| HV | assembler | gold_single_cable, stainless_steel_normal_fluid_pipe, steel_screw, steel_rotor, rubber_ring, hv_electric_motor |
| EV | assembler | aluminium_single_cable, titanium_normal_fluid_pipe, stainless_steel_screw, stainless_steel_rotor, rubber_ring, ev_electric_motor |
| IV | assembler | tungsten_single_cable, tungsten_steel_normal_fluid_pipe, tungsten_steel_screw, tungsten_steel_rotor, silicone_rubber_ring, iv_electric_motor |
| LuV | assembly_line | luv_electric_motor, niobium_titanium_small_fluid_pipe, hsss_plate, hsss_screw, silicone_rubber_ring, hsss_rotor, niobium_titanium_single_cable, soldering_alloy |
| ZPM | assembly_line | zpm_electric_motor, polybenzimidazole_normal_fluid_pipe, osmiridium_plate, osmiridium_screw, silicone_rubber_ring, osmiridium_rotor, vanadium_gallium_single_cable, soldering_alloy |
| UV | assembly_line | uv_electric_motor, naquadah_large_fluid_pipe, tritanium_plate, tritanium_screw, silicone_rubber_ring, naquadah_alloy_rotor, yttrium_barium_cuprate_single_cable, soldering_alloy |


## conveyor_module

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | tin_single_cable, lv_electric_motor, rubber |
| MV | assembler | copper_single_cable, mv_electric_motor, rubber |
| HV | assembler | gold_single_cable, hv_electric_motor, rubber |
| EV | assembler | aluminium_single_cable, ev_electric_motor, rubber |
| IV | assembler | tungsten_single_cable, iv_electric_motor, silicone_rubber |
| LuV | assembly_line | luv_electric_motor, hsss_plate, hsss_ring, hsss_round, hsss_screw, niobium_titanium_single_cable, soldering_alloy, lubricant |
| ZPM | assembly_line | zpm_electric_motor, osmiridium_plate, osmiridium_ring, osmiridium_round, osmiridium_screw, vanadium_gallium_single_cable, soldering_alloy, lubricant |
| UV | assembly_line | uv_electric_motor, tritanium_plate, tritanium_ring, tritanium_round, tritanium_screw, yttrium_barium_cuprate_single_cable, soldering_alloy, lubricant |


## robot_arm

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | tin_single_cable, steel_rod, lv_electric_motor, lv_electric_piston |
| MV | assembler | copper_single_cable, aluminium_rod, mv_electric_motor, mv_electric_piston |
| HV | assembler | gold_single_cable, stainless_steel_rod, hv_electric_motor, hv_electric_piston |
| EV | assembler | aluminium_single_cable, titanium_rod, ev_electric_motor, ev_electric_piston |
| IV | assembler | tungsten_single_cable, tungsten_steel_rod, iv_electric_motor, iv_electric_piston |
| LuV | assembly_line | long_hsss_rod, hsss_gear, small_hsss_gear, luv_electric_motor, luv_electric_piston, niobium_titanium_single_cable, soldering_alloy, lubricant |
| ZPM | assembly_line | long_osmiridium_rod, osmiridium_gear, small_osmiridium_gear, zpm_electric_motor, zpm_electric_piston, vanadium_gallium_single_cable, soldering_alloy, lubricant |
| UV | assembly_line | long_tritanium_rod, tritanium_gear, small_tritanium_gear, uv_electric_motor, uv_electric_piston, yttrium_barium_cuprate_single_cable, soldering_alloy, lubricant |


## emitter

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | brass_rod, tin_single_cable, quartzite_gem |
| MV | assembler | electrum_rod, copper_single_cable, flawless_emerald_gem |
| HV | assembler | chromium_rod, gold_single_cable, ender_eye |
| EV | assembler | platinum_rod, aluminium_single_cable, quantum_eye |
| IV | assembler | iridium_rod, tungsten_single_cable, quantum_star |
| LuV | assembly_line | hsss_frame, luv_electric_motor, long_ruridit_rod, quantum_star, palladium_foil, niobium_titanium_single_cable, soldering_alloy |
| ZPM | assembly_line | naquadah_alloy_frame, zpm_electric_motor, long_osmiridium_rod, quantum_star, trinium_foil, vanadium_gallium_single_cable, soldering_alloy |
| UV | assembly_line | tritanium_frame, uv_electric_motor, long_tritanium_rod, gravi_star, naquadria_foil, yttrium_barium_cuprate_single_cable, soldering_alloy, naquadria |


## sensor

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | brass_rod, steel_plate, quartzite_gem |
| MV | assembler | electrum_rod, aluminium_plate, flawless_emerald_gem |
| HV | assembler | chromium_rod, stainless_steel_plate, ender_eye |
| EV | assembler | platinum_rod, titanium_plate, quantum_eye |
| IV | assembler | iridium_rod, tungsten_steel_plate, quantum_star |
| LuV | assembly_line | hsss_frame, luv_electric_motor, ruridit_plate, quantum_star, palladium_foil, niobium_titanium_single_cable, soldering_alloy |
| ZPM | assembly_line | naquadah_alloy_frame, zpm_electric_motor, osmiridium_plate, quantum_star, trinium_foil, vanadium_gallium_single_cable, soldering_alloy |
| UV | assembly_line | tritanium_frame, uv_electric_motor, tritanium_plate, gravi_star, naquadria_foil, yttrium_barium_cuprate_single_cable, soldering_alloy, naquadria |


## field_generator

| Tier | Made in | Ingredients |
|---|---|---|
| LV | assembler | ender_pearl, steel_plate, manganese_phosphide_quadruple_wire |
| MV | assembler | ender_eye, aluminium_plate, magnesium_diboride_quadruple_wire |
| HV | assembler | quantum_eye, stainless_steel_plate, mercury_barium_calcium_cuprate_quadruple_wire |
| EV | assembler | nether_star, double_titanium_plate, uranium_triplatinum_quadruple_wire |
| IV | assembler | quantum_star, double_tungsten_steel_plate, samarium_iron_arsenic_oxide_quadruple_wire |
| LuV | assembly_line | hsss_frame, hsss_plate, quantum_star, luv_emitter, fine_indium_tin_barium_titanium_cuprate_wire, niobium_titanium_single_cable, soldering_alloy |
| ZPM | assembly_line | naquadah_alloy_frame, naquadah_alloy_plate, quantum_star, zpm_emitter, fine_uranium_rhodium_dinaquadide_wire, vanadium_gallium_single_cable, soldering_alloy |
| UV | assembly_line | tritanium_frame, tritanium_plate, gravi_star, uv_emitter, fine_enriched_naquadah_trinium_europium_duranide_wire, yttrium_barium_cuprate_single_cable, soldering_alloy, naquadria |


## energy_input_hatch

| Tier | Made in | Ingredients |
|---|---|---|
| ULV | assembler | ulv_machine_hull, red_alloy_single_cable, ulv_voltage_coil |
| LV | assembler | lv_machine_hull, tin_single_cable, lv_voltage_coil |
| MV | assembler | mv_machine_hull, copper_single_cable, ulpic_chip, mv_voltage_coil |
| HV | assembler | hv_machine_hull, gold_single_cable, lpic_chip, hv_voltage_coil, sodium_potassium |
| EV | assembler | ev_machine_hull, aluminium_single_cable, mpic_chip, ev_voltage_coil, sodium_potassium |
| IV | assembler | iv_machine_hull, tungsten_single_cable, hpic_chip, iv_voltage_coil, sodium_potassium |
| LuV | assembly_line | luv_machine_hull, niobium_titanium_single_cable, hpic_chip, luv_voltage_coil, sodium_potassium, soldering_alloy |
| ZPM | assembly_line | zpm_machine_hull, vanadium_gallium_single_cable, uhpic_chip, zpm_voltage_coil, sodium_potassium, soldering_alloy |
| UV | assembly_line | uv_machine_hull, yttrium_barium_cuprate_single_cable, uhpic_chip, uv_voltage_coil, sodium_potassium, soldering_alloy |
| UHV | assembly_line | uhv_machine_hull, europium_single_cable, uhpic_chip, ruthenium_trinium_americium_neutronate_double_wire, sodium_potassium, soldering_alloy |


## transformer_2a

| Tier | Made in | Ingredients |
|---|---|---|
| ULV | assembler | ulv_transformer_1a, tin_double_cable, red_alloy_double_cable |
| LV | assembler | lv_transformer_1a, copper_double_cable, tin_double_cable |
| MV | assembler | mv_transformer_1a, gold_double_cable, copper_double_cable, ulpic_chip |
| HV | assembler | hv_transformer_1a, aluminium_double_cable, gold_double_cable, lpic_chip |
| EV | assembler | ev_transformer_1a, platinum_double_cable, aluminium_double_cable, mpic_chip |
| IV | assembler | iv_transformer_1a, niobium_titanium_double_cable, platinum_double_cable, hpic_chip |
| LuV | assembler | luv_transformer_1a, vanadium_gallium_double_cable, niobium_titanium_double_cable, hpic_chip |
| ZPM | assembler | zpm_transformer_1a, yttrium_barium_cuprate_double_cable, vanadium_gallium_double_cable, uhpic_chip |
| UV | assembler | uv_transformer_1a, europium_double_cable, yttrium_barium_cuprate_double_cable, uhpic_chip |


## battery_buffer_4x

| Tier | Made in | Ingredients |
|---|---|---|
| ULV | crafting | lead_quadruple_wire, ulv_machine_hull |
| LV | crafting | tin_quadruple_wire, lv_machine_hull |
| MV | crafting | copper_quadruple_wire, mv_machine_hull |
| HV | crafting | gold_quadruple_wire, hv_machine_hull |
| EV | crafting | aluminium_quadruple_wire, ev_machine_hull |
| IV | crafting | tungsten_quadruple_wire, iv_machine_hull |
| LuV | crafting | niobium_titanium_quadruple_wire, luv_machine_hull |
| ZPM | crafting | vanadium_gallium_quadruple_wire, zpm_machine_hull |
| UV | crafting | yttrium_barium_cuprate_quadruple_wire, uv_machine_hull |
| UHV | crafting | europium_quadruple_wire, uhv_machine_hull |

