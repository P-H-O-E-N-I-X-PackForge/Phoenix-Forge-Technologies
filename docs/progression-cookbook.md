# Progression cookbook

How to tune what players can do, and when, **from config files**, without a new mod version. Every file below can be
edited with the game running; each is read again when it changes (Conflux research needs `/reload`).

| What | File |
| --- | --- |
| Conflux research trees | `config/phoenix_conflux/research/<namespace>/<tree>.json` |
| Turn a whole feature on or off (Excavate, Essentials, ...) | `config/phoenix_gates.json` |
| Change any Excavate setting as research completes | `config/phoenix_excavate_gates.json` |
| Change any Essentials setting as research completes | `config/phoenix_essentials_gates.json` |
| Gate single warps and kits | `config/phoenix_essentials/gate_rules.json` |

All of them share one idea: a **gate expression**. Research is per team, so "the team has researched it" is what is asked.

---

## 1. Gate expressions

| Expression | Open when |
| --- | --- |
| `conflux:node/phoenixconflux:px_core` | the team has finished that research node |
| `conflux:flag/px_awakened` | the team has the flag a node unlocks (`unlocks: [{ "type": "flag", "value": "px_awakened" }]`) |
| `conflux:discipline` | the player has chosen any discipline |
| `conflux:discipline/sculk` | the player's discipline is Sculk (`phoenix`, `sculk`, `void`, `sealed_a`, `sealed_b`) |
| `conflux:core/void` | the team has finished the Void discipline's commitment node |
| `` (empty) | always |

Combine them: `a | b` is "either", `a & b` is "both" (`&` binds tighter), `!a` is "not".
`conflux:discipline & !conflux:node/phoenixconflux:px_ring1_a` is "has a discipline but has not done the first ring".

Real node ids to use in examples (all in `data/phoenixconflux/conflux/research`):
`px_core` (Ember Awakening), `px_ring1_a`, `px_ring2_a`, `sk_core`, `sk_branch_a`, `sk_growth_a`, `vd_core`, `vd_near_a`,
`vd_mid_a`, `sa_entry`, `sa_commitment`, `sb_entry`, `sb_commitment`, `mat_root`, `mat_alloy_theory`, `mat_casting`,
`mat_stainless`, `mat_titanium_working`, `px_cx_root`, `sk_cx_root`, `vd_cx_root`.

---

## 2. Conflux research from config files

The trees ship inside the mod. Anything in `config/phoenix_conflux/research` is laid on top of them, in every world:

* **Change a tree**: put a file with the **same path as the tree's id** there. `phoenixconflux:discipline_phoenix` is
  `config/phoenix_conflux/research/phoenixconflux/discipline_phoenix.json`.
* **Add a tree**: any new file, e.g. `config/phoenix_conflux/research/pft/steel_age.json` is the tree `pft:steel_age`.
* **Remove a tree**: an empty file next to it, `discipline_sealed_b.deleted`.
* **Editing in the Research Terminal** (right-click the canvas or sidebar as an op) saves here, so what you build in game is a file you can commit.
* **Start from what exists**: `/conflux research export` writes every tree into the folder (it never overwrites a file that is
  already there). Edit, then `/reload` (or `/conflux research reload`).

A node looks like this:

```json
{
  "id": "pft:big_veins",
  "title": "Wider Seams",
  "lore": "Where one vein ends, the next begins.",
  "icon": "minecraft:iron_pickaxe",
  "position": [2, 1],
  "prerequisites": ["phoenixconflux:px_core"],
  "cost": { "energetic": 300, "material": 200 },
  "unlocks": [ { "type": "flag", "value": "big_veins" } ]
}
```

`unlocks` types: `flag` (a name the gates above can ask for), `recipe` (a recipe id the node unlocks), `recipe_tag`,
`multiblock`. That is how research opens machines and recipes; the gates below are how it opens everything else.

**Add a node that gates Excavate**: add the node above to a tree, then use `conflux:node/pft:big_veins` or
`conflux:flag/big_veins` in the examples below. No code change needed.

---

## 3. Turning a whole feature on or off: `config/phoenix_gates.json`

