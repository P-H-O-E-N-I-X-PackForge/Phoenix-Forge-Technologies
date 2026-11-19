/**
Greenhouse recipe type
 */

GTCEuStartupEvents.registry("gtceu:recipe_type", (event) => {
    event
        .create("greenhouse")
        .category("test")
        .setEUIO("in")
        .setMaxIOSize(3, 4, 1, 0)
        .setItemSlotsOverlay(IO.IN, 0, 2, GTGuiTextures.BOX_OVERLAY)
        .setProgressBar(GTGuiTextures.PROGRESS_BAR_BATH) /* TODO 8.0: needs a ProgressBarTextureSet */
        .setSound(GTSoundEntries.COOLING);
});
