"""Render research tables and dimensional examples; no Engine execution."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))
def write(name,value):
    text=value.rstrip()+'\n' if isinstance(value,str) else json.dumps(value,indent=2,ensure_ascii=False)+'\n'
    (ROOT/name).write_text(text,encoding='utf-8',newline='\n')

def derive():
    for name in ('sources.json','data/climate_normals.json','data/research_rows.json','data/resource_constraints.json','data/habitat_passages.json'):
        write(name,read(name))
    sources=read('sources.json')['sources']
    source={x['id']:x for x in sources}
    text='# Sources and scope\n\nOnly the stated passages were used. No source PDFs, images, maps or bulk prose are imported.\n\n'
    for s in sources:
        text+='## '+s['id']+'\n\n'+s['author']+'. '+s['year']+'. ['+s['title']+']('+s['url']+'). '+s['locator']+'.\n\n'+s['limits']+'\n\n'
    write('SOURCES.md',text)
    climate=read('data/climate_normals.json')['months']
    report='# G1 — R1 evidence tables\n\n'
    report+='| Month | Mean daily max °C | Mean daily min °C | Rainfall mm/month | Air-frost days/month | Low/high distribution bounds |\n| --- | ---: | ---: | ---: | ---: | --- |\n'
    for m in climate:
        report+='| '+m['month']+' | '+' | '.join(format(m[k],'.2f') for k in ('mean_daily_max_c','mean_daily_min_c','rainfall_mm','air_frost_days'))+' | Not estimated |\n'
    report+='\n[MO]('+source['MO']['url']+'): UK aggregate, 1991–2020; high transcription confidence, low local medieval applicability. These are distinct monthly normals, not temperature extremes or percentile bounds. Annual rainfall is 1,162.67 mm. No daily weather distribution is supplied.\n\n'
    report+='## Other observations and explicit gaps\n\n| Quantity / unit | Low | Anchor | High | Place / period | Source / locator | Limits |\n| --- | ---: | ---: | ---: | --- | --- | --- |\n'
    rows=read('data/research_rows.json')['rows']
    show=lambda x:'Not estimated' if x is None else format(x,'.9g')
    for r in rows:
        if r['source']=='MO':
            continue
        cells=[r['quantity']+' / '+r['unit'],show(r['low']),show(r['typical']),show(r['high']),r['region']+'; '+r['period'],'['+r['source']+']('+source[r['source']]['url']+'); '+r['locator'],r['note']]
        report+='| '+' | '.join(c.replace('|','/') for c in cells)+' |\n'
    report+='\nNumeric transcription confidence is high where a cited value exists. Historical-site application remains unqualified. Calendar bounds are coarse month encodings with partial-month qualifiers. Null is missing evidence, not zero.\n\n'
    report+='## How the evidence was produced and how to use it\n\n'
    report+='OWDA uses tree rings to reconstruct summer soil-moisture conditions. Its 1315 map supports a wet event with spatial differences; it supplies neither a disaster probability nor winter temperature. Local historical calibration is still required.\n\n'
    report+='Peat accumulation is a slow depth process, not a cut-fuel allowance after drainage or extraction. No density or recoverable stock is inferred.\n\n'
    report+='Roe guidance describes conditional births and seasonal behavior. The leaflet gives normal litters of one/two with exceptional triplets; the BDS webpage says usually two/three. The broad range is retained without selecting a typical count. Net growth and historical density remain unknown.\n\n'
    report+='Trout guidance connects spawning with water/substrate, not fish density or survival. Hazel first-fruit recording marks an observed event, not crop abundance or the duration of available food.\n\n'
    report+='Clay composition describes industrial raw feed; a deposit still needs identification and process selection. No modern output or occurrence probability is imported. Woodland and soil/cover distinctions are in R1_HANDOFF.md.\n'
    write('RESEARCH.md',report)
    rain=sum(F(str(m['rainfall_mm'])) for m in climate)
    water=F(10000)*F(1,1000)*1000
    calculations={'source':'CALC','confidence':'Exact dimensional arithmetic under explicit assumptions; no ecological calibration',
      'hectare_m2':10000,'litres_per_m3':1000,'rain_litres_per_ha_per_mm':int(water),
      'sum_monthly_rain_mm':float(rain),'published_annual_rain_mm':1162.67,'monthly_versus_annual_difference_mm':float(rain-F('1162.67')),
      'uniform_peat_depth_increment_m3_per_ha_per_year':[5,10],'constant_depth_rate_years_for_1m':[1000,2000],
      'limits':['Rainfall is not available/potable water; runoff/infiltration remain unselected.',
                'Uniform active peat area and constant depth rates are hypothetical dimensional examples.',
                'Peat volume is not dry fuel mass; compaction, hydrology and disturbance are omitted.']}
    write('data/calculations.json',calculations)
    manifest=read('source_manifest.json')
    for r in manifest['engine_reference']['files']:
        file='reference/'+r['path'].rsplit('/',1)[1]
        canonical=json.dumps(read(file),sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
        r.update(snapshot=file,snapshot_sha256=hashlib.sha256((ROOT/file).read_bytes()).hexdigest(),canonical_json_sha256=hashlib.sha256(canonical).hexdigest())
    write('source_manifest.json',manifest)
    return {'records':len(rows),'months':len(climate),'sources':len(sources),'world_execution':False}

if __name__=='__main__':
    print(json.dumps(derive()))
