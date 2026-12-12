"""Run deterministic local quality gates; browser test opt-in on local machines, required in CI."""
from pathlib import Path
import subprocess,sys,argparse,json,time
R=Path(__file__).resolve().parents[1];P=R/'reports';P.mkdir(exist_ok=True)
a=argparse.ArgumentParser();a.add_argument('--release',action='store_true');a.add_argument('--browser',action='store_true');a.add_argument('--base',default='https://a562643376.github.io/AIPM/');args=a.parse_args()
py=sys.executable
steps=[('build',[py,'scripts/build.py','--base',args.base]+(['--release'] if args.release else [])),('validate',[py,'scripts/validate.py']),('p0',[py,'scripts/audit_p0.py']),('schema',[py,'scripts/audit_schema_v54.py']),('knowledge',[py,'scripts/audit_v55.py']),('public_copy',[py,'scripts/audit_public_copy.py']),('enhancement',[py,'scripts/audit_v57.py']+(['--release'] if args.release else [])),('webmcp_syntax',['node','--check','assets/js/webmcp.js']),('webmcp_tools',['node','tests/webmcp-test.cjs']),('webmcp_output',[py,'scripts/check_webmcp_output.py']),('indexnow_unit',[py,'tests/test_indexnow.py']),('live_retry_unit',[py,'tests/test_verify_live.py']),('learning_guidance',[py,'tests/test_learning_guidance.py']),('wechat_media',[py,'tests/test_wechat_media.py'])]
if args.browser:steps.append(('browser',[py,'scripts/browser_tech_v57.py']))
records=[]
for n,c in steps:
 start=time.monotonic();p=subprocess.run(c,cwd=R,capture_output=True,text=True);(P/f'v57-gate-{n}.txt').write_text(p.stdout+p.stderr);records.append({'step':n,'returncode':p.returncode,'elapsed_seconds':round(time.monotonic()-start,2)});print(n,p.returncode,flush=True)
 if p.returncode:
  print((p.stdout+p.stderr)[-12000:],flush=True);break
report={'mode':'release' if args.release else 'candidate','passed':len(records)==len(steps) and all(x['returncode']==0 for x in records),'steps':records,'browser_requested':args.browser};(P/'v57-quality-gate.json').write_text(json.dumps(report,indent=2));raise SystemExit(not report['passed'])