A feature with no binding is open to everyone. A binding opens it when **any** of its `anyOf` expressions is open.
`scope` is a dimension id, or `*` for everywhere (the default).

Excavate's features: `excavate:vein_mining`, `excavate:vein_placing`, `excavate:vein_harvesting`,
`excavate:vein_tool_use`, `excavate:vein_replacing`, `excavate:vein_planting`.
Essentials' features: `essentials:teleport` (home, spawn, warp, back, rtp, tpa, tpx, top), `essentials:kits`,
`essentials:social` (msg, nick, ignore, afk).

```json
{
  "bindings": [
    { "feature": "excavate:vein_mining",     "anyOf": ["conflux:node/phoenixconflux:px_core"] },
    { "feature": "excavate:vein_placing",    "anyOf": ["conflux:node/phoenixconflux:px_ring1_a",
                                                        "conflux:node/phoenixconflux:sk_branch_a"] },
    { "feature": "excavate:vein_harvesting", "anyOf": ["conflux:discipline/sculk"] },
    { "feature": "excavate:vein_replacing",  "anyOf": ["conflux:node/phoenixconflux:mat_casting"] },
    { "feature": "excavate:vein_mining", "scope": "phoenixconflux:conflux/void",
                                           "anyOf": ["conflux:core/void"] },

    { "feature": "essentials:teleport", "anyOf": ["conflux:discipline"] },
    { "feature": "essentials:teleport", "scope": "phoenixconflux:conflux/sculk",
                                        "anyOf": ["conflux:discipline/sculk"] },
    { "feature": "essentials:kits",     "anyOf": ["!conflux:discipline"] }
  ]
}
```

Read that as: vein mining needs Ember Awakening; placing needs either ring node; harvesting is Sculk only; in the Void
dimension vein mining also needs the Void commitment; teleport commands need a discipline (and inside the Sculk
dimension, the Sculk one); kits are only for players who have not chosen yet.

---

## 3b. Gating Continuum space missions, per kind and per body

Continuum asks the same gate system before a rocket leaves. The features are `continuum:survey`, `continuum:extract`
(resource runs), `continuum:outpost` (deploy, haul and repair), `continuum:station`, `continuum:rescue` and
`continuum:shell`. A binding with `scope` `*` (or none) applies to every body. A binding whose `scope` is a **body id**
(`phoenix_continuum:ember`) or a **system id** (`phoenix_continuum:tenebrae`) is a lock **on top of** the general rule:
the player must pass the `*` rule, and then one of the bindings for that body or system if there are any. A body can be
locked further this way, never opened past the general rule.

```json
{ "feature": "continuum:outpost", "anyOf": ["conflux:flag/space_outposts"] },
{ "feature": "continuum:outpost", "scope": "phoenix_continuum:event", "anyOf": ["conflux:flag/space_singularity_shield"] }
```

Outposts need Remote Outposts everywhere, and the Event Horizon outpost also needs the singularity shielding research.
The Deep Space tree (group Space) has a node for each kind (`space_extraction`, `space_outposts`, `space_stations`,
`space_rescue`, `space_shells`). Which bodies *appear*, and when they can be surveyed, is still set on the body itself
(`gate.detected_research`, `gate.surveyed_research`).

---

## 4. Excavate: change any setting as research completes

`config/phoenix_excavate_gates.json` lists **tiers**. A player's settings are the server config with every open tier applied
in order, later tiers winning, so list them from the lowest up. A tier has `when` (gate expression, empty is always),
an optional `scope`, and `set`.

Settings a tier can set (named as in the server config):

| Group | Keys |
| --- | --- |
| Size and speed | `maxVeinSizeCap`, `veinBlocksPerTick`, `veinTriggerDebounceTicks` |
| Locks (when true the player cannot change that setting; the value is forced on) | `lockMaxVeinSize`, `lockRespectDurability`, `lockRespectHunger`, `lockRespectEnchantments`, `lockCollectToPlayer`, `lockToolTier`, `lockPlaceConsumesInventory`, `lockPlaceReplacesMatching`, `lockOreList`, `lockAnyList` |
| What is allowed | `disabledShapes`, `disabledMatchModes`, `requiredEnchantment`, `harvestReplants`, `useExtraItems` |
| Lists | `oreListDefaults`, `anyListDefaults` |
| Machines | `allowFakePlayerVeinMining`, `machineShape`, `machineMatchMode` |

