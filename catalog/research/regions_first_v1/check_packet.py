"""Check the Catalog evidence packet, not an Engine region."""
from fractions import Fraction as F
import hashlib,json,math,re
from pathlib import Path
from urllib.parse import unquote
ROOT=Path(__file__).resolve().parent
def read(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
def check():
    src=read('sources.json')['sources']; ids={s['id'] for s in src}
    assert len(ids)==len(src)==18
    assert all(all(s.get(k) for k in ('author','title','year','url','locator','limits')) for s in src)
    rows=read('data/research_rows.json')['rows']
    assert len(rows)==len({r['id'] for r in rows})==66
    for r in rows:
        assert r['source'] in ids and all(r[k] for k in ('unit','region','period','locator','confidence'))
        v=[r[k] for k in ('low','typical','high') if r[k] is not None]
        assert v==sorted(v) and all(type(x) in (int,float) and math.isfinite(x) for x in v)
        if r['kind']=='evidence_gap': assert r['source']=='GAP' and not v
        if r['kind']=='seasonal_window': assert r['typical'] is None and 1<=r['low']<=r['high']<=12
    assert sum(r['kind']=='evidence_gap' for r in rows)==8
    assert sum(r['source']=='MO' for r in rows)==49
    model=read('data/climate_normals.json'); months=model['months']
    assert model['runtime_adoption'] is False and model['period']=='1991–2020' and model['uncertainty_distribution'] is None
    assert [m['month'] for m in months]==['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec']
    for m in months:
        assert m['mean_daily_min_c']<=m['mean_daily_max_c'] and m['rainfall_mm']>=0 and 0<=m['air_frost_days']<=31
        assert m['source']=='MO' and m['confidence']['medieval_local_applicability']=='low'
        for k in ('mean_daily_max_c','mean_daily_min_c','rainfall_mm','air_frost_days'):
            r=next(r for r in rows if r['quantity']==m['month']+': '+k)
            assert r['typical']==m[k] and r['low'] is None and r['high'] is None
    calc=read('data/calculations.json')
    # Independent geometry: one millimetre over a 100 m x 100 m square.
    assert calc['rain_litres_per_ha_per_mm']==100*100*F(1,1000)*1000==10000
    rain=sum(F(str(m['rainfall_mm'])) for m in months)
    assert float(rain)==calc['sum_monthly_rain_mm']
    assert abs(rain-F(str(calc['published_annual_rain_mm'])))<=F(7,100)
    assert [F(1,2)*10000/1000,F(1)*10000/1000]==calc['uniform_peat_depth_increment_m3_per_ha_per_year']
    assert [1000/F(1),1000/F(1,2)]==calc['constant_depth_rate_years_for_1m']
    resources=read('data/resource_constraints.json')
    assert resources['runtime_adoption'] is False and len(resources['resources'])==len({x['id'] for x in resources['resources']})==11
    for r in resources['resources']:
        assert r['sources'] and set(r['sources'])<=ids and r['confidence'] and r['conservation']
        assert r['initial_quantity'] is None and r['renewal_rate'] is None and r['runtime_adoption'] is False
    bundle=read('data/habitat_passages.json'); parts=bundle['passages']
    assert bundle['runtime_adoption'] is False and len(parts)==len({p['id'] for p in parts})==len({p['text'] for p in parts})==16
    assert len({p['cover'] for p in parts})==8
    prose=(ROOT/'HABITAT_PASSAGES.md').read_text(encoding='utf-8')
    for p in parts:
        assert p['id'] in prose and p['text'] in prose and p['conditions'] and p['missing_support']
        assert p['effects']==[] and p['grants_access'] is False and p['sets_private_knowledge'] is False
    manifest=read('source_manifest.json')
    assert manifest['runtime_adoption'] is False and manifest['publication']['new_pull_request'] is False
    assert manifest['engine_reference']['commit']=='638e0ae2e7117b486b52c82133cd886ec19f828f'
    for r in manifest['engine_reference']['files']:
        assert hashlib.sha256((ROOT/r['snapshot']).read_bytes()).hexdigest()==r['snapshot_sha256']
        canon=json.dumps(read(r['snapshot']),sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
        assert hashlib.sha256(canon).hexdigest()==r['canonical_json_sha256']
    cast=read('reference/greywater_cast.json'); ab=read('reference/abilities.json')
    assert len(cast['people'])==11 and len(cast['households'])==4
    assert len(ab['stats'])==8 and len(ab['skills'])==22 and len(ab['traits'])==13
    jobs=read('reference/jobs.json')['jobs']
    assert all(p['job'] in jobs for p in cast['people'].values())
    broken=[]
    for p in ROOT.rglob('*.md'):
        for href in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            if re.match(r'^[A-Za-z]+:',href) or href.startswith('#'): continue
            if not (p.parent/unquote(href.split('#')[0])).exists(): broken.append((p.name,href))
    assert not broken,broken
    assert not any(p.name.startswith('NEEDS_LIST') for p in ROOT.rglob('*'))
    return dict(status='passed',research_records=66,explicit_gaps=8,climate_normals=49,monthly_records=12,sources=18,external_sources=15,resource_constraints=11,habitat_passages=16,original_cast_references=11,engine_world_executed=False)
if __name__=='__main__': print(json.dumps(check()))
