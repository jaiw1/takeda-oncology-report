"""Build data.json from EMA's medicines JSON report and Eurostat hlth_cd_asdr2 (standardised death rates)."""
import json, sys, datetime as dt
ema = json.load(open(sys.argv[1]))['data']
def ds(s):
    try: return dt.datetime.strptime(s, '%d/%m/%Y').date()
    except Exception: return None
# portfolio
PORT = {'Fruzaqla': 'C18-C21', 'Iclusig': 'C91-C95', 'Ninlaro': 'C88_C90_C96', 'Zejula': 'C56'}
port = []
for x in ema:
    if x['category'] == 'Human' and x['name_of_medicine'] in PORT:
        port.append({k: x[k] for k in ['name_of_medicine','international_non_proprietary_name_common_name','therapeutic_area_mesh','marketing_authorisation_developer_applicant_holder','medicine_status','marketing_authorisation_date','european_commission_decision_date','conditional_approval','orphan_medicine','accelerated_assessment','revision_number','medicine_url']} | {'icd10': PORT[x['name_of_medicine']]})
# oncology landscape: ATC L01, human, ever authorised
onc = []
for x in ema:
    if x['category'] != 'Human' or not str(x['atc_code_human']).startswith('L01'): continue
    d = ds(x['marketing_authorisation_date'])
    if not d: continue
    onc.append([x['name_of_medicine'], d.year, x['marketing_authorisation_developer_applicant_holder'], x['medicine_status'], x['generic'] == 'Yes' or x['biosimilar'] == 'Yes', x['orphan_medicine'] == 'Yes', x['therapeutic_area_mesh']])
# eurostat
def load(f, sex):
    d = json.load(open(f)); dims = d['id']; size = d['size']
    idx = {k: d['dimension'][k]['category']['index'] for k in dims}
    inv = {k: {v: kk for kk, v in idx[k].items()} for k in dims}
    out = []
    for flat, v in d['value'].items():
        flat = int(flat); pos = []
        for s in reversed(size): pos.append(flat % s); flat //= s
        pos = list(reversed(pos)); rec = {k: inv[k][p] for k, p in zip(dims, pos)}
        g = rec['geo']
        if len(g) == 2 or g == 'EU27_2020':
            out.append([rec['icd10'], sex, g, int(rec['time']), v])
    labels = d['dimension']['geo']['category']['label']
    return out, labels
a, lab = load(sys.argv[2], 'T'); b, _ = load(sys.argv[3], 'F')
rates = [r for r in a if r[0] != 'C56'] + b
geos = sorted({r[2] for r in rates})
out = {'portfolio': port, 'oncology': onc, 'rates': rates, 'geo': {g: lab.get(g, g) for g in geos},
       'ema_meta': json.load(open(sys.argv[1]))['meta'] if 'meta' in json.load(open(sys.argv[1])) else {}}
json.dump(out, open(sys.argv[4], 'w'), separators=(',', ':'))
print(len(port), 'products;', len(onc), 'oncology medicines;', len(rates), 'rate rows;', len(geos), 'geos')
print([ (p['name_of_medicine'], p['marketing_authorisation_developer_applicant_holder']) for p in port])
