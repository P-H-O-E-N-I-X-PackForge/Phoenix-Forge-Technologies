# Machines and multiblocks by tier

Generated from `recipes-20261111-215134.csv` by `tools/dump_report.py`.

## Recipe types

"Recipes by power tier" counts the recipes by the voltage they draw. "Controller needs" is the highest tier of
tier-named parts (hull, motor, circuit...) in the cheapest crafting recipe of the multiblock controller of the same
name, a proxy for the tier you must reach to build it. A dash means no controller of that name has a recipe
(a singleblock-only recipe type, or the controller has a different item id).

| Recipe type | Recipes | Lowest | Highest | Controller needs | Recipes by power tier |
|---|---|---|---|---|---|
| gtceu:alloy_smelter | 1058 | ULV | MV | - | ULV 612, LV 380, MV 66 |
| gtceu:assembler | 1422 | ULV | UHV | - | ULV 651, LV 237, MV 60, HV 107, EV 66, IV 156, LuV 52, ZPM 40, UV 34, UHV 19 |
| gtceu:bender | 574 | ULV | MV | - | ULV 19, LV 286, MV 269 |
| gtceu:brewery | 100 | ULV | IV | - | ULV 29, HV 1, IV 70 |
| gtceu:canner | 64 | ULV | IV | - | ULV 34, LV 7, MV 4, HV 7, EV 8, IV 4 |
| gtceu:centrifuge | 465 | ULV | LuV | - | ULV 256, LV 108, MV 11, HV 12, EV 4, IV 73, LuV 1 |
| gtceu:chemical_bath | 279 | ULV | EV | - | ULV 219, LV 29, MV 10, HV 19, EV 2 |
| gtceu:chemical_reactor | 294 | ULV | LuV | - | ULV 22, LV 179, MV 32, HV 45, EV 10, IV 4, LuV 2 |
| gtceu:coke_oven | 3 | ULV | ULV | - | ULV 3 |
| gtceu:compressor | 623 | ULV | IV | - | ULV 617, LV 4, HV 1, IV 1 |
| gtceu:cutter | 1790 | ULV | LuV | - | ULV 831, LV 898, MV 19, HV 18, EV 12, IV 9, LuV 3 |
| gtceu:extractor | 2527 | ULV | HV | - | ULV 63, LV 1145, MV 428, HV 891 |
| gtceu:extruder | 745 | ULV | HV | - | ULV 13, LV 45, MV 501, HV 186 |
| gtceu:fermenter | 1 | ULV | ULV | - | ULV 1 |
| gtceu:fluid_heater | 7 | ULV | IV | - | ULV 1, LV 5, IV 1 |
| gtceu:fluid_solidifier | 626 | ULV | HV | - | ULV 415, LV 26, MV 157, HV 28 |
| gtceu:forge_hammer | 2680 | ULV | HV | - | ULV 145, LV 2534, HV 1 |
| gtceu:forming_press | 157 | ULV | HV | - | ULV 8, LV 40, MV 45, HV 64 |
| gtceu:large_boiler | 8 | ULV | ULV | - | ULV 8 |
| gtceu:large_chemical_reactor | 377 | ULV | LuV | HV | ULV 22, LV 203, MV 35, HV 61, EV 25, IV 25, LuV 6 |
| gtceu:lathe | 295 | ULV | HV | - | ULV 132, LV 133, MV 26, HV 4 |
| gtceu:macerator | 7640 | ULV | HV | - | ULV 5835, LV 1804, HV 1 |
| gtceu:mixer | 228 | ULV | UV | - | ULV 140, LV 19, MV 13, HV 17, EV 23, IV 10, LuV 3, ZPM 1, UV 2 |
| gtceu:ore_washer | 605 | ULV | LV | - | ULV 363, LV 242 |
| gtceu:packer | 3314 | ULV | LV | - | ULV 261, LV 3053 |
| gtceu:polarizer | 36 | ULV | IV | - | ULV 1, LV 20, HV 7, IV 8 |
| gtceu:primitive_blast_furnace | 18 | ULV | ULV | - | ULV 18 |
| gtceu:rock_breaker | 11 | ULV | EV | - | ULV 2, MV 3, HV 4, EV 2 |
| gtceu:sifter | 56 | ULV | LV | - | ULV 23, LV 33 |
| gtceu:spooling | 543 | ULV | UV | - | ULV 526, LV 2, MV 2, HV 2, EV 3, IV 2, LuV 2, ZPM 2, UV 2 |
| gtceu:steam_boiler | 2 | ULV | ULV | - | ULV 2 |
| gtceu:welder | 175 | ULV | EV | - | ULV 106, LV 49, MV 8, HV 11, EV 1 |
| gtceu:wiremill | 356 | ULV | MV | - | ULV 220, LV 135, MV 1 |
| phoenixcore:construction_core | 62 | ULV | ULV | LV | ULV 62 |
| phoenixcore:sanctum_ward | 4 | ULV | ULV | - | ULV 4 |
| phoenixcore:water_source | 2 | ULV | ULV | - | ULV 2 |
| gtceu:air_scrubber | 1 | LV | LV | - | LV 1 |
| gtceu:alloy_blast_smelter | 113 | LV | ZPM | EV | LV 14, MV 19, HV 18, EV 46, IV 8, LuV 6, ZPM 2 |
| gtceu:arc_furnace | 4406 | LV | LV | - | LV 4406 |
| gtceu:autoclave | 44 | LV | IV | - | LV 26, MV 1, HV 15, EV 1, IV 1 |
| gtceu:circuit_assembler | 109 | LV | UV | - | LV 16, MV 17, HV 10, EV 26, IV 18, LuV 9, ZPM 11, UV 2 |
| gtceu:combustion_generator | 15 | LV | LV | - | LV 15 |
| gtceu:distillery | 253 | LV | IV | - | LV 192, MV 40, HV 10, EV 6, IV 5 |
| gtceu:electrolyzer | 202 | LV | IV | - | LV 85, MV 114, EV 1, IV 2 |
| gtceu:electromagnetic_separator | 21 | LV | EV | - | LV 17, MV 2, EV 2 |
| gtceu:gas_collector | 4 | LV | HV | - | LV 2, MV 1, HV 1 |
| gtceu:gas_turbine | 18 | LV | LV | - | LV 18 |
| gtceu:implosion_compressor | 170 | LV | EV | - | LV 168, EV 2 |
| gtceu:laser_engraver | 154 | LV | ZPM | - | LV 32, MV 10, HV 87, EV 11, IV 12, LuV 1, ZPM 1 |
| gtceu:pyrolyse_oven | 26 | LV | HV | LV | LV 2, MV 23, HV 1 |
| gtceu:steam_turbine | 1 | LV | LV | - | LV 1 |
| gtceu:thermal_centrifuge | 242 | LV | LV | - | LV 242 |
| gtceu:vacuum_freezer | 289 | LV | UHV | HV | LV 1, MV 249, HV 18, EV 12, IV 4, LuV 2, ZPM 1, UV 1, UHV 1 |
| phoenixcore:botanical_growth | 5 | LV | EV | - | LV 1, MV 2, HV 1, EV 1 |
| phoenixcore:earth_sieve | 5 | LV | LV | - | LV 5 |
| phoenixcore:ember_igniter | 1 | LV | LV | - | LV 1 |
| phoenixcore:greenhouse | 104 | LV | MV | LV | LV 76, MV 28 |
| phoenixcore:jukeblock | 1 | LV | LV | - | LV 1 |
| phoenixcore:lapidary | 72 | LV | LV | - | LV 72 |
| phoenixcore:vine_growth | 5 | LV | HV | - | LV 1, MV 2, HV 2 |
| gtceu:cracker | 31 | MV | HV | HV | MV 4, HV 27 |
| gtceu:distillation_tower | 63 | MV | LuV | HV | MV 44, HV 10, EV 5, IV 3, LuV 1 |
| gtceu:electric_blast_furnace | 206 | MV | ZPM | - | MV 60, HV 36, EV 66, IV 18, LuV 13, ZPM 13 |
| phoenixcore:growth | 4 | MV | EV | - | MV 1, HV 2, EV 1 |
| gtceu:scanner | 25 | HV | IV | - | HV 3, EV 7, IV 15 |
| phoenixcore:simulated_colony | 159 | HV | IV | IV | HV 19, IV 140 |
| phoenixcore:source_extraction | 10 | HV | HV | - | HV 10 |
| phoenixcore:source_imbuement | 5 | HV | EV | - | HV 4, EV 1 |
| gtceu:assembly_line | 65 | EV | UHV | IV | EV 5, IV 12, LuV 19, ZPM 22, UV 5, UHV 2 |
| gtceu:plasma_generator | 8 | EV | EV | - | EV 8 |
| phoenix_continuum:swarm_control_uplink | 1 | EV | EV | - | EV 1 |
| phoenixcore:aetherial_fabrication | 2 | EV | EV | - | EV 2 |
| phoenixcore:dimensional_anchoring | 4 | EV | EV | - | EV 4 |
| phoenixcore:source_reactor | 4 | EV | EV | - | EV 4 |
| gtceu:fusion_reactor | 24 | IV | ZPM | - | IV 4, LuV 13, ZPM 7 |
| phoenixcore:apis_progenitor | 27 | IV | LuV | IV | IV 24, LuV 3 |
| phoenixcore:astral_weaving | 5 | IV | UV | - | IV 2, LuV 1, ZPM 1, UV 1 |
| phoenixcore:bio_engine | 1 | IV | IV | - | IV 1 |
| phoenixcore:comb_decanting | 71 | IV | IV | - | IV 71 |
| phoenixcore:confectionery_fabricator | 1 | IV | IV | - | IV 1 |
| phoenixcore:phoenixware_fusion_mk1 | 11 | IV | ZPM | - | IV 3, LuV 6, ZPM 2 |
| gtceu:research_station | 34 | LuV | UHV | ZPM | LuV 12, ZPM 17, UV 4, UHV 1 |
| phoenix_fission:fusion_reactor | 24 | LuV | UV | - | LuV 9, ZPM 10, UV 5 |
| phoenixcore:honey_chamber | 1 | LuV | LuV | - | LuV 1 |

