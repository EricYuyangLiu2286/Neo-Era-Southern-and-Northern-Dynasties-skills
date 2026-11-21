"""Gate 16: condition tooltips read a scope saved inside hidden_trigger.

When the engine builds a condition list (scripted GUI IsValidTooltip, the
possible of scripted_buttons and decisions, an event option's trigger) it does
not walk hidden_trigger. Judgement (IsValid, the option being clickable) still
does. A temporary scope saved only inside hidden_trigger is therefore unset in
the tooltip pass, and a later read of it outside hidden_trigger fails there
(lookup/engine-facts.md, 界面预览会走效果; T6R collective defence confirmation page).
Write such saves outside hidden_trigger; a save prints no tooltip line.

Entries: IsValidTooltip calls found in gui/, data_binding/ or localization/
(scripted_guis is_valid), scripted_buttons possible, decisions possible, and
event option triggers, limited to organization files. Scripted triggers and
script values are expanded in written order with $PARAM$ substituted. A scope
saved anywhere outside hidden_trigger earlier in the chain counts as visible.

Issues: unguarded reads outside hidden_trigger of a name saved only inside it.
Hints (not counted): the same reads on the left of ?= (no error, but the
tooltip evaluates them as false).
"""
from __future__ import annotations
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
import pdx
from _international_org_preview import ORG_MARK

PARAM_RE = re.compile(r'\$([A-Za-z0-9_]+)\$')
READ_RE = re.compile(r'(?<![A-Za-z_])scope:([A-Za-z0-9_$]+)')
SAVES = {'save_temporary_scope_as', 'save_scope_as', 'save_temporary_scope_value_as', 'save_scope_value_as'}


def line_of(text, off):
    return text.count('\n', 0, off) + 1


class Def:
    def __init__(self, kind, name, rel, text, node):
        self.kind, self.name, self.rel, self.text, self.node = kind, name, rel, text, node


def load_defs(root):
    out = {'trigger': {}, 'value': {}}
    for kind, folder in (('trigger', 'common/scripted_triggers'), ('value', 'common/script_values')):
        for p in sorted((root / folder).glob('*.txt')):
            text = p.read_text(encoding='utf-8-sig')
            try:
                tree = pdx.parse(text)
            except ValueError:
                continue
            rel = p.relative_to(root).as_posix()
            for n in tree.children or []:
                if n.key:
                    out[kind][n.key] = Def(kind, n.key, rel, text, n)
    return out


class Scan:
    def __init__(self, defs):
        self.defs, self.hits = defs, []

    def sub(self, s, params):
        return None if s is None else PARAM_RE.sub(lambda m: params.get(m.group(1), m.group(0)), s)

    def args(self, n, text, params):
        out = {}
        for c in n.children or []:
            if c.key is not None:
                out[c.key] = self.sub(c.value, params) if c.children is None else self.sub(text[c.vstart:c.vend], params)
        return out

    def reads(self, st, raw, guarded_left, rel, text, n, params):
        s = self.sub(raw, params)
        for m in READ_RE.finditer(s or ''):
            info = st['saved'].get(m.group(1))
            if info and info['hidden']:
                self.hits.append({'entry': st['entry'], 'path': ' → '.join(st['path'][1:]) or '（入口内）', 'save': info['loc'],
                                  'read': f'{rel}:{line_of(text, n.start)}', 'name': m.group(1),
                                  'guarded': guarded_left and m.start() == 0})

    def walk(self, nodes, params, rel, text, st, hidden, depth=0):
        if depth > 80:
            return
        for n in nodes or []:
            key = self.sub(n.key, params)
            if n.key is None:
                if n.children is not None:
                    self.walk(n.children, params, rel, text, st, hidden, depth + 1)
                elif not hidden:
                    self.reads(st, n.value, False, rel, text, n, params)
                continue
            if key in SAVES:
                if n.children is None:
                    name = self.sub(n.value, params)
                else:
                    nm, val = n.get('name'), n.get('value')
                    name = self.sub(nm.value, params) if nm is not None else None
                    if val is not None and not hidden:
                        self.reads(st, val.value if val.children is None else text[val.vstart:val.vend], False, rel, text, val, params)
                if name and (name not in st['saved'] or not hidden or st['saved'][name]['hidden']):
                    st['saved'][name] = {'loc': f'{rel}:{line_of(text, n.start)}', 'hidden': hidden}
                continue
            if key == 'hidden_trigger':
                self.walk(n.children, params, rel, text, st, True, depth + 1)
                continue
            if key == 'exists':
                continue
            if not hidden:
                self.reads(st, n.key, n.op == '?=', rel, text, n, params)
                if n.children is None:
                    self.reads(st, n.value, False, rel, text, n, params)
            if n.children is None:
                v = self.sub(n.value, params)
                if v in self.defs['value']:
                    self.expand(self.defs['value'][v], {}, st, hidden, depth)
            target = self.defs['trigger'].get(key) or self.defs['value'].get(key)
            if target is not None:
                self.expand(target, self.args(n, text, params) if n.children is not None else {}, st, hidden, depth)
            elif n.children is not None:
                self.walk(n.children, params, rel, text, st, hidden, depth + 1)

    def expand(self, d, args, st, hidden, depth):
        sig = (d.kind, d.name, tuple(sorted(args.items())), hidden)
        if sig in st['stack'] or len(st['stack']) > 50:
            return
        st['stack'].append(sig)
        st['path'].append(f'{d.name}@{d.rel}:{line_of(d.text, d.node.start)}')
        self.walk(d.node.children, args, d.rel, d.text, st, hidden, depth + 1)
        st['path'].pop()
        st['stack'].pop()

    def entry(self, label, rel, text, nodes, preset):
        st = {'entry': label, 'saved': {n: {'loc': '入口提供', 'hidden': False} for n in preset}, 'path': [label], 'stack': []}
        self.walk(nodes, {}, rel, text, st, False)


