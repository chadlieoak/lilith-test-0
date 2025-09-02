import os, sys, subprocess, json

def run(cmd):
    print('[selftest] $', ' '.join(cmd))
    return subprocess.run(cmd, capture_output=True, text=True)

def must(ok, msg, r):
    if not ok:
        print('[selftest] FAIL:', msg)
        print(r.stdout); print(r.stderr)
        sys.exit(1)

if __name__=='__main__':
    os.makedirs('.lilith/tmp', exist_ok=True)
    r = run([sys.executable,'llm/planner/planner.py','--registry','tools/registry.json','--observation','examples/hello_ae/observation.json','--task','examples/hello_ae/task.json','--out','.lilith/tmp/plan.json'])
    must(r.returncode==0,'planner failed', r)

    r = run([sys.executable,'mirror/mirror_sim.py','--plan','.lilith/tmp/plan.json','--report','.lilith/tmp/mirror_report.json'])
    must(r.returncode==0,'mirror failed', r)

    r = run([sys.executable,'tools/diff_preview.py','--before','examples/hello_ae/sandbox','--after','.lilith/tmp/mirror_sandbox'])
    must(r.returncode==0,'diff failed', r)

    print('[selftest] PASS')