Note on size: with `lockMaxVeinSize` on, a player's size **is** the cap. With it off it is the lower of the cap and what
they chose themselves.

### A progression ladder for vein size

```json
{ "tiers": [
  { "when": "",
    "set": { "maxVeinSizeCap": 16, "lockMaxVeinSize": true } },
  { "when": "conflux:node/phoenixconflux:px_core",
    "set": { "maxVeinSizeCap": 32 } },
  { "when": "conflux:node/phoenixconflux:px_ring1_a | conflux:node/phoenixconflux:sk_branch_a",
    "set": { "maxVeinSizeCap": 64, "lockMaxVeinSize": false } },
  { "when": "conflux:node/phoenixconflux:mat_alloy_theory",
    "set": { "maxVeinSizeCap": 256 } }
] }
```

### Lock settings until their research is done

```json
{ "tiers": [
  { "when": "!conflux:node/phoenixconflux:mat_stainless",
    "set": { "lockRespectDurability": true, "lockRespectEnchantments": true } },
  { "when": "!conflux:node/phoenixconflux:mat_titanium_working",
    "set": { "lockToolTier": true } },
  { "when": "!conflux:flag/big_veins",
    "set": { "lockCollectToPlayer": true, "lockPlaceConsumesInventory": true } }
] }
```

`!node` means "not researched yet": the lock holds until the team finishes it, then stops applying.

### Take away, then give back

```json
{ "tiers": [
  { "when": "",
    "set": { "disabledShapes": ["tunnel", "layer"], "disabledMatchModes": ["match_any"] } },
  { "when": "conflux:node/phoenixconflux:vd_near_a",
    "set": { "disabledShapes": ["layer"] } },
  { "when": "conflux:node/phoenixconflux:vd_mid_a",
    "set": { "disabledShapes": [], "disabledMatchModes": [] } }
] }
```

Each `set` of a list **replaces** it, so the last open tier decides the whole list. Names are written without the
`phoenix_excavate:` prefix. Shapes: `blob`, `tunnel`, `layer`, `wall`, `staircase`, `shapeless`. Match modes: `exact`,
`match_ore`, `match_any`.

### Speed, cost, and requirements

```json
{ "tiers": [
  { "when": "", "set": { "veinBlocksPerTick": 4, "veinTriggerDebounceTicks": 20,
                         "requiredEnchantment": "minecraft:efficiency" } },
  { "when": "conflux:node/phoenixconflux:mat_casting", "set": { "veinBlocksPerTick": 8, "veinTriggerDebounceTicks": 10 } },
  { "when": "conflux:core/void", "set": { "veinBlocksPerTick": 32, "veinTriggerDebounceTicks": 2,
                                          "requiredEnchantment": "" } }
] }
```

### Per dimension and per discipline

```json
{ "tiers": [
  { "when": "conflux:discipline/phoenix", "set": { "maxVeinSizeCap": 48 } },
  { "when": "conflux:discipline/void", "scope": "phoenixconflux:conflux/void",
    "set": { "maxVeinSizeCap": 128, "harvestReplants": false } }
] }
```

### More ores in the default lists as the team learns

```json
{ "tiers": [
  { "when": "conflux:node/phoenixconflux:mat_root",
    "set": { "oreListDefaults": ["TAG:c:ores/coal", "TAG:c:ores/iron", "TAG:c:ores/copper"] } },
  { "when": "conflux:node/phoenixconflux:mat_titanium_working",
    "set": { "oreListDefaults": ["TAG:c:ores", "TAG:c:ores/titanium"], "lockOreList": true } }
] }
```

### Machines (a machine with a fake player)

A machine's fake player has no team, so use an empty `when` and a `scope` for the dimension:

```json
{ "tiers": [
  { "when": "", "scope": "phoenixconflux:conflux/sealed_a",
    "set": { "allowFakePlayerVeinMining": true, "machineShape": "phoenix_excavate:blob" } }
] }
```

