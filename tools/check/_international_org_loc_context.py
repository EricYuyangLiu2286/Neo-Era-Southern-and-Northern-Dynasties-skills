"""Gate 21: bare data contexts in localization must exist where the key is shown.

A bracket expression that starts with a bare context - a script scope (ROOT,
SCOPE, THIS, PREV) or a data type name such as JournalEntry, Country, Scope,
ScriptedProgressBar - reads an object the place showing the key must supply.
JE status_desc has no JournalEntry: F14 (2026-11-21) wrote
[JournalEntry.GetCustom('nesnd_cw_display_french_will')] into
nesnd_congress_status_voting/_recess/_review and the engine logged
"No context supplied (Use SetDataContext), wanted context of type 'JournalEntry'"
on every frame.

Mounts. Each localization key is attached where the organization's files name it:
  JE status_desc / reason (field or first_valid desc), the implicit JE name,
  <je>_reason and <je>_goal keys; progress bar name / desc / second_desc and
  the desc of a weekly/monthly/yearly_progress factor; event title / desc /
  flavor / option name; custom_tooltip and custom_tooltip_no_bullet keys;
  scripted button name / desc; decision name and <decision>_desc; each
  localization_key row of a customizable_localization definition, grouped by
  the definition's type (journal_entry, country, ...).
  Keys inlined with $key$ belong to the same mount.
  GUI strings and GUI text/tooltip keys: a journal entry widget
  (gui/journal_entry_widgets/) has JournalEntry; any widget inside an element
  with datamodel or datacontext has the object that element sets, and so does
  anything inside a types/type/template definition (filled in where it is
  used); other bare contexts in a GUI have no base-game precedent.

Files. Without PATHS the gate reads the organization's files (names
nesnd_congress*, nesnd_org*, nesnd_agenda*, nesnd_cw*). PATHS (root-relative
paths, e.g. git diff --name-only of a batch) adds those files: a mount written
in one of them is judged, and so is any mount, wherever written, whose key or
an inlined key is defined in a listed localization file.

The allowed contexts of each mount are read from the base game the same way
(scanning its journal entries, progress bars, events, effects and loc), with one
base-game location per cell; a context with no base-game precedent at that mount
is reported. Bare context names come from logs/data_types (Script Scope
promotes and data type receivers that are not global functions).

Call sites of customizable localization (S14). A customizable_localization row
is shown where the definition is called, and its bare contexts are those of the
call: base localization/english/interfaces_l_english.yml:4315 calls
[Law.GetCountry.GetCustom('impose_law_error')] and the row it picks,
IMPOSE_LAW_NO_OPTIONS_NO_COOLDOWN (common/customizable_localization/03_misc.txt,
type = country), reads [Law. ...]; ip2_misc_03_l_english.yml:152 calls
[JournalEntry.GetCustom('get_sepoy_mutiny_progress_madras')] and that row
(00_ip2_custom_loc.txt, type = journal_entry) reads [JournalEntry. ...]. So a
bare context C in a row passes when some localization or GUI string of the same
tree calls C. ... .GetCustom('<definition>') with C at the head of the call
chain. Whether C exists at the call site is judged there (GUI part of this
gate, gates 20 and 23). Without such a call the row is judged by the type
table as before.
"""
from __future__ import annotations
from collections import defaultdict
from pathlib import Path
import re
from _international_org_nested_loc import ORG_FILE, LANGS, load_loc, load_custom
import pdx  # tools/lib, put on sys.path by _international_org_nested_loc

SCRIPT = ('ROOT', 'SCOPE', 'THIS', 'PREV')
HEAD = re.compile(r"(?<![\w.'$@])([A-Za-z_]\w*)(?=\s*\.)")
HINT = "改经会场或作用域取（例：nesnd_cw_display_venue('nesnd_congress_').GetJournalEntry.GetCustom(…)）"
GUI_JE = 'gui/journal_entry_widgets/'


def data_types(path):
    types, globals_ = set(), set()
    for p in Path(path).glob('data_types_*.txt'):
        for block in re.split(r'\n-{10,}\n', p.read_text('utf-8', 'replace').replace('\r', '')):
            lines = [s for s in block.split('\n') if s.strip()]
            if not lines:
                continue
            name = lines[0].split('(', 1)[0].strip()
            if '.' in name:
                types.add(name.split('.', 1)[0])
            elif 'Global' in block:
                globals_.add(name)
    return (types - globals_) | set(SCRIPT)


