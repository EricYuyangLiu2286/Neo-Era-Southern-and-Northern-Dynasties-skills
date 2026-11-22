"""Gate 23: observer mode must not hand the empty player country to script.

An observer has no player country; GetPlayer is empty. A scripted_gui called
with GuiScope.SetRoot(GetPlayer.MakeScope) then runs its scope = country
triggers on nothing and the engine logs
"Script system error! untyped trigger [ Scoped object of type 'country' is not
valid (... 4294967295) ] Script location: <unknown>:0"
(F19, observer run 2026-11-22 on copy 8e00249: the window's catalogue-restore
widget asked nesnd_cw_restore_catalogue with the observer's empty player).

The base game guards player reads for observers with GetMetaPlayer.IsObserver
or GetPlayer.IsValid: gui/country_panel.gui:281
"[And(Not(GetMetaPlayer.IsObserver), GetPlayer.CanSignTreatyWith(Country.Self))]",
gui/custom_tooltip.gui:8315 the same, gui/culture_info_panel.gui:590
visible = "[GetPlayer.IsValid]" #not for observers on the container.

Judged: every property in the organization's gui whose value, after expanding
data_binding macros, calls a scripted gui with GetPlayer anywhere in the call
(GetScriptedGui(...) and GetPlayer in one value) or calls SetRoot(GetPlayer...).
It passes when the guard (GetMetaPlayer.IsObserver or GetPlayer.IsValid) is
  a. in the same value (the base-game And(Not(GetMetaPlayer.IsObserver), ...)),
  b. in the visible of the element that holds the property, or
  c. in the visible of any enclosing block.
enabled does not count: a disabled button still shows its text and tooltip.
Inside a widget type definition (types X { type name = base { ... } }) a
property without a guard there passes when every place that uses the type
(an element or item named after it) is guarded by b or c, or sits in another
type whose uses all are. A type with no use in the files read is reported.
Files: the organization's gui files (nesnd_congress*, nesnd_cw*, ...), plus
the gui files listed in PATHS (root-relative, e.g. git diff --name-only).
"""
from __future__ import annotations
from pathlib import Path
import re
from _international_org_nested_loc import ORG_FILE, split_args
from _international_org_setroot import load_macros
from _international_org_text_props import parse, Block

GUARD = re.compile(r'GetMetaPlayer\.IsObserver|GetPlayer\.IsValid')
SETROOT_PLAYER = re.compile(r'\bSetRoot\s*\(\s*GetPlayer\b')
SCRIPTED_GUI = re.compile(r'\bGetScriptedGui\s*\(')
MACRO_CALL = re.compile(r'\b(\w+)\s*\(')


def expand_all(expr, macros, depth=0):
    """Replace every data_binding macro call in EXPR by its body, repeatedly."""
    if depth > 8:
        return expr
    out, pos, changed = [], 0, False
    for m in MACRO_CALL.finditer(expr):
        if m.start() < pos or m[1] not in macros:
            continue
        args, end = split_args(expr, m.end())
        params, body = macros[m[1]]
        if args is None or len(args) != len(params) or (params == [] and args != ['']):
            continue
        for name, value in zip(params, args):
            body = re.sub(r'\b' + re.escape(name) + r'\b', lambda _: value, body)
        out.append(expr[pos:m.start()])
        out.append(body)
        pos, changed = end, True
    out.append(expr[pos:])
    text = ''.join(out)
    return expand_all(text, macros, depth + 1) if changed else text


def calls_player(expanded):
    if SETROOT_PLAYER.search(expanded):
        return True
    return bool(SCRIPTED_GUI.search(expanded)) and 'GetPlayer' in expanded


def own_visible(block):
    return [it[2] for it in block.items if not isinstance(it, Block) and it[1] == 'visible']


def scan(root, paths=None):
    root = Path(root)
    macros = load_macros(root)
    gui = root / 'gui'
    org = [p for p in sorted(gui.rglob('*.gui'))
           if ORG_FILE.search(p.name) or (paths and p.relative_to(root).as_posix() in paths)] if gui.is_dir() else []
    pending = []      # (type name, where, key) unguarded inside a type definition
    uses = {}         # type name -> [(guarded, enclosing type or None, where)]
    defined = set()
    issues, sites = [], 0

    def walk(block, rel, guarded, in_type):
        nonlocal sites
        vis = own_visible(block)
        here = guarded or any(GUARD.search(v) for v in vis)
        h = block.header
        if len(h) == 1 and h[0] not in ('item', 'state', 'blockoverride'):
            uses.setdefault(h[0], []).append((here, in_type, f'{rel}:{block.line}'))
        for it in block.items:
            if isinstance(it, Block):
                hh = it.header
                if len(hh) >= 2 and hh[0] == 'type':
                    defined.add(hh[1])
                    walk(it, rel, False, hh[1])
                elif len(hh) == 2 and hh[0] == 'types':
                    walk(it, rel, False, None)
                else:
                    walk(it, rel, here, in_type)
                continue
            _, key, value, line = it
            if 'GetPlayer' not in value:
                continue
            expanded = expand_all(value, macros)
            if not calls_player(expanded):
                continue
            sites += 1
            if here or GUARD.search(expanded):
                continue
            where = f'{rel}:{line}'
            if in_type:
                pending.append((in_type, where, key))
            else:
                issues.append(f'{where} {key} 把玩家国家交给界面脚本，所在元素和上层容器都没有观察者判；在最近一层容器加 visible = "[Not(GetMetaPlayer.IsObserver)]"')

    for p in org:
        rel = p.relative_to(root).as_posix()
        walk(parse(p.read_text(encoding='utf-8-sig')), rel, False, None)

    memo = {}

    def type_guarded(name, seen=frozenset()):
        if name in memo:
            return memo[name]
        if name in seen:
            return False
        sites_ = uses.get(name, [])
        ok = bool(sites_) and all(g or (t is not None and type_guarded(t, seen | {name})) for g, t, _ in sites_)
        memo[name] = ok
        return ok

    for name, where, key in pending:
        if type_guarded(name):
            continue
        bad = [w for g, t, w in uses.get(name, []) if not (g or (t is not None and type_guarded(t)))]
        shown = '、'.join(bad) if bad else '读到的文件里没有使用处'
        issues.append(f'{where} {key} 在类型 {name} 里把玩家国家交给界面脚本，类型内没有观察者判，使用处也没有（{shown}）；在使用处的容器加 visible = "[Not(GetMetaPlayer.IsObserver)]"')
    return {'issues': sorted(set(issues)), 'sites': sites, 'types': len(defined)}
