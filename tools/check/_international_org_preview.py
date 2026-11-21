"""Gate 15: same-chain write-then-read in UI entry points that the engine previews.

Event options, scripted_buttons effect, decisions when_taken and scripted_guis
effect are evaluated in preview mode while shown (lookup/engine-facts.md,
界面预览). In preview, variable effects do not run but limits do, so a later
read of a variable written earlier in the same chain fails. Saved scopes are
still saved in preview; a later read only fails when the write is behind a
condition or loop the read is not inside.

Walk: scripted effects, triggers and script values are expanded in written
order with $PARAM$ substituted. if/else_if/else branches start from the writes
before the chain. A dispatcher limit `flag:A ?= flag:B` with two literal flags
is evaluated statically. Loop bodies run once. trigger_event is not followed.
Reads on the left of ?=, right of exists =, and has_variable-style keys are
guarded. Reads inside the value of set_variable and the like are not counted.

Issues (count toward the gate), preview entries only:
  variable read after a same-chain write;
  saved-scope read after a write that does not dominate it.
Hints (listed, not counted): dominated saved-scope reads, and every late read
reached only from execute-only scripted GUIs.
"""
from __future__ import annotations
from itertools import count
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
import pdx

READ_RE = re.compile(r'(?<![A-Za-z_])(var|global_var|local_var|scope):([A-Za-z0-9_$]+)')
PARAM_RE = re.compile(r'\$([A-Za-z0-9_]+)\$')
VAR_WRITE = {
    'set_variable': 'var', 'change_variable': 'var',
    'set_global_variable': 'global_var', 'change_global_variable': 'global_var',
    'set_local_variable': 'local_var', 'change_local_variable': 'local_var',
}
SCOPE_WRITE = {'save_scope_as', 'save_temporary_scope_as'}
SCOPE_VALUE_WRITE = {'save_scope_value_as', 'save_temporary_scope_value_as'}
TRIGGER_BLOCKS = {'limit', 'trigger', 'possible', 'is_valid', 'is_shown', 'visible', 'trigger_if', 'trigger_else_if'}
BRANCH_KEYS = {'if', 'else_if', 'else', 'trigger_if', 'trigger_else_if', 'trigger_else', 'while', 'random_list'}
LOOP_PREFIX = ('every_', 'random_', 'ordered_', 'any_')
SKIP_KEYS = {'ai_chance', 'trigger_event', 'name', 'default_option', 'highlighted_option', 'fallback'}
NONREAD_KEYS = {'has_variable', 'has_global_variable', 'has_local_variable', 'remove_variable', 'remove_global_variable',
                'remove_local_variable', 'clear_saved_scope', 'clear_variable_list', 'clear_global_variable_list',
                'clear_local_variable_list', 'has_variable_list', 'has_global_variable_list', 'has_local_variable_list',
                'custom_tooltip', 'custom_tooltip_no_bullet', 'post_notification', 'text', 'variable', 'name'}
ORG_MARK = ('nesnd_org_', 'nesnd_cw_', 'nesnd_congress')


def line_of(text: str, offset: int) -> int:
    return text.count('\n', 0, offset) + 1


def prefix(a, b):
    return b[:len(a)] == a


class Def:
    def __init__(self, kind, name, rel, text, node):
        self.kind, self.name, self.rel, self.text, self.node = kind, name, rel, text, node


def load_defs(root: Path):
    out = {'effect': {}, 'trigger': {}, 'value': {}}
    for kind, folder in (('effect', 'common/scripted_effects'), ('trigger', 'common/scripted_triggers'), ('value', 'common/script_values')):
        for path in sorted((root / folder).glob('*.txt')):
            text = path.read_text(encoding='utf-8-sig')
            try:
                tree = pdx.parse(text)
            except ValueError:
                continue
            rel = path.relative_to(root).as_posix()
            for n in tree.children or []:
                if n.key:
                    out[kind][n.key] = Def(kind, n.key, rel, text, n)
    return out


