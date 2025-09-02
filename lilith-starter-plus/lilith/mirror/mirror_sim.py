import json, argparse, os, shutil

def run_step(step, root):
    t = step['tool']
    if t == 'fs.write_file':
        p = os.path.join(root, step['input']['path'])
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p,'w',encoding='utf-8') as f: f.write(step['input']['content'])
        return {'ok':True}
    elif t == 'template.render':
        tfile = 'overlays/commons/templates/CoqModule@1.txt'
        if not os.path.exists(tfile): return {'ok':False, 'error':'template not found'}
        txt = open(tfile,'r',encoding='utf-8').read().replace('{{module}}','Core')
        with open(os.path.join(root,'.last_render.txt'),'w',encoding='utf-8') as f: f.write(txt)
        return {'ok':True}
    elif t == 'diff.preview':
        return {'ok':True}
    return {'ok':False,'error':'unknown tool ' + t}

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--plan', required=True)
    ap.add_argument('--report', required=True)
    a=ap.parse_args()
    plan = json.load(open(a.plan,'r',encoding='utf-8'))
    tmp = '.lilith/tmp/mirror_sandbox'
    if os.path.exists(tmp): shutil.rmtree(tmp)
    os.makedirs(tmp, exist_ok=True)
    ok=True; errors=[]
    if plan.get('type')=='plan':
        for i, st in enumerate(plan['steps']):
            r = run_step(st, tmp)
            if not r.get('ok'):
                ok=False; errors.append({'step':i,'error':r.get('error')}); break
    else:
        ok=False; errors.append({'error':'not a plan'})
    json.dump({'ok':ok,'errors':errors,'tmp_root':tmp}, open(a.report,'w',encoding='utf-8'), indent=2)
    print(json.dumps({'ok':ok,'errors':errors}))