def brackets(text):
    """Top-level [ ... ] spans of a localization value."""
    out, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch == '[':
            if depth == 0:
                start = i + 1
            depth += 1
        elif ch == ']' and depth:
            depth -= 1
            if depth == 0:
                out.append(text[start:i])
    return out


def strip_quotes(expr):
    return re.sub(r"'[^']*'", "''", expr)


class Contexts:
    def __init__(self, names):
        self.names = names

    def in_expr(self, expr):
        return {m[1] for m in HEAD.finditer(strip_quotes(expr)) if m[1] in self.names}

    def in_loc(self, text):
        out = set()
        for b in brackets(text):
            out |= self.in_expr(b)
        return out


def line_at(t, i):
    return t.count('\n', 0, i) + 1


UNPARSED = []  # root-relative files pdx.parse could not read during the last mounts() call


def scalar(node):
    """The unquoted scalar value of NODE, or None for a block or a $PARAMETER$ of a scripted effect."""
    v = pdx.unquote(node.value) if node.children is None and node.value else None
    return None if v and '$' in v else v


def field_desc(node):
    """Keys a text field names: its scalar value, or every scalar desc inside its block.

    status_desc = key, or status_desc = { first_valid = { triggered_desc = { desc = key } } desc = key }.
    """
    if node.children is None:
        v = scalar(node)
        if v:
            yield node, v
        return
    for n in node.walk():
        if n is not node and n.key == 'desc' and scalar(n):
            yield n, scalar(n)


def blocks(tree):
    """First-level definition blocks of a file (key = { ... })."""
    return [n for n in tree.children or [] if n.key and n.children is not None]


def first(node, *keys):
    """First-level children of NODE whose key is one of KEYS."""
    return [c for c in node.children or [] if c.key in keys]


def mounts(root, keep):
    """(mount, key, where) for the files of ROOT that KEEP accepts.

    Fields are taken by nesting level from pdx.parse (tools/lib), never by
    indentation or line position: a definition is a first-level block of the
    file and its name/desc/title fields are first-level children of that block.
    """
    UNPARSED.clear()

    def files(folder, deep=False):
        d = root / folder
        if not d.is_dir():
            return []
        found = d.rglob('*.txt') if deep else d.glob('*.txt')
        return [p for p in sorted(found) if keep(p)]

    def read(p):
        raw, rel = p.read_text('utf-8-sig', 'replace'), p.relative_to(root).as_posix()
        try:
            return raw, rel, pdx.parse(raw)
        except ValueError:
            UNPARSED.append(rel)
            return raw, rel, None

    def at(raw, rel, node):
        return f'{rel}:{line_at(raw, node.start)}'

    for p in files('common/journal_entries'):
        raw, rel, tree = read(p)
        for je in blocks(tree) if tree else []:
            where = at(raw, rel, je)
            yield 'JE 名称', je.key, where
            yield 'JE reason（字段或隐含 _reason）', je.key + '_reason', where
            yield 'JE _goal（隐含）', je.key + '_goal', where
            for f in first(je, 'status_desc'):
                for n, k in field_desc(f):
                    yield 'JE status_desc', k, at(raw, rel, n)
            for f in first(je, 'reason'):
                for n, k in field_desc(f):
                    yield 'JE reason（字段或隐含 _reason）', k, at(raw, rel, n)
    for p in files('common/scripted_progress_bars'):
        raw, rel, tree = read(p)
        for bar in blocks(tree) if tree else []:
            for f in first(bar, 'name', 'desc', 'second_desc'):
                if scalar(f):
                    yield '进度条 ' + f.key, scalar(f), at(raw, rel, f)
            for f in first(bar, 'weekly_progress', 'monthly_progress', 'yearly_progress'):
                for n in f.walk():
                    if n.key == 'desc' and scalar(n):
                        yield '进度条增减项 desc', scalar(n), at(raw, rel, n)
    for p in files('events', deep=True):
        raw, rel, tree = read(p)
        for ev in blocks(tree) if tree else []:
            for f in first(ev, 'title', 'desc', 'flavor'):
                for n, k in field_desc(f):
                    yield '事件 ' + f.key, k, at(raw, rel, n)
            for opt in first(ev, 'option'):
                for f in first(opt, 'name'):
                    for n, k in field_desc(f):
                        yield '事件 option name', k, at(raw, rel, n)
    for p in [*files('common', deep=True), *files('events', deep=True)]:
        raw, rel, tree = read(p)
        for n in tree.walk() if tree else []:
            if n.key not in ('custom_tooltip', 'custom_tooltip_no_bullet'):
                continue
            keys = [scalar(n)] if n.children is None else [scalar(c) for c in first(n, 'text')]
            for k in keys:
                if k:
                    yield 'custom_tooltip', k, at(raw, rel, n)
    for p in files('common/scripted_buttons'):
        raw, rel, tree = read(p)
        for button in blocks(tree) if tree else []:
            for f in first(button, 'name', 'desc'):
                if scalar(f):
                    yield '按钮 ' + f.key, scalar(f), at(raw, rel, f)
    for p in files('common/decisions'):
        raw, rel, tree = read(p)
        for d in blocks(tree) if tree else []:
            where = at(raw, rel, d)
            yield '决议名称', d.key, where
            yield '决议 _desc（隐含）', d.key + '_desc', where
    for p in files('common/customizable_localization'):
        raw, rel, tree = read(p)
        for n in blocks(tree) if tree else []:
            kind = n.scalar('type') or '?'
            for t in first(n, 'text'):
                for c in first(t, 'localization_key'):
                    if scalar(c):
                        yield f'自定义本地化行（type = {kind}）', scalar(c), at(raw, rel, c)


