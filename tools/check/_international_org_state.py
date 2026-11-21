"""Persistent organization state: extract writes and compare with the key table.

The key table is references/international-org-state.md. Each layer section holds
one six-column table. Rows under the heading that starts with 待实现 are planned
keys (references/international-org-lifecycle.md) and must not exist in code yet.
"""
from collections import defaultdict
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
import pdx

TABLE = Path(__file__).resolve().parents[2] / 'references' / 'international-org-state.md'
LAYERS = ['组织', '调度', '会期', '表决', '登记', '议题', '发出物', '界面', '外部']
WRITE = {
    'set_variable': 'var', 'change_variable': 'var', 'clamp_variable': 'var',
    'add_to_variable_list': 'list',
    'set_global_variable': 'gvar', 'change_global_variable': 'gvar', 'clamp_global_variable': 'gvar',
    'add_to_global_variable_list': 'glist',
}
CLASS_NAME = {'var': '变量', 'list': '变量名单', 'gvar': '全局变量', 'glist': '全局变量名单',
              'modifier': '修正（add_modifier）', 'mwa': '修正（modifiers_while_active）', 'journal': '日志'}
DISSOLVE = re.compile(r'^(删除|移除修正|结束日志|随日志结束|退回（.+）|保留（.+）)$')


def is_org_file(rel):
    """The organization file set of international-org.md sections 2 and 12."""
    name = rel.rsplit('/', 1)[-1]
    if rel.startswith('events/'):
        return name == 'nesnd_congress.txt'
    return rel.startswith('common/') and bool(re.match(r'nesnd_(org|agenda|congress|cw)_|nesnd_congress\.txt', name))


def layer(rel):
    """Same layer names as the definition table; non-organization files are 外部."""
    if not is_org_file(rel):
        return '外部'
    name = rel.rsplit('/', 1)[-1]
    folder = rel.split('/')[1] if rel.startswith('common/') else 'events'
    if 'nesnd_org_flow' in name: return '调度'
    if 'nesnd_org_registry' in name: return '登记'
    if 'window' in name or name.startswith('nesnd_cw_') or folder in ('scripted_guis', 'customizable_localization'): return '界面'
    if 'nesnd_org_session' in name: return '会期'
    if 'nesnd_org_ballot' in name: return '表决'
    if name.startswith('nesnd_agenda_'): return '议题'
    if 'nesnd_org_measures' in name or 'nesnd_congress_measures' in name: return '发出物'
    if folder in ('journal_entries', 'events', 'scripted_buttons', 'decisions', 'on_actions', 'diplomatic_actions',
                  'diplomatic_plays', 'war_goal_types', 'scripted_progress_bars'):
        return '调度'
    return '组织'


def label(rel):
    """Writer label used in the 写入 column: bare stem for scripted effects, folder/stem otherwise."""
    stem = rel[:-4] if rel.endswith('.txt') else rel
    if stem.startswith('common/scripted_effects/'):
        return stem.rsplit('/', 1)[-1]
    return stem.removeprefix('common/')


def norm(key):
    return key.replace('$ORG$', 'congress')


def _name(n, field='name'):
    return n.scalar(field) if n.children is not None else n.value