def entries(root):
    out = []
    ui = ''
    for p in list((root / 'gui').rglob('*.gui')) + list((root / 'data_binding').glob('*.txt')) + list((root / 'localization').rglob('*.yml')):
        ui += p.read_text(encoding='utf-8-sig', errors='replace')
    shown = set(re.findall(r"GetScriptedGui\('([A-Za-z0-9_]+)'\)\.IsValidTooltip", ui))
    for p in sorted((root / 'common/scripted_guis').glob('*.txt')):
        text = p.read_text(encoding='utf-8-sig')
        rel = p.relative_to(root).as_posix()
        for d in pdx.parse(text).children or []:
            if d.key in shown and d.children is not None and d.get('is_valid') is not None:
                ss = d.get('saved_scopes')
                out.append((f'{rel}:{line_of(text, d.start)} {d.key}.is_valid', rel, text, d.get('is_valid').children, ss.values() if ss is not None else []))
    for folder in ('common/scripted_buttons', 'common/decisions'):
        for p in sorted((root / folder).glob('*.txt')):
            text = p.read_text(encoding='utf-8-sig')
            if 'congress' not in p.name and not any(m in text for m in ORG_MARK):
                continue
            rel = p.relative_to(root).as_posix()
            for d in pdx.parse(text).children or []:
                pos = d.get('possible') if d.children is not None else None
                if pos is not None and pos.children:
                    out.append((f'{rel}:{line_of(text, d.start)} {d.key}.possible', rel, text, pos.children, []))
    for p in sorted((root / 'events').glob('*.txt')):
        text = p.read_text(encoding='utf-8-sig')
        if not any(m in text for m in ORG_MARK):
            continue
        rel = p.relative_to(root).as_posix()
        own = p.name.startswith('nesnd_congress')
        for ev in pdx.parse(text).children or []:
            for o in (ev.all('option') if ev.children else []):
                tr = o.get('trigger')
                if tr is not None and tr.children and (own or any(m in text[o.start:o.end] for m in ORG_MARK)):
                    out.append((f'{rel}:{line_of(text, o.start)} {ev.key} option.trigger', rel, text, tr.children, []))
    return out


def scan(root: Path):
    """Return {'entries': n, 'issues': [...], 'hints': [...]}, one row per read point and name."""
    sc = Scan(load_defs(root))
    ents = entries(root)
    for e in ents:
        sc.entry(*e)
    rows = {}
    for h in sc.hits:
        r = rows.setdefault((h['read'], h['name'], h['guarded']), dict(h, entries=set()))
        r['entries'].add(h['entry'])
    def fmt(r):
        more = f'（另 {len(r["entries"]) - 1} 个入口）' if len(r['entries']) > 1 else ''
        return f"{r['read']} scope:{r['name']}：存于 hidden_trigger {r['save']}；{r['entry']}{more}；路径 {r['path']}"
    ordered = sorted(rows.values(), key=lambda r: (r['read'], r['name']))
    return {'entries': len(ents),
            'issues': [fmt(r) for r in ordered if not r['guarded']],
            'hints': [fmt(r) for r in ordered if r['guarded']]}