---

## 5. Essentials: change any setting as research completes

`config/phoenix_essentials_gates.json` has the same shape. **Any key of the Essentials server config can go in `set`**,
under the name it has there:

| Group | Keys |
| --- | --- |
| Teleport | `teleportWarmupSeconds`, `teleportCooldownSeconds`, `cancelOnMove`, `cancelOnDamage` |
| Cooldowns | `warpCooldownSeconds`, `tpxCooldownSeconds`, `topCooldownSeconds`, `tpaCooldownSeconds`, `rtpCooldownSeconds` |
| Homes and back | `homesPerPlayer`, `backAfterDeath` |
| Random teleport | `rtpMinRadius`, `rtpMaxRadius`, `rtpMaxAttempts`, `rtpAllowedDimensions` |
| Teleport requests | `tpaTimeoutSeconds`, `tpaTeammateBypassDelay` |
| Commands on or off | `enableHome`, `enableSpawn`, `enableWarp`, `enableBack`, `enableRtp`, `enableTpa`, `enableMsg`, `enableNick`, `enableIgnore`, `enableAfk`, `enablePlayerInfo`, `enableSeen`, `enablePlaytime`, `enableKit`, `enableHealFeed`, `enableInvsee`, `enableGodFly`, `enableGamemodeShortcuts`, `enableTop`, `enableTpx`, `enableTpforce` |

A command that is off in the server config still exists, so a tier can turn it on for the players who earn it; players
who have not are told it is not available to them yet.

### More homes as the team progresses

```json
{ "tiers": [
  { "when": "",                                              "set": { "homesPerPlayer": 1 } },
  { "when": "conflux:discipline",                            "set": { "homesPerPlayer": 3 } },
  { "when": "conflux:node/phoenixconflux:px_ring1_a",        "set": { "homesPerPlayer": 5 } },
  { "when": "conflux:core/phoenix | conflux:core/sculk | conflux:core/void",
                                                              "set": { "homesPerPlayer": 10 } }
] }
```

### Teleporting gets faster, and farther

```json
{ "tiers": [
  { "when": "", "set": { "teleportWarmupSeconds": 10, "teleportCooldownSeconds": 300,
                         "cancelOnMove": true, "cancelOnDamage": true } },
  { "when": "conflux:node/phoenixconflux:mat_root",
    "set": { "teleportWarmupSeconds": 5,  "teleportCooldownSeconds": 120 } },
  { "when": "conflux:node/phoenixconflux:mat_casting",
    "set": { "teleportWarmupSeconds": 2,  "teleportCooldownSeconds": 30, "cancelOnMove": false } }
] }
```

### Random teleport: locked, then wider, then in more dimensions

```json
{ "tiers": [
  { "when": "", "set": { "enableRtp": false } },
  { "when": "conflux:node/phoenixconflux:vd_core",
    "set": { "enableRtp": true, "rtpMaxRadius": 1000, "rtpCooldownSeconds": 1800,
             "rtpAllowedDimensions": ["minecraft:overworld"] } },
  { "when": "conflux:node/phoenixconflux:vd_mid_a",
    "set": { "rtpMaxRadius": 5000, "rtpCooldownSeconds": 600,
             "rtpAllowedDimensions": ["minecraft:overworld", "phoenixconflux:conflux/void"] } }
] }
```

### Switch things off by what they have chosen

```json
{ "tiers": [
  { "when": "conflux:discipline/sealed_a | conflux:discipline/sealed_b",
    "set": { "enableTpa": false, "enableBack": false, "enableTop": false } }
] }
```

### Commands that must be earned

```json
{ "tiers": [
  { "when": "",                                       "set": { "enableTpx": false, "enableTop": false, "enableGodFly": false } },
  { "when": "conflux:node/phoenixconflux:sk_growth_a", "set": { "enableTop": true } },
  { "when": "conflux:core/void",                       "set": { "enableTpx": true } }
] }
```

(`enableGodFly` and anything staff-only should stay behind permissions as well; tiers are about progression.)