## Multiblock controllers

Every registered multiblock id from the GregTech and Phoenix sources: the highest tier of tier-named parts in the
cheapest recipe that crafts its controller (a dash means it uses none, like casings and coils only), that recipe,
and its ingredients. "No crafting recipe" means nothing in the dump makes it (creative-only or a different id).

| Multiblock | Tier of parts | Recipe | Ingredients |
|---|---|---|---|
| gtceu:pyrolyse_oven | LV | phoenixcore:shaped/pyrolyse_oven_pftsteelandbronzerecipes | lv_electric_piston, tin_quadruple_wire, lv_machine_hull, lv_electric_pump |
| phoenixcore:construction_core | LV | phoenixcore:shaped/construction_core_pftmachinerecipes | manganese_phosphide_single_wire, lv_robot_arm, lv_machine_hull, lv_electric_motor |
| phoenixcore:greenhouse | LV | phoenixcore:shaped/greenhouse_pftmachinerecipes | tempered_glass, lv_machine_hull, lv_electric_piston, lv_electric_pump |
| phoenixcore:large_steam_sieve | LV | phoenixcore:shaped/large_steam_sieve_pftsteamagerecipes | steam_machine_casing, item_filter, lv_earth_sieve |
| gtceu:central_monitor | MV | gtceu:shaped/central_monitor | computer_monitor_cover, mv_sensor, mv_machine_hull, mv_emitter, frostproof_machine_casing |
| gtceu:cleanroom | HV | gtceu:shaped/cleanroom | item_filter, stainless_steel_rotor, hv_machine_hull, hv_electric_motor |
| gtceu:cracker | HV | gtceu:shaped/cracking_unit | cupronickel_coil_block, hv_electric_pump, hv_machine_hull |
| gtceu:distillation_tower | HV | phoenixcore:shaped/distillation_tower_pftsteelandbronzerecipes | stainless_steel_large_fluid_pipe, hv_electric_pump, hv_machine_hull |
| gtceu:large_chemical_reactor | HV | gtceu:shaped/large_chemical_reactor | stainless_steel_rotor, polytetrafluoroethylene_large_fluid_pipe, hv_electric_motor, hv_machine_hull |
| gtceu:large_packer | HV | gtceu:shaped/large_packer | hv_robot_arm, hsla_steel_plate, hv_packer, hv_conveyor_module |
| gtceu:vacuum_freezer | HV | gtceu:shaped/vacuum_freezer | hv_electric_pump, frostproof_machine_casing, gold_single_cable |
| gtceu:alloy_blast_smelter | EV | gtceu:shaped/blast_alloy_smelter | tantalum_carbide_plate, aluminium_single_cable, ev_alloy_smelter |
| phoenix_continuum:continuum_launch_complex | EV | gtceu:assembler/continuum_launch_complex | ev_machine_hull, solid_machine_casing, steel_frame, ev_electric_motor, ev_robot_arm, hv_electric_pump, soldering_alloy |
| gtceu:active_transformer | IV | phoenixcore:assembler/active_transformer | iv_transformer_16a, superconductive_honey_double_wire, hpic_chip, pcb_coolant |
| gtceu:assembly_line | IV | gtceu:shaped/assembly_line | assembly_line_casing, iv_robot_arm, iv_machine_hull |
| gtceu:large_arc_smelter | IV | gtceu:shaped/large_arc_smelter | platinum_single_cable, graphite_dust, iv_arc_furnace, tantalum_carbide_plate |
| gtceu:large_assembler | IV | gtceu:shaped/large_assembler | iv_robot_arm, platinum_single_cable, iv_assembler, iv_conveyor_module |
| gtceu:large_autoclave | IV | gtceu:shaped/large_autoclave | double_hsla_steel_plate, iv_autoclave, iv_electric_pump, platinum_single_cable |
| gtceu:large_brewer | IV | gtceu:shaped/large_brewer | molybdenum_disilicide_spring, iv_fermenter, iv_brewery, iv_fluid_heater, iv_electric_pump, platinum_single_cable |
| gtceu:large_centrifuge | IV | gtceu:shaped/large_centrifuge | molybdenum_disilicide_spring, stainless_steel_huge_fluid_pipe, iv_centrifuge, iv_electric_motor, platinum_single_cable |
| gtceu:large_chemical_bath | IV | gtceu:shaped/large_ore_washer | iv_electric_pump, tempered_glass, iv_ore_washer, iv_conveyor_module, platinum_single_cable |
| gtceu:large_circuit_assembler | IV | gtceu:shaped/large_circuit_assembler | iv_robot_arm, platinum_single_cable, iv_circuit_assembler, iv_conveyor_module |
| gtceu:large_cutter | IV | gtceu:shaped/large_cutter | tungsten_carbide_buzzsaw_blade, iv_conveyor_module, iv_cutter, iv_lathe, iv_electric_motor, platinum_single_cable |
| gtceu:large_distillery | IV | gtceu:shaped/large_distillery | iridium_large_fluid_pipe, iv_electric_pump, distillation_tower |
| gtceu:large_electrolyzer | IV | gtceu:shaped/large_electrolyzer | black_steel_plate, platinum_single_cable, iv_electrolyzer |
| gtceu:large_electromagnet | IV | gtceu:shaped/large_electromagnet | blue_steel_plate, osmium_quadruple_wire, iv_electromagnetic_separator, platinum_single_cable |
| gtceu:large_engraving_laser | IV | gtceu:shaped/large_engraver | iv_emitter, iv_electric_piston, iv_laser_engraver, double_tantalum_carbide_plate, platinum_single_cable |
| gtceu:large_extractor | IV | gtceu:shaped/large_extractor | iv_electric_pump, tempered_glass, iv_extractor, iv_canner, iv_electric_piston, platinum_single_cable |
| gtceu:large_extruder | IV | gtceu:shaped/large_extruder | iv_electric_piston, molybdenum_disilicide_spring, iv_extruder, platinum_single_cable |
| gtceu:large_maceration_tower | IV | gtceu:shaped/large_macerator | tungsten_carbide_plate, iv_electric_piston, iv_macerator, iv_electric_motor, platinum_single_cable |
| gtceu:large_material_press | IV | gtceu:shaped/large_material_press | iv_electric_piston, platinum_single_cable, iv_bender, iv_compressor, iv_forming_press, iv_forge_hammer |
| gtceu:large_mixer | IV | gtceu:shaped/large_mixer | polybenzimidazole_normal_fluid_pipe, osmiridium_rotor, iv_mixer, iv_electric_motor, platinum_single_cable |
| gtceu:large_sifting_funnel | IV | gtceu:shaped/large_sifter | hsla_steel_plate, iv_electric_piston, iv_sifter, platinum_single_cable |
| gtceu:large_solidifier | IV | gtceu:shaped/large_solidifier | polyethylene_normal_fluid_pipe, iv_electric_pump, iv_fluid_solidifier, platinum_single_cable |
| gtceu:large_spooler | IV | gtceu:shaped/large_spooler | hsla_steel_plate, hsla_steel_spring, iv_spooler, iv_electric_motor, platinum_single_cable |
| gtceu:large_welder | IV | gtceu:shaped/large_welder | hsla_steel_plate, molybdenum_disilicide_coil_block, iv_welder, iv_electric_piston, platinum_single_cable |
| gtceu:large_wiremill | IV | gtceu:shaped/large_wiremill | hsla_steel_plate, hsla_steel_spring, iv_wiremill, iv_electric_motor, platinum_single_cable |
| phoenix_continuum:continuum_swarm_array | IV | gtceu:assembler/continuum_swarm_array | iv_machine_hull, solid_machine_casing, steel_frame, iv_sensor, iv_emitter, soldering_alloy |
| phoenix_continuum:continuum_swarm_control_array | IV | gtceu:assembler/continuum_swarm_control_array | iv_machine_hull, solid_machine_casing, steel_frame, iv_sensor, iv_emitter, iv_field_generator, soldering_alloy |
| phoenixcore:apis_progenitor | IV | phoenixcore:assembler/apis_progenitor_recipe_assembler | honey_treat, iv_machine_hull, fine_platinum_wire, honey |
| phoenixcore:comb_decanter | IV | phoenixcore:assembler/comb_decanter_recipe_assembler | honey_block, conductive_honey_coil, samarium_iron_arsenic_oxide_double_wire, iv_field_generator, soldering_alloy |
| phoenixcore:simulated_colony | IV | phoenixcore:assembler/simulated_colony_recipe_assembler | source_imbued_titanium_gear, iv_machine_hull, honey_treat, sugar_water |
| phoenixcore:swarm_nurturer | IV | phoenixcore:assembler/swarm_nurturer_recipe_assembler | iv_machine_hull, stainless_steel_frame, source_imbued_titanium_screw, rtm_alloy_coil_block, vanadium_gallium |
| gtceu:high_performance_computation_array | LuV | gtceu:assembly_line/high_performance_computing_array | data_bank, luv_field_generator, data_orb, computer_monitor_cover, uranium_rhodium_dinaquadide_double_wire, normal_optical_pipe, soldering_al |
| phoenixcore:advanced_cracking_unit | LuV | phoenixcore:assembly_line/advanced_cracker | hssg_coil_block, luv_machine_hull, luv_electric_pump, luv_emitter, resonant_rhodium_alloy_gear, soldering_alloy, vanadium_gallium, hssg |
| phoenixcore:astral_spinning_wheel | LuV | gtceu:assembler/astral_spinning_wheel | luv_machine_hull, machine_casing_invariant_naquadah_alloy, astral_filament_dust, luv_electric_motor, naquadah_alloy_gear, soldering_alloy |
| gtceu:mega_vacuum_freezer | ZPM | gtceu:shaped/mega_vacuum_freezer | niobium_titanium_normal_fluid_pipe, zpm_field_generator, vacuum_freezer, dense_rhodium_plated_palladium_plate, ruthenium_trinium_americium_n |
| gtceu:network_switch | ZPM | gtceu:assembly_line/network_switch | computer_casing, zpm_emitter, zpm_sensor, enriched_naquadah_trinium_europium_duranide_double_wire, tritanium_foil, normal_optical_pipe, sold |
| gtceu:research_station | ZPM | gtceu:assembly_line/research_station | data_bank, luv_sensor, luv_field_generator, zpm_electric_motor, uranium_rhodium_dinaquadide_double_wire, trinium_foil, normal_optical_pipe,  |
| gtceu:rotary_hearth_furnace | ZPM | gtceu:shaped/rotary_hearth_furnace | naquadah_spring, zpm_field_generator, electric_blast_furnace, dense_naquadah_alloy_plate, ruthenium_trinium_americium_neutronate_quadruple_w |
| phoenixcore:astral_loom | ZPM | gtceu:assembler/astral_loom | zpm_machine_hull, machine_casing_invariant_naquadah_alloy, zpm_electric_motor, double_naquadah_alloy_plate, skein, soldering_alloy |
| phoenixcore:stellar_forge | UV | gtceu:assembler/stellar_forge | uv_machine_hull, phoenix_heart_casing, fusion_glass, neutronium_plate, uv_field_generator, uv_emitter, uv_sensor, soldering_alloy |
| gtceu:charcoal_pile_igniter | - | gtceu:shaped/charcoal_pile_igniter | bronze_plate, iron_rotor, bronze_brick_casing, flint_and_steel |
| gtceu:coke_oven | - | gtceu:shaped/coke_oven | coke_oven_bricks, iron_plate |
| gtceu:data_bank | - | gtceu:assembly_line/data_bank | computer_casing, data_orb, fine_cobalt_wire, fine_copper_wire, normal_optical_pipe, indium_tin_barium_titanium_cuprate_double_wire, solderin |
| gtceu:electric_blast_furnace | - | gtceu:shaped/electric_blast_furnace | blast_furnace, heatproof_machine_casing, tin_single_cable |
| gtceu:implosion_compressor | - | gtceu:shaped/implosion_compressor | obsidian, solid_machine_casing, gold_single_cable |
| gtceu:multi_smelter | - | gtceu:shaped/multi_furnace | furnace, heatproof_machine_casing, copper_single_cable |
| gtceu:power_substation | - | gtceu:shaped/power_substation | lapotron_crystal, mpic_chip, palladium_substation_casing |
| gtceu:primitive_blast_furnace | - | gtceu:shaped/bronze_primitive_blast_furnace | iron_rod, iron_screw, iron_plate, firebricks |
| gtceu:primitive_pump | - | gtceu:shaped/primitive_pump | iron_ring, wood_normal_fluid_pipe, iron_screw, iron_rotor, treated_wood_planks, cobblestone_slab, wood_large_fluid_pipe |
| gtceu:steam_grinder | - | gtceu:shaped/steam_grinder_from_hp | steam_machine_casing, potin_gear, hp_steam_macerator |
| gtceu:steam_oven | - | gtceu:shaped/steam_oven_from_hp | steam_machine_casing, invar_gear, bronze_firebox_casing, hp_steam_furnace |
| phoenixcore:aetherical_fabricator | - | phoenixcore:assembler/aetherial_fabricator | source_imbued_titanium_drill_head, source_imbued_titanium_gear, source_imbued_titanium_plate, dense_zircalloy_plate, source_titanium_filamen |
| phoenixcore:alchemical_imbuer | - | gtceu:assembler/alchemical_imbuer | source_gem_block, stainless_steel_large_fluid_pipe, sourcestone, clean_machine_casing, soldering_alloy |
| phoenixcore:bio_aetheric_engine | - | gtceu:assembler/bio_aetheric_engine | sourcestone, source_gem_block, source_imbued_titanium_large_fluid_pipe, stable_machine_casing, source_fibers, frost_reinforced_stained_steel |
| phoenixcore:dimensional_anchor | - | phoenixcore:assembler/dimensional_anchor | frost_reinforced_stained_steel_drilling_kit, frost_reinforced_stained_steel_gear, dense_frost_reinforced_stained_steel_plate, dense_zircallo |
| phoenixcore:large_steam_compressor | - | phoenixcore:shaped/large_steam_compressor_pftsteelandbronzerecipes | steam_machine_casing, dense_steel_plate, hp_steam_compressor, fiery_bronze_gear |
| phoenixcore:melliferious_matrix | - | phoenixcore:assembly_line/melferious_matrix | sturdy_machine_casing, resonant_rhodium_alloy_plate, honey_treat, conductive_honey_coil, extremely_modified_space_grade_steel_quadruple_wire |
| phoenixcore:source_reactor | - | gtceu:assembler/source_reactor | source_gem_block, source_imbued_titanium_normal_fluid_pipe, sourcestone, source_imbued_titanium_frame, stable_machine_casing, titanium_rotor |
| phoenixcore:steam_foundry | - | phoenixcore:shaped/steam2 | steam_machine_casing, bronze_gear, lp_steam_alloy_smelter |
| phoenixcore:steam_separator | - | phoenixcore:shaped/steam | steam_machine_casing, steel_gear, tin_rotor |
| gtceu:connected_texture_test | no crafting recipe in the dump |  |  |
| phoenix_fission:fusion_reactor | no crafting recipe in the dump |  |  |
| phoenix_fission:high_performance_breeder_reactor | no crafting recipe in the dump |  |  |
| phoenix_fission:molten_salt_reactor | no crafting recipe in the dump |  |  |
| phoenix_fission:pressurized_fission_reactor | no crafting recipe in the dump |  |  |
| phoenix_fission:rtg_array | no crafting recipe in the dump |  |  |
| phoenix_fission:thermoelectric_generator | no crafting recipe in the dump |  |  |
| phoenix_tesla_network:tesla_relay | no crafting recipe in the dump |  |  |
| phoenixcore:aether_crucible | no crafting recipe in the dump |  |  |
| phoenixcore:cinder_forge | no crafting recipe in the dump |  |  |
| phoenixcore:conflux_cascade_engine | no crafting recipe in the dump |  |  |
| phoenixcore:conflux_harmonic_lens | no crafting recipe in the dump |  |  |
| phoenixcore:conflux_panoptic_engine | no crafting recipe in the dump |  |  |
| phoenixcore:conflux_resonance_web | no crafting recipe in the dump |  |  |
| phoenixcore:drone_controller | no crafting recipe in the dump |  |  |
| phoenixcore:emberwake_alloy_hearth | no crafting recipe in the dump |  |  |
| phoenixcore:harmonic_lock | no crafting recipe in the dump |  |  |
| phoenixcore:high_pressure_plasma_arc_furnace | no crafting recipe in the dump |  |  |
| phoenixcore:honey_crystallization_chamber | no crafting recipe in the dump |  |  |
| phoenixcore:jukeblock | no crafting recipe in the dump |  |  |
| phoenixcore:large_steam_sifter | no crafting recipe in the dump |  |  |
| phoenixcore:phoenix_forge | no crafting recipe in the dump |  |  |
| phoenixcore:phoenixware_fusion_mk1 | no crafting recipe in the dump |  |  |
| phoenixcore:sanctum_ward | no crafting recipe in the dump |  |  |
| phoenixcore:superheated_pyrolysing_oven | no crafting recipe in the dump |  |  |
