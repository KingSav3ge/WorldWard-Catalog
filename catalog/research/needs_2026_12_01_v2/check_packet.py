"""Check this Catalog research handoff, not Engine mechanics or historical truth."""
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads((ROOT/path).read_text(encoding='utf-8'))


def leaves(obj, prefix=''):
    if isinstance(obj,dict):
        for k,v in obj.items():
            yield from leaves(v,prefix+'.'+k if prefix else k)
    elif isinstance(obj,list):
        for i,v in enumerate(obj):
            yield from leaves(v,prefix+'['+str(i)+']')
    else:
        yield prefix,obj


def check(*, allow_pending_validation=False):
    provenance=read('PROVENANCE_V2.json')
    assert provenance['runtime_adoption'] is False
    assert provenance['engine_reference']['commit']=='2ef630f133fdecc65afa98f4d337bc3b94a005fd'
    old=read('prior_v1/provenance.json')['preserved_files_sha256']
    assert len(old)==44
    for name,digest in old.items():
        assert hashlib.sha256((ROOT/'prior_v1'/name).read_bytes()).hexdigest()==digest,name
    sources=read('data/sources_v2.json')['sources']
    ids={s['id'] for s in sources}
    assert len(ids)==len(sources)
    topics=read('data/research_tables_v2.json')['topics']
    assert {t['id'] for t in topics}=={'G1.'+str(i) for i in range(1,22)}
    measurements=[]
    for t in topics:
        assert t['measurements'] and t['practice'].strip()
        for row in t['measurements']:
            measurements.append(row)
            assert row['topic']==t['id']
            assert row['region'] and row['period'] and row['unit'] and row['basis']
            assert row['confidence'] in ('high','medium','low')
            assert row['sources'] and set(row['sources'])<=ids
            values=[row[k] for k in ('low','typical','high') if row[k] is not None]
            assert all(type(x) in (int,float) and math.isfinite(x) for x in values)
            assert values==sorted(values),row['id']
    assert len({r['id'] for r in measurements})==len(measurements)==60
    assert len(read('data/research_additions.json')['rows'])==23
    current=read('reference_engine/materials.json')
    candidate=read('candidate/materials.json')
    changes=read('data/proposed_changes_v2.json')['changes']
    assert len(changes)==13
    for name in ('materials','animals','currencies'):
        before=dict(leaves(read('reference_engine/'+name+'.json')))
        after=dict(leaves(read('candidate/'+name+'.json')))
        assert before.keys()==after.keys()
        delta={k for k in before if before[k]!=after[k]}
        expected={'status'}|{r['path'] for r in changes if r['file']==name+'.json'}
        assert delta==expected,(name,delta,expected)
        for c in changes:
            if c['file']==name+'.json':
                assert before[c['path']]==c['current'] and after[c['path']]==c['proposed']
                assert c['sources'] and set(c['sources'])<=ids and c['confidence']
    for key in current['materials']:
        assert candidate['materials'][key]==current['materials'][key]
    base_cast=read('reference_engine/greywater_cast.json')
    cast=read('prior_v1/candidate/greywater_cast.json')
    assert len(cast['people'])==25 and len(cast['households'])==9
    for pid,p in base_cast['people'].items():
        assert cast['people'][pid]==p,pid
    for hh,h in base_cast['households'].items():
        assert cast['households'][hh]==h,hh
    assert cast['kin'][:len(base_cast['kin'])]==base_cast['kin']
    assert cast['affinity'][:len(base_cast['affinity'])]==base_cast['affinity']
    cards=read('data/greywater_character_cards_v2.json')['cards']
    assert {c['actor_id'] for c in cards}==set(cast['people'])
    assert all(c['effects_granted']==[] and c['knowledge_limit'] for c in cards)
    names=read('data/names_v2.json')['entries']
    assert len(names)==len({n['id'] for n in names})==41
    assert all(n['source'] in ids and n['locator'] and n['frequency_weight'] is None for n in names)
    lines=read('data/npc_line_bank_v2.json')['entries']
    assert len(lines)==len({e['id'] for e in lines})==len({e['text'] for e in lines})==78
    assert len({e['trait_style'] for e in lines})==13
    assert len({e['situation'] for e in lines})==6
    assert all(e['conditions'] and e['effects_granted']==[] for e in lines)
    desc=read('prior_v1/data/descriptions.json')
    expected={'materials':set(current['materials']),
              'buildings':set(read('reference_engine/buildings.json')['buildings']),
              'jobs':set(read('reference_engine/jobs.json')['jobs']),
              'animals':set(read('reference_engine/animals.json')['species'])}
    assert all(set(desc[k])==v for k,v in expected.items())
    openings=list((ROOT/'prior_v1/openings').glob('*.json'))
    assert len(openings)==9
    for p in openings:
        o=json.loads(p.read_text(encoding='utf-8'))
        assert o['approval']['launch_control_enabled'] is False,p.name
    scene_text=(ROOT/'OPENING_SCENES_V2.md').read_text(encoding='utf-8')
    passage_ids=re.findall(r'^## ([A-Z0-9]+-[0-9]{2}) —',scene_text,re.M)
    expected_passages={p+'-'+str(i).zfill(2) for p in ['H01','H02','H03','H04','H05','H06','N01','F01','MC1415'] for i in range(1,4)}
    assert len(passage_ids)==27 and set(passage_ids)==expected_passages
    conditions=(ROOT/'OPENING_CONDITIONS_V2.md').read_text(encoding='utf-8')
    assert all('| '+p+'-01/02/03 |' in conditions for p in ['H01','H02','H03','H04','H05','H06','N01','F01','MC1415'])
    design=(ROOT/'reference_engine/LIVING_WORLD_DESIGN.md').read_text(encoding='utf-8').splitlines()
    numeric=read('data/numeric_line_inventory.json')['numeric_lines']
    assert [(r['source_line'],r['source_text']) for r in numeric]==[(i,s) for i,s in enumerate(design,1) if re.search('[0-9]',s)]
    assert len(numeric)==328
    calc=read('data/calculations.json')
    acre=F(43560)*F(3048,10000)**2
    for row in calc['reaping']:
        expected_seconds=F(5,2)*row['hours_per_day']*3600*100/acre
        assert math.isclose(row['seconds_per_100m2'],float(expected_seconds),rel_tol=1e-12)
    assert math.isclose(calc['required_sown_m2_before_dues_storage_fallow'],float(F(2500*365,3500)/F(45,10)*100),rel_tol=1e-12)
    assert calc['birth_daily_threshold_per10000']==7
    assert math.isclose(calc['birth_probability_initial_365_always_eligible_days'],1-(F(9993,10000)**365),rel_tol=1e-12)
    for row in calc['learning']:
        assert math.isclose(row['cumulative_practice_hours_from_zero'],sum(48*1.045**s for s in range(row['skill'])),rel_tol=1e-12)
    margins=read('data/margin_sensitivity_v2.json')
    assert len(margins['processes'])==104 and len(margins['forged_items'])==40
    ref=[r for r in margins['processes'] if r['profile']=='candidate' and r['skill']==65]
    assert len(ref)==13 and all(r['after_materials_tools_wage']>0 for r in ref)
    quarry=next(r for r in ref if r['process']=='quarry')
    assert quarry['after_materials_tools_wage']==float(F(2250)-F(8500,800)-F(1500))
    dress=next(r for r in ref if r['process']=='dress')
    assert dress['after_materials_tools_wage']==400
    statuses=read('data/work_status_v2.json')['items']
    assert {r['id'] for r in statuses}==({'G1.'+str(i) for i in range(1,22)}|{'G2.'+str(i) for i in range(1,7)}|{'G3.'+str(i) for i in range(1,5)})
    assert len(statuses)==31 and all(r['runtime_adoption'] is False for r in statuses)
    values=read('data/value_provenance_v2.json')['values']
    supplied={(r['file'],r['path']):r for r in values}
    assert len(supplied)==len(values)
    for folder,nameset in [('reference_engine',('materials','animals','currencies','production','buildings','labour','abilities','greywater_cast','jobs')),
                           ('candidate',('materials','animals','currencies'))]:
        for name in nameset:
            file=folder+'/'+name+'.json'
            for path,value in leaves(read(file)):
                if type(value) in (int,float):
                    record=supplied.pop((file,path))
                    assert record['value']==value and record['confidence'] and set(record['sources'])<=ids
    assert not supplied
    options=read('data/decision_options_v2.json')
    assert options['adopted'] is False and options['stat_scale']==[0,100]
    assert [len(o['stats']) for o in options['stat_options']]==[6,8,10]
    # Later source: retain every new material and apply only the reviewed deltas.
    observed=read('reference_observed/materials.json')
    observed_candidate=read('candidate_observed/materials.json')
    assert len(observed['materials'])==84 and observed_candidate['materials']==observed['materials']
    changed=[]
    for path,value in leaves(observed):
        actual=dict(leaves(observed_candidate)).get(path)
        if value!=actual:
            changed.append(path)
    assert set(changed)=={'status'}|{c['path'] for c in changes if c['file']=='materials.json'}
    assert set(dict(leaves(observed)))==set(dict(leaves(observed_candidate)))
    for name in ('animals','currencies'):
        assert read('candidate_observed/'+name+'.json')==read('candidate/'+name+'.json')
    delta=read('data/source_delta_observed.json')
    assert len(delta['comparisons'])==12 and sum(x['unchanged'] for x in delta['comparisons'])==7
    lines=read('data/numeric_line_delta_observed.json')['added_or_replaced_numeric_lines']
    assert len(lines)==39
    latest_lines=(ROOT/'reference_observed/LIVING_WORLD_DESIGN.md').read_text(encoding='utf-8').splitlines()
    assert all(latest_lines[r['observed_line']-1]==r['text'] for r in lines)
    supplement=(ROOT/'SOURCE_DELTA_OBSERVED.md').read_text(encoding='utf-8')
    extra=set(observed['materials'])-set(current['materials'])
    assert len(extra)==10 and all('| '+key+' |' in supplement for key in extra)
    later=read('data/margins_observed.json')
    assert later['wage_scenarios_g_barley_equivalent_per_hour']=={
        'skilled_opportunity_table':1500,'adopted_day_hire':750,'adopted_harvest_hire':1000}
    assert len(later['processes'])==384 and len(later['forged_items'])==120
    # Independent invariant: only the hourly cost differs among wage scenarios.
    for row in later['processes']:
        assert math.isclose(row['margin'],row['output_value']-row['material_cost']-row['tool_amortization']-row['hourly_wage'],abs_tol=1e-8)
        if row['process']=='quarry' and row['skill']==65 and row['price_profile']=='candidate':
            assert math.isclose(row['margin'],2250-8500/800-row['hourly_wage'],abs_tol=1e-8)
    observed_values=read('data/numeric_provenance_observed.json')['values']
    observed_supplied={(r['file'],r['path']):r for r in observed_values}
    assert len(observed_supplied)==len(observed_values)==473
    for name in ('materials','production','labour','cooking'):
        file='reference_observed/'+name+'.json'
        for path,value in leaves(read(file)):
            if type(value) in (int,float):
                record=observed_supplied.pop((file,path))
                assert record['value']==value and delta['commit'] in record['source'] and record['confidence']
    assert not observed_supplied
    broken=[]
    for p in ROOT.rglob('*.md'):
        for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            if re.match(r'^[A-Za-z]+:',link) or link.startswith('#'):
                continue
            dest=(p.parent/unquote(link.split('#')[0])).resolve()
            if allow_pending_validation and dest.name=='VALIDATION_V2.md':
                continue
            if not dest.exists():
                broken.append((p.relative_to(ROOT).as_posix(),link))
    assert not broken,broken
    assert not (ROOT/'prior_v1/reference/NEEDS_LIST.md').exists()
    return {'status':'passed','research_topics':21,'measurements':60,'new_measurements':23,'sources':len(sources),
            'preserved_prior_files':44,'current_material_precisions_preserved':len(current['materials']),
            'cast_people':25,'character_cards':25,'name_forms':41,'new_lines':78,'opening_passages':27,
            'disabled_opening_proposals':9,'numeric_lines_covered':328,'process_margin_cases':104,'forge_margin_cases':40,
            'proposed_changes':13,'numeric_values_with_provenance':len(values),'G_items_accounted_for':31,'description_counts':{k:len(v) for k,v in expected.items()},
            'later_source_materials':84,'later_added_numeric_lines':39,'later_material_descriptions':10,
            'later_process_cases':384,'later_forge_cases':120,'later_numeric_provenance':473,
            'runtime_or_historical_qualification':False}


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allow-pending-validation',action='store_true')
    args=parser.parse_args()
    print(json.dumps(check(allow_pending_validation=args.allow_pending_validation)))
