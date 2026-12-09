"""Validate grants.json (Grants for organisations hub). Run: python3 tools/validate_grants.py"""
import json, re, sys, datetime
E=[]; d=json.load(open('grants.json'))
if not re.match(r'^\d{4}-\d{2}-\d{2}$', d.get('updated','')): E.append('updated must be YYYY-MM-DD')
items=d.get('items') or []
if len(items)<20: E.append('items list too short – never empty the list')
SEC={'fund'}  # only real funding calls – no partnership leads, corporate or 'growth' items
EL={'direct','partner','cond','route'}; ELN=EL|{'no'}; CONT={'EU','AS','AF','NA','SA','OC','GL'}
TYP={'direct','consortium','embassy','corporate','foundation','award','institutional','tech','network','membership','probono','representation'}
ST={None,'rolling','ongoing','recurring','upcoming','confirm'}
TH={'climate','env','energy','circular','green','edu','vet','he','youth','digital','ai','dskills','dinnov','socinn','inclusion','civic','democracy','rights','media','medialit','entre','startups','rnd','gender','women','intl','capacity','culture','sdg','health','rural','community'}
seen=set()
for it in items:
    i=it.get('id','?')
    if i in seen: E.append(f'{i}: duplicate id')
    seen.add(i)
    for k in ['t','f','fc','cont','sec','typ','el','url','src','added','ver','s']:
        if not it.get(k): E.append(f'{i}: missing {k}')
    if it.get('sec') not in SEC: E.append(f'{i}: bad sec')
    if it.get('el') not in ELN: E.append(f'{i}: bad el (Türkiye class: direct/partner/cond/route/no)')
    if (it.get('ee') or {}).get('el') not in ELN: E.append(f'{i}: ee.el (Estonia class) missing or invalid')
    if it.get('elo') not in EL: E.append(f'{i}: elo (class for other eligible countries) missing or invalid')
    if not it.get('c'): E.append(f'{i}: c (eligible countries/groups) missing')
    if it.get('el')=='no' and (it.get('ee') or {}).get('el')=='no' and it.get('c')==['TR']: E.append(f'{i}: not accessible for anyone – move to "na"')
    if it.get('cont') not in CONT: E.append(f'{i}: bad cont')
    if it.get('typ') not in TYP: E.append(f'{i}: bad typ')
    if it.get('st') not in ST: E.append(f'{i}: bad st')
    for r in it.get('reg',[]):
        if r not in CONT: E.append(f'{i}: bad reg {r}')
    for t in it.get('th',[]):
        if t not in TH: E.append(f'{i}: unknown theme {t}')
    for k in ['dl']:
        if it.get(k):
            try: datetime.datetime.fromisoformat(it[k])
            except Exception: E.append(f'{i}: {k} must be ISO 8601 with offset')
    if not it.get('dl') and not it.get('st'): E.append(f'{i}: needs dl or st')
    for k in ['pub','added','ver','lastdl']:
        if it.get(k) and not re.match(r'^\d{4}-\d{2}-\d{2}$',it[k]): E.append(f'{i}: {k} must be YYYY-MM-DD')
    s=it.get('s') or {}
    for k in 'erfpxg':
        if not isinstance(s.get(k),(int,float)) or not 0<=s[k]<=10: E.append(f'{i}: score {k} must be 0-10')
    if not str(it.get('url','')).startswith('http'): E.append(f'{i}: url')
PS=d.get('ps') or []
if len(PS)<5: E.append('ps (partner searches) list too short – never empty it')
pseen=set()
for p in PS:
    i=p.get('id','?')
    if i in pseen: E.append(f'{i}: duplicate ps id')
    pseen.add(i)
    for k in ['prog','grp','k','org','t','seek','via','url','added']:
        if not p.get(k): E.append(f'{i}: missing {k}')
    if p.get('grp') not in {'erasmus','cb','horizon','other'}: E.append(f'{i}: grp must be erasmus/cb/horizon/other')
    if p.get('k') not in {'lead','join'}: E.append(f'{i}: k must be lead or join')
    for k in ['pdl','cdl','posted','added']:
        if p.get(k) and not re.match(r'^\d{4}-\d{2}-\d{2}$',p[k]): E.append(f'{i}: {k} must be YYYY-MM-DD')
    if not str(p.get('url','')).startswith('http'): E.append(f'{i}: url')
if d.get('v')!=2: E.append('v must be 2')
for n in d.get('na',[]):
    if not n.get('t') or not n.get('why'): E.append('na entry needs t and why')
print('\n'.join(E) if E else f'OK – {len(items)} grants, {len(PS)} partner searches, {len(d.get("na",[]))} not-accessible entries')
sys.exit(1 if E else 0)
