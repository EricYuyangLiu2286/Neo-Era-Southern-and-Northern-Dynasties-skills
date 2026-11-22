"""Check the motion keys, registry signatures and the declared set of leaves."""
from pathlib import Path
import re,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'lib'))
import pdx

def sources(root):
    return {p.relative_to(root).as_posix():p.read_text('utf-8-sig') for p in [*(root/'common').rglob('*.txt'),root/'events/nesnd_congress.txt'] if p.is_file() and p.name.startswith(('nesnd_org_','nesnd_agenda_','nesnd_congress'))}

def collect(data):
    out={}
    for path,src in data.items():
        orgvalues=path=='common/script_values/nesnd_congress.txt'
        if (not path.endswith('/nesnd_org_registry.txt') and not orgvalues) or '/customizable_localization/' in path:continue
        for n in pdx.parse(src).children:
            if orgvalues and n.key!='nesnd_congress_agenda_ai_adjust':continue
            hook=n.key.removeprefix('nesnd_org_agenda_').removeprefix('nesnd_congress_agenda_')
            if hook in ('nesnd_org_kind_has','vote_context','ui_collect'):continue
            rows={}
            for branch in n.children:
                if hook=='ui_catalogue':
                    if branch.key=='nesnd_org_agenda_ui_collect':
                        k=branch.scalar('TOPIC')
                        if k in rows: raise ValueError(f'{path}: duplicate dispatch {n.key}/{k}')
                        rows[k]=(branch.key,tuple(x.key for x in branch.children))
                    continue
                if hook=='ai_docket':
                    m=re.fullmatch(r'nesnd_agenda_(\w+)_ai_docket',branch.key or '')
                    if m:
                        k=branch.scalar('MOTION') or m[1];rows[k]=(branch.key,tuple(x.key for x in branch.children or []));continue
                    k=branch.scalar('target')
                    if k and k.startswith('flag:'):rows[k[5:]]=(branch.key,tuple())
                    continue
                lim=branch.get('limit')
                if not lim:continue
                flags=[x for x in lim.walk() if str(x.value).startswith('flag:')]
                if len(flags)!=1:continue
                k=flags[0].value[5:]
                if k in rows: raise ValueError(f'{path}: duplicate dispatch {n.key}/{k}')
                name='nesnd_agenda_'+k+'_'+('desc' if hook=='describe' else hook)
                leaf=next((x for x in branch.walk() if x.key==name or x.value==name),None)
                if leaf is None:
                    leaf=next((x for x in branch.walk() if str(x.key).startswith('nesnd_agenda_family_') and x.key.endswith('_'+hook) or str(x.value).startswith('nesnd_agenda_family_') and x.value.endswith('_'+hook)),None)
                    if leaf is None:rows[k]=('missing:'+name,());continue
                    name=leaf.key if leaf.key.startswith('nesnd_agenda_') else leaf.value
                binder=next((x for x in lim.walk() if x.key=='nesnd_agenda_family_levy_bind_vote'),None)
                args=tuple(x.key for x in (binder or leaf).children or [])
                rows[k]=(name,args)
            out[hook]=dict(path=path,name=n.key,node=n,rows=rows)
    return out
def ui_check(root,kinds):
    files=['gui/nesnd_congress_window.gui','gui/journal_entry_widgets/nesnd_congress_entry.gui','common/scripted_buttons/nesnd_congress.txt','common/decisions/nesnd_congress_voting.txt','data_binding/nesnd_cw_display.txt']
    files += ['common/'+folder+'/nesnd_congress_window.txt' for folder in ('scripted_effects','scripted_triggers','scripted_guis','script_values','customizable_localization')]
    files += ['localization/'+l+'/'+base+'_l_'+l+'.yml' for l in ('english','simp_chinese') for base in ('nesnd_congress','nesnd_congress_window')]
    names='(?:'+'|'.join(sorted(kinds,key=len,reverse=True))+')'
    literal=re.compile(r"(?:flag:|nesnd_cw_options_|MakeScopeFlag\(')"+names+r"\b")
    state=re.compile(r"(?:global_var:|var:)nesnd_congress_|(?:GetGlobalVariable|GetVariable|Var|GetGlobalList)\('nesnd_congress_")
    calls=re.compile(r'\bnesnd_org_\w+')
    entries={'nesnd_org_'+h for h in ('file','cast_vote','answer_signature','set_voting_mode','withdraw','support')}
    problems=[]
    for path in files:
        s=(root/path).read_text('utf-8-sig') if (root/path).is_file() else ''
        owner=''
        for i,line in enumerate(s.splitlines(),1):
            if line.startswith('#'):continue
            if m:=re.match(r'^(\w+)\s*=',line):owner=m[1]
            if literal.search(line):problems.append(f'{path}:{i} named motion/cache')
            if path.startswith('data_binding/') or (path.startswith('common/') and owner.startswith('nesnd_cw_display_')):continue
            if state.search(line):problems.append(f'{path}:{i} direct state read')
            # Event text entry keys call the checked text registry, outside the window boundary.
            if path.startswith('localization/') and re.match(r'\s*nesnd_congress_event_\w+:',line):continue
            for call in calls.findall(line):
                if call not in entries:problems.append(f'{path}:{i} core {call}')
    return problems
