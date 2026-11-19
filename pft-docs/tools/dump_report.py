#!/usr/bin/env python3
"""Turns a recipe dump into planning tables.

    python dump_report.py <recipes-*.csv> [output directory]

The recipes file comes from `/phoenixrecipes dump`. Writes:

    materials-by-tier.md   for each material, the first voltage tier whose parts consume it, and what it takes to make
    machines-by-tier.md    per recipe type: how many recipes run at each tier, and what tier of parts the machine needs;
                           and the tier each multiblock controller needs
    tier-costs.md          what the key parts (hull, casing, motor, pump, circuit...) ask for at each tier

How the tiers are worked out. GregTech names its parts by tier (`gtceu:hv_electric_motor`), so "the first tier-named part a
material goes into" is a dependable measure of when a pack needs it: steel goes into LV parts, aluminium MV, stainless HV,
titanium EV, tungsten steel IV. A graph walk over the recipes was tried and abandoned: world sources, hand tools and
recycling loops (ingot to nugget and back) cannot be told apart from real production in the recipe data, and every
attempt gave nonsense such as titanium ingots at ULV.

"Made at" uses the recipe's own power draw and leaves out macerator, arc furnace and extractor recipes, which are almost
all recycling, so it shows the cheapest real route. It does not follow ingredients.
"""
import collections
import csv
import io
import os
import re
import sys

TIERS = ['ULV', 'LV', 'MV', 'HV', 'EV', 'IV', 'LuV', 'ZPM', 'UV', 'UHV', 'UEV', 'UIV', 'UXV', 'OpV', 'MAX']
TI = {n: i for i, n in enumerate(TIERS)}
LOWER = {n.lower(): i for i, n in enumerate(TIERS)}
TIER_PREFIX = re.compile(r'^[a-z0-9_]+:(ulv|lv|mv|hv|ev|iv|luv|zpm|uv|uhv|uev|uiv|uxv|opv|max)_(.+)$')
ITEM = re.compile(r'^\s*(?:\d+x |\d+mB )?(\S+?)(?: @\d+%)?\s*$')
RECYCLING_TYPES = {'gtceu:macerator', 'gtceu:arc_furnace', 'gtceu:extractor'}

FORMS = ['tiny_dust', 'small_dust', 'dust', 'impure_dust', 'pure_dust', 'ingot', 'hot_ingot', 'nugget', 'plate',
         'dense_plate', 'double_plate', 'rod', 'long_rod', 'bolt', 'screw', 'ring', 'round', 'foil', 'gear', 'small_gear',
         'rotor', 'spring', 'small_spring', 'fine_wire', 'gem', 'flawed_gem', 'chipped_gem', 'flawless_gem',
         'exquisite_gem', 'lens', 'block', 'frame', 'raw_ore', 'crushed_ore', 'purified_ore', 'refined_ore', 'ore',
         'normal_fluid_pipe', 'large_fluid_pipe', 'wire', 'cable', 'turbine_blade']
FORMS.sort(key=len, reverse=True)


def items_of(cell):
    out = []
    for part in cell.split(' | '):
        m = ITEM.match(part)
        if m and m.group(1) != '':
            out.append(m.group(1))
    return out


def tier_of_item(name):
    m = TIER_PREFIX.match(name)
    return LOWER[m.group(1)] if m else None


def table(header, rows):
    out = ['| ' + ' | '.join(header) + ' |', '|' + '|'.join(['---'] * len(header)) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(str(c) for c in r) + ' |')
    return '\n'.join(out) + '\n'