class Loc:
    def __init__(self, root):
        self.loc = load_loc(root)

    def expanded(self, lang, key, seen=None):
        """[(key, text)] for KEY and the keys it inlines with $k$."""
        seen = set() if seen is None else seen
        if key in seen or key not in self.loc[lang]:
            return []
        seen.add(key)
        text = self.loc[lang][key][2]
        out = [(key, text)]
        for k in re.findall(r'\$([\w.]+)\$', text):
            out += self.expanded(lang, k, seen)
        return out


def base_table(game, ctx):
    """{mount: {context: (where, key)}} from the base game."""
    loc = Loc(game)
    table = defaultdict(dict)
    for mount, key, where in mounts(game, lambda p: True):
        for k, text in loc.expanded('english', key):
            for c in ctx.in_loc(text):
                table[mount].setdefault(c, (where, key if k == key else f'{key}（经 ${k}$）'))
    return table


GETCUSTOM = re.compile(r"\.\s*GetCustom\s*\(\s*'([\w.\-]+)'\s*\)")
CUSTOM_MOUNT = '自定义本地化行'


def chain_head(text, end):
    """Head identifier of the call chain that ends at END (the '.' before GetCustom)."""
    i, depth = end, 0
    while i > 0:
        ch = text[i - 1]
        if ch == ')':
            depth += 1
        elif ch == '(':
            if depth == 0:
                break
            depth -= 1
        elif depth == 0 and not (ch.isalnum() or ch in '_.'):
            break
        i -= 1
    m = re.match(r'\s*([A-Za-z_]\w*)', text[i:end])
    return m[1] if m else None


def call_heads(root):
    """{definition: {head: where}} for every .GetCustom('definition') in ROOT's localization and GUI."""
    out = defaultdict(dict)
    files = [p for lang in LANGS for p in sorted((root / 'localization' / lang).rglob('*.yml'))]
    files += sorted((root / 'gui').rglob('*.gui')) if (root / 'gui').is_dir() else []
    for p in files:
        text = p.read_text('utf-8-sig', 'replace')
        if 'GetCustom' not in text:
            continue
        rel = p.relative_to(root).as_posix()
        for m in GETCUSTOM.finditer(text):
            head = chain_head(text, m.start())
            if head:
                out[m[1]].setdefault(head, f'{rel}:{line_at(text, m.start())}')
    return out


def row_definitions(root):
    """{localization_key: [definition, ...]} for customizable_localization rows."""
    out = defaultdict(list)
    for name, keys in load_custom(root).items():
        for k in keys:
            out[pdx.unquote(k)].append(name)
    return out


def selected(root, p, paths):
    """Organization file, or listed in PATHS."""
    return bool(ORG_FILE.search(p.name)) or (paths is not None and p.relative_to(root).as_posix() in paths)