# The registry owns the motion-to-leaf dispatch tables. All other organization
# and shared scripts in these three directories must use the registry interfaces.
SCRIPT_DIRS = {'scripted_effects', 'scripted_triggers', 'script_values'}
REGISTRIES = {f'common/{folder}/nesnd_org_registry.txt' for folder in SCRIPT_DIRS}

# Historical callers may supply these literal KIND arguments to filing interfaces.
NAMED_FILINGS = {
    'nesnd_congress_request_peace': {'poland_land', 'poland_guarantee'},
    'nesnd_congress_fill_docket': {'breach', 'admission'},
    'nesnd_congress_default_motion': {'aid_economic', 'levy_raise'},
}
FILING_CALLS = {'nesnd_org_file_referral', 'nesnd_org_register_pending', 'nesnd_org_agenda_candidates'}


def mask_named_filings(src):
    edits = []
    for owner in pdx.parse(src).children:
        if owner.key not in NAMED_FILINGS:
            continue
        allowed = {'flag:' + kind for kind in NAMED_FILINGS[owner.key]}
        for call in owner.walk():
            if call.key in FILING_CALLS and call.op == '=':
                for arg in call.all('KIND'):
                    if arg.op == '=' and arg.value in allowed:
                        edits.append((arg.vstart, arg.vend, ''))
    return pdx.replace_spans(src, edits)


