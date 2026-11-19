/**
Core recipe type
 */

GTCEuStartupEvents.registry("gtceu:recipe_type", (event) => {
    event
        .create("construction_core")
        .category("test")
        .setEUIO("in")
        .setMaxIOSize(2, 1, 1, 0)
        .setItemSlotsOverlay(IO.IN, 0, 1, GTGuiTextures.BOX_OVERLAY)
        .setProgressBar(GTGuiTextures.PROGRESS_BAR_BATH) /* TODO 8.0: needs a ProgressBarTextureSet */
        .setSound(GTSoundEntries.COOLING);
});
