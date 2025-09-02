import json
def load_registry(p): return json.load(open(p,'r',encoding='utf-8'))
def validate_plan(plan, registry):
    if not isinstance(plan, dict) or plan.get('type')!='plan': return False, 'not a plan'
    steps = plan.get('steps')
    if not isinstance(steps, list) or not steps: return False, 'missing steps'
    tools = {t['name']: t for t in registry['tools']}
    for i, st in enumerate(steps):
        if 'tool' not in st or 'input' not in st: return False, f'step {i} missing tool/input'
        if st['tool'] not in tools: return False, f'unknown tool {st["tool"]}'
        if st['tool']=='fs.write_file' and not st['input'].get('path','').startswith('sandbox/'):
            return False, 'fs.write_file must target sandbox/'
    return True, 'ok'
