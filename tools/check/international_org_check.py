"""Read-only international-organization inventory and structural gates.

Usage: python -B tools/check/international_org_check.py ROOT [--state-skeleton | --preview | --tooltip] [--game DIR] [--data-types DIR] [--paths FILE]
ROOT is an unpacked mod tree, with common/, events/, gui/, localization/.
Gate 14 compares persistent writes with references/international-org-state.md;
--state-skeleton prints the extracted keys as that table's rows instead.
Gate 15 finds same-chain write-then-read in previewed UI entries;
--preview prints only that gate with its hints.
Gate 16 finds condition-tooltip reads of scopes saved inside hidden_trigger;
--tooltip prints only that gate with its hints.
Gate 17 compares the document-text alias files, the generated regions of the
event file and the generated selection effects with the event-text registry
and the slot catalogue (tools/check/international_org_doc_aliases.py writes them).
Gate 18 finds localization keys reached through a nested lookup (Localize,
SelectLocalization key arguments, Localize(Concatenate(...)), GetCustom) that
read SCOPE.
Gate 19 finds timed variables set on the venue journal entry.
Gate 20 finds SetRoot arguments that, after data_binding macro expansion, do
not end in .MakeScope.
Gate 21 finds bare data contexts (ROOT, SCOPE, JournalEntry, Country, ...) in
localization shown at a place whose base-game counterpart never supplies them
(reads the base game and logs/data_types; --game, --data-types).
Gate 22 finds GUI text = "..." that is neither one key nor one [ ] expression,
and text elements whose resolved fontsize_min is not below their fontsize
(follows widget types and using templates through the base game's gui/).
Gate 23 finds organization gui properties that hand GetPlayer to a scripted
gui or SetRoot with no observer guard (GetMetaPlayer.IsObserver or
GetPlayer.IsValid) in the value, the element's visible or an enclosing visible.
Gate 24 finds MOD localization .yml files outside localization/<language>/replace/
(author rule 2026-11-22: MOD localization lives only under replace/).
Gates 20-23 read the organization's files; --paths FILE (one root-relative
path per line, e.g. git diff --name-only <start> HEAD) adds those files.
Writes Markdown to stdout only; exit 0 = all gates pass, 1 = findings,
2 = invalid input. This checks structure, not engine execution or gameplay.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys
import _international_org_structure as structure
import _international_org_boundaries as boundaries
from _international_org_inventory import load
import _international_org_state as state
import _international_org_preview as preview
import _international_org_tooltip as tooltip
import international_org_doc_aliases as doc_aliases
import _international_org_nested_loc as nested_loc
import _international_org_venue_timers as venue_timers
import _international_org_setroot as setroot
import _international_org_loc_context as loc_context
import _international_org_text_props as text_props
import _international_org_observer as observer
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
from catalog import GAME, MOD
from loc_layout import outside_replace
DATA_TYPES = MOD.parent / 'logs' / 'data_types'

# Stable public interface schema. Topic membership comes from register, never
# from a fixed topic count. Removing an entire dispatcher must also fail.
REQUIRED = {
    'scripted_effects': 'register enact candidates describe signature_context note_opposition after_result settlement_text ai_docket ui_catalogue',
    'scripted_triggers': 'can_file still_valid offer_shown territory_at_peace ui_state_terms',
    'script_values': 'ai_offer lane territorial importance cost dedupe targetless statutory priority extra_request aid_ballot state_payload war_payload ui_category ui_offer_detail ui_grant_state',
}

def arguments(text, start):
    """Split one call, respecting nested calls, quoted literals and commas."""
    depth = 0
    quote = None
    pieces = []
    for i in range(start, len(text)):
        ch = text[i]
        if quote:
            if ch == quote and text[i-1] != '\\':
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == '(':
            depth += 1
        elif ch == ')' and not depth:
            return pieces + [text[start:i].strip()], i + 1
        elif ch == ')':
            depth -= 1
        elif ch == ',' and not depth:
            pieces.append(text[start:i].strip())
            start = i + 1
    raise ValueError('Unclosed call')

def category(expr):
    if re.fullmatch(r"[A-Za-z_]\w*(?:\((?:'[^']*'|\w+)?\))?(?:\.\w+(?:\((?:'[^']*'|\w+)?\))?)*\.MakeScope", expr):
        return '对象.MakeScope'
    match = re.match(r'(MakeScopeFlag|MakeScopeBool|MakeScopeValue)\s*\(', expr)
    if match:
        args, end = arguments(expr, match.end())
        if end == len(expr) and len(args) == 1 and args[0]:
            if match[1]=='MakeScopeFlag' and args[0]=='Scope.GetFlagName':return '旗标名单.MakeScopeFlag'
            if match[1] != 'MakeScopeFlag' or re.fullmatch(r"'[A-Za-z_]\w*'", args[0]):
                return match[1]
    return '不合规'

def ui_scope_calls(text):
    for match in re.finditer(r'\bAddScope\s*\(', text):
        args, _ = arguments(text, match.end())
        assert len(args) == 2 and re.fullmatch(r"'\w+'", args[0]), args
        yield text.count('\n', 0, match.start()) + 1, args[0][1:-1], args[1], category(args[1])


def table(headers, rows):
    def cell(x): return str(x).replace('|', '&#124;').replace('\n','<br>')
    return '| '+' | '.join(headers)+' |\n|'+'---|'*len(headers)+'\n'+'\n'.join('| '+' | '.join(map(cell,row))+' |' for row in rows)


def run(root,state_table=state.TABLE,game=GAME,data_types=DATA_TYPES,paths=None):
    inv=load(root)
    data=structure.sources(root)
    routes=structure.collect(data)
    kinds=set(routes.get('register',{}).get('rows',{}))
    if not kinds: raise ValueError('common/scripted_effects/nesnd_org_registry.txt:1 missing register dispatcher')
    gates=defaultdict(list)
    def issue(gate,loc,message): gates[gate].append(f'{loc} {message}')
    def location(name):
        d=inv.DEFS.get(name)
        return f'{d.file}:{d.start}' if d else 'common/scripted_effects/nesnd_org_registry.txt:1'
    gates['登记集合、叶契约、议题分支与界面边界']
    for msg in structure.check(root):
        # Legacy checks mention definitions; add a source anchor to every item.
        name=next((x for x in re.findall(r'nesnd_\w+',msg) if x in inv.DEFS),None)
        issue('登记集合、叶契约、议题分支与界面边界',location(name) if not re.search(r'\.[a-z]+:\d+',msg) else '',msg)
    gates['完整接口与议题文件']
    for folder,hooks in REQUIRED.items():
        path=f'common/{folder}/nesnd_org_registry.txt'
        for hook in hooks.split():
            if hook not in routes or routes[hook]['path']!=path:
                issue('完整接口与议题文件',path+':1','missing dispatcher '+hook)
    if 'ai_adjust' not in routes:
        issue('完整接口与议题文件','common/script_values/nesnd_congress.txt:1','missing organization ai_adjust dispatcher')
    # A topic may live in any existing nesnd_agenda_* file (no file per topic, SKILL.md §2):
    # check that each of E/T/V holds at least one nesnd_agenda_<kind>_* definition.
    defined={(str(d.file).replace(chr(92),'/').split('/')[1],n) for n,d in inv.DEFS.items() if n.startswith('nesnd_agenda_')}
    for kind in sorted(kinds):
        for folder in ('scripted_effects','scripted_triggers','script_values'):
            if not any(f==folder and n.startswith(f'nesnd_agenda_{kind}_') for f,n in defined):
                issue('完整接口与议题文件',f'common/{folder}/nesnd_agenda_*.txt:1',f'missing topic definitions nesnd_agenda_{kind}_*')
    for p in data:
        match=re.search(r'/nesnd_agenda_(.+)\.txt$',p)
        if match and not match[1].startswith('family_') and match[1] not in kinds:
            issue('完整接口与议题文件',p+':1','topic has no register row')
    result=boundaries.scan(data)
    gates['公用层组织名、国家与通知作用域']
    gates['议题数值组织绑定']
    gates['会期表决互调与核心层方向']
    gates['变量单层写入']
    # Preserve precise locations instead of reporting only the old aggregate counts.
    for p,s in data.items():
        folder=p.split('/')[1];stem=Path(p).stem
        generic=stem.startswith(('nesnd_org_','nesnd_agenda_'))
        if not generic or '/customizable_localization/' in p: continue
        for n in structure.pdx.parse(s).children:
            body=inv.strip_comments(s[n.start:n.end]);line=s.count('\n',0,n.start)+1
            if folder in ('scripted_effects','scripted_triggers'):
                for j,ln in enumerate(body.splitlines()):
                    if 'congress' in ln: issue('公用层组织名、国家与通知作用域',f'{p}:{line+j}','hardcoded congress: '+ln.strip())
                    for cc in re.findall(r'\bcc_\w+',ln):
                        if cc not in {'cc_partner','cc_new_migrants','cc_result_yes','cc_result_no'}:
                            issue('公用层组织名、国家与通知作用域',f'{p}:{line+j}','undeclared notification scope '+cc)
            if folder=='script_values' and stem.startswith('nesnd_org_'):
                for j,ln in enumerate(body.splitlines()):
                    invalid=re.findall(r'nesnd_congress_\w+',ln)
                    if invalid: issue('议题数值组织绑定',f'{p}:{line+j}',', '.join(invalid))
    for p,name,line,raw in result['numeric_runtime']:
        issue('议题数值组织绑定',f'{p}:{line}','hardcoded organization: '+raw)
    for p,name,tag,line in result['unexpected_countries']:
        issue('公用层组织名、国家与通知作用域',f'{p}:{line}',f'{name}: undeclared c:{tag}')
    for caller,callee,p,line in result['dependencies']:
        issue('会期表决互调与核心层方向',f'{p}:{line}',f'{caller} -> {callee}')
    for field,layers in result['multi'].items():
        issue('变量单层写入',next(iter(layers.values()))[0],field+' '+str(dict(layers)))
    gates['调用实参与空接口']
    gates['临时与保存作用域异名']
    gates['名单比较、期限与界面嵌套']
    scopes=[defaultdict(list),defaultdict(list)]
    calls=defaultdict(list)
    for d in inv.DEFS.values():
        if not d.node: continue
        for n in d.node.walk():
            if n is not d.node: calls[n.key].append((d,n))
    for d in inv.DEFS.values():
        if not d.node: continue
        for n in d.node.walk():
            loc=f'{d.file}:{inv.line_of(inv.TEXT[d.file],n.start)}'
            callee=inv.DEFS.get(n.key)
            if n is not d.node and callee and callee.kind in ('效果','触发器'):
                given={c.key for c in n.children or []}
                if given!=set(callee.params): issue('调用实参与空接口',loc,f'{n.key}: supplied {sorted(given)} / consumed {callee.params}')
            if re.fullmatch(r'save_(temporary_)?scope(_value)?_as',n.key or ''):
                name=n.scalar('name') if n.children is not None else n.value
                if name: scopes[int('temporary_' in n.key)][name.replace('$ORG$','congress')].append(loc)
            if n.key in ('variable_list_size','local_variable_list_size','global_variable_list_size'):
                if sorted(c.key or '' for c in n.children or [])!=['name','value']:
                    issue('名单比较、期限与界面嵌套',loc,'list comparison requires name and value')
            if d.file.endswith('.gui') and n.key in ('container','flowcontainer'):
                if any(c.key in ('hbox','vbox') for c in n.children or []): issue('名单比较、期限与界面嵌套',loc,'container directly contains hbox/vbox')
    # The original audit also checked callers outside the conference file set.
    owned={inv.rel(p) for p in inv.CONGRESS}
    for path,text in inv.TEXT.items():
        if path in owned or not path.endswith('.txt') or not path.startswith(('common/','events/')):continue
        if not re.search(r'nesnd_(org|agenda|congress)_',text):continue
        for n in structure.pdx.parse(text).walk():
            loc=f'{path}:{inv.line_of(text,n.start)}'
            callee=inv.DEFS.get(n.key)
            if callee and callee.kind in ('效果','触发器'):
                given={c.key for c in n.children or []}
                if given!=set(callee.params):issue('调用实参与空接口',loc,f'external {n.key}: supplied {sorted(given)} / consumed {callee.params}')
            if re.fullmatch(r'save_(temporary_)?scope(_value)?_as',n.key or ''):
                name=n.scalar('name') if n.children is not None else n.value
                if name:scopes[int('temporary_' in n.key)][name.replace('$ORG$','congress')].append(loc)
    for name in sorted(scopes[0].keys() & scopes[1].keys()):
        issue('临时与保存作用域异名',scopes[0][name][0],name+' saved '+str(scopes[0][name])+' temporary '+str(scopes[1][name]))
    # Resolve duration forwarding through effect arguments, without using a game installation.
    value_names=set()
    for p in (root/'common/script_values').glob('*.txt'):
        value_names.update(n.key for n in structure.pdx.parse(p.read_text('utf-8-sig')).children)
    def duration(owner,value,seen=()):
        if re.fullmatch(r'\$[A-Z_]+\$',value):
            pair=(owner,value)
            if pair in seen: return False
            uses=calls.get(owner,[])
            return bool(uses) and all(duration(d.name,n.scalar(value[1:-1],'') or '',seen+(pair,)) for d,n in uses)
        return bool(re.fullmatch(r'\d+(?:\.\d+)?',value) or value.replace('$ORG$','congress') in value_names)
    for d in inv.DEFS.values():
        if not d.node: continue
        for n in d.node.walk():
            if n.key in ('days','weeks','months','years') and not duration(d.name,n.value or ''):
                issue('名单比较、期限与界面嵌套',f'{d.file}:{inv.line_of(inv.TEXT[d.file],n.start)}','invalid duration '+str(n.value))
    gates['双语本地化及文字登记']
    referenced={}
    def loc_needed(key,where):
        if key.startswith(('nesnd_','je_nesnd_')): referenced.setdefault(key,where)
    for kind in sorted(kinds):
        for suffix in ('','_desc','_ballot','_passed','_category'):
            loc_needed('nesnd_agenda_'+kind+suffix,location('nesnd_agenda_'+kind+'_register'))
    def substitutions(owner,param,seen=()):
        if param=='ORG':return {'congress'}
        pair=(owner,param)
        if pair in seen:return set()
        values=set()
        for caller,n in calls.get(owner,[]):
            value=n.scalar(param)
            if not value:continue
            if re.fullmatch(r'\$\w+\$',value):values.update(substitutions(caller.name,value[1:-1],seen+(pair,)))
            else:values.add(value)
        return values
    def expand_loc(key,path,line):
        d=next((d for d in inv.DEFS.values() if d.file==path and d.start<=line<=d.end),None)
        choices={key}
        for param in re.findall(r'\$(\w+)\$',key):
            values=substitutions(d.name,param) if d else set()
            if not values:
                issue('双语本地化及文字登记',f'{path}:{line}','unresolved localization template '+key)
                return set()
            choices={s.replace('$'+param+'$',v) for s in choices for v in values}
        return choices
    for p in inv.CONGRESS:
        path=inv.rel(p);text=inv.TEXT[path]
        for i,line in enumerate(text.splitlines(),1):
            if line.lstrip().startswith('#'): continue
            for key in re.findall(r'\b(?:localization_key|text|tooltip|custom_tooltip)\s*=\s*"?((?:nesnd_|je_nesnd_)[\w.$]+)',line):
                for expanded in expand_loc(key,path,i):loc_needed(expanded,f'{path}:{i}')
            if p.suffix=='.yml':
                for key in re.findall(r'\$(nesnd_\w+|je_nesnd_\w+)\$',line):loc_needed(key,f'{path}:{i}')
                for m in re.finditer(r'GetVarTimeRemaining\(([^,]+),',line):
                    if not m[1].endswith('.MakeScope'):issue('名单比较、期限与界面嵌套',f'{path}:{i}','GetVarTimeRemaining requires .MakeScope')
    for lang in inv.LOC:
        for key,where in referenced.items():
            if key not in inv.LOC[lang]:issue('双语本地化及文字登记',where,f'{lang}: missing {key}')
    gates['界面 AddScope 实参']
    for path in ('gui/nesnd_congress_window.gui','gui/journal_entry_widgets/nesnd_congress_entry.gui','data_binding/nesnd_cw_display.txt'):
        for line,name,expr,kind in ui_scope_calls(inv.TEXT.get(path,'')):
            if kind=='不合规':issue('界面 AddScope 实参',f'{path}:{line}',f'{name}: {expr}')
    # Match every scripted-GUI call, including saved scopes and the declared root type.
    gui_defs={n.key:n for n in structure.pdx.parse(inv.TEXT.get('common/scripted_guis/nesnd_congress_window.txt','')).children}
    for path in ('gui/nesnd_congress_window.gui','gui/journal_entry_widgets/nesnd_congress_entry.gui'):
        text=inv.TEXT.get(path,'')
        pattern=r"GetScriptedGui\('([^']+)'\)\.(\w+)\((GuiScope\.SetRoot\(.*?\.End)\)"
        matches=list(re.finditer(pattern,text))
        if len(matches)!=text.count('GetScriptedGui('):
            issue('界面 AddScope 实参',path+':1','unrecognized scripted GUI call shape')
        for m in matches:
            name,method,chain=m.groups();loc=f'{path}:{text.count(chr(10),0,m.start())+1}'
            n=gui_defs.get(name)
            if n is None:
                issue('界面 AddScope 实参',loc,'undefined scripted GUI '+name);continue
            saved=n.get('saved_scopes');expected=set(saved.values() if saved else [])
            actual=set(re.findall(r"AddScope\('(\w+)'",chain))
            if actual!=expected:issue('界面 AddScope 实参',loc,f'{name} saved_scopes expected {sorted(expected)}, got {sorted(actual)}')
            expected_root='GetPlayer.MakeScope' if n.scalar('scope')=='country' else "nesnd_cw_display_venue('nesnd_congress_').GetJournalEntry.MakeScope"
            if not chain.startswith('GuiScope.SetRoot('+expected_root+')'):
                issue('界面 AddScope 实参',loc,f'{name} SetRoot expected {expected_root}')
    gates['议题常量类型']
    for kind in kinds:
        for prop in ('lane','territorial','importance'):
            key=f'nesnd_agenda_{kind}_{prop}';d=inv.DEFS.get(key)
            if not d or not d.node or not re.fullmatch('[0-4]',d.node.value or ''):
                issue('议题常量类型',location(key),key+' must be a literal integer 0..4')
    gates['定义唯一与六个公开入口']
    for name,first,second in inv.DUP_DEFS:
        if name.startswith('None@') or first.split('/')[0:2]!=second.split('/')[0:2]: continue
        issue('定义唯一与六个公开入口',second,f'duplicate {name}, first {first}')
    for name in inv.ENTRIES:
        if name not in inv.DEFS: issue('定义唯一与六个公开入口','common/scripted_effects/nesnd_org_flow.txt:1','missing '+name)
    gates['状态键表']
    found,_=state.compare(root,state_table)
    for category in ('缺行','多行','种类不符','写入不全','键的写法','解散时用词','表格格式'):
        for item in found.get(category,[]):issue('状态键表','',category+'：'+item)
    gates['预览读法']
    seen=preview.scan(root)
    for item in seen['issues']:issue('预览读法','',item)
    gates['提示读法']
    tips=tooltip.scan(root)
    for item in tips['issues']:issue('提示读法','',item)
    gates['文书别名与登记一致']
    for item in doc_aliases.compare(root,'congress',kinds):issue('文书别名与登记一致','',item)
    gates['嵌套取键不读 SCOPE']
    nested=nested_loc.scan(root,kinds)
    for item in nested['issues']:issue('嵌套取键不读 SCOPE','',item)
    gates['会场日志不放限时变量']
    timers=venue_timers.scan(root)
    for item in timers['issues']:issue('会场日志不放限时变量','',item)
    gates['SetRoot 取作用域']
    roots=setroot.scan(root,paths)
    for item in roots['issues']:issue('SetRoot 取作用域','',item)
    gates['本地化数据上下文']
    contexts=loc_context.scan(root,game,data_types,paths)
    for item in contexts['issues']:issue('本地化数据上下文','',item)
    gates['界面文字属性']
    props=text_props.scan(root,game,paths)
    for item in props['issues']:issue('界面文字属性','',item)
    gates['观察者取玩家']
    watch=observer.scan(root,paths)
    for item in watch['issues']:issue('观察者取玩家','',item)
    # Gate 24 stands alone rather than inside gate 17: gate 17 compares the
    # generated alias files with the registry, this one covers every yml.
    gates['本地化只放 replace']
    for rel in outside_replace(root):issue('本地化只放 replace',rel,'本地化 yml 必须放在 localization/<语言>/replace/ 下（作者 2026-11-22）')
    # Four audit tables. Calls use exact tokens and parameter-expanded ORG.
    edges=Counter();refs=defaultdict(list)
    for d in inv.DEFS.values():
        for ref in d.refs:
            edges[(ref['layer'],d.layer)]+=1
            refs[d.name].append(f"{ref['file']}:{ref['line']}")
    print('# 国际组织结构检查\n\nROOT: '+str(root)+'\n\n静态检查；不执行游戏规则。议题集合来自 register，AI 自主候选来自 ai_docket；本地化扫描整个 ROOT/localization。\n\n## 清单\n\n### 1 定义清单\n')
    print(table(['定义','种类','文件:行','行数','层','参数','调用位置'],[(d.name,d.kind,d.loc,d.lines,d.layer,', '.join(d.params) or '—','; '.join(refs[d.name]) or '—') for d in sorted(inv.DEFS.values(),key=lambda d:(d.file,d.start))]))
    print('\n### 2 层间调用表\n')
    print(table(['调用方 / 被调用方',*inv.LAYERS],[(a,*[edges[a,b] for b in inv.LAYERS]) for a in [*inv.LAYERS, "外部"]]))
    print('\n### 3 议题接口及本地化矩阵\n')
    rows=[]
    for kind in sorted(kinds):
        interfaces=[]
        for hook,spec in routes.items():
            leaf=spec['rows'].get(kind)
            interfaces.append(hook+': '+(leaf[0]+' @ '+location(leaf[0]) if leaf else '—'))
        locs=[]
        for suffix in ('','_desc','_ballot','_passed','_category'):
            key='nesnd_agenda_'+kind+suffix
            locs.append(key+': '+'; '.join(lang+' '+(':'.join(map(str,inv.LOC[lang][key])) if key in inv.LOC[lang] else 'MISSING') for lang in inv.LOC))
        rows.append((kind,'\n'.join(interfaces),'\n'.join(locs)))
    print(table(['议题','接口（含族分发）','五键×两语'],rows))
    print('\n### 4 登记分发矩阵\n')
    print(table(['分发器','位置',*sorted(kinds)],[(spec['name'],spec['path']+':'+str(data[spec['path']].count('\n',0,spec['node'].start)+1),*[('('+','.join(spec['rows'][k][1])+') '+spec['rows'][k][0]) if k in spec['rows'] else '—' for k in sorted(kinds)]) for spec in routes.values()]))
    print('\n## 门槛\n')
    for name,items in gates.items():
        print(f'### {name}：'+('不通过' if items else '通过')+f'（{len(items)}）\n')
        for item in sorted(items): print('- '+item)
        print()
    print(f"### 预览读法提示（不计入门槛）：{len(seen['hints'])}\n\n入口 {seen['entries']} 个。写入支配读取的保存作用域，以及只从仅执行的界面脚本走到的后读。\n")
    for item in seen['hints']: print('- '+item)
    print()
    print(f"### 提示读法提示（不计入门槛）：{len(tips['hints'])}\n\n入口 {tips['entries']} 个。在 ?= 左边读 hidden_trigger 里保存的作用域：不报错，但条件提示里取值为假。\n")
    for item in tips['hints']: print('- '+item)
    print()
    print(f"第 18 关查了 {nested['sites']} 处嵌套取键、{nested['keys']} 个被取的键；第 19 关查了 {timers['files']} 个组织文件。\n")
    print('第 20–23 关的文件范围：组织命名的文件'+(f"，另加 --paths 列出的 {len(paths)} 个文件" if paths is not None else '（未给 --paths）')+'。\n')
    print(f"第 20 关查了 {roots['sites']} 处 SetRoot；第 21 关查了 {contexts['sites']} 处挂载的文字（含 $键$ 展开）；第 22 关查了 {props['texts']} 处 text、{props['sized']} 个能算出字号和最小字号的文字框（模板 {props['templates']} 个、类型 {props['types']} 个）；第 23 关查了 {watch['sites']} 处把玩家交给界面脚本的属性（类型定义 {watch['types']} 个）。\n")
    print('### 第 21 关挂处表（本体先例）\n')
    if contexts['base_unparsed']:print('本体有 '+str(len(contexts['base_unparsed']))+' 个文件 pdx.parse 读不下，未收先例：'+'、'.join(contexts['base_unparsed'])+'\n')
    print(table(['挂处','可用的裸上下文：本体出处'],[(m,'\n'.join(f'{c}：{w}（{k}）' for c,(w,k) in sorted(v.items()))) for m,v in sorted(contexts['table'].items())]))
    print()
    print(f"### 第 21 关按调用处放行的自定义本地化行：{len(contexts['by_call'])}\n\n行里的裸上下文是调用处 X.…GetCustom('定义名') 的头 X；调用处本身照第 21 关界面部分与第 20、23 关查。\n")
    for item in contexts['by_call']: print('- '+item)
    print()
    count=sum(map(len,gates.values()))
    print(f'总计：{len(kinds)} 种议题，{len(routes)} 个分发器，{len(inv.DEFS)} 个定义；{len(gates)} 项门槛，{count} 处问题。')
    return int(bool(count))


def main():
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('root',type=Path,help='unpacked mod root; read only')
    parser.add_argument('--state-skeleton',action='store_true',help='print extracted persistent keys as key-table rows and exit')
    parser.add_argument('--state-table',type=Path,default=state.TABLE,help='key table to compare (default: references/international-org-state.md)')
    parser.add_argument('--preview',action='store_true',help='run only gate 15 (preview reads) and print its issues and hints')
    parser.add_argument('--tooltip',action='store_true',help='run only gate 16 (tooltip reads of hidden_trigger saves) and print its issues and hints')
    parser.add_argument('--game',type=Path,default=GAME,help='base game folder for gates 21 and 22 (default: tools/lib/catalog.py GAME); read only')
    parser.add_argument('--data-types',type=Path,default=DATA_TYPES,help='logs/data_types dump for gate 21 (default: the user documents folder)')
    parser.add_argument('--paths',type=Path,help='file listing root-relative paths, one per line (e.g. git diff --name-only <start> HEAD); gates 20-23 also read these files')
    args=parser.parse_args()
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    try:
        if not (args.root/'common').is_dir():parser.error('ROOT must contain common/')
        if args.state_skeleton:
            print(state.skeleton(args.root.resolve()));return 0
        if args.preview:
            seen=preview.scan(args.root.resolve())
            print(f"# 预览读法\n\nROOT: {args.root}\n\n入口 {seen['entries']} 个；问题 {len(seen['issues'])}，提示 {len(seen['hints'])}。\n\n## 问题\n")
            for item in seen['issues']:print('- '+item)
            print('\n## 提示（不计入门槛）\n')
            for item in seen['hints']:print('- '+item)
            return int(bool(seen['issues']))
        if args.tooltip:
            tips=tooltip.scan(args.root.resolve())
            print(f"# 提示读法\n\nROOT: {args.root}\n\n入口 {tips['entries']} 个；问题 {len(tips['issues'])}，提示 {len(tips['hints'])}。\n\n## 问题\n")
            for item in tips['issues']:print('- '+item)
            print('\n## 提示（不计入门槛）\n')
            for item in tips['hints']:print('- '+item)
            return int(bool(tips['issues']))
        if not (args.game/'gui').is_dir():parser.error('--game must contain gui/')
        if not any(args.data_types.glob('data_types_*.txt')):parser.error('--data-types must contain data_types_*.txt')
        paths=None
        if args.paths:
            paths={line.strip().replace('\\','/').removeprefix('./') for line in args.paths.read_text(encoding='utf-8-sig').splitlines() if line.strip()}
        return run(args.root.resolve(),args.state_table,args.game,args.data_types,paths)
    except (ValueError,KeyError,OSError,AssertionError) as exc:
        print(f'INPUT_OR_STRUCTURE_ERROR: {exc}',file=sys.stderr)
        return 2

if __name__=='__main__':sys.exit(main())
