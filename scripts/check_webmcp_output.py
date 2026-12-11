import json,jsonschema
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'reports/v57-webmcp-results.json'
r=json.loads(p.read_text()); errors=[]
for name,schema in r['schemas'].items():
 jsonschema.Draft202012Validator.check_schema(schema)
validators={k:jsonschema.Draft202012Validator(v) for k,v in r['schemas'].items()}
for x in r['results']:
 for e in validators[x['tool']].iter_errors(x['response']):errors.append({'tool':x['tool'],'error':e.message[:300]})
q=p.with_name('v57-webmcp-audit.json');s=json.loads(q.read_text());s['output_schema_cases']=len(r['results']);s['output_schema_errors']=errors;q.write_text(json.dumps(s,ensure_ascii=False,indent=2));p.unlink();print('Output schemas',len(r['results']),len(errors));raise SystemExit(bool(errors))