class Scanner:
    def __init__(self, defs):
        self.defs = defs
        self.hits = []
        self.ids = count(1)

    def subst(self, s, params):
        if s is None:
            return None
        return PARAM_RE.sub(lambda m: params.get(m.group(1), m.group(0)), s)

    def args(self, node, text, params):
        out = {}
        for c in node.children or []:
            if c.key is None:
                continue
            out[c.key] = self.subst(c.value if c.children is None else text[c.vstart:c.vend], params)
        return out

    def write(self, st, key, loc):
        cond = tuple(st['cond'])
        old = st['written'].get(key)
        if old is None or not prefix(old[1], cond):
            st['written'][key] = (loc, cond)

    def note_reads(self, st, raw, guarded_left, rel, text, node, part, params, ctx):
        s = self.subst(raw, params)
        if not s:
            return
        for m in READ_RE.finditer(s):
            kind, name = m.group(1), m.group(2)
            if guarded_left and m.start() == 0 and part == 'key':
                continue  # scope:a.var:b ?= ... guards only the leftmost link
            key = (kind, name)
            if key in st['written']:
                wloc, wcond = st['written'][key]
                self.hits.append({
                    'entry': st['entry'], 'preview': st['preview'], 'path': ' → '.join(st['path']),
                    'write': wloc, 'read': f'{rel}:{line_of(text, node.start)}',
                    'name': f'{kind}:{name}', 'context': ctx,
                    'dominated': prefix(wcond, tuple(st['cond'])),
                })

    def static_flag(self, n, params):
        lim = n.get('limit') if n.children is not None else None
        if lim is None or not lim.children or len(lim.children) != 1:
            return None
        c = lim.children[0]
        if c.children is not None or c.op not in ('=', '?='):
            return None
        a, b = self.subst(c.key, params) or '', self.subst(c.value, params) or ''
        if a.startswith('flag:') and b.startswith('flag:'):
            return a == b
        return None

    def walk(self, nodes, params, ctx, rel, text, st, depth=0):
        if depth > 60:
            return
        chain_done = False
        chain_base = chain_union = None
        for n in nodes or []:
            key = self.subst(n.key, params)
            if chain_base is not None and key not in ('else_if', 'else'):
                chain_union.update(st['written'])
                st['written'] = chain_union
                chain_base = chain_union = None
            verdict = None
            if key == 'if':
                chain_done = False
            if key in ('if', 'else_if', 'else'):
                if chain_done and key != 'if':
                    continue
                verdict = self.static_flag(n, params) if key != 'else' else None
                if verdict is False:
                    continue
                if verdict is True:
                    chain_done = True
                if key == 'if' or chain_base is None:
                    chain_base, chain_union = dict(st['written']), dict(st['written'])
                if key != 'if':
                    chain_union.update(st['written'])
                    st['written'] = dict(chain_base)
            if key in SKIP_KEYS:
                continue
            if n.key is None:
                if n.children is not None:
                    self.walk(n.children, params, ctx, rel, text, st, depth + 1)
                elif ctx == 'trigger':
                    self.note_reads(st, n.value, False, rel, text, n, 'value', params, ctx)
                continue
            loc = f'{rel}:{line_of(text, n.start)}'
            if ctx == 'effect' and key in VAR_WRITE:
                if n.children is None:
                    name = self.subst(n.value, params)
                else:  # the value is not evaluated in preview; its reads are not counted
                    nm = n.get('name')
                    name = self.subst(nm.value if nm is not None else None, params)
                if name:
                    self.write(st, (VAR_WRITE[key], name), loc)
                continue
            if ctx == 'effect' and key in SCOPE_WRITE:
                self.write(st, ('scope', self.subst(n.value, params)), loc)
                continue
            if ctx == 'effect' and key in SCOPE_VALUE_WRITE:
                nm = n.get('name')
                if nm is not None:
                    self.write(st, ('scope', self.subst(nm.value, params)), loc)
                continue
            if key in NONREAD_KEYS or key == 'exists':
                continue
            sub_ctx = 'trigger' if key in TRIGGER_BLOCKS else ctx
            reads_as = 'trigger' if READ_RE.match(key or '') else ctx
            self.note_reads(st, n.key, n.op == '?=', rel, text, n, 'key', params, ctx if n.children is not None else reads_as)
            if n.children is None:
                self.note_reads(st, n.value, False, rel, text, n, 'value', params, 'trigger' if ctx == 'trigger' else reads_as)
            if n.children is None:
                self.call_value(n.value, params, st, depth)
            target = self.lookup(key, ctx)
            if target is not None:
                self.expand(target, self.args(n, text, params) if n.children is not None else {}, st, depth)
                continue
            if n.children is not None:
                gated = (key in BRANCH_KEYS and verdict is not True) or (key or '').startswith(LOOP_PREFIX) or n.op == '?='
                if gated:
                    st['cond'].append(next(self.ids))
                self.walk(n.children, params, sub_ctx, rel, text, st, depth + 1)
                if gated:
                    st['cond'].pop()
        if chain_base is not None:
            chain_union.update(st['written'])
            st['written'] = chain_union

    def call_value(self, raw, params, st, depth):
        v = self.subst(raw, params)
        if v and v in self.defs['value']:
            self.expand(self.defs['value'][v], {}, st, depth)

    def lookup(self, key, ctx):
        order = ('effect', 'trigger', 'value') if ctx == 'effect' else ('trigger', 'value', 'effect')
        for k in order:
            if key in self.defs[k]:
                return self.defs[k][key]
        return None

    def expand(self, d, args, st, depth):
        sig = (d.kind, d.name, tuple(sorted(args.items())))
        if sig in st['stack'] or len(st['stack']) > 40:
            return
        st['stack'].append(sig)
        st['path'].append(f'{d.name}@{d.rel}:{line_of(d.text, d.node.start)}')
        ctx = 'effect' if d.kind == 'effect' else 'trigger'
        self.walk(d.node.children, args, ctx, d.rel, d.text, st, depth + 1)
        st['path'].pop()
        st['stack'].pop()

    def entry(self, label, rel, text, nodes, preview):
        st = {'entry': label, 'preview': preview, 'written': {}, 'path': [label], 'stack': [], 'cond': []}
        self.walk(nodes, {}, 'effect', rel, text, st)