def extract(root):
    """Return writes as dicts: key, cls, rel, definition, line, layer, timed, holder hint."""
    root = Path(root)
    texts = {}
    for p in sorted([*root.glob('common/**/*.txt'), *root.glob('events/*.txt')]):
        rel = p.relative_to(root).as_posix()
        try:
            texts[rel] = (p.read_text('utf-8-sig'), pdx.parse(p.read_text('utf-8-sig')))
        except (ValueError, UnicodeDecodeError):
            if is_org_file(rel):
                raise ValueError(rel + ': unreadable organization file')
    # Callers of scripted effects, for names that are a bare parameter such as $JOURNAL$.
    calls = defaultdict(list)
    effects = {n.key for rel, (s, t) in texts.items() if rel.startswith('common/scripted_effects/') and is_org_file(rel) for n in t.children}
    owner = {}
    for rel, (s, t) in texts.items():
        if not is_org_file(rel):
            continue
        for top in t.children:
            for n in top.walk():
                if n is not top and n.key in effects and n.children is not None:
                    calls[n.key].append((top.key, n))
            owner[top.key] = rel

    def resolve(definition, value, seen=()):
        m = re.fullmatch(r'\$(\w+)\$', value)
        if not m or m[1] == 'ORG':
            return {value}
        if (definition, value) in seen:
            return set()
        out = set()
        for caller, n in calls.get(definition, []):
            given = n.scalar(m[1])
            if given:
                out |= resolve(caller, given, seen + ((definition, value),))
        return out or {value}

    rows = []
    added = set()
    jes = []
    for rel, (s, t) in texts.items():
        org = is_org_file(rel)
        for top in t.children:
            if rel.startswith('common/journal_entries/') and org and top.key and top.key.startswith('je_'):
                jes.append((top.key, rel, s.count('\n', 0, top.start) + 1))
            stack = [(top, [])]
            while stack:
                n, chain = stack.pop()
                found = []
                if n.key in WRITE:
                    found = [(_name(n), WRITE[n.key])]
                elif n.key == 'add_modifier':
                    found = [(_name(n), 'modifier')]
                elif n.key == 'add_journal_entry':
                    found = [(_name(n, 'type'), 'journal')]
                elif n.key == 'modifiers_while_active' and org and rel.startswith('common/journal_entries/'):
                    found = [(c.value, 'mwa') for c in n.children or [] if c.key is None]
                for raw, cls in found:
                    if not raw:
                        continue
                    line = s.count('\n', 0, n.start) + 1
                    timed = any(c.key in ('days', 'weeks', 'months', 'years') for c in n.children or [])
                    for key in sorted(resolve(top.key, raw)):
                        if not (org or 'congress' in key or '$ORG$' in key):
                            continue
                        if cls == 'journal':
                            added.add(norm(key))
                        hint = '—' if cls in ('gvar', 'glist') else '日志所属国' if cls in ('journal', 'mwa') else holder_hint(chain)
                        rows.append(dict(key=key, cls=cls, rel=rel, definition=top.key, line=line, layer=layer(rel),
                                         timed=timed or cls == 'mwa', holder=hint))
                if n.children:
                    step = chain if n.key in CONTROL or n.key is None or n is top else chain + [n.key]
                    stack.extend((c, step) for c in reversed(n.children))
    # Journals the engine activates from their own conditions have no add_journal_entry.
    for key, rel, line in jes:
        if norm(key) not in added:
            rows.append(dict(key=key, cls='journal', rel=rel, definition=key, line=line, layer=layer(rel), timed=False, holder='日志所属国'))
    return rows


CONTROL = set('if else else_if limit hidden_effect custom_tooltip while effect immediate option random_list trigger AND OR NOT NOR NAND '
              'on_weekly_pulse on_monthly_pulse on_yearly_pulse on_complete on_fail on_timeout on_invalid'.split())


def holder_hint(chain):
    if not chain:
        return '国家（作用域待核）'
    last = chain[-1]
    if 'venue' in last: return '会场日志'
    if last.startswith('je:'): return '措施日志'
    if last == 'owner': return '日志所属国'
    if last == '$HOLDER$': return '案卷持有者'
    return '国家（' + last + '）'


def preferred(rows):
    """One table key per (normalized key, class): the $ORG$ spelling wins over a congress literal."""
    out = {}
    for r in rows:
        k = (norm(r['key']), r['cls'])
        if k not in out or ('$ORG$' in r['key'] and '$ORG$' not in out[k]):
            out[k] = r['key']
    return out


def table_class(kind):
    k = kind.strip()
    if k.startswith('全局变量名单'): return 'glist'
    if k.startswith('全局变量'): return 'gvar'
    if '变量名单' in k.split('（')[0]: return 'list'
    if '变量' in k.split('（')[0]: return 'var'
    if k.startswith('修正'): return 'mwa' if 'modifiers_while_active' in k else 'modifier'
    if k.startswith('日志'): return 'journal'
    return None


