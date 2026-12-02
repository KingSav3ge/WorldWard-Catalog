"""Review a later pinned source without rewriting the earlier research snapshot."""
from copy import deepcopy
from fractions import Fraction as F
import difflib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
OBSERVED = '32a20f9d5aafe2d79388df5ffcd04d42a3e0a622'


def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))


def write(name, value):
    target = ROOT/name
    assert target.resolve().is_relative_to(ROOT.resolve())
    target.parent.mkdir(parents=True, exist_ok=True)
    content = value if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False)+'\n'
    target.write_text(content, encoding='utf-8', newline='\n')


def leaves(value, prefix=''):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from leaves(child, prefix+'.'+key if prefix else key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from leaves(child, prefix+'['+str(index)+']')
    else:
        yield prefix, value


def reconcile():
    materials = read('reference_observed/materials.json')
    candidate = deepcopy(materials)
    changes = read('data/proposed_changes_v2.json')['changes']
    for change in changes:
        if change['file'] != 'materials.json':
            continue
        target = candidate
        parts = change['path'].split('.')
        for key in parts[:-1]:
            target = target[key]
        assert target[parts[-1]] == change['current']
        target[parts[-1]] = change['proposed']
    candidate['status'] = 'Proposed local-margin sensitivity; rebased on observed source; unadopted, not historical calibration'
    write('candidate_observed/materials.json', candidate)
    assert len(materials['materials']) == 84
    assert all(candidate['materials'][k] == v for k, v in materials['materials'].items())
    for file in ('animals','currencies'):
        # The source tree proves these files unchanged; retain the existing proposal.
        write('candidate_observed/'+file+'.json', read('candidate/'+file+'.json'))

    old = (ROOT/'reference_engine/LIVING_WORLD_DESIGN.md').read_text(encoding='utf-8').splitlines()
    new = (ROOT/'reference_observed/LIVING_WORLD_DESIGN.md').read_text(encoding='utf-8').splitlines()
    added = []
    for tag, a, b, c, d in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
        if tag not in ('insert','replace'):
            continue
        for i in range(c,d):
            if re.search(r'[0-9]',new[i]):
                added.append({'observed_line':i+1,'text':new[i],
                              'review':'Wages/cooking supplement in SOURCE_DELTA_OBSERVED.md; reported runs are source claims, not rerun here'})
    write('data/numeric_line_delta_observed.json', {'base_commit':OBSERVED,'added_or_replaced_numeric_lines':added})

    production = read('reference_observed/production.json')
    labour = read('reference_observed/labour.json')['profiles']['labour-1']
    # Distinct cost scenarios: the skilled opportunity table was NOT replaced by day-hire wages.
    wages = {'skilled_opportunity_table': F(production['wages_in_barley_g_per_day']['skilled'],8),
             'adopted_day_hire': F(labour['wages_g_per_day']['day'],8),
             'adopted_harvest_hire': F(labour['wages_g_per_day']['harvest'],8)}
    bands = [(0,F(61,100)),(40,F(85,100)),(65,F(1)),(100,F(121,100))]
    def value(model,key,quantity):
        table = 'per_piece' if model['materials'][key]['kind']=='count' else 'per_kg'
        return F(quantity*model['value_in_barley'][table][key],1 if table=='per_piece' else 1000)
    margins, forged = [], []
    for label, model in [('observed',materials),('candidate',candidate)]:
        for name,p in production['processes'].items():
            if 'output' not in p:
                continue
            inputs = {'barley':p['input_g']} if name=='grind' else p.get('inputs',{})
            expense = sum((value(model,k,q) for k,q in inputs.items()),F())
            revenue = value(model,p['output'],p['output_g'])+sum((value(model,k,q) for k,q in p.get('byproducts',{}).items()),F())
            wear = sum((value(model,t,1)/model['items'][t]['wear_hours'] for t in p.get('tools',[]) if model['items'][t]['wear_hours']),F())
            for skill,factor in bands:
                for scenario,wage in wages.items():
                    margins.append({'price_profile':label,'process':name,'skill':skill,'throughput_factor':float(factor),
                        'wage_scenario':scenario,'hourly_wage':float(wage),'output_value':float(revenue*factor),
                        'material_cost':float(expense*factor),'tool_amortization':float(wear),
                        'margin':float((revenue-expense)*factor-wear-wage)})
        forge=production['processes']['forge']
        for item in forge['makes_items']:
            recipe=model['items'][item]
            direct=sum((value(model,k,q) for k,q in recipe['materials_g'].items()),F())
            iron=recipe['materials_g']['iron']
            fuel=value(model,'charcoal',F(iron*forge['charcoal_g_per_kg_iron'],1000))
            hours=F(iron*forge['labour_seconds_per_kg_iron'],1000*3600)
            for skill,factor in bands:
                for scenario,wage in wages.items():
                    forged.append({'price_profile':label,'item':item,'skill':skill,'wage_scenario':scenario,
                        'labour_hours':float(hours/factor),'labour_value':float(hours/factor*wage),
                        'input_and_fuel':float(direct+fuel),'sale_value':float(value(model,item,1)),
                        'margin':float(value(model,item,1)-direct-fuel-hours/factor*wage)})
    assert len(margins)==384 and len(forged)==120
    write('data/margins_observed.json', {'base_engine_commit':OBSERVED,'runtime_adoption':False,
        'wage_scenarios_g_barley_equivalent_per_hour':{k:float(v) for k,v in wages.items()},
        'limits':['Analytic proportional rates only; not Engine execution, sales, cash availability or household affordability',
                  'Day-hire wages do not replace skilled opportunity costs; servants require separate meals and maintenance',
                  'No capital, hauling, demand, idle time, spoilage or physical density qualification'],
        'processes':margins,'forged_items':forged})
    numeric=[]
    for file in ('materials','production','labour','cooking'):
        for path,v in leaves(read('reference_observed/'+file+'.json')):
            if type(v) in (int,float):
                numeric.append({'file':'reference_observed/'+file+'.json','path':path,'value':v,
                    'source':'https://github.com/KingSav3ge/Fulcrum-Engine/blob/'+OBSERVED+'/FulcrumEngine/data/'+file+'.json',
                    'confidence':'High transcription; historical calibration not established'})
    write('data/numeric_provenance_observed.json',{'base_engine_commit':OBSERVED,'values':numeric})
    provenance=read('PROVENANCE_V2.json')
    provenance['later_source_observation']={'commit':OBSERVED,'original_reference_retained':True,
        'comparison':'data/source_delta_observed.json','supplement':'SOURCE_DELTA_OBSERVED.md',
        'candidate_material_count':84,'qualification':'Dated delta only; not a continuously tracking head or joined-release qualification'}
    write('PROVENANCE_V2.json',provenance)
    return {'observed_materials':84,'added_numeric_lines':len(added),'numeric_values_with_observed_provenance':len(numeric),
            'observed_process_cases':len(margins),'observed_forge_cases':len(forged),'runtime_execution':False}


if __name__=='__main__':
    print(json.dumps(reconcile()))