### A single warp or kit: `config/phoenix_essentials/gate_rules.json`

A name that is not listed is open to everyone; one that is listed is hidden from the lists and refuses to work for a player
whose expression is closed.

```json
{
  "warps": {
    "hub":        "",
    "deep_vault": "conflux:node/phoenixconflux:vd_near_a",
    "sculk_gate": "conflux:discipline/sculk",
    "forge":      "conflux:node/phoenixconflux:px_ring1_a | conflux:core/phoenix"
  },
  "kits": {
    "starter":  "!conflux:discipline",
    "builder":  "conflux:node/phoenixconflux:mat_root",
    "explorer": "conflux:discipline/void | conflux:discipline/sealed_a"
  }
}
```

---

## 6. What this does not do

* **Per-player preferences** (Excavate's own toggles) stay the player's choice; tiers set the limits around them.
* **A gate is asked about the player doing it.** Machines' fake players have no team, so gate machines by dimension.
* **Tiers read the research at the moment of the action**, and the Excavate screen is told about changes within two
  seconds. A newly finished node is felt as soon as the team has it.
* A **typo'd gate id is closed**, never open, so a mistake locks a feature instead of unlocking it. The log says which id.

---

## 7. Pre-generating the world with Chunky

Chunky is in the pack, with safe settings (`config/chunky/config.json`): it does **not** resume a pre-generation by itself after a
restart (`continueOnRestart: false`) and it reports progress every 15 seconds, not every second. Nothing runs until someone
starts it. The Conflux dimensions are heavier to generate than vanilla ones (large landforms, the big structures and the
colossi), so pre-generating a ring round the place you will be, while you are away from the computer, is the way to remove
lag from the first flight over new ground.

**The short way (Conflux).** `/conflux pregen start weak|normal|strong` fills a circle round the middle of the world you are in
(400, 1000 or 2500 blocks). `/conflux pregen colossus <id>` fills just the area of the nearest colossus of that kind.
`/conflux pregen status`, `pause`, `resume` and `stop` do what they say. While anything runs, a guard watches the game: if the
server's ticks take too long (or, in single player, the frame rate drops) for a few seconds it pauses the pre-generation by itself, and
it carries on when things have been calm for a while. Its limits are in `config/phoenix_conflux/chunky_guard.json`
(`pauseAboveMspt` 70, `minClientFps` 20, `badSecondsToPause` 4, `goodSecondsToResume` 25; `enabled: false` turns it off).

The commands below are Chunky's own, for finer control.

Run these as an operator. A world is a dimension id: `minecraft:overworld`, `phoenixconflux:conflux/phoenix`,
`phoenixconflux:conflux/sculk`, `phoenixconflux:conflux/void`, `phoenixconflux:conflux/sealed_a`, `phoenixconflux:conflux/sealed_b`.

```
/chunky world phoenixconflux:conflux/phoenix
/chunky center 0 0
/chunky shape circle
/chunky radius 1000
/chunky start
```

| Your machine | Radius to try | How |
| --- | --- | --- |
| Weak (4 cores or fewer, 8 GB of RAM, or the game is run from a laptop on battery) | 400 to 600 | One dimension at a time, only while you are not playing. Pause the moment it stutters. |
| Ordinary | 1000 to 1500 | One dimension at a time; you can play carefully while it runs. |
| Strong (8+ cores, 16 GB or more for the game) | 2500 or more | It can run while you play. Give the game more memory first. |

Useful while it runs:

* `/chunky progress` says how far it is. `/chunky pause` stops it and `/chunky continue` carries on where it left off.
* `/chunky cancel` ends it. What was generated stays.
* `/chunky quiet 60` makes it report once a minute.
* If the game stutters, pause it. The cost is the work done per second, not the amount, so going slower is always safe.
* A colossus is about 1,300 chunks across, so one pre-generation ring of radius 1000 covers a few of them only if one is near; use
  `/conflux colossus locate <id>` and centre Chunky on it (`/chunky center <x> <z>`, radius 360) to generate just that one.

Do not run Chunky in two dimensions at once on a weak machine, and do not start one while the world is saving or while
another player is flying fast.
