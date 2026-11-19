# The Aether Crucible, and recipes that differ by discipline

The Aether Crucible (`phoenixcore:aether_crucible`, around EV) is the everyday resource-production machine. It took over
the common-ore work of the Dimensional Anchor and the Aetherial Fabricator: still good, not the best, with a slight edge
from its logic. It has its own recipe type, `phoenixcore:aether_crucible`; it no longer runs assembler recipes.

## What it makes

1. **Echoes** (`crucible/echo_overworld`, `echo_nether`, `echo_end`, `echo_moon`): the *lesser* dimension runs of the
   Anchor and the Fabricator, moved here. They give the same ores for the same blazing or voidic drilling fluid, but need
   no drilling kit and no dimension. The *better* runs, which use a miner module, stay in the Anchor and the Fabricator.
   These work for every team.
2. **Common ores by discipline** (`crucible/<discipline>/common_ores`): the ores that discipline's Conflux dimension gives
   plentifully. One recipe per discipline, and each only runs for a team that has chosen that discipline. They cost
   2000 mB distilled water, half an EV machine's power, and five minutes, and give raw ore; the amount of each ore is its
   weight times six.
3. **The controller**: crafted in an assembler from an EV machine hull, two Source Fiber Machine Casings, an EV field
   generator, two EV pumps, nickel, zinc and silver plates (metals the dimensions give), and 288 mB soldering alloy.

The recipes are added when the game loads its recipes, not at data generation, so they will not appear in
`src/generated`. Check them in game (EMI) or in the recipe dump.

## How a recipe can differ by discipline

A recipe carries a **Discipline condition** (`DisciplineCondition`, registered as `phoenixcore:discipline`). It passes when
the machine owner's team has chosen the given discipline in Conflux research: `phoenix`, `sculk`, `void`, `sealed_a` or
`sealed_b`. A machine with no owner, or a team with no discipline yet, runs none of these recipes. EMI shows
"Only for the discipline: X" on the recipe.

This is separate from Conflux's gated recipes (`data/phoenixconflux/conflux/gated_recipes`), which restrict a whole
*recipe type* to a discipline. The condition works per recipe, so one machine can run different recipes for different
disciplines.

## Writing discipline recipes (the system)

All in `net.phoenix.core.common.data.recipe.pft.discipline`, written in Java on top of `PftRecipe`.

**One recipe for one discipline**

```java
DisciplineRecipes.crucible(provider, Discipline.SCULK, "echo_stone")
        .inputFluids("gtceu:distilled_water 1000")
        .itemOutputs("16x minecraft:sculk")
        .duration(400)
        .EUt(GTValues.VA[GTValues.EV] / 2)
        .save();
```

`crucible` fills in the recipe type, the id (`crucible/<discipline>/<name>`) and the condition. For any other machine use
`DisciplineRecipes.recipe(provider, "<recipe type>", Discipline.X, "<name>")`, and for the Crucible with no discipline
`DisciplineRecipes.crucibleAny(provider, "<name>")`. Any `PftRecipe` can also take a condition directly with
`.condition(new DisciplineCondition("sculk"))`.

**The common-ore run for a discipline** is built from the table in `Discipline.java`:

```java
DisciplineRecipes.commonOres(provider, Discipline.VOID, 6) // 6 raw ore for every point of weight
```

To change what a discipline gives, edit its list in `Discipline.java` (`ore("silver", 3)` is silver with weight 3). Ore
names are minerals or metals: the table maps `tin` to raw cassiterite, `zinc` to sphalerite, `lead` to galena and `nickel`
to pentlandite, and uses vanilla raw iron, copper and gold. An ore with no raw item in the pack is left out and logged
(`[PFT] no raw ore item ...`) and does not stop the recipe.

**Adding a discipline** means adding a constant to `Discipline` and its ores; `PftCrucibleRecipes.disciplines` then makes
its recipe. Its id must match the id Conflux research uses.

## The Crucible's own mechanics

- **Aetheric** (any fluid hatch in the structure): recipes that burn a blazing or voidic drilling fluid take 15% less
  time. Nothing else changes.
- **Resonant** (an Aether Catalyst Hatch, plus an attuned catalyst): every recipe takes 30% less time and runs twice in
  parallel while the resonance lasts. It stacks with the Aetheric bonus on drilling-fluid recipes.
- **Attuning**: right-click the Aether Catalyst Hatch holding a catalyst. The hatch has a screen of its own, which opens only
  when it is clicked with a catalyst. It shows a code to crack: guess glyphs, and it answers how many are in the right place and how many
  in the wrong place. Crack it within the tries and the catalyst is eaten and the resonance starts; run out of tries and
  you keep the catalyst and can try again.
- **Catalysts** (`AetherCatalysts.java`, placeholders to tune): Lesser (amethyst shard) is a code of 3 from 4 glyphs,
  8 tries, 5 minutes; Greater (echo shard) 4 from 5, 8 tries, 20 minutes; Perfect (nether star) 5 from 6, 9 tries,
  60 minutes. The resonance only counts down while the Crucible is working.
- Both the Crucible and the catalyst hatch use the standard Phoenix machine screen; the code puzzle is on the hatch's.

## Where the common ores come from

The tables in `Discipline.java` are read off the regions of each dimension in Conflux's
`ProvinceVeinTemplates.java`: the ores that appear in several regions with the higher weights. If the dimensions' ore
generation changes, change the tables to match; they are not read from Conflux automatically.

## Not done yet

- The Anchor's and Fabricator's better recipes were left alone.
- The discipline recipes all share one shape (water in, raw ore out). Give them more individual inputs and outputs in
  `PftCrucibleRecipes.disciplines` or with `DisciplineRecipes.crucible` as the design settles.
