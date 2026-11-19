/**
 * Registry for sigle block machines
 */
GTCEuStartupEvents.registry("gtceu:recipe_type", phoenixvine => {
    phoenixvine.create("test_turbine")
        .category("multiblock")
        .setEUIO("in")
        .setMaxIOSize(2, 2, 2, 2)
        .setItemSlotsOverlay(IO.IN, 0, 1, GTGuiTextures.SOLIDIFIER_OVERLAY)
        .setProgressBar(GTGuiTextures.PROGRESS_ARROW)
        .setSound(GTSoundEntries.ARC);
    phoenixvine.create("earth_sieve")
        .setEUIO("in")
        .setItemSlotsOverlay(IO.IN, 0, 1, GTGuiTextures.SOLIDIFIER_OVERLAY)
        .setMaxIOSize(1, 16, 0, 0)
        .setProgressBar(GTGuiTextures.PROGRESS_ARROW)
        .setSound(GTSoundEntries.FORGE_HAMMER)
    phoenixvine.create("ember_igniter")
        .setEUIO("in")
        .setItemSlotsOverlay(IO.IN, 0, 0, GTGuiTextures.SOLIDIFIER_OVERLAY)
        .setMaxIOSize(2, 1, 2, 0)
        .setProgressBar(GTGuiTextures.PROGRESS_ARROW)
        .setSound(GTSoundEntries.FURNACE)
    phoenixvine.create("confectionery_fabricator")
        .setEUIO("in")
        .setItemSlotsOverlay(IO.IN, 0, 1, GTGuiTextures.SOLIDIFIER_OVERLAY)
        .setMaxIOSize(2, 1, 5, 0)
        .setProgressBar(GTGuiTextures.PROGRESS_ARROW)
        .setSound(GTSoundEntries.SCIENCE)
    phoenixvine.create("thermo_generator")
        .setEUIO("out")
        .setItemSlotsOverlay(IO.IN, 0, 1, GTGuiTextures.SOLIDIFIER_OVERLAY)
        .setMaxIOSize(0, 0, 1, 1)
        .setProgressBar(GTGuiTextures.PROGRESS_ARROW)
        .setSound(GTSoundEntries.SCIENCE)
    phoenixvine.create('water_source')
        .category('simple')
        .setEUIO('in')
        .setMaxIOSize(1, 0, 0, 1)
        .setItemSlotsOverlay(IO.IN, 0, 0, GTGuiTextures.CIRCUIT_OVERLAY)
        .setProgressBar(GTGuiTextures.PROGRESS_BAR_BATH) /* TODO 8.0: needs a ProgressBarTextureSet */
        .setSound(GTSoundEntries.BATH)
});

GTCEuStartupEvents.registry("gtceu:machine", phoenixvine => {






    phoenixvine.create('earth_sieve', 'simple')
        .tiers(GTValues.LV, GTValues.MV, GTValues.HV)
        .definition((tier, builder) => {
            return builder
                .recipeType('earth_sieve')
                .workableTieredHullModel('gtceu:block/machines/sifter')
    })

    phoenixvine.create("thermo_generator", "simple")
        .tiers(GTValues.LV, GTValues.MV, GTValues.HV)
        .definition((tier, builder) =>
            builder
                .rotationState(RotationState.NON_Y_AXIS)
                .recipeType("thermo_generator")
                .workableTieredHullModel("gtceu:block/machines/thermal_centrifuge")

        )

    phoenixvine.create("confectionery_fabricator", "simple")
        .tiers(GTValues.IV, GTValues.LuV, GTValues.ZPM)
        .definition((tier, builder) =>
            builder
                .rotationState(RotationState.NON_Y_AXIS)
                .recipeType("confectionery_fabricator")
                .workableTieredHullModel("gtceu:block/machines/thermal_centrifuge")
        )
    phoenixvine.create("ember_igniter", "simple")
        .tiers(GTValues.LV, GTValues.MV, GTValues.HV)
        .definition((tier, builder) =>
            builder
                .rotationState(RotationState.NON_Y_AXIS)
                .recipeType("ember_igniter")
                .workableTieredHullModel("gtceu:block/machines/sifter")

        )
    phoenixvine.create('water_source', 'simple')
        .tiers(GTValues.ULV)
        .definition((tier, builder) => {
            return builder
                .recipeType('water_source')
                .workableTieredHullModel('gtceu:block/machines/ore_washer')
        })


});
