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
"""
from __future__ import annotations
from collections import defaultdict
from pathlib import Path
import re
from _international_org_nested_loc import ORG_FILE, LANGS, load_loc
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


def strip_comments(t):
    return re.sub(r'#[^\n]*', '', t)


def block_at(t, i):
    depth = 0
    for j in range(i, len(t)):
        if t[j] == '{':
            depth += 1
        elif t[j] == '}':
            depth -= 1
            if depth == 0:
                return t[i:j + 1]
    return t[i:]


def line_at(t, i):
    return t.count('\n', 0, i) + 1


def field_keys(t, field):
    for m in re.finditer(r'(?<![\w.])' + field + r'\s*=\s*(\{|"?([\w.]+)"?)', t):
        if m[1] == '{':
            for k in re.finditer(r'\bdesc\s*=\s*"?([\w.]+)"?', block_at(t, m.start(1))):
                yield m.start(), k[1]
        else:
            yield m.start(), m[2]


def mounts(root, keep):
    """(mount, key, where) for the files of ROOT that KEEP accepts."""
    def files(folder, pattern='*.txt', deep=False):
        d = root / folder
        if not d.is_dir():
            return []
        found = d.rglob(pattern) if deep else d.glob(pattern)
        return [p for p in sorted(found) if keep(p)]

    def read(p):
        return strip_comments(p.read_text('utf-8-sig', 'replace')), p.relative_to(root).as_posix()

    for p in files('common/journal_entries'):
        t, rel = read(p)
        for off, k in field_keys(t, 'status_desc'):
            yield 'JE status_desc', k, f'{rel}:{line_at(t, off)}'
        for off, k in field_keys(t, 'reason'):
            yield 'JE reason（字段或隐含 _reason）', k, f'{rel}:{line_at(t, off)}'
        for m in re.finditer(r'^(je_\w+)\s*=\s*\{', t, re.M):
            where = f'{rel}:{line_at(t, m.start())}'
            yield 'JE 名称', m[1], where
            yield 'JE reason（字段或隐含 _reason）', m[1] + '_reason', where
            yield 'JE _goal（隐含）', m[1] + '_goal', where
    for p in files('common/scripted_progress_bars'):
        t, rel = read(p)
        for m in re.finditer(r'^\w+\s*=\s*\{', t, re.M):
            body = block_at(t, m.end() - 1)
            for f in ('name', 'desc', 'second_desc'):
                mm = re.search(r'^\t' + f + r'\s*=\s*"?([\w.]+)"?', body, re.M)
                if mm:
                    yield '进度条 ' + f, mm[1], f'{rel}:{line_at(t, m.start() + mm.start())}'
            for mm in re.finditer(r'_progress\s*=\s*\{', body):
                inner = block_at(body, mm.end() - 1)
                for k in re.finditer(r'\bdesc\s*=\s*"?([\w.]+)"?', inner):
                    yield '进度条增减项 desc', k[1], f'{rel}:{line_at(t, m.start() + mm.end() + k.start())}'
    for p in files('events', deep=True):
        t, rel = read(p)
        for f in ('title', 'desc', 'flavor'):
            for off, k in field_keys(t, f):
                yield '事件 ' + f, k, f'{rel}:{line_at(t, off)}'
        for m in re.finditer(r'\boption\s*=\s*\{', t):
            mm = re.search(r'\bname\s*=\s*"?([\w.]+)"?', block_at(t, m.end() - 1))
            if mm:
                yield '事件 option name', mm[1], f'{rel}:{line_at(t, m.start())}'
    for p in [*files('common', deep=True), *files('events', deep=True)]:
        t, rel = read(p)
        for m in re.finditer(r'\bcustom_tooltip(?:_no_bullet)?\s*=\s*(\{|"?([\w.]+)"?)', t):
            if m[1] == '{':
                mm = re.search(r'\btext\s*=\s*"?([\w.]+)"?', block_at(t, m.start(1)))
                k = mm[1] if mm else None
            else:
                k = m[2]
            if k:
                yield 'custom_tooltip', k, f'{rel}:{line_at(t, m.start())}'
    for p in files('common/scripted_buttons'):
        t, rel = read(p)
        for m in re.finditer(r'^\w+\s*=\s*\{', t, re.M):
            body = block_at(t, m.end() - 1)
            for f in ('name', 'desc'):
                mm = re.search(r'^\t' + f + r'\s*=\s*"?([\w.]+)"?', body, re.M)
                if mm:
                    yield '按钮 ' + f, mm[1], f'{rel}:{line_at(t, m.start() + mm.start())}'
    for p in files('common/decisions'):
        t, rel = read(p)
        for m in re.finditer(r'^(\w+)\s*=\s*\{', t, re.M):
            where = f'{rel}:{line_at(t, m.start())}'
            yield '决议名称', m[1], where
            yield '决议 _desc（隐含）', m[1] + '_desc', where
    for p in files('common/customizable_localization'):
        raw, rel = p.read_text('utf-8-sig', 'replace'), p.relative_to(root).as_posix()
        try:
            tree = pdx.parse(raw)
        except ValueError:
            continue
        for n in tree.children or []:
            if not n.key or not n.children:
                continue
            kind = n.scalar('type') or '?'
            for t in n.all('text'):
                for c in t.children or []:
                    if c.key == 'localization_key' and c.value:
                        yield f'自定义本地化行（type = {kind}）', pdx.unquote(c.value), f'{rel}:{line_at(raw, c.start)}'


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
    loc = Loc(root)
    issues, sites = set(), 0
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
                    allowed = '、'.join(sorted(table.get(mount, {}))) or '无'
                    via = '' if k == key else f'（经 ${k}$）'
                    issues.add(f'{where} {mount} {key}{via}：裸上下文 {c} 在此处无本体先例（本体此处可用：{allowed}）；{HINT}')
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
    return {'issues': sorted(issues), 'sites': sites, 'table': {m: dict(v) for m, v in table.items()}}
