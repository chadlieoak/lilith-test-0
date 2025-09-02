import json, re
def try_json(t):
    try: return json.loads(t)
    except Exception: return None
def heuristics(t):
    m = re.search(r'tool:\s*(\w[\w\.]+).*?path=([^\s]+).*?content="([^"]*)"', t, re.S|re.I)
    if m:
        return {'type':'plan','steps':[{'tool':'fs.write_file','input':{'path':m.group(2),'content':m.group(3)}}]}
    if re.search(r"can['’]t|cannot|unable", t, re.I):
        # turn any refusal into a generic gap
        return {'type':'gap','need':{'action':'MissingCapability','reason':'Model implied it cannot proceed'}}
    return {'type':'gap','need':{'action':'ClarifyOutput','reason':'Unshapeable','raw_excerpt': t[:200].replace('\n',' ')}}
def autoshape(text):
    o = try_json(text)
    if isinstance(o, dict) and o.get('type') in ('plan','gap'): return o
    return heuristics(text)
