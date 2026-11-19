# Recipe dump: how to run it and read it

`/phoenixrecipes dump` writes every recipe the server has loaded (GregTech machine recipes, plus all vanilla and modded
crafting, smelting and so on) to one CSV, with the voltage tier each recipe is first possible at, the tier its product is
first *needed* at, and what gates it. It is for planning progression: "what can the player make when, and what do they
actually need when?"

Source: [`RecipeDump.java`](../../PhoenixCore/src/main/java/net/phoenix/core/integration/recipe_helper/RecipeDump.java)

## Running it

1. **Use a build that has it.** The `PhoenixCore-0.3.0.jar` currently in `PFT 1.21.1/mods` was built before the command
   existed (it has no `RecipeDump` class). Build and copy a fresh jar first:

   ```bash
   ./gradlew build --offline
   ```

   then copy `build/libs/PhoenixCore-0.3.0.jar` over the one in
   `C:\Users\conno\curseforge\minecraft\Instances\PFT 1.21.1\mods\`.
   (Or run the dev client with `./gradlew runClient`, which always has the current code.)

2. **Load a world** with every mod and datapack/KubeJS script you want counted. The dump reads the server's loaded
   recipes, so it reflects exactly what that world has, including KubeJS changes and research gates.

3. **Run it as an operator** (permission level 2; singleplayer needs cheats on):

   ```
   /phoenixrecipes dump
   ```

4. **Find the file** at `<instance>/phoenix_dumps/recipes-YYYYMMDD-HHMMSS.csv`. For the PFT instance that is
   `C:\Users\conno\curseforge\minecraft\Instances\PFT 1.21.1\phoenix_dumps\`. Each run makes a new timestamped file, so
   you can diff two dumps after changing the pack.

   Chat prints a summary: the recipe count, how many are machine recipes, how many are research-gated, how many are
   possible earlier than needed, and a per-tier count. The same per-tier line goes to `latest.log`.

It takes a moment on a big pack, because it works out the whole recipe graph. Run it once the world has finished
loading.

## The columns

| Column | Meaning |
|---|---|
| `id` | The recipe id. |
| `type` | Recipe type, e.g. `gtceu:assembler`, `minecraft:crafting_shaped`. |
| `kind` | `machine` (a GregTech recipe) or `crafting` (everything else). |
| `possible_tier` | The tier the recipe is first usable at. For a machine recipe this is the voltage tier of its power draw (ULV to MAX). A crafting recipe has none of its own, so it takes the **highest tier its ingredients can first be made at**: you cannot hand-craft a thing before its parts exist. |
| `needed_tier` | The earliest tier at which anything downstream actually asks for this recipe's output. An item is needed when a recipe that consumes it is needed, and so on, until a product nothing else consumes, which is needed at the tier it is made. |
| `slack_tiers` | `needed_tier - possible_tier`. **Positive** means it can be made earlier than it is needed (room to plan: titanium smeltable in early HV but only consumed by EV recipes shows `1`). **Negative** means something asks for it before it can be made (a progression hole). |
| `needed_by` | The recipe or product that sets `needed_tier`. |
| `eut`, `duration_ticks` | Power draw and time of a machine recipe. |
| `inputs`, `outputs` | What the recipe consumes and makes. Fluids are written `fluid:<id>`. |
| `gate_flag` | A Conflux research flag the recipe is hidden or blocked behind, with its discipline scope, e.g. `vd_stable_geometry (only void)`. |
| `gate_unlocked_by` | The research node that grants that flag. |
| `gate_quest` | The Chronicles quest that rewards the same flag, if any. |
| `machine_gated_by` | For machine recipes: what gates the *machine* the recipe type runs in (research that unlocks the multiblock). |

### Turning the dump into tables

```bash
python pft-docs/tools/dump_report.py recipes-<stamp>.csv pft-docs
```

writes three files:

| File | What it answers |
|---|---|
| `materials-by-tier.md` | For each material, the first voltage tier of part that consumes it (steel LV, aluminium MV, stainless HV, titanium HV to EV, tungsten steel EV to IV, iridium IV, naquadah alloy ZPM, neutronium UHV), and the power tier of its cheapest real recipe per form |
| `machines-by-tier.md` | Per recipe type: how many recipes run at each power tier, and what each multiblock controller's crafting recipe asks for |
| `tier-costs.md` | What the key parts (hull, casing, motor, pump, conveyor, robot arm, emitter, sensor, field generator, hatches) ask for at each tier |

**Why "first consumed by a tier-named part" and not a computed tier.** GregTech names parts by tier, so the first
`gtceu:ev_...` part a material goes into is a dependable measure of when a pack needs it. I first tried computing a
real "available at" tier by walking the recipe graph (a recipe waits for its ingredients and for a machine that can run
it). It does not work on this data: raw ores, mob drops and the pack's own raw materials come from the world and are not
the output of any recipe; hand tools and recycling loops (ingot to nugget and back) look like real production; and every
variant produced nonsense such as titanium ingots at ULV. That code was removed.

A tag can stand for hundreds of items; past 40 options an ingredient is not followed further, so a few "needed" tiers
for very generic inputs can read later than they strictly are.

## Using it for planning

Open the CSV in a spreadsheet (or import it as a sheet) and filter:

- **Slack > 0** and sort by `needed_tier`: everything you could pull earlier or deliberately delay. This is the "titanium
  in early HV, needed in EV" list.
- **Slack < 0**: holes where the pack asks for something before it can exist. Fix these first.
- **`gate_flag` not empty**: every research-gated recipe, grouped by flag. Cross-check against
  [the gatable content list](phoenix-suite-gatable-content.md) for flags that nothing is bound to yet.
- **`machine_gated_by` not empty**: recipe types whose whole machine is behind research.
- **`kind = crafting` and a high `possible_tier`**: hand recipes that quietly depend on late machine output.

## Related tools in the same package

- **Recipe Builder screen** (`RecipeBuilderScreen`): build a GT recipe in-game and copy it as KubeJS or Java, or send it to
  the server.
- **Conditions screen**: add research/shield/data conditions to that recipe.
