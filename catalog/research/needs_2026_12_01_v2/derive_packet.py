"""Derive this research packet from pinned references; no Engine/App execution."""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
BASE = '2ef630f133fdecc65afa98f4d337bc3b94a005fd'


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def write(name, value):
    target = ROOT / name
    assert target.resolve().is_relative_to(ROOT.resolve())
    target.parent.mkdir(parents=True, exist_ok=True)
    text = value.rstrip() + '\n' if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False) + '\n'
    target.write_text(text, encoding='utf-8', newline='\n')


def num(value):
    return float(value) if isinstance(value, F) else value


def flatten(value, prefix=''):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from flatten(child, prefix + '.' + key if prefix else key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from flatten(child, prefix + '[' + str(index) + ']')
    else:
        yield prefix, value


def derive():
    for name in ('animals.json', 'buildings.json', 'currencies.json', 'greywater_cast.json', 'jobs.json'):
        write('reference_engine/' + name, read('prior_v1/reference/' + name))
    sources = read('prior_v1/data/sources.json')['sources'] + read('data/source_additions.json')['sources']
    assert len({s['id'] for s in sources}) == len(sources)
    by_source = {s['id']: s for s in sources}
    for identity, path in [('ENGINE', None), ('CALC', 'prior_v1/data/threshold_review.json')]:
        previous = deepcopy(by_source[identity])
        previous['id'] = identity + '_V1'
        if path:
            previous['url'] = path
        previous['current_pass'] = 'Preserved first-pass source scope'
        sources.append(previous)
    by_source = {s['id']: s for s in sources}
    by_source['ENGINE']['url'] = 'https://github.com/KingSav3ge/Fulcrum-Engine/tree/' + BASE
    by_source['ENGINE']['locator'] = 'Current paths and Git blob identities in PROVENANCE_V2.json'
    by_source['ENGINE']['current_pass'] = 'Current selected research source inspected'
    by_source['CALC']['url'] = 'data/calculations.json'
    by_source['CALC']['locator'] = 'Current calculations and margin_sensitivity_v2.json'
    by_source['CALC']['current_pass'] = 'Recomputed in this packet; not observed historical data'
    sources.append({'id':'AUTHOR','author':'WorldWard Arise / Catalog contributors','title':'Original authoring and decision options',
        'year':'2026','url':'DECISION_OPTIONS_V2.md','locator':'Explicitly proposed options and original fiction',
        'limits':'Not empirical measurement, canon adoption or an implemented rule','current_pass':'Authored in this delivery'})
    by_source = {s['id']:s for s in sources}
    by_source['S22']['url'] = 'https://pure.royalholloway.ac.uk/ws/files/27817538/2017leachdsphd.pdf'
    by_source['S22']['locator'] = 'Printed pp.70, 134–135, 148; original record locators cited there'
    by_source['S22']['current_pass'] = 'Reopened at public /ws/files/ endpoint; specific passages read'
    for s in sources:
        is_new = s['id'].startswith('S') and s['id'][1:].isdigit() and int(s['id'][1:]) >= 26
        s.setdefault('current_pass', 'Newly opened source/passages' if is_new else 'Retained earlier research; not all locators reopened in this pass')
    write('data/sources_v2.json', {'schema_version': 1, 'sources': sources})
    bibliography = '# Research sources v2\n\n'
    for s in sources:
        bibliography += '## ' + s['id'] + '\n\n' + s['author'] + '. ' + s['year'] + '. [' + s['title'] + '](' + s['url'] + '). ' + s.get('locator', '') + '.\n\n' + s.get('limits', '') + ' ' + s['current_pass'] + '.\n\n'
    write('SOURCES_V2.md', bibliography)

    original = read('prior_v1/data/research_tables.json')['topics']
    topics = []
    serial = 0
    for topic in original:
        target = {'id': topic['id'], 'title': topic['title'], 'status': 'Draft evidence and explicit gaps; not complete historical calibration',
                  'practice': topic['practice'], 'measurements': []}
        for row in topic['measurements']:
            if row['quantity'].startswith('Roman wheat cultivation') or row['quantity'].startswith('Roman barley cultivation'):
                continue  # Replaced by the re-opened, explicitly localized prescriptions.
            serial += 1
            old = deepcopy(row)
            raw_sources = old.get('source', '')
            ids = re.findall(r'S[0-9]+|ENGINE|CALC', raw_sources) if isinstance(raw_sources, str) else list(raw_sources)
            region, period = 'Unqualified local profile', 'No qualified historical period'
            if any(s in ids for s in ('S07', 'S08')):
                region, period = 'Modern physiological comparator', 'FAO/WHO/UNU 2004'
            elif 'S17' in ids:
                region, period = 'Modern traditional-kiln comparator, Asia', '1953 study'
            elif 'S18' in ids or 'S19' in ids:
                region, period = 'Roman Italy', 'c.160 BCE / c.60 CE; source-specific'
            elif 'S14' in ids:
                region, period = 'Cambrai, northern France', '1298–1360 source scope'
            elif 'S05' in ids:
                region, period = 'Peterborough estate, England', 'Medieval accounts; exact series needs source-specific dating'
            elif 'S06' in ids:
                region, period = 'Named English cities', 'Medieval coroners: source-specific series'
            elif 'S13' in ids:
                region, period = 'Carlisle, England', '1377 levy'
            elif 'S09' in ids:
                region, period = 'Northwestern Europe, spatially varying', '1315–1317 episode'
            elif any(s in ids for s in ('S01', 'S02', 'S03', 'S04', 'S10', 'S11', 'S12', 'S21', 'S22', 'S23', 'S24', 'S25')):
                region, period = 'England / source-specific comparator', 'Source-specific; not automatically northern France'
            if ids == ['ENGINE']:
                region, period = 'Authored Greywater/game baseline', 'Versioned model, not historical measurement'
            values = {k: old.get(k) if type(old.get(k)) in (int, float) else None for k in ('low', 'typical', 'high')}
            notes = old.get('notes', '')
            if 'Great Famine core episode' in row['quantity']:
                values = dict(low=None, typical=None, high=None)
                notes += ' Dated episode 1315–1317, not low/typical/high probabilities.'
            confidence_text = old.get('confidence', 'low')
            confidence = next((c for c in ('low', 'medium', 'high') if c in confidence_text.lower()), 'low')
            if ids == ['ENGINE'] and 'calculation' not in old.get('basis', ''):
                confidence = 'low'
            ids = [sid + '_V1' if sid in ('ENGINE', 'CALC') else sid for sid in ids]
            target['measurements'].append({'id': 'R1-' + str(serial).zfill(3), 'topic': topic['id'],
                'quantity': old['quantity'], 'unit': old['unit'], **values, 'region': region, 'period': period,
                'sources': ids or ['ENGINE'], 'locator': 'Retained first-pass row; full source locators in SOURCES_V2',
                'basis': old.get('basis', 'unqualified'), 'confidence': confidence,
                'original_confidence': confidence_text, 'notes': notes})
        topics.append(target)
    index = {t['id']: t for t in topics}
    additions = read('data/research_additions.json')['rows']
    for row in additions:
        index[row['topic']]['measurements'].append(row)
    practices = {
        'G1.1': 'Grain meals, pottage, pulses and available animal foods differed by season, means and work. Harvest allowances (S03) describe a selected workforce, not every household. Cato S18 is a separate prescriptive estate context. Calories alone do not establish nutritional adequacy.',
        'G1.2': 'Grain could be kept in different barns and granaries with distinct moisture, pests and handling (S04). Drying, salting and other preservation were different processes. Exact medieval shelf-life distributions for each food/store remain unqualified.',
        'G1.3': 'Accounts distinguish sowing, seed and harvest; fallow and rotation affect land use (S02). Retain local measures and gross/net conventions. Roman prescriptions S19 belong to a different setting; French local series remain to be extracted.',
        'G1.4': 'Roman prescriptions separate draught ploughing, harrowing, hoeing, weeding and reaping (S19). Distinguish worker, team, crew and elapsed processing. The English cutting/binding comparison does not include every grain-to-store task.',
        'G1.5': 'Estate dairying and wool work produced different seasonal outputs (S05). Calf feed, milk retained and products sold are separate. Cato\'s ox ration is a distinct ancient prescription, not total intake for every animal.',
        'G1.6': 'Frames, infill, roof, foundations and fittings need different work and repair schedules. The lime chemistry constrains feed/output; it does not measure a medieval firing cycle. Local building bills remain open.',
        'G1.7': 'Inventories and finds show assemblages of tools and repairable goods (S24); clothing reconstructions use layered, patched garments (S23). Rehafting, sharpening, patching and reuse do not equal destroying an entire item. Exact replacement intervals remain open.',
        'G1.8': 'Accounts record money alongside food or other allowances, and task pay alongside day pay. Clark S01 and Leach S22 represent different workers and dates. Keep those contexts instead of making one national wage.',
        'G1.9': 'Accounting value, actual coin, a tally or delayed debt were distinct. A price unit need not mean a coin changed hands. French account systems and Roman chronology require their own profiles; household cash distributions remain open.',
        'G1.10': 'Households changed through births, deaths, marriage and migration. The records here do not supply a complete age-specific population schedule. Model rates remain authored; source/code timing must be reconciled before fitting historical hazards.',
        'G1.11': 'The opened mortality evidence concerns outcomes, not a treatment manual or universal healer effectiveness. Select a dated care tradition and appropriate clinical/historical review before assigning treatment effects or healing times. No clinical replacement timer is supplied.',
        'G1.12': 'Manorial records distinguish officers, courts, obligations and local custom (S10). Estates, parishes, boroughs and Crown offices overlap rather than forming one population ladder. A fictional council must be labelled as such.',
        'G1.13': 'Coroners record fatal cases rather than all quarrels (S06); courts also preserve accusations, testimony and decisions. Do not turn an urban person-year rate into a probability that one village fight kills.',
        'G1.14': 'Liability depended on recipient, tenure, assessment and occasion (S10, S12, S13). A one-off levy, a rent, tithe and market toll are different obligations. Record actual collection separately from what was owed.',
        'G1.15': 'Markets and fairs had particular grants, locations and operating histories (S11). A charter is not proof a market functioned at the chosen date. Goods, money, unsold stock and return travel remain finite.',
        'G1.16': 'Account for distance, route, load, terrain, weather and rests. ORBIS uses sustained travel-day model rates, not hourly medieval road speeds.',
        'G1.17': 'Sowing and harvest met seasonal constraints; the reconstructed 1315–1317 crisis was correlated across years and places (S09). It supplies no independent annual famine probability or daily weather distribution.',
        'G1.18': 'Separate household heat/cooking from fuel already charged to workshops. The London aggregate reconstruction includes industry and must not be multiplied by household size as a domestic ration.',
        'G1.19': 'Apprenticeship joined household service and productive work with training and institutional access (S22). Contract years are not effective practice hours. Informal rural learning differed; no universal exponential gain curve is measured here.',
        'G1.20': 'Fatality records preserve selected incidents, not every blow or near miss. Actual contests depend on participants, circumstances and intervention. Keep historical evidence separate from Ian\'s lethality choice and Claude\'s resolver.',
        'G1.21': 'Religious calendars could date agreements and organize gatherings (S42). Estate rations and monastic accounts describe particular practices, not every lay household. Local observance, belief, capacity and participation need separate records.'
    }
    for k, v in practices.items():
        index[k]['practice'] = v
    combined = {'schema_version': 2, 'status': 'Proposed', 'runtime_adoption': False, 'base_engine_commit': BASE, 'topics': topics}
    write('data/research_tables_v2.json', combined)
    tables = '# G1 — Research tables v2\n\n'
    for t in topics:
        tables += '## ' + t['id'] + ' — ' + t['title'] + '\n\n| Quantity / unit | Low | Typical / anchor | High | Region and period | Basis / confidence | Sources and limits |\n| --- | --- | --- | --- | --- | --- | --- |\n'
        for r in t['measurements']:
            display = lambda v: 'Not established' if v is None else format(v, '.9g')
            links = ', '.join('[' + sid + '](' + by_source[sid]['url'] + ')' if sid in by_source else sid for sid in r['sources'])
            cells = [r['quantity'] + ' / ' + r['unit'], display(r['low']), display(r['typical']), display(r['high']),
                     r['region'] + '; ' + r['period'], r['basis'] + '; ' + r['confidence'], links + ': ' + r['notes']]
            tables += '| ' + ' | '.join(str(c).replace('|', '/') for c in cells) + ' |\n'
        tables += '\n' + t['practice'] + '\n\n'
    tables += 'Sources/locators: SOURCES_V2.md. See RESEARCH_METHOD_AND_ERRATA.md for transfer limits. Null is an evidence gap, not zero.\n'
    write('RESEARCH_TABLES_V2.md', tables)

    # Full-file candidates retain the current schema, including declared precision.
    materials = read('reference_engine/materials.json')
    proposal = deepcopy(materials)
    proposal['status'] = 'Proposed local-margin sensitivity; unadopted, not historical calibration'
    changes = []
    old_changes = read('prior_v1/data/proposed_changes.json')['changes']
    for c in old_changes:
        if c['file'] != 'materials.json':
            continue
        _, kind, key = c['path'].split('.')
        before = materials['value_in_barley'][kind][key]
        assert before == c['old'], (key, before, c['old'])
        proposal['value_in_barley'][kind][key] = c['proposed']
        changes.append({'file': 'materials.json', 'path': c['path'], 'current': before, 'proposed': c['proposed'],
                        'unit': c['unit'], 'sources': ['ENGINE', 'CALC'], 'confidence': 'high arithmetic; low historical calibration',
                        'basis': 'Experienced-worker cost sensitivity, not an observed market price'})
    for key, value in [('stone', 15), ('dressed_stone', 70)]:
        before = proposal['value_in_barley']['per_kg'][key]
        proposal['value_in_barley']['per_kg'][key] = value
        changes.append({'file': 'materials.json', 'path': 'value_in_barley.per_kg.' + key, 'current': before, 'proposed': value,
                        'unit': 'g barley-equivalent/kg', 'sources': ['ENGINE', 'CALC'], 'confidence': 'high arithmetic; low historical calibration',
                        'basis': 'Positive reference-worker margin before capital/transport/spoilage; not a historical quote'})
    write('candidate/materials.json', proposal)
    animals = read('reference_engine/animals.json')
    animal_candidate = deepcopy(animals)
    animal_candidate['status'] = 'Proposed regional fleece sensitivity; unadopted'
    assert animal_candidate['species']['sheep']['wool_g_per_year'] == 1200
    animal_candidate['species']['sheep']['wool_g_per_year'] = 800
    changes.append({'file': 'animals.json', 'path': 'species.sheep.wool_g_per_year', 'current': 1200, 'proposed': 800,
                    'unit': 'g/head/year', 'sources': ['S05'], 'confidence': 'medium regional anchor; low universal transfer',
                    'basis': 'Rounded vicinity of the earlier Peterborough fleece anchor, not an all-England mean'})
    write('candidate/animals.json', animal_candidate)
    currencies = read('reference_engine/currencies.json')
    currency_candidate = deepcopy(currencies)
    currency_candidate['status'] = 'Proposed chronology clarification; denominations and price level unchanged'
    note = ('Late-Republican/early-Imperial accounting needs a dated selection. Aureus availability and the '
            '25-denarius convention are not universal Republican circulation. The price level remains authored.')
    changes.append({'file': 'currencies.json', 'path': 'currencies.roman_republic.note',
                    'current': currencies['currencies']['roman_republic']['note'], 'proposed': note,
                    'unit': 'text', 'sources': ['S20'], 'confidence': 'medium chronological scope; price unqualified',
                    'basis': 'Clarification only; no denomination or numeric price-level change'})
    currency_candidate['currencies']['roman_republic']['note'] = note
    write('candidate/currencies.json', currency_candidate)
    write('data/proposed_changes_v2.json', {'schema_version': 1, 'status': 'Proposed', 'runtime_adoption': False,
          'base_engine_commit': BASE, 'changes': changes,
          'hold': ['production/building replacement rates lack qualified evidence', 'demography has no existing JSON loader format']})

    production = read('reference_engine/production.json')
    bands = [(0, F(61, 100)), (40, F(85, 100)), (65, F(1)), (100, F(121, 100))]
    wage = F(production['wages_in_barley_g_per_day']['skilled'], 8)
    def value(model, key, quantity):
        table = 'per_piece' if model['materials'][key]['kind'] == 'count' else 'per_kg'
        return F(quantity * model['value_in_barley'][table][key], 1 if table == 'per_piece' else 1000)
    margins = []
    tools = []
    for label, model in [('current', materials), ('candidate', proposal)]:
        for name, p in production['processes'].items():
            if 'output' not in p:
                continue
            inputs = p.get('inputs', {})
            if name == 'grind':
                inputs = {'barley': p['input_g']}
            expense = sum((value(model, k, q) for k, q in inputs.items()), F())
            revenue = value(model, p['output'], p['output_g']) + sum((value(model, k, q) for k, q in p.get('byproducts', {}).items()), F())
            wear = sum((value(model, t, 1) / model['items'][t]['wear_hours'] for t in p.get('tools', []) if model['items'][t]['wear_hours']), F())
            for skill, factor in bands:
                margins.append({'profile': label, 'process': name, 'skill': skill, 'throughput_factor': num(factor),
                    'material_cost': num(expense * factor), 'output_value': num(revenue * factor), 'amortized_tool_cost': num(wear),
                    'skilled_wage': num(wage), 'after_materials_tools_wage': num((revenue - expense) * factor - wear - wage)})
        forge = production['processes']['forge']
        for item in forge['makes_items']:
            recipe = model['items'][item]
            direct = sum((value(model, k, q) for k, q in recipe['materials_g'].items()), F())
            iron = recipe['materials_g']['iron']
            fuel = value(model, 'charcoal', F(iron * forge['charcoal_g_per_kg_iron'], 1000))
            seconds = F(iron * forge['labour_seconds_per_kg_iron'], 1000)
            for skill, factor in bands:
                pay = seconds / 3600 / factor * wage
                tools.append({'profile': label, 'item': item, 'skill': skill, 'input_and_fuel': num(direct + fuel),
                    'labour_hours': num(seconds / 3600 / factor), 'labour_value': num(pay),
                    'sale_value': num(value(model, item, 1)), 'margin': num(value(model, item, 1) - direct - fuel - pay)})
    write('data/margin_sensitivity_v2.json', {'schema_version': 1, 'base_engine_commit': BASE, 'runtime_adoption': False,
        'assumptions': ['Unrounded barley-equivalent accounting, not actual coin settlement or income',
          'Published proportional rate model; no execution of Engine production',
          'Uniform skilled opportunity wage, not a claim apprentices receive that wage',
          'Amortized tool wear where a process lists a tool; capital, hauling, idle time, spoilage and finite demand excluded',
          'Volume-priced goods follow the current table convention; this does not certify physical density or mass accounting'],
        'processes': margins, 'forged_items': tools})
    report = '# G3.2 — Proposed data and margin sensitivity\n\nFrozen 2ef source comparison. Read [the later source supplement](SOURCE_DELTA_OBSERVED.md) and use candidate_observed/ for observed 32a source; the earlier candidate is retained for reproduction.\n\n| File / field | Current | Proposed | Basis |\n| --- | --- | --- | --- |\n'
    for c in changes:
        report += '| ' + c['file'] + ': ' + c['path'] + ' | ' + str(c['current']).replace('|','/') + ' | ' + str(c['proposed']).replace('|','/') + ' | ' + c['basis'] + ' |\n'
    report += '\nAll files are separately proposed and inactive. Current precision fields and schema are retained. Old materials candidates must not overwrite newer source. Production/buildings remain reference-only; no unqualified replacement bills/rates are invented. Demographic constants are reviewed separately, not presented as an existing Engine JSON format.\n\n'
    report += '## Process comparison\n\n| Process | Skill | Current margin | Candidate margin |\n| --- | ---: | ---: | ---: |\n'
    for process in sorted({m['process'] for m in margins}):
        for skill, _ in bands:
            a = next(m for m in margins if m['profile']=='current' and m['process']==process and m['skill']==skill)
            b = next(m for m in margins if m['profile']=='candidate' and m['process']==process and m['skill']==skill)
            report += '| ' + process + ' | ' + str(skill) + ' | ' + format(a['after_materials_tools_wage'], '.3f') + ' | ' + format(b['after_materials_tools_wage'], '.3f') + ' |\n'
    report += '\nUnits are grams barley-equivalent per idealized worker-hour after materials, listed tool amortization and the full reference skilled wage. Inputs/outputs scale together. Remaining negative novice cases are exposed; the candidate is not a general-equilibrium or affordable-household result. Forge-item details and assumptions are in data/margin_sensitivity_v2.json. No simulation was run.\n'
    write('DATA_CANDIDATES_V2.md', report)

    area = F(43560) * F(3048,10000)**2
    harvest = [{'hours_per_day': h, 'seconds_per_100m2': float(F(5,2)*h*3600*100/area),
                'current_36000_ratio': float(F(36000)/(F(5,2)*h*3600*100/area))} for h in (8,10,12)]
    cumulative = lambda s: 48 * (1.045**s - 1) / .045
    learning = [{'skill': s, 'cumulative_practice_hours_from_zero': cumulative(s),
                 'years_at_1500_hours': cumulative(s)/1500} for s in (20,35,50,65,75,80,100)]
    grain = F(2500*365,3500)
    calculations = {'schema_version': 1, 'basis': 'Explicit analytic comparisons, not runtime outcomes',
        'international_acre_m2': float(area), 'reaping': harvest, 'learning': learning,
        'learning_time_basis': 'Effective credited practice, not elapsed or working years; ignores individual modifiers, teaching and work availability.',
        'grain_area_basis': 'One real-yield harvest, fully edible grain at the stated energy; processing losses, actual storage timing, fallow and pasture omitted.',
        'annual_grain_kg_2500kcal_3500kcal_perkg': float(grain),
        'real_barley_net_food_kg_per100m2_after_seed': 4.5,
        'required_sown_m2_before_dues_storage_fallow': float(grain/F(45,10)*100),
        'gross_harvest_tenth_before_seed_required_sown_m2': float(grain/F(39,10)*100),
        'tenth_after_seed_required_sown_m2': float(grain/F(405,100)*100),
        'daily_3bp_compounded_annual_loss_percent': (1-(1-.0003)**365)*100,
        'birth_daily_threshold_per10000': 28*100//365,
        'birth_probability_initial_365_always_eligible_days': 1-(1-(28*100//365)/10000)**365,
        'birth_probability_limits': 'Conditional initial risk only; illness, spouse, cooldown and other eligibility change the realized rate.',
        'four_91_day_periods': 364}
    write('data/calculations.json', calculations)
    write('data/demography_parameter_review.json', {'schema_version': 1, 'status': 'Source review; not an Engine loader format',
        'base_engine_commit': BASE, 'source_path': 'FulcrumEngine/runtime/demography.py', 'source_git_blob_sha': '98726cf2d22890fbab70da7ea692266cc18534e2',
        'current': {'births_per_year_x100': 28, 'birth_age_inclusive': [18,42], 'minimum_days_after_last_birth':365,
          'death_bands_age_less_than_percent': [[1,15],[5,5],[13,1],[50,1],[60,2],[70,4],[80,9],[90,18],[200,40]],
          'marry_ages_inclusive':[18,35], 'elder_food_need_age':60,'elder_job_age':65},
        'proposed_historical_replacements': None, 'confidence': 'high source transcription; low empirical calibration',
        'findings': ['Daily integer birth hazard differs from the annual label',
          'Age increments before birthday mortality-band selection, leaving the under-one band unused on that path',
          'ID-derived birthdays and newborn born_at need reconciliation before demographic calibration',
          'Food/job age cutoffs differ; do not infer universal historical retirement']})

    design = (ROOT/'reference_engine/LIVING_WORLD_DESIGN.md').read_text(encoding='utf-8')
    inventory, section, results = [], '', False
    for n, line in enumerate(design.splitlines(), 1):
        if re.match(r'^#{1,4} ', line):
            section, results = line, False
        if line.startswith('**Results') or line.startswith('**What the simulation shows'):
            results = True
        if not re.search(r'[0-9]', line):
            continue
        kind = 'reported_result' if results else 'parameter_or_example'
        if line.startswith('#') or re.search(r'1 December 2026|C[0-9]+\.[0-9]+|Phase [0-9]', line):
            kind = 'document_identity_or_reference' if not line.startswith('|') else kind
        group = ('abilities' if 'Stats, skills' in section else 'labour_care' if 'labour market' in section else
                 'engineering_and_community' if 'Small saves' in section else 'materials_and_world')
        inventory.append({'source_line':n,'section':section,'source_text':line,'kind':kind,'review_group':group,
             'assessment':'See THRESHOLD_REVIEW_V2; no historical truth or adoption inferred from numeric-line coverage'})
    write('data/numeric_line_inventory.json', {'schema_version':1,'source_commit':BASE,
          'source_path':'docs/engine/LIVING_WORLD_DESIGN.md','source_git_blob_sha':'093aa5b93fcb170b02429d0f1f69e547900b532b',
          'coverage':'Every line containing an ASCII digit in the retained source snapshot; not unnumbered semantic conditions',
          'numeric_lines':inventory})
    summary = {'topics':len(topics), 'measurements':sum(len(t['measurements']) for t in topics),
               'new_measurements':len(additions), 'sources':len(sources), 'numeric_source_lines':len(inventory),
               'process_margin_cases':len(margins), 'forge_margin_cases':len(tools), 'proposed_changes':len(changes)}
    write('data/derivation_summary.json', summary)
    statuses = []
    for i in range(1, 22):
        statuses.append({'id':'G1.'+str(i), 'status':'draft evidence; calibration incomplete',
                         'artifact':'RESEARCH_TABLES_V2.md', 'runtime_adoption':False})
    for identity, artifact, status in [
        ('G2.1','NAMES_V2.md','dated forms delivered; distributions incomplete'),
        ('G2.2','GREYWATER_CHARACTERS_V2.md','cast and cards proposed; integration pending'),
        ('G2.3','LINE_BANK_V2.md','authored lines delivered; selector not implemented'),
        ('G2.4','prior_v1/DESCRIPTIONS.md','descriptions delivered; current ID coverage checked'),
        ('G2.5','CULTURE_AND_FAITH_V2.md','bounded dossiers; local specialist work incomplete'),
        ('G2.6','OPENING_SCENES_V2.md','held writing and format proposals; no starts enabled'),
        ('G3.1','THRESHOLD_REVIEW_V2.md','current review delivered; U4 remains open'),
        ('G3.2','DATA_CANDIDATES_V2.md','partial proposed values; no unqualified replacements invented'),
        ('G3.3','DECISION_OPTIONS_V2.md','three stat options delivered; U1 remains open'),
        ('G3.4','DECISION_OPTIONS_V2.md','three balance options delivered; U3 remains open')]:
        statuses.append({'id':identity,'status':status,'artifact':artifact,'runtime_adoption':False})
    write('data/work_status_v2.json',{'schema_version':1,'items':statuses})
    options={'schema_version':1,'status':'Proposed','adopted':False,'source':'AUTHOR','confidence':'authored game options, not historical or clinical measurement',
        'stat_scale':[0,100],'ordinary_reference_band':[40,60],
        'stat_options':[
          {'id':'A','stats':['Strength','Endurance','Coordination','Wits','Perception','Presence']},
          {'id':'B','recommended_for_discussion':True,'stats':['Strength','Endurance','Agility','Dexterity','Wits','Perception','Presence','Resilience']},
          {'id':'C','stats':['Strength','Endurance','Agility','Dexterity','Wits','Perception','Presence','Resilience','Composure','Insight']}],
        'balance_options':[{'id':name,'ordinary_poor_household_days_below_5_food_days_percent_max':n}
                           for name,n in [('Gentle',5),('Standard',15),('Severe',25)]],
        'test_harvest_percentages':[100,70,40],'consecutive_bad_year_case_required':True}
    write('data/decision_options_v2.json',options)
    provenance_rows=[]
    for name in ('materials','animals','currencies','production','buildings','labour','abilities','greywater_cast','jobs'):
        for path,value in flatten(read('reference_engine/'+name+'.json')):
            if type(value) in (int,float):
                provenance_rows.append({'file':'reference_engine/'+name+'.json','path':path,'value':value,'sources':['ENGINE'],
                    'confidence':{'transcription':'high','historical_calibration':'low'},'basis':'Authored current Engine baseline, not newly calibrated'})
    for name in ('materials','animals','currencies'):
        lookup={c['path']:c for c in changes if c['file']==name+'.json'}
        for path,value in flatten(read('candidate/'+name+'.json')):
            if type(value) in (int,float):
                c=lookup.get(path)
                provenance_rows.append({'file':'candidate/'+name+'.json','path':path,'value':value,'sources':c['sources'] if c else ['ENGINE'],
                    'confidence':c['confidence'] if c else {'transcription':'high','historical_calibration':'low'},
                    'basis':c['basis'] if c else 'Unchanged current baseline; no new historical calibration'})
    write('data/value_provenance_v2.json',{'schema_version':1,'purpose':'Sidecar evidence; not an Engine loader format','values':provenance_rows})
    return summary


if __name__ == '__main__':
    print(json.dumps(derive()))
