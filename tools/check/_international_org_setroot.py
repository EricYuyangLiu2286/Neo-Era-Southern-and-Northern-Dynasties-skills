"""Gate 20: every SetRoot( ... ) argument must end in a scope.

GuiScope.SetRoot and the other SetRoot calls take a scope object. A data_binding
macro or a variable read hands back a value that is not a scope, and the engine
logs "Promote 'SetRoot' returned nullptr" on every frame (F12, 2026-11-21:
nesnd_cw_display_venue('nesnd_congress_') read the venue global variable and was
passed straight to SetRoot; the fix appended .GetJournalEntry.MakeScope).

All 53 SetRoot calls in the base game (1.15.1 gui/, data_binding/, English
localization) end in .MakeScope, e.g. gui/character_panel.gui:36
Character.MakeScope. The gate expands data_binding macros at the head of the
argument (with their parameters) and reports any argument that, once expanded,
does not end in .MakeScope.

Sites: quoted strings in the organization's gui/ and data_binding/ files and
values in its localization files (file names nesnd_congress*, nesnd_org*,
nesnd_agenda*, nesnd_cw*), plus the gui/, data_binding/ and localization files
listed in PATHS (root-relative, e.g. git diff --name-only of a batch).
"""
from __future__ import annotations
from pathlib import Path
import re
from _international_org_nested_loc import ORG_FILE, LANGS, load_loc, split_args

CALL = re.compile(r'\bSetRoot\s*\(')
SCOPE_END = re.compile(r'\.MakeScope\s*$')


def load_macros(root):
    """{name: (params, body)} for every data_binding macro."""
    out = {}
    folder = root / 'data_binding'
    for p in sorted(folder.glob('*.txt')) if folder.is_dir() else []:
        text = p.read_text(encoding='utf-8-sig')
        for m in re.finditer(r'definition\s*=\s*"(\w+)(?:\(([^"]*)\))?"\s*replace_with\s*=\s*"([^"]*)"', text):
            params = [x.strip() for x in m[2].split(',')] if m[2] else []
            out[m[1]] = (params, m[3])
    return out


def expand_head(expr, macros, depth=0):
    """Replace a macro call at the head of EXPR by its body, repeatedly."""
    m = re.match(r'(\w+)\s*\(', expr)
    if not m or m[1] not in macros or depth > 8:
        return expr
    args, end = split_args(expr, m.end())
    params, body = macros[m[1]]
    if args is None or len(args) != len(params):
        return expr
    for name, value in zip(params, args):
        body = re.sub(r'\b' + re.escape(name) + r'\b', lambda _: value, body)
    return expand_head(body + expr[end:], macros, depth + 1)


def sites(root, paths=None):
    """(where, text) for organization UI strings and localization values, plus files listed in PATHS."""
    ui = [*(root / 'gui').rglob('*.gui'), *(root / 'data_binding').glob('*.txt')] if (root / 'gui').is_dir() else []
    for p in sorted(ui):
        rel = p.relative_to(root).as_posix()
        if not ORG_FILE.search(p.name) and not (paths and rel in paths):
            continue
        for i, line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(), 1):
            for quoted in re.findall(r'"([^"]*)"', line):
                if CALL.search(quoted):
                    yield f'{rel}:{i}', quoted
    loc = load_loc(root)
    for lang in LANGS:
        for key, (rel, line, text) in loc[lang].items():
            if (ORG_FILE.search(rel.rsplit('/', 1)[-1]) or (paths and rel in paths)) and CALL.search(text):
                yield f'{rel}:{line}', text


def scan(root, paths=None):
    root = Path(root)
    macros = load_macros(root)
    issues, count = set(), 0
    for where, text in sites(root, paths):
        for m in CALL.finditer(text):
            args, _ = split_args(text, m.end())
            if not args or len(args) != 1:
                continue
            count += 1
            expanded = expand_head(args[0], macros)
            if not SCOPE_END.search(expanded):
                shown = args[0] if expanded == args[0] else f'{args[0]}（展开为 {expanded}）'
                issues.add(f'{where} SetRoot 的实参不是作用域：{shown}；补 .Get<类型>.MakeScope（例：.GetJournalEntry.MakeScope）')
    return {'issues': sorted(issues), 'sites': count}
