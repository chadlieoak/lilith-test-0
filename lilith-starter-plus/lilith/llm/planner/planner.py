import json, argparse, os
from llm.autoshaper.shaper import autoshape
from tools.validator import load_registry, validate_plan

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--registry', required=True)
    ap.add_argument('--observation', required=True)
    ap.add_argument('--task', required=True)
    ap.add_argument('--out', required=True)
    a=ap.parse_args()
    reg = load_registry(a.registry)
    obs = json.load(open(a.observation,'r',encoding='utf-8'))
    task = json.load(open(a.task,'r',encoding='utf-8'))
    shaped = autoshape(task.get('prompt','tool: fs.write_file path=sandbox/README.md content="Hello"'))
    if shaped.get('type')=='plan':
        ok, why = validate_plan(shaped, reg)
        if not ok:
            shaped = {'type':'gap','need':{'action':'FixPlan','reason': why}}
    os.makedirs('.lilith/tmp', exist_ok=True)
    json.dump(shaped, open(a.out,'w',encoding='utf-8'), indent=2)
    print('[planner] wrote', a.out)