def write(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote', path)


def load(path):
    with open(path, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r['_in'] = items_of(r['inputs'])
        r['_out'] = items_of(r['outputs'])
        r['_power'] = TI.get(r['possible_tier'])
    return rows


def first_tiered_use(rows):
    """item -> (tier, recipe id): the lowest tier-named part any recipe turns it into."""
    use = {}
    for r in rows:
        tiers = [tier_of_item(o) for o in r['_out']]
        tiers = [t for t in tiers if t is not None]
        if not tiers:
            continue
        t = min(tiers)
        for i in r['_in']:
            if i not in use or t < use[i][0]:
                use[i] = (t, r['id'])
    return use


def made_at(rows):
    """item -> (power tier, recipe id): the cheapest recipe that makes it, ignoring recycling types."""
    made = {}
    for r in rows:
        if r['type'] in RECYCLING_TYPES or r['_power'] is None:
            continue
        for o in r['_out']:
            if o not in made or r['_power'] < made[o][0]:
                made[o] = (r['_power'], r['id'])
    return made


def materials(rows, use, made, out_dir, stamp):
    mats = collections.defaultdict(dict)
    for item in set(use) | set(made):
        if not item.startswith('gtceu:'):
            continue
        name = item[len('gtceu:'):]
        form, m = None, None
        for fm in FORMS:
            if name.endswith('_' + fm):
                form, m = fm, name[:-(len(fm) + 1)]
                break
        if form is None:
            continue
        mats[m][form] = item
    rows_out = []
    for m, forms in mats.items():
        if not any(f in forms for f in ('dust', 'ingot', 'gem', 'plate')):
            continue
        uses = [use[i] for i in forms.values() if i in use]
        first = min(uses) if uses else None

        def made_form(*fs):
            for f in fs:
                if f in forms and forms[f] in made:
                    return TIERS[made[forms[f]][0]]
            return '-'
        rows_out.append((first[0] if first else 99, m, TIERS[first[0]] if first else 'never',
                         first[1].split('/')[-1][:44] if first else '', made_form('dust'), made_form('ingot', 'gem'),
                         made_form('plate'), made_form('rod'), made_form('gear'), len(forms)))
    rows_out.sort(key=lambda x: (x[0], x[1]))
    groups = collections.defaultdict(list)
    for r in rows_out:
        groups[r[0]].append(r)
    text = ['# GregTech materials by tier', '',
            f'Generated from `{stamp}` by `tools/dump_report.py`.', '',
            '**First consumed at** is the lowest voltage tier of any tier-named part (`gtceu:ev_...`) that a recipe makes out of',
            'one of this material\'s forms. It is when a pack needs the material, not when it can first be made. "Via" is the',
            'recipe that sets it. **Made at** is the power tier of the cheapest recipe for that form, leaving out macerator, arc',
            'furnace and extractor recipes (recycling). Materials nothing tiered consumes are listed last as "never".', '',
            f'{len(rows_out)} materials with at least a dust, ingot, gem or plate.', '',
            '## How many materials each tier first asks for', '',
            table(['First consumed at', 'Materials'], [(TIERS[t] if t < 99 else 'never', len(v)) for t, v in sorted(groups.items())])]
    for t, v in sorted(groups.items()):
        if t == 99:
            text += [f'## Never consumed by a tier-named part ({len(v)})', '',
                     'Stone and ore variants, bee products, decorative and pack-specific materials. Names only:', '',
                     ', '.join(x[1] for x in v), '']
            continue
        text += [f'## First consumed at {TIERS[t]} ({len(v)})', '',
                 table(['Material', 'Via', 'Dust made at', 'Ingot / gem made at', 'Plate made at', 'Rod made at', 'Gear made at', 'Forms'],
                       [(x[1], x[3]) + x[4:] for x in v]), '']
    write(os.path.join(out_dir, 'materials-by-tier.md'), '\n'.join(text))


def machines(rows, use, out_dir, stamp, multiblock_file):
    types = collections.defaultdict(list)
    for r in rows:
        if r['kind'] == 'machine' and r['_power'] is not None:
            types[r['type']].append(r['_power'])
    # what tier of parts a machine's own crafting recipe needs
    crafted = {}
    by_id = {r['id']: r for r in rows}
    for r in rows:
        for o in r['_out']:
            if r['kind'] == 'other' or r['type'].endswith('shaped') or True:
                tiers = [tier_of_item(i) for i in r['_in']]
                tiers = [t for t in tiers if t is not None]
                if o not in crafted or (tiers and (not crafted[o][0] or max(tiers) < crafted[o][0][0])):
                    crafted[o] = ((max(tiers), r['id']) if tiers else None, r['id'])
    rows_out = []
    for t, tiers in sorted(types.items()):
        ns, path = t.split(':', 1)
        hist = collections.Counter(tiers)
        spread = ', '.join(f'{TIERS[k]} {v}' for k, v in sorted(hist.items()))
        ctrl = crafted.get(f'{ns}:{path}')
        need = TIERS[ctrl[0][0]] if ctrl and ctrl[0] else '-'
        rows_out.append((t, len(tiers), TIERS[min(tiers)], TIERS[max(tiers)], need, spread))
    rows_out.sort(key=lambda x: (TI.get(x[2], 99), x[0]))
    ids = []
    if os.path.exists(multiblock_file):
        ids = [x.strip() for x in open(multiblock_file, encoding='utf-8') if x.strip()]
    mrows = []
    for mb in ids:
        c = crafted.get(mb)
        if c is None:
            mrows.append((99, mb, 'no crafting recipe in the dump', '', ''))
        else:
            r = by_id.get(c[1])
            ing = ', '.join(dict.fromkeys(i.split(':')[-1] for i in (r['_in'] if r else [])
                                          if not i.split(':')[-1] in ('programmed_circuit',)))[:140]
            tier = TIERS[c[0][0]] if c[0] else '-'
            mrows.append((c[0][0] if c[0] else 50, mb, tier, c[1], ing))
    mrows.sort(key=lambda x: (x[0], x[1]))
    text = ['# Machines and multiblocks by tier', '', f'Generated from `{stamp}` by `tools/dump_report.py`.', '',
            '## Recipe types', '',
            '"Recipes by power tier" counts the recipes by the voltage they draw. "Controller needs" is the highest tier of',
            'tier-named parts (hull, motor, circuit...) in the cheapest crafting recipe of the multiblock controller of the same',
            'name, a proxy for the tier you must reach to build it. A dash means no controller of that name has a recipe',
            '(a singleblock-only recipe type, or the controller has a different item id).', '',
            table(['Recipe type', 'Recipes', 'Lowest', 'Highest', 'Controller needs', 'Recipes by power tier'], rows_out),
            '## Multiblock controllers', '',
            'Every registered multiblock id from the GregTech and Phoenix sources: the highest tier of tier-named parts in the',
            'cheapest recipe that crafts its controller (a dash means it uses none, like casings and coils only), that recipe,',
            'and its ingredients. "No crafting recipe" means nothing in the dump makes it (creative-only or a different id).', '',
            table(['Multiblock', 'Tier of parts', 'Recipe', 'Ingredients'], [(x[1], x[2], x[3], x[4]) for x in mrows])]
    write(os.path.join(out_dir, 'machines-by-tier.md'), '\n'.join(text))


KEY_PARTS = ['machine_hull', 'machine_casing', 'electric_motor', 'electric_piston', 'electric_pump', 'conveyor_module',
             'robot_arm', 'emitter', 'sensor', 'field_generator', 'energy_input_hatch', 'transformer_2a', 'battery_buffer_4x',
             'item_input_hatch', 'fluid_input_hatch']


def tier_costs(rows, out_dir, stamp):
    best = {}
    for r in rows:
        for o in r['_out']:
            m = TIER_PREFIX.match(o)
            if not m or not o.startswith('gtceu:'):
                continue
            fam = m.group(2)
            if fam not in KEY_PARTS:
                continue
            key = (fam, LOWER[m.group(1)])
            if key not in best or len(r['_in']) < len(best[key]['_in']):
                best[key] = r

    def short(r):
        parts = []
        for i in r['_in']:
            n = i.split(':')[-1]
            if n in ('programmed_circuit',) or n.endswith(('hammer', 'file', 'saw', 'wrench', 'screwdriver')):
                continue
            if n not in parts:
                parts.append(n)
        return ', '.join(parts[:8])
    text = ['# What the key parts ask for at each tier', '', f'Generated from `{stamp}` by `tools/dump_report.py`.', '',
            'For each key part and tier, the crafting recipe with the fewest distinct ingredients, with the ingredient names',
            '(tools and programmed circuits left out).', '']
    for fam in KEY_PARTS:
        rows_out = []
        for t in range(len(TIERS)):
            r = best.get((fam, t))
            if r:
                rows_out.append((TIERS[t], r['type'].split(':')[-1], short(r)))
        if rows_out:
            text += [f'## {fam}', '', table(['Tier', 'Made in', 'Ingredients'], rows_out), '']
    write(os.path.join(out_dir, 'tier-costs.md'), '\n'.join(text))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    rows = load(sys.argv[1])
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, '..')
    stamp = os.path.basename(sys.argv[1])
    use = first_tiered_use(rows)
    made = made_at(rows)
    materials(rows, use, made, out_dir, stamp)
    machines(rows, use, out_dir, stamp, os.path.join(here, 'multiblock-ids.txt'))
    tier_costs(rows, out_dir, stamp)


if __name__ == '__main__':
    main()
