/**
ae2 related tags
 */

ServerEvents.tags("item", (event) => {
    event.remove("c:dusts/ender_pearl", "ae2:ender_dust");
    event.remove("c:dusts/certus_quartz", "ae2:certus_quartz_dust");
    event.remove("c:dusts/fluix", "ae2:fluix_dust");
    event.remove("c:silicon", "ae2:silicon");
    event.add("ae2:growth_acceleratable", "minecraft:budding_amethyst");
    event.add("c:silicon", "gtceu:silicon_plate");
});