def gui_strings(root, paths=None):
    """(where, rel, value, provided) for quoted strings of organization GUI files.

    PROVIDED is True when an enclosing element sets datamodel or datacontext.
    """
    folder = root / 'gui'
    for p in sorted(folder.rglob('*.gui')) if folder.is_dir() else []:
        if not selected(root, p, paths):
            continue
        rel = p.relative_to(root).as_posix()
        text = p.read_text(encoding='utf-8-sig')
        stack = [False]
        pos = 0
        for m in re.finditer(r'"(?:[^"\\\n]|\\.)*"|#[^\n]*|[{}]|\b(datamodel|datacontext)\b|\b(text|tooltip|raw_text)\s*=\s*"([^"]*)"', text):
            tok = m.group()
            if tok.startswith('#'):
                continue
            if tok == '{':
                # a widget type or template is filled in where it is used
                head = text[text.rfind(chr(10), 0, m.start()) + 1:m.start()]
                stack.append(stack[-1] or bool(re.match(r'\s*(types\s+\w+|template\s+\w+|type\s+\w+\s*=)', head)))
            elif tok == '}':
                if len(stack) > 1:
                    stack.pop()
            elif m[1]:
                stack[-1] = True
            elif m[2]:
                yield f'{rel}:{line_at(text, m.start())}', rel, m[2], m[3], stack[-1]
            elif tok.startswith('"'):
                yield f'{rel}:{line_at(text, m.start())}', rel, None, tok[1:-1], stack[-1]


def scan(root, game, data_types_dir, paths=None):
    """PATHS: None, or a set of root-relative paths to read besides the organization's files."""
    root, game = Path(root), Path(game)
    ctx = Contexts(data_types(data_types_dir))
    table = base_table(game, ctx)
    base_unparsed = list(UNPARSED)
    loc = Loc(root)
    callers, rows = call_heads(root), row_definitions(root)
    issues, sites, by_call = set(), 0, set()
    # With PATHS every mount is collected; a mount counts when its own file is
    # selected or a key it shows is defined in a listed localization file.
    keep = (lambda p: bool(ORG_FILE.search(p.name))) if paths is None else (lambda p: True)
    for mount, key, where in mounts(root, keep):
        own = paths is None or selected(root, root / where.rsplit(':', 1)[0], paths)
        for lang in LANGS:
            chain = loc.expanded(lang, key)
            if not own and not any(loc.loc[lang][k][0] in paths for k, _ in chain):
                continue
            for k, text in chain:
                found = ctx.in_loc(text)
                sites += 1 if lang == LANGS[0] else 0
                for c in sorted(found - set(table.get(mount, {}))):
                    if mount.startswith(CUSTOM_MOUNT):
                        heads = {h: w for d in rows.get(key, ()) for h, w in callers.get(d, {}).items()}
                        if c in heads:
                            by_call.add(f'{where} {key}：{c} 沿用调用处 {heads[c]}')
                            continue
                    allowed = '、'.join(sorted(table.get(mount, {}))) or '无'
                    via = '' if k == key else f'（经 ${k}$）'
                    issues.add(f'{where} {mount} {key}{via}：裸上下文 {c} 在此处无本体先例（本体此处可用：{allowed}）；{HINT}')
    for rel in UNPARSED:
        if paths is None or selected(root, root / rel, paths):
            issues.add(f'{rel}:1 pdx.parse 读不下，第 21 关没有查这个文件的挂处')
    for where, rel, prop, value, provided in gui_strings(root, paths):
        texts = []
        if prop and re.fullmatch(r'[\w.\-]+', value):
            for lang in LANGS:
                texts += [(f'{value}' + ('' if k == value else f'（经 ${k}$）'), ctx.in_loc(t)) for k, t in loc.expanded(lang, value)]
        else:
            found = ctx.in_loc(value) if '[' in value else ctx.in_expr(value)
            texts.append((None, found))
        for label, found in texts:
            sites += 1
            for c in sorted(found):
                if provided and c not in SCRIPT:
                    continue
                if c == 'JournalEntry' and rel.startswith(GUI_JE):
                    continue
                shown = f' {label}' if label else ''
                issues.add(f'{where}{shown}：界面里的裸上下文 {c} 没有 datamodel／datacontext 提供，也不是日志挂件里的 JournalEntry；{HINT}')
    return {'issues': sorted(issues), 'sites': sites, 'table': {m: dict(v) for m, v in table.items()},
            'base_unparsed': base_unparsed, 'by_call': sorted(by_call)}