def parse_table(path=TABLE):
    text = Path(path).read_text('utf-8')
    rows = []
    section = None
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith('## '):
            title = line[3:].strip()
            section = '待实现' if title.startswith('待实现') else next((l for l in LAYERS if title.startswith(l)), None)
            continue
        if section and line.startswith('| ') and not line.startswith('| 键 ') and not line.startswith('|---'):
            cells = [c.strip() for c in line.strip().strip('|').split(' | ')]
            if len(cells) != 6:
                rows.append(dict(line=i, section=section, bad='expected 6 cells, got %d' % len(cells)))
                continue
            key = cells[0].strip('`')
            rows.append(dict(line=i, section=section, key=key, kind=cells[1], cls=table_class(cells[1]), holder=cells[2],
                             writes=cells[3], clear=cells[4], dissolve=cells[5]))
    return rows


def compare(root, path=TABLE):
    """Return {category: [messages]} for gate 14."""
    rows = extract(root)
    pref = preferred(rows)
    code = defaultdict(list)
    for r in rows:
        code[(r['layer'], norm(r['key']), r['cls'])].append(r)
    writers = defaultdict(set)
    for r in rows:
        writers[(norm(r['key']), r['cls'])].add((label(r['rel']), r['definition']))
    table = parse_table(path)
    name = Path(path).name
    out = defaultdict(list)
    listed = defaultdict(list)
    by_key = defaultdict(set)
    for t in table:
        if 'bad' in t:
            out['表格格式'].append(f"{name}:{t['line']} {t['bad']}")
            continue
        if t['cls'] is None:
            out['种类不符'].append(f"{name}:{t['line']} {t['key']}: unknown kind {t['kind']}")
            continue
        nk = norm(t['key'])
        if t['section'] == '待实现':
            if any(k[1:] == (nk, t['cls']) for k in code):
                out['多行'].append(f"{name}:{t['line']} {t['key']}: planned row already written in code; move it to its layer")
            continue
        listed[(t['section'], nk, t['cls'])].append(t)
        by_key[nk].add(t['cls'])
        if not DISSOLVE.match(t['dissolve']):
            out['解散时用词'].append(f"{name}:{t['line']} {t['key']}: {t['dissolve']}")
        want = pref.get((nk, t['cls']))
        if want and t['key'] != want:
            out['键的写法'].append(f"{name}:{t['line']} {t['key']}: source spelling is {want}")
        for lab, definition in sorted(writers.get((nk, t['cls']), ())):
            if lab not in t['writes'] or definition not in t['writes']:
                out['写入不全'].append(f"{name}:{t['line']} {t['key']}: missing writer {lab}：{definition}")
    code_by_key = defaultdict(set)
    for (lay, nk, cls) in code:
        code_by_key[nk].add(cls)
    for k, rs in sorted(code.items()):
        if k in listed:
            continue
        lay, nk, cls = k
        r = rs[0]
        if nk in by_key and cls not in by_key[nk] and not any(t[1] == nk and t[2] == cls for t in listed):
            out['种类不符'].append(f"{r['rel']}:{r['line']} {r['key']}: code {CLASS_NAME[cls]}, table {sorted(CLASS_NAME[c] for c in by_key[nk])}")
        else:
            out['缺行'].append(f"{r['rel']}:{r['line']} {r['key']} ({CLASS_NAME[cls]}, {lay}层)")
    for k, ts in sorted(listed.items()):
        if k in code:
            continue
        lay, nk, cls = k
        if nk in code_by_key and cls not in code_by_key[nk]:
            continue  # reported above as a kind mismatch
        for t in ts:
            out['多行'].append(f"{name}:{t['line']} {t['key']} ({CLASS_NAME[cls]}, {lay}层) not written there")
    return out, rows


def skeleton(root):
    """Six-column rows grouped by layer; 写入, 平时何时清 and 解散时 stay empty."""
    rows = extract(root)
    pref = preferred(rows)
    seen = defaultdict(dict)
    for r in rows:
        k = (norm(r['key']), r['cls'])
        seen[r['layer']].setdefault(k, r)
    lines = []
    for lay in LAYERS:
        if not seen[lay]:
            continue
        lines += [f'## {lay}层', '', '| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |', '|---|---|---|---|---|---|']
        for (nk, cls), r in sorted(seen[lay].items(), key=lambda x: x[0]):
            kind = {'var': '变量', 'modifier': '修正（add_modifier）'}.get(cls, CLASS_NAME[cls])
            lines.append(f"| {pref[(nk, cls)]} | {kind} | {r['holder']} |  |  |  |")
        lines.append('')
    return '\n'.join(lines)
