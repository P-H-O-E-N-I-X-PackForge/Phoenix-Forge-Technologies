# Conflux: how to build (and rebuild) research from scratch

This is the full reference for Conflux research on PFT 1.21.1: where the files go, every field, what each thing does when a player uses it, and everything outside the research trees that points at them. Mod versions this was written against: Conflux 0.2.4, Core 0.8.x, Continuum 0.2.5.

**Right now no research tree ships.** The default trees were removed from Conflux (`data/phoenixconflux/conflux/research/`) and from Core (`data/phoenix_continuum/conflux/research/continuum.json`). Everything below is what you need to write them again. [Section 14](#14-what-still-points-at-the-old-trees) lists the things that were pointing at the old node and flag ids, so you know what to re-point.

Contents

1. [The mental model](#1-the-mental-model)
2. [Where files live, load order and reloading](#2-where-files-live-load-order-and-reloading)
3. [Three ways to edit](#3-three-ways-to-edit)
4. [Tree file reference](#4-tree-file-reference)
5. [Node reference](#5-node-reference)
6. [Costs and where the data comes from](#6-costs-and-where-the-data-comes-from)
7. [Unlocks](#7-unlocks)
8. [Flags](#8-flags)
9. [Disciplines](#9-disciplines)
10. [Gating things with research](#10-gating-things-with-research) (10.5 is the list of everything gateable)
11. [The discipline worlds: stages, themes, spawns, signatures, hooks](#11-the-discipline-worlds-stages-themes-spawns-signatures-hooks)
12. [Quests (Chronicles)](#12-quests-chronicles)
13. [Space (Continuum)](#13-space-continuum)
14. [What still points at the old trees](#14-what-still-points-at-the-old-trees)
15. [Commands, testing and validation](#15-commands-testing-and-validation)
16. [Java API and events](#16-java-api-and-events)
17. [A suggested order for rebuilding](#17-a-suggested-order-for-rebuilding)

---

## 1. The mental model

- A **tree** is one JSON file: a title, a group for the sidebar, some rules about who sees it, and a list of **nodes**.
- A **node** is one thing a team can research. It has a cost, prerequisites and a list of **unlocks**.
- Research belongs to a **team** (the player's team if a team mod is present, otherwise the player). Progress is stored in the world (`WorldResearchData`) and synced to the team's clients.
- An unlock does one of a handful of things (section 7). The important one is the **flag**: a plain string stored on the team. Flags are the glue. Recipes, features, quests, world stages, space missions and other mods all ask "does this team have flag X?".
- A **discipline** is just a string id on a tree (`"discipline": "phoenix"`). There is no separate registry. A team picks one at the Research Terminal's discipline picker and *commits* by researching that tree's commitment node.
- Currency is **data** of five types (material, biological, energetic, computational, arcane). Nodes cost data. Machines produce it.

Everything is server-authoritative. Clients only get a copy of the trees and the team's progress to draw the terminal.

---

## 2. Where files live, load order and reloading

Research trees come from three places. Later ones win, tree by tree, by id.

| Order | Source | Path |
| --- | --- | --- |
| 1 | Datapacks and mod jars | `data/<namespace>/conflux/research/<path>.json` |
| 2 | The old per-world edit folder (still read, never written) | `<world>/conflux_edits/<namespace>/<path>.json` |
| 3 | **The config folder** (what the editor writes, and what you write by hand) | `config/phoenix_conflux/research/<namespace>/<path>.json` |

- A tree's **id** is `<namespace>:<path>` taken from the file. `data/phoenixconflux/conflux/research/sculk/main.json` is the tree `phoenixconflux:sculk/main`. Sub folders are fine.
- A file in the config folder with the same id **replaces** the datapack tree. A new id **adds** one.
- An empty file named `<path>.deleted` next to where the tree would be **removes** a tree that a datapack or jar provides. Deleting a tree in the editor writes this marker, which is how default trees are removed without touching the mod. Delete the marker to bring the tree back.
- The config folder is part of the pack. Pack-side research needs no mod update.

Reloading: trees load on a normal datapack reload. `/conflux research reload` just runs `/reload`. The terminal applies an edit immediately without a reload and sends it to every online player.

Dev convenience: when the server's run folder sits next to a project that has `src/main/resources/data/<namespace>/conflux/research/`, the editor also writes the tree there. That is how edits made in a dev instance land in the repo.

Other data folders Conflux reads (all normal datapack reloads):

| Folder (`data/<ns>/…`) | What it is | Section |
| --- | --- | --- |
| `conflux/research/` | Trees | 4 to 7 |
| `conflux/gated_recipes/` | Recipe restrictions | 10 |
| `conflux/signatures/` | Discipline meters | 11 |
| `conflux/themes/<discipline>.json` | Biome, sky and colour stages of a discipline world | 11 |
| `conflux/spawns/` | Mobs for a discipline world | 11 |
| `conflux_hooks/` | World event rules | 11 |
| `conflux/sculk/` | Sculk specific world data | 11 |

---

## 3. Three ways to edit

**In the Research Terminal (the canvas).** Open any Research Terminal (or `/conflux view`) as an op (permission level 2). Everything is done in place, and every change is saved at once to `config/phoenix_conflux/research/` and sent to all players. There is no separate editor.

- **New chapter (tree):** right-click in the sidebar and choose **+ New chapter**, or right-click the canvas and choose **+ New chapter…**. With no trees loaded, right-click anywhere on the empty canvas. It opens a full screen with collapsible sections: **Basics** (title, category, namespace, order, description), **Discipline** (main tree of discipline = `discipline`, only for discipline = `requires_discipline`), **What opens it** (`requires_milestones`, `milestone_hint`) and **Leaving the discipline** (`switch_cost`, one box per data type). Closing the screen saves an existing chapter; **Discard changes** throws the edits away. A new chapter starts with one start node.
- **New category:** right-click the sidebar, **+ New category…**. Categories are the `group` and can be nested with `/`. Rename and delete a category from its sidebar row.
- **Edit or delete a chapter:** right-click its sidebar row (**Edit chapter…**, **Delete chapter…**) or right-click the canvas (**Edit chapter…**).
- **Check a chapter:** **Check chapter…** from either menu lists the validation errors and warnings below.
- **Copy chapter JSON:** from either menu; puts the whole tree on your clipboard.
- **Add a node:** right-click empty canvas, **+ New node here**. Right-click a node for **Edit…**, Duplicate, Copy, **Link / unlink to…**, **Make a start node** and Delete. Paste with Ctrl+V, undo and redo with Ctrl+Z and Ctrl+Y, **Auto-arrange tree** from the canvas menu.
- **Move a node:** hold Shift and drag it (or middle-drag).
- **Edit a node:** **Edit…** opens tabs for Basic Info (title, lore, hint, icon, hidden, commitment, exclusion group, milestone, required flags), Cost, Unlocks, Position & Links (prerequisites, any-of prerequisites) and a Raw JSON preview.

The old separate editor (`/conflux editor`, `/confluxeditor`) has been removed. Everything it did is in the terminal, plus the tree fields it never had.

**By hand.** Write the JSON into `config/phoenix_conflux/research/<namespace>/<path>.json`, then `/conflux research reload`.

**Export first.** `/conflux research export` writes every tree currently loaded to the config folder, so you can edit them as files. Use it to start from whatever is loaded.

All three produce the same files. Pick one and be consistent: saving from the terminal rewrites the whole file, so hand-formatting is lost.

Validation (what **Check chapter…** reports, and what to check yourself):

- Errors: two nodes with the same id; a prerequisite that is not in this tree; a node that needs itself; every node has a prerequisite so nothing can be started; a loop of prerequisites.
- Warnings: no nodes; a node with no title; a node that costs nothing and unlocks nothing; an unknown unlock type; two nodes on the same canvas position; an exclusion group with a single member.

Note: validation looks at one tree at a time. A prerequisite in another tree is reported as "not in this tree", but the game itself looks nodes up across all trees. Prefer keeping prerequisites inside the tree so the check stays quiet.

---

## 4. Tree file reference

```json
{
  "title": "Kindling",
  "description": "Markdown **works** here.",
  "group": "Basics",
  "order": 0,
  "discipline": "phoenix",
  "requires_discipline": "phoenix",
  "requires_milestones": ["phoenix_committed", "sculk_committed"],
  "milestone_hint": "Commit to the Phoenix or the Sculk first.",
  "switch_cost": { "energetic": 50000, "material": 25000 },
  "nodes": [ ... ]
}
```

| Field | Type | Meaning |
| --- | --- | --- |
| `title` | string | Shown in the sidebar and the card in the corner of the canvas. Defaults to the file name. |
| `description` | string (markdown) | The tree's blurb. |
| `group` | string | The sidebar heading. See below. Default `Research`, or `Discipline` if the tree has a `discipline` and no group. |
| `order` | int | Sort position inside its group (lowest first). Ties sort by title. Default 0. |
| `discipline` | string | Marks this as **that discipline's main tree**. It is what the discipline picker looks for, and researching its nodes puts a team in that discipline (section 9). Leave it off for ordinary trees. |
| `requires_discipline` | string | Only teams that chose this discipline can research this tree. See "who sees a tree" below. |
| `requires_milestones` | string list | The tree is open once the team holds **any one** of these milestones (section 9). Until then it is closed, and a discipline whose main tree is closed cannot be entered. |
| `milestone_hint` | string | Text shown for a closed tree or discipline. |
| `switch_cost` | data cost map | What leaving this discipline costs. Only meaningful on a discipline's main tree. Committed teams pay ten times this. See section 9. |
| `nodes` | list | The nodes (section 5). |

**The sidebar and groups.** The sidebar files trees under a heading, the `group`. Headings appear in a fixed order (below), any others after them in the order first seen. A group can be nested with `/`, such as `Tiers/Electric`. Each row shows how many nodes are researched and a green dot when something can be researched now.

A heading outside this list sorts after these. To put a new heading in a fixed place, add it to the list in `ResearchTerminalScreen.sideRows` (it currently reads `Basics, Foundations, Discipline, Tiers, Dispensations, Chronicle, Space`).

**Who sees a tree.**

- A team with no discipline chosen sees **every tree** of every discipline. They can read all of it, but they can only research a node in a tree whose `requires_discipline` matches their discipline, or has none. Nodes of other disciplines' trees show as not researchable.
- A team that has chosen a discipline sees: trees with no `discipline` and no `requires_discipline` (shared trees), its own discipline's main tree, and trees whose `requires_discipline` is its own. Every other discipline's main tree, and trees whose `requires_discipline` names another discipline, are hidden.
- Researching also checks `requires_discipline` and `requires_milestones` on the server, so hiding is not the only protection.

---

## 5. Node reference

```json
{
  "id": "mypack:ember_awakening",
  "title": "Ember Awakening",
  "lore": "Markdown lore shown in the node viewer.",
  "hint": "Shown to a player who can see the node but cannot read it yet.",
  "icon": "minecraft:blaze_powder",
  "position": [0, 0],
  "prerequisites": ["mypack:other_node"],
  "prerequisites_any": ["mypack:a", "mypack:b"],
  "exclusion_group": "path_choice",
  "requires_flags": ["sig:ember:2"],
  "hidden": false,
  "commitment": false,
  "milestone": "phoenix_committed",
  "cost": { "energetic": 500, "material": 200 },
  "unlocks": [
    { "type": "flag", "value": "px_awakened" },
    { "type": "item", "value": "minecraft:diamond*4" }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `id` | Required. A resource location, unique across **all** trees (not just this one). The namespace is free: `phoenixcore:`, `mypack:`, anything. Other systems refer to nodes by this id. |
| `title` | Display name. Defaults to the id path. |
| `lore` | Markdown, rendered by the Phoenix Wiki renderer (headings, bold, lists, callouts, tables, item icons). |
| `hint` | Shown for a visible but unreadable node. |
| `icon` | An item id drawn on the node. Default `minecraft:book`. |
| `position` | `[x, y]` grid coordinates on the canvas. Whole numbers. Keep nodes on separate cells. |
| `prerequisites` | Node ids that must **all** be researched first. |
| `prerequisites_any` | Node ids where **at least one** must be researched first. Can be combined with `prerequisites`. |
| `exclusion_group` | A name. Researching one node locks out **every other node** in any tree that shares the name, for that team. Locked-out nodes can never be researched. Use it for either/or choices. |
| `requires_flags` | Flags the team must already hold before this can be researched. Checked when research is attempted. Works with any flag (section 8), including signature levels like `sig:ember:2`. Researching is not undone if a flag is lost later. |
| `hidden` | If true the node is invisible until its prerequisites are met. Search, Ready and the canvas skip it. |
| `commitment` | If true, researching it **commits** the team to the tree's discipline (section 9). Only has an effect in a tree that has a `discipline`. |
| `milestone` | A name. Researching the node gives the team the milestone `ms:<name>`, which can open other trees or disciplines (`requires_milestones`). |
| `cost` | Data cost map (section 6). Omit for free. |
| `unlocks` | List of `{ "type", "value" }` (section 7). |

A node is **researchable** when: it is not already researched, not locked out, every `prerequisites` node is researched, at least one `prerequisites_any` node is researched (if any are listed), every `requires_flags` flag is held, the tree is open to the team (`requires_discipline`, `requires_milestones`), and the team can afford the cost. Costs are paid from the team's data pool, all or nothing.

---

## 6. Costs and where the data comes from

Cost keys: `material`, `biological`, `energetic`, `computational`, `arcane`. Values are whole numbers. `arcane` is only offered in the editor and the terminal (and produced by the Resonance Web) when Ars Nouveau is installed.

The team's data is a pool kept with the Research Terminal (`ConfluxDataStore`). It is filled by Conflux machines depositing into data hatches, such as the Harmonic Lens and the Resonance Web multiblocks. Reading and spending always happens through the team pool, not the individual terminal block.

For testing, `/conflux dev data <type> <amount>` adds to your team's pool.

Rough scale in the old trees: starter nodes cost 50 to 500 of one type, discipline main nodes a few thousand, chronicles tens of thousands, `switch_cost` 50 000 and more. Use your own numbers; nothing in code depends on them.

---

## 7. Unlocks

Each entry in a node's `unlocks` is `{ "type": "...", "value": "..." }`. Unknown types are ignored (the editor warns), so a typo cannot break a tree's load.

| Type | `value` | When researched | Also |
| --- | --- | --- | --- |
| `flag` | any string | Adds the flag to the team. | Removed again if the team abandons the discipline of that tree. |
| `recipe` | a recipe id | Adds the flag `recipe:<id>`. Recipes named by any node's `recipe` unlock are **closed to every team** until a node granting them is researched. | Same removal on abandon. |
| `recipe_tag` | a tag string | Nothing stored. It is a name that code can ask about with `hasRecipeTag(team, tag)`: true if any researched node has that unlock. | Used by other mods and scripts. |
| `multiblock` | a machine id (e.g. `gtceu:large_chemical_reactor`) | Lets the team **form** that multiblock. A machine named by any node's `multiblock` unlock cannot be formed by anyone until some node granting it is researched. | Removed on abandon. |
| `world_stage` | a stage name | Advances the team's discipline world to that stage (section 11): biome palette, colours, etc. | Not removed on abandon. |
| `item` | an item as a command writes it, with optional `*count` | Handed to the researching player (dropped at their feet if the inventory is full). Shown with its enchantments and components in the viewer before claiming. | Researching through "Research All" pays the same. |
| `archive` | a Phoenix Archive entry id | Unlocks that archive entry for the player, and shows a "Read lore" button. | Needs Phoenix Archive. |

`item` examples: `minecraft:diamond*4`, `minecraft:diamond_sword[minecraft:enchantments={levels:{"minecraft:sharpness":5}}]*1`.

The viewer lists the recipes a `flag` unlock opens (read from the gated recipe rules that need that flag), the machines a `multiblock` unlock allows, and what the node leads to.

---

## 8. Flags

Flags are strings. A team's flags come from:

- **Node unlocks** of type `flag` (and `recipe:<id>` from `recipe`).
- **Milestones**: `ms:<name>` from a node with `milestone`.
- **Signature levels**: `sig:<meter>:<level>` (section 11). Computed from the meter, not stored, so they disappear if the meter falls.
- **Quests and hooks**: Chronicles rewards, hook rules and the API can grant flags (`ConfluxApi.grantFlag`).

Flags are read in many places:

- `requires_flags` on a node.
- `flag` on a gated recipe rule (section 10).
- Gate expressions: `conflux:flag/<name>` (section 10).
- Chronicles conditions: `conflux:flag:<name>` (section 12).
- Continuum body gates and mission gates (section 13).
- Other mods through `ConfluxApi.hasFlag`.

Naming: pick a convention and keep it, for example `<discipline-prefix>_<thing>` (`px_awakened`) for discipline flags and `space_<thing>` for space. There are no reserved names except the prefixes `ms:`, `sig:` and `recipe:`.

---

## 9. Disciplines

**What a discipline is.** A string id. It exists because some tree has `"discipline": "<id>"`. The discipline picker needs that tree to exist to let a team choose it.

**Choosing and committing.**

1. At the picker (`/conflux discipline`, or the Research Terminal) a team chooses a discipline. This only succeeds if a tree with that `discipline` exists, the team has not committed, and the tree is open (`requires_milestones` met).
2. Researching **any node** in a discipline's main tree also puts a team with no discipline into it.
3. Researching a node with `"commitment": true` in that tree **commits** the team. Committed teams are bound to it until they pay to leave.

**Leaving.** Abandoning a discipline costs the main tree's `switch_cost`:

- A team that has researched nothing pays nothing.
- A team that chose but has not committed pays `switch_cost`.
- A committed team pays **ten times** `switch_cost`.

Abandoning removes the team's researched nodes of that discipline's **main tree only**, un-locks its exclusions, and removes the `flag`, `recipe` and `multiblock` unlocks those nodes gave. Other trees, items already handed out, world stages and milestones are kept. The first discipline a team ever abandons is remembered for the ending.

**Milestones and sealed paths.** A milestone is `ms:<name>`, given by researching a node that has `"milestone": "<name>"`. A tree with `requires_milestones` is closed until the team holds **any** of the listed milestones. A discipline whose main tree is closed cannot be entered. This is how the sealed disciplines were hidden behind committing to another path. The terminal shows `milestone_hint` for a closed one.

**Hard-coded: the picker cards.** The picker's cards (title, lore, colours, and a `sealed` look) are **written in code**, in `DisciplinePickerScreen.CARDS`, for exactly five ids: `phoenix`, `sculk`, `void`, `sealed_a`, `sealed_b`. A card with no matching `discipline` tree is shown but cannot be chosen. Practical rules:

- To rebuild the five existing paths, use those five ids as the `discipline` values.
- To add a **new** discipline id you need a code change: a new card, and for the world a theme, spawns, a dimension and so on (section 11). The research side alone works with any id, but a team could only pick it by being given it another way, such as the API.

**What else keys off the discipline id.** Gated recipe rules (`only_disciplines`, `except_disciplines`), signature meters (`discipline`), themes and spawns (file name or `discipline` field), hook conditions (`discipline`), gate expressions `conflux:discipline` and `conflux:discipline/<id>`, `conflux:core/<id>`, the Continuum `disciplines/` affinities, the discipline dimensions (`conflux/<id>`), and the ending.

`conflux:core/<id>` means "has researched that discipline's commitment node".

---

## 10. Gating things with research

There are four mechanisms. Use whichever fits.

### 10.1 Recipe restrictions: `data/<ns>/conflux/gated_recipes/<name>.json`

A rule attaches a research condition to recipes.

```json
{
  "flag": "px_contained_reactions",
  "only_disciplines": ["phoenix"],
  "except_disciplines": [],
  "recipe_types": [ { "type": "gtceu:chemical_reactor", "min_tier": "hv" } ],
  "recipe_ids": [],
  "output_items": [],
  "output_tags": [],
  "crafting": false
}
```

- **What it matches:** `recipe_ids` (exact recipe ids), `recipe_types` (a machine recipe type from a minimum voltage tier up, such as `hv`), `output_items`, `output_tags` (item tags). Machine recipes are matched by type or id. Crafting-table recipes are only reached when `"crafting": true`, and then by `recipe_ids`, `output_items` or `output_tags`. Furnaces, stonecutters and similar are not covered.
- **`flag`:** the research flag that opens the recipe. With no flag the recipe is simply closed to whoever is in scope.
- **Scope:** `only_disciplines` limits the rule to those disciplines; `except_disciplines` exempts them. With neither, it applies to every team. A team with no discipline is outside an `only_disciplines` rule.
- A recipe a rule closes **for good** (no flag) is hidden from EMI for that team. One that only waits for research stays visible with its requirement.
- The check uses the nearest player within 24 blocks of the machine.
- To give each discipline a different recipe for the same result, write one recipe per discipline and close each with `except_disciplines` or `only_disciplines` and no flag.

Which node opens it: any node with `{"type":"flag","value":"<the flag>"}`, or a quest reward, or the API.

### 10.2 `recipe` and `multiblock` unlocks

Section 7: a recipe or machine named by a node's unlock is closed until researched. Simplest way to gate a single recipe or a single multiblock without writing a rule file.

### 10.3 Feature gates: `config/phoenix_gates.json`

Provided by Phoenix Wiki's gate system and used by Excavate, Essentials and Continuum. A binding opens a feature when **any** of its `anyOf` expressions is open:

```json
{ "bindings": [
  { "feature": "excavate:vein_mining", "anyOf": ["conflux:node/phoenixcore:px_core"] },
  { "feature": "essentials:teleport", "scope": "phoenixconflux:conflux/void", "anyOf": ["conflux:core/void"] }
] }
```

Expression syntax: `a | b` (either), `a & b` (both), `!a`, parentheses. A feature with no binding is open to everyone.

Conflux terms:

| Expression | True when the player's team… |
| --- | --- |
| `conflux:node/<node id>` | has researched that node |
| `conflux:flag/<flag>` | has that flag |
| `conflux:discipline` | has a discipline |
| `conflux:discipline/<id>` | is in that discipline |
| `conflux:core/<id>` | has researched that discipline's commitment node |

`!conflux:discipline` means "has not chosen yet".

See `progression-cookbook.md` for ready examples of Excavate tiers (`config/phoenix_excavate_gates.json`), Essentials kits and teleports, and Continuum missions.

### 10.4 Per-player feature tiers

Excavate and Essentials each read their own tier file (`phoenix_excavate_gates.json`, Essentials gate rules). They take the same expressions, so they key off nodes and flags the same way.

### 10.5 Everything that can be gated, in one place

Every row can be opened by a node, a flag, a discipline or a committed discipline, using the same expressions (section 10.3). Where a row says "bindings", it means `config/phoenix_gates.json`. `scope` on a binding is a dimension id unless the row says otherwise.

| What | How you gate it | Ids / format |
| --- | --- | --- |
| **Recipes** (machine and crafting table) | Gated recipe rules (10.1), or a `recipe` unlock (section 7) | Rule files in `conflux/gated_recipes/` |
| **Multiblock machines** | `multiblock` unlock on a node (section 7). A machine named by any node is closed until researched | Machine id, e.g. `gtceu:large_chemical_reactor` |
| **A single item's use, interaction or breaking** | Core's use gates: `data/<ns>/phoenix/use_gates/*.json` | `{ "gate": "<expression>", "items": [ids or #tags], "blocks": [ids or #tags], "actions": ["use","interact","break"], "message": "..." }` |
| **Excavate** (vein mining) | Bindings | `excavate:vein_mining`, `vein_placing`, `vein_harvesting`, `vein_tool_use`, `vein_replacing`, `vein_planting`. Per-player settings by tier in `config/phoenix_excavate_gates.json` |
| **Essentials** | Bindings; single warps and kits in `config/phoenix_essentials/gate_rules.json` | `essentials:teleport`, `essentials:kits`, `essentials:social`. gate_rules: `{ "warps": { "name": "<expr>" }, "kits": { "name": "<expr>" } }` |
| **Continuum space** | Bindings, `scope` may also be a body or system id (section 13) | `continuum:map`, `missions`, `swarms`, `travel`, `anomalies`, `black_hole`, `survey`, `extract`, `outpost`, `station`, `rescue`, `shell` |
| **Continuum bodies** | `gate` and `visibility` in the body files (section 13) | Research node ids |
| **Tesla suite abilities** | Bindings | `tesla:discharge`, `tesla:lore_scan`, `tesla:suite_menu`, `tesla:tesla_mode` |
| **Guilds** | Bindings | `guilds:create`, `home`, `alliances`, `chat`, `wiki` |
| **Domains (claims)** | Bindings | `domains:claiming`, `domains:chunkloading`, `domains:claim_flags` |
| **Chronicles (quests)** | Bindings | `chronicles:claim_rewards`, `submit_tasks`, `emergency_items`, `auto_claim`, and a single quest as `chronicles:quest/<quest id>` |
| **Shop entries** | `/phoenixshop require "<entry name>" <expression>` (op). Empty expression opens it again | Any expression |
| **Solaris map features** | Solaris's own system: its server config `progressionGates` and `/solaris gate grant|revoke|check`, and `/solaris feature set|get`. Conflux can set it up for you with `gateMapFeatures: true` in `config/phoenixconflux.yaml` (underground map, globe view and mob display need the discipline's commitment node) | Features: `globe_view`, `shape_planner`, `png_export`, `web_export`, `guild_share`, `fullscreen_map`, `show_coordinates`, `waypoints`, `minimap`, `world_map`, `underground_map`, `settings_menu`, `goto_coordinate`, `theme_select`, `wiki`, `hillshading`, `vignette`, `black_and_white`, `chunk_grid`, `show_mobs` |
| **World stages of the discipline dimension** | `world_stage` unlock (section 11) | Stage names from the theme |
| **Discipline entry** | `requires_milestones` on the main tree (section 9) | Milestones |
| **Research itself** | `requires_flags`, `prerequisites`, `exclusion_group` on a node; `requires_discipline` / `requires_milestones` on a tree | Sections 4 and 5 |

For the full inventory of PhoenixCore's own multiblocks, machines, items and hatches that you might gate, see `pft-docs/phoenix-suite-gatable-content.md`. Gating machines and items by research is done with `multiblock` and `recipe` unlocks, or with a gated recipe rule on the item they make.

If a feature has no binding it is open to everyone. When it has bindings it is open if **any** of them is open, so a second binding on the same feature adds a way in, it does not tighten the first. The exception is the Continuum mission kinds, where a body or system scope is a lock on top of the general rule (section 13).

---

## 11. The discipline worlds: stages, themes, spawns, signatures, hooks

Each discipline has its own dimension (`phoenixconflux:conflux/<discipline>`). Research reaches into it through **world stages**.

### World stages

A `world_stage` unlock (section 7) advances the discipline world for the team that researched it. A **theme** file lists what each stage looks like.

`data/<ns>/conflux/themes/<discipline>.json`:

- `display_name`
- `biome_palette.stages`: a list of `{ "stage": "<name>", "biomes": [ ... ] }`. `initial` is the starting stage. Later entries are the names your `world_stage` unlocks use. `default_biomes` maps biome roles to biomes.
- `structures`: texture overrides and particle density.
- `skybox`: `sky_color`, `fog_color`, `fog_density`, `render_mode`.
- `color_progression`: a list of `{ "milestone": "<stage>", "grass_color", "water_color", "foliage_color" }`, one per stage.
- `gt_veins`: `common_veins`, `rare_veins`, `density` (GregTech vein names for that dimension).

The stage names used by the old themes were `initial`, `thermal_recursion`, `molten_path`, `solar_recursion`, `catalyst_infusion`, `extinction_protocol`, `stellar_ascendance`, `sculk_resonance`, `echo_chamber`, `warden_presence`, `bio_collapse`, `void_convergence`, `dimensional_fracture`, `dimensional_rift`, `reality_instability`, `desolation`. A `world_stage` value that no theme lists does nothing visible.

### Spawns: `data/<ns>/conflux/spawns/<discipline>.json`

```json
{ "discipline": "phoenix",
  "spawns": [ { "entity": "phoenixcore:teto_slime", "weight": 4, "cap": 4, "placement": "ground" } ] }
```

`placement` is `ground` or `air`. Global spawn settings (enabled, interval, chance, count radius) are in `config/phoenixconflux.yaml`.

### Signature meters: `data/<ns>/conflux/signatures/<id>.json`

A per-team number with a ceiling and named levels, shown as a bar in the sidebar.

```json
{ "discipline": "phoenix", "title": "Ember", "description": "...", "color": "FF7A2E",
  "icon": "minecraft:blaze_powder", "max": 1000, "start": 100,
  "gain_per_minute": 0, "decay_per_minute": 3,
  "levels": [ { "at": 0, "name": "Cold" }, { "at": 100, "name": "Kindled" }, { "at": 350, "name": "Blazing" } ] }
```

Every level reached is a flag `sig:<id>:<level>` (so `sig:ember:2` is true at level 2 or above), usable in `requires_flags`, recipe rules and gate expressions. The meter moves by the difference of gain and decay, counted from game time, so time away counts (up to a day). Things move it from code (`Signatures.add/set/level`) or a registered mechanic. `/conflux dev signature show` and `... <id> add|set <n>` for testing. The three shipped meters are `ember`, `loop` and `patience`.

### Hook rules: `data/<ns>/conflux_hooks/<name>.json`

React to things happening in the discipline worlds.

```json
{ "enabled": true,
  "on": "region_entered",
  "conditions": { "discipline": "sculk", "region": "sculk_marsh" },
  "once": "team",
  "cooldown_ticks": 0,
  "actions": [
    { "type": "message", "value": "The ground here is soft, and it remembers your steps." },
    { "type": "flag", "value": "sculk_marsh_found" },
    { "type": "archive", "value": "sculk_marsh" }
  ] }
```

- `on`: one event name or a list, or `*` for all. Events: `discipline_entered`, `discipline_left`, `region_entered` (data `region`), `void_edge` (data `margin`), `familiarity_up` (data `level`, `chunk_x`, …), `landform_discovered`.
- `conditions`: `discipline`, `dimension`, `y_min`, `y_max`, and for any other key the event's data must equal it; `min_<key>` / `max_<key>` compare numbers.
- `once`: `player`, `team` or never (default). `cooldown_ticks`: a per-player cooldown.
- `actions`: `flag`, `unlock` (a node id, free), `archive`, `chronicles` (fires a Chronicles trigger with `data`), `command` (`"as": "player"` with permission 2, or `"server"`), `message`, `event` (fires another hook event). Placeholders in values: `{player}`, `{x}`, `{y}`, `{z}`.
- Chained events stop after three levels. `/conflux world fire <type>` triggers one for testing and `/conflux world rules` lists the loaded rules.

An example file ships disabled (`example_marsh_wanderer.json`). Hooks are the way to grant a flag or an unlock from a place, not from a node.

---

## 12. Quests (Chronicles)

Phoenix Chronicles has Conflux support built on the API:

- **Task `conflux_research`**: done when a node is researched, or a flag is held (`flag_mode`).
- **Reward `conflux_unlock`**: grants a node or a flag when the quest is claimed.
- **Condition `conflux:flag:<flag>`**: use it in a quest's `enable_if` to show it only to teams that hold a flag.
- Conflux world hooks can fire Chronicles triggers named `phoenixconflux:conflux/world/<event>`.

A quest can therefore be a second route to a recipe: grant the flag a gated recipe rule asks for. Quests live under `config/phoenix_chronicles/quests/`. The Chronicles quest book shows quests hidden until the discipline's first flag, so each player sees only their own line.

---

## 13. Space (Continuum)

Continuum asks Conflux about research in three ways. All of them reach nodes and flags by id, so they keep working when you recreate trees, as long as you use the same ids.

**Bodies** (`data/phoenix_continuum/continuum/bodies/<body>.json`, in Core): each body can carry

```json
"gate": { "min_tier": "mid", "detected_research": "phoenixcore:space_aurelian_signals",
          "surveyed_research": "phoenixcore:space_survey_ember" }
```

`detected_research` is the node that moves the body from Unknown to Detected, `surveyed_research` the one that allows Surveyed (needed for extraction, outposts, stations). `min_tier` is the launch pad tier needed. A body may also have `visibility` (a condition tree: `always`, `never`, `research`, `flag`, `discipline`, `stage`, `visible`, `advancement`, `all_of`, `any_of`, `not`) and `grants_research` (nodes or flags granted when a body reaches a stage). `continuum/disciplines/<id>.json` gives each discipline travel and yield affinities.

**Gated recipes for space machines** are in Core: `data/phoenix_continuum/conflux/gated_recipes/continuum_space_*.json`, using the flags `space_rocketry`, `space_hull`, `space_propulsion`, `space_launch`, `space_stellar_shield`, `space_singularity_shield`.

**Mission kinds** are gated per kind and per body or system in `config/phoenix_gates.json`: features `continuum:survey`, `continuum:extract`, `continuum:outpost`, `continuum:station`, `continuum:rescue`, `continuum:shell`. A binding with no `scope` applies to every body. A binding whose `scope` is a body id (`phoenix_continuum:ember`) or a system id (`phoenix_continuum:tenebrae`) is a lock **on top of** the general rule: the player must pass the general rule and then one of the bindings for that body or system if any exist. A body can be locked further this way, never opened past the general rule.

```json
{ "feature": "continuum:outpost", "anyOf": ["conflux:flag/space_outposts"] },
{ "feature": "continuum:outpost", "scope": "phoenix_continuum:event", "anyOf": ["conflux:flag/space_singularity_shield"] }
```

Other Continuum features: `continuum:map`, `continuum:missions`, `continuum:swarms`, `continuum:travel`, `continuum:anomalies`.

For the Deep Space tree to work again the nodes referenced by body `gate` fields must exist with the same ids (`phoenixcore:space_*`), or you must edit the bodies. There are 68 bodies; a search for `gate` in the body files lists every node id they need.

---

## 14. What still points at the old trees

Removing the trees did not remove these. They refer to node ids, flags, milestones or stage names that no longer exist, so they are inert or permanently closed until you recreate them (or edit them).

- **Gated recipe rules** in Conflux (`restrict_*.json`) use the flags `px_cold_work`, `px_contained_reactions`, `sk_heat_tolerance`, `sk_sterile_assembly`, `vd_settled_mass`, `vd_stable_geometry`, `sa_etched_concession`, `sb_vigil_clause`. Rules with `only_disciplines` only affect a team in that discipline, which cannot exist without a discipline tree. Delete the files if you do not want them.
- **Core's space gates:** the six `continuum_space_*` rules (flags in section 13) close those recipes for everyone until a node grants the flag.
- **Continuum bodies:** the `gate.detected_research` and `gate.surveyed_research` nodes of 68 bodies (`phoenixcore:space_*`) do not exist, so bodies stay Unknown or Detected.
- **Pack gate bindings:** `config/phoenix_gates.json` uses `conflux:flag/space_*` for the mission kinds.
- **Quests:** quests with `conflux:flag:<flag>` conditions (the discipline lines).
- **World themes:** `world_stage` names are only reachable through unlocks; with no nodes no stage advances.
- **Signature meters** still exist; their discipline needs a tree for a team to be in it.
- **Hook rules** that grant flags or nodes.
- **The picker cards**: still show; none can be chosen until a tree with the matching `discipline` exists.

---

## 15. Commands, testing and validation

Client (anyone): `/conflux view` (detached terminal), `/conflux discipline` (picker), `/conflux wiki`. Editing is done in the terminal itself (section 3) and needs permission level 2.

Server (permission level 2):

| Command | Does |
| --- | --- |
| `/conflux research export` | Write every loaded tree to `config/phoenix_conflux/research/`. |
| `/conflux research reload` | Run `/reload`. |
| `/conflux dev data <type> <amount>` | Add data to your team's pool. |
| `/conflux dev unlock <node id or all>` | Research a node (or every node) for your team with no cost. |
| `/conflux dev reset` | Wipe your team's research, discipline and flags. |
| `/conflux dev signature show` / `<id> add <n>` / `<id> set <n>` | Look at or move a meter. |
| `/conflux dev panoptic set <stage> <progress>` / `reset` | The panoptic tree state. |
| `/conflux world fire <type>`, `rules`, `familiarity` | Fire or list world hooks, set chunk familiarity. |
| `/conflux dimension …`, `structure …`, `colossus …`, `pregen …` | Discipline world tools (not research). |

A good test loop: `/conflux dev reset`, `/conflux dev data material 9999` (and the other types), open the terminal, research, and watch the flag take effect with `/conflux dev unlock` for the nodes in between. To see a gate working, test with a player who has not researched the node.

Checks to make after writing a tree:

1. **Check chapter…** shows no errors for it.
2. A start node exists (a node with no prerequisites).
3. Node ids are unique across all your trees.
4. Every flag a rule, gate, quest or hook asks for is granted by exactly the node you meant.
5. For a discipline: a tree with `discipline`, exactly one `commitment` node, a `switch_cost`.
6. In a world with no discipline chosen you can see and read every tree but not research the discipline-only ones.

---

## 16. Java API and events

Other mods go through `net.phoenix.conflux.api.ConfluxApi`:

```java
ConfluxApi.hasFlag(serverPlayer, "px_awakened");
ConfluxApi.isUnlocked(serverPlayer, nodeId);
ConfluxApi.discipline(serverPlayer);          // the discipline id or null
ConfluxApi.grantFlag(serverPlayer, "my_flag");
ConfluxApi.grantUnlock(serverPlayer, nodeId); // free, no cost, syncs to the team
ConfluxApi.archiveUnlocker                    // set by Phoenix Archive for `archive` unlocks
```

Events (`net.phoenix.conflux.api.event`): `ConfluxResearchEvent` (pre and post a node is researched), `ConfluxTeamChangedEvent`, `ConfluxWorldEvent` (the hook events). Phoenix Wiki's `SuiteGates` is how the `conflux:` gate expressions are registered (`registerResolver("conflux", …)`).

The authoritative store is `WorldResearchData` (a team-scoped SavedData). The cost-spending research path the terminal uses is `tryUnlock`.

---

## 17. A suggested order for rebuilding

1. Decide the discipline ids (reuse `phoenix`, `sculk`, `void`, `sealed_a`, `sealed_b` unless you are changing code) and the flag naming convention.
2. Write each discipline's main tree: a root, a handful of nodes and one `commitment` node. Set `switch_cost`. Test choosing and committing with `/conflux dev reset`.
3. Add the supporting trees (`requires_discipline`, groups, orders) and any `milestone`s and `requires_milestones` for sealed paths.
4. Add the `world_stage` unlocks you want and check the theme file has a matching stage.
5. Write the gated recipe rules and point their `flag`s at nodes. Delete the old `restrict_*.json` you do not want.
6. Write `config/phoenix_gates.json` bindings for features (Excavate, Essentials, Continuum) and the tier files.
7. Rebuild the Deep Space tree so the body `gate` nodes exist, or edit the bodies.
8. Recreate the quests that grant or wait on flags.
9. Run through section 15's checks with a fresh team, with and without a discipline.
