# PhoenixCore: removing recipes, hiding items in EMI, adding recipes

Everything here is in the PhoenixCore repo, under `src/main/java/net/phoenix/core`. After a change, rebuild Core (and upload it to CurseForge and update the pin if it is for the pack; see `pakku-and-builds.md`).

| I want to… | Where |
| --- | --- |
| Remove a recipe | `common/data/recipe/pft/PftRemovals.java` |
| Swap one ingredient in existing recipes | `PftRemovals.java`, the `RecipeReplacements.RULES` at the end of `apply()` |
| Hide an item or a recipe category in EMI | `integration/emi/PhoenixEmiPlugin.java` |
| Add a recipe | `common/data/recipe/pft/` (one file per area) |
| Add a new item or block | `common/data/item/PhoenixItems.java`, `common/block/PhoenixBlocks.java` |

---

## 1. Removing recipes: `PftRemovals.java`

Each list matches recipes a different way. Add a line to the one that fits. Matching recipes are removed from the game itself, so EMI stops showing them too.

| List | What it matches | Example |
| --- | --- | --- |
| `IDS` | One exact recipe id | `"gtceu:shapeless/blaze_rod_to_powder"` |
| `OUTPUTS` | Every recipe that **makes** this item | `"extendedae:circuit_cutter"` |
| `OUTPUTS_AND_INPUTS` | Every recipe that makes it **or uses it** | `"ae2:quartz_slab"` |
| `TYPES` | A whole recipe type | `"ae2:inscriber"` |
| `MODS` | Every recipe of a mod (the namespace) | `"advancedperipherals"` |
| `ID_REGEX` | Recipe ids by pattern | `"^thermal:parts/[a-z_]+_gear$"` |
| `OUTPUT_REGEX` | Output item ids by pattern | `"^utilitarian:(magnet\|well_behaved_dropper)$"` |
| `INPUT_REGEX` | Input item ids by pattern | `"^sophisticatedstorage:.*copper.*tier_upgrade$"` |

Finding a recipe's id: hover the recipe in EMI with advanced tooltips on (F3+H), or search `logs/latest.log` or the datapack. GregTech machine recipes have ids like `gtceu:assembler/...`; crafting recipes like `minecraft:...` or `gtceu:shaped/...`.

To **replace** a recipe: remove it here (usually by id or by output) and write your own (section 3). If your new recipe keeps the same id as the base one, the base one still has to be removed first, or give yours a new id.

### Swapping an ingredient instead

At the end of `apply()` there are rules of this shape:

```java
RecipeReplacements.RULES.add(new RecipeReplacements.Rule(
        modOrNull,        // only recipes of this mod, or null for any
        idPatternOrNull,  // only recipe ids matching this regex, or null for any
        outputOrNull,     // only recipes that make this item, or null for any
        "gtceu:iron_rod", // the ingredient to replace
        "phoenixcore:aurum_steel_rod")); // what to put there instead
```

This keeps a recipe and changes one of its inputs. The existing rules (wrought iron tools in the first Ars book, europium frame, the ZPM casing and others) are examples.

---

## 2. Hiding things in EMI: `PhoenixEmiPlugin.java`

- **Items:** `HIDDEN_ITEMS` is a list of regex patterns matched against item ids. Add one:
  ```java
  java.util.regex.Pattern.compile("^modid:item_name$"),
  ```
  This only **hides the item in EMI**. The item still exists and its recipes still work. To get rid of an item properly, also remove its recipes (section 1).
- **Whole recipe categories:** add the category id to `HIDDEN_CATEGORIES`, for example `"ae2:certus_growth"`.

Recipes removed in `PftRemovals` never reach EMI, so you do not need to hide them again.

---

## 3. Adding recipes: `common/data/recipe/pft/`

There is a file per area: `PftHvEvRecipes`, `PftIvRecipes`, `PftSteamAgeRecipes`, `PftSteelAndBronzeRecipes`, `PftAe2Recipes`, `PftGreenhouseRecipes`, `PftMachineRecipes`, `PftSmeltingRecipes` and more. Add to the one that fits, or create a new file and call its `init(provider)` from `PftGtRecipes.java`.

### A GregTech machine recipe

```java
PftRecipe.gt(provider, "assembler", "my_recipe_id")
        .itemInputs("4x gtceu:steel_plate", "gtceu:lv_machine_hull")
        .inputFluids("gtceu:lubricant 100")
        .itemOutputs("phoenixcore:my_item")
        .duration(200)
        .EUt(32)
        .save();
```

- The first string is the machine's recipe type (`assembler`, `macerator`, `centrifuge`, `large_chemical_reactor`, `alloy_blast_smelter`, `assembly_line` and so on).
- The second is the recipe id.
- Items are `"<count>x <id>"`; `#` in front of an id means an item tag, such as `"#gtceu:circuits/mv"`. Fluids are `"<id> <millibuckets>"`.
- Other builder calls you will see used: `.circuit(n)`, `.chancedOutput("item", 8500)`, `.outputFluids(...)`, `.notConsumable(...)`, `.blastFurnaceTemp(...)`, `.stationResearch(...)`.
- `GTValues.VA[GTValues.EV]` gives the voltage for `EUt`.

### A crafting table recipe

```java
PftCrafting.shaped(provider, "my_item_pft", "phoenixcore:my_item",
        new String[] { "SSS", "S S", "SSS" },
        "S", "gtceu:steel_plate");

PftCrafting.shapeless(provider, "my_dust_pft", "2x gtceu:steel_dust",
        "1x minecraft:coal", "gtceu:iron_dust");
```

A shaped recipe takes the output, the pattern rows, then pairs of key letter and ingredient. A shapeless one takes the output and the ingredients.

### Furnace and similar

`PftSmeltingRecipes.java`.

### GregTech ids that changed in GT8

Some ids you may remember no longer exist. Examples we already had to fix: oil is `light_oil`, `heavy_oil`, `raw_oil`; plutonium and uranium are split into isotopes (`plutonium_239`, `uranium_238`, `uranium_235`); long rods are `long_<material>_rod`; sugar cane is `minecraft:sugar_cane`; coke is the tag `#c:gems/coke`. A wrong id does not crash: the recipe is skipped, which is how you find it (below).

---

## 4. New items and blocks

- Items: `common/data/item/PhoenixItems.java`.
- Blocks: `common/block/PhoenixBlocks.java`.
- Fission rods, coolers, moderators and blankets: `common/fission/PftFissionComponents.java`.
- After adding one, run `gradlew runData` in the Core repo to generate its model, blockstate and language entries into `src/generated/resources`, and commit those files. (`runData` also regenerates other generated files; check the diff for anything unexpected.)

---

## 5. Checking your work

1. Build Core and start the game or a server (see `pakku-and-builds.md`, section 7, for a server test).
2. Search `logs/latest.log` for:
   - `skipped recipe` and `skipped crafting recipe`: a recipe of ours was dropped because an ingredient or result does not exist. Each is a typo or a mod that is not in the pack;
   - `no recipe type`: a wrong machine type name in `PftRecipe.gt`.
3. Look the recipe up in EMI. A removed recipe should be gone; a new one should show with its ingredients.