def entries(root: Path):
    """(label, rel, text, nodes, preview) for every organization UI entry."""
    out = []
    ui = ''.join(p.read_text(encoding='utf-8-sig', errors='replace') for p in (root / 'gui').rglob('*.gui'))
    ui += ''.join(p.read_text(encoding='utf-8-sig', errors='replace') for p in (root / 'data_binding').glob('*.txt'))
    for path in sorted((root / 'events').glob('*.txt')):
        text = path.read_text(encoding='utf-8-sig')
        if not any(m in text for m in ORG_MARK):
            continue
        rel = path.relative_to(root).as_posix()
        own = path.name.startswith('nesnd_congress')
        for ev in pdx.parse(text).children or []:
            if ev.children is None:
                continue
            for opt in ev.all('option'):
                if own or any(m in text[opt.start:opt.end] for m in ORG_MARK):
                    body = [c for c in opt.children if c.key != 'trigger']
                    out.append((f'{rel}:{line_of(text, opt.start)} {ev.key} option', rel, text, body, True))
    for folder, field in (('common/scripted_buttons', 'effect'), ('common/decisions', 'when_taken'), ('common/scripted_guis', 'effect')):
        for path in sorted((root / folder).glob('*.txt')):
            text = path.read_text(encoding='utf-8-sig')
            if 'congress' not in path.name and 'nesnd_cw' not in text and 'nesnd_org_' not in text:
                continue
            rel = path.relative_to(root).as_posix()
            for d in pdx.parse(text).children or []:
                eff = d.get(field) if d.children is not None else None
                if eff is None or eff.children is None:
                    continue
                preview = True
                if folder.endswith('scripted_guis'):
                    preview = any(f"GetScriptedGui({q}{d.key}{q}).ExecuteTooltip" in ui for q in "'\"")
                out.append((f'{rel}:{line_of(text, eff.start)} {d.key}.{field}', rel, text, eff.children, preview))
    return out


def scan(root: Path):
    """Return {'entries': n, 'issues': [...], 'hints': [...]}, one row per read point and name."""
    sc = Scanner(load_defs(root))
    ents = entries(root)
    for e in ents:
        sc.entry(*e)
    rows = {}
    for h in sc.hits:
        if h['context'] not in ('trigger', 'effect'):
            continue
        variable = not h['name'].startswith('scope:')
        issue = h['preview'] and (variable or not h['dominated'])
        k = (h['read'], h['name'])
        r = rows.setdefault(k, dict(h, issue=False, entries=[]))
        if issue and not r['issue']:
            r.update(h, issue=True, entries=r['entries'])
        r['entries'].append(h['entry'])
    def fmt(r):
        others = len(set(r['entries'])) - 1
        kind = '预览' if r['preview'] else '仅执行'
        reason = '' if r['name'].startswith(('var:', 'global_var:', 'local_var:')) else ('，写入支配读取' if r['dominated'] else '，写入不支配读取')
        more = f'（另 {others} 个入口）' if others > 0 else ''
        return f"{r['read']} {r['name']}：写 {r['write']}{reason}；[{kind}] {r['entry']}{more}；路径 {r['path']}"
    ordered = sorted(rows.values(), key=lambda r: (r['read'], r['name']))
    return {'entries': len(ents),
            'issues': [fmt(r) for r in ordered if r['issue']],
            'hints': [fmt(r) for r in ordered if not r['issue']]}