def check(root):
    data=sources(root);routes=collect(data);kinds=set(routes['register']['rows']);problems=[]
    pat=re.compile(r'\bflag:('+'|'.join(sorted(kinds))+r')\b')
    for path,src in data.items():
        parts = Path(path).parts
        if (parts[0] != 'common' or parts[1] not in SCRIPT_DIRS or path in REGISTRIES
                or not parts[-1].startswith(('nesnd_org_', 'nesnd_congress'))):
            continue
        if path == 'common/scripted_effects/nesnd_congress.txt':
            src = mask_named_filings(src)
        for i, line in enumerate(src.splitlines(), 1):
            for match in pat.finditer(line.partition('#')[0]):
                problems.append(f'{path}:{i} named motion {match[0]}')
    defs={ (path.split('/')[1],n.key):(n,src[n.start:n.end]) for path,src in data.items() if path.startswith('common/') and ('/nesnd_agenda_' in path or path.endswith('/nesnd_org_registry.txt')) for n in pdx.parse(src).children }
    for hook,spec in routes.items():
        path=spec['path'];src=data[path];name=spec['name'];rows=spec['rows']
        doc=re.search(r'^# Leaves '+re.escape(name)+r': (.+)$',src,re.M)
        declared={}
        if doc:
            for group in doc[1].split(' | '):
                args,names=group.split(' -> ')
                args,_,family=args.partition(' @ ')
                for kind in names.split(', '):
                    if family and rows.get(kind,('',()))[0]!=family:problems.append(f'{name}/{kind}: wrong family')
                for k in names.split(', '):declared[k]=tuple() if args=='none' else tuple(args.split(', '))
        actual={k:v[1] for k,v in rows.items()}
        if declared!=actual:problems.append(f'{name}: contract {len(declared)} / actual {len(rows)}')
        if set(rows)!=kinds:problems.append(f'{name}: missing {sorted(kinds-set(rows))}')
        for k,(leaf,args) in rows.items():
            d=defs.get((path.split('/')[1],leaf))
            if hook=='describe':continue
            if not d:problems.append(f'{name}: {leaf} missing');continue
            needed=set(re.findall(r'\$(\w+)\$',re.sub(r'#.*','',d[1])))
            if leaf=='nesnd_agenda_family_levy_ai_adjust':needed={'BASE','SHORTFALL'}
            if needed!=set(args):problems.append(f'{leaf}: passed {args} / consumed {sorted(needed)}')
        patterns={}
        for branch in spec['node'].children:
            lim=branch.get('limit')
            if not lim:continue
            flags=[x.value[5:] for x in lim.walk() if str(x.value).startswith('flag:')]
            if len(flags)!=1 or flags[0] not in rows:continue
            k=flags[0]
            line=src[branch.start:branch.end].split('=',1)[-1].strip()
            line=line.replace('flag:'+k,'flag:<motion>').replace('nesnd_agenda_'+k+'_','nesnd_agenda_<motion>_')
            args=rows[k][1]
            impl=rows[k][0]
            if '_family_' in impl:
                for arg in args:
                    line=re.sub(r'(?<!\w)'+arg+r' = [^\s{}]+',arg+' = <argument>',line)
                args=(impl,*args)
            if args in patterns and line!=patterns[args]:problems.append(f'{name}: unequal rows for {args} at {k}')
            patterns.setdefault(args,line)
        if hook=='ai_offer':
            active={k for k in kinds if (d:=defs.get(('scripted_effects',routes['ai_docket']['rows'].get(k,('',()))[0]))) and 'add_to_local_variable_list' in d[1]}
            # Existing behavior is a contract, while new topic membership remains extensible.
            established_active = set('aid_civil aid_economic aid_military ceasefire claim_exchange kars levy_lower levy_raise mazovia poland_guarantee poland_migration poland_sanction rhine_withdrawal sanction'.split())
            established_inactive = set('admission breach claim poland_land interval'.split())
            for k in sorted((established_active & kinds)-active):
                problems.append(f'nesnd_agenda_{k}_ai_docket: established autonomous candidate was removed')
            for k in sorted(established_inactive & active):
                problems.append(f'nesnd_agenda_{k}_ai_docket: established non-autonomous topic became autonomous')
            for k in set(rows)-active:
                v=defs.get(('script_values',rows[k][0]))
                if not v or v[0].value!='0':problems.append(f'{name}: non-autonomous score for {k} must be zero')
        block=src[spec['node'].start:spec['node'].end]
        key='scope:agenda_kind' if '/script_values/' in path else '$KIND$'
        if hook!='ai_docket' and any(m[1]!=key for m in re.finditer(r'([^\s{}]+) \?= flag:\w+',block)):
            problems.append(name+': inconsistent dispatch key')
    event=data['events/nesnd_congress.txt']
    for node in pdx.parse(event).children:
        if node.key=='nesnd_congress.11':continue
        chunk=re.sub(r'#.*','',event[node.start:node.end])
        if hits:=pat.findall(chunk):problems.append(f'{node.key}: {len(hits)} named motion flags')
    registry=data.get('common/customizable_localization/nesnd_org_registry.txt','')
    outputs=set()
    for node in pdx.parse(registry).children:
        outputs.add(node.key)
        options=[x for x in node.children if x.key=='text']
        known=[]
        for x in options[:-1]:
            trigger=x.get('trigger')
            known.extend(t.value[5:] for t in (trigger.children if trigger else []) if t.key=='scope:congress_kind' and str(t.value).startswith('flag:'))
        if len(options)!=len(kinds)+1 or set(known)!=kinds or len(known)!=len(kinds) or options[-1].get('trigger') or not options[-1].scalar('localization_key').endswith('_fallback'):
            problems.append(f'{node.key}: expected all registered motions and an unconditional fallback')
    expected={'nesnd_org_agenda_'+s+'_text' for s in ('economic_title','ballot','passed','rejected','proposer_veto','krakow_veto','target_receipt','signature_request','harmed','ballot_terms','passed_terms','receipt_terms')}
    if outputs!=expected:problems.append(f'text registry missing or extra: {sorted(outputs^expected)}')
    problems.extend(ui_check(root,kinds))
    return problems
