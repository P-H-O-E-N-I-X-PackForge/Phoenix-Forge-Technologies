One .json file per personal dimension spec. See PACKDEV.md in Continuum ("Personal dimension worldgen").

{ "body": "phoenix_continuum:luna", "type": "flat", "biome": "minecraft:stony_peaks",
  "layers": ["minecraft:bedrock", "minecraft:stone*60", "minecraft:gravel"] }

{ "match": { "type": "moon" }, "type": "auto" }

type: void, flat, noise (settings + biome), overworld_like, auto, generator (a generator object)
optional: dimension_type, arrival (surface/platform/fixed + y), plot_structure
match: type (planet/moon/star/black_hole), system, ids (a list)  - needs Infiniverse
