import os, sys, json, hashlib
from pathlib import Path
def tree(root):
    out={}; rp=Path(root)
    if not rp.exists(): return out
    for p in rp.rglob('*'):
        if p.is_file():
            out[p.relative_to(rp).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out
if __name__=='__main__':
    import argparse; ap=argparse.ArgumentParser()
    ap.add_argument('--before',required=True); ap.add_argument('--after',required=True)
    a=ap.parse_args(); tb=tree(a.before); ta=tree(a.after)
    added=sorted(set(ta)-set(tb)); removed=sorted(set(tb)-set(ta))
    changed=sorted([k for k in ta.keys() & tb.keys() if ta[k]!=tb[k]])
    print(json.dumps({'added':added,'removed':removed,'changed':changed}, indent=2))
