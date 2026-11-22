"""Gate 22: text properties of the organization's GUI.

a. text = "..." must name one localization key or be one [ ... ] expression.
   Anything else (literal words around a bracket, two brackets, formatting
   outside the bracket) is logged on every frame as
   "Unlocalized text '...' ... use the raw_text property instead of text"
   (F12: gui/shared/nesnd_cw_sitting.gui:31
   "[Localize('nesnd_cw_pending')] ([nesnd_cw_queue_count('nesnd_congress_')])";
   base game: gui/custom_tooltip.gui:8801 "#v [State.GetName]#!" logs the same).
   The 2117 single-bracket texts of the base game never appear in the logs.
b. The final fontsize_min of a text element must be smaller than its fontsize.
   Both are followed through the element's widget type (types blocks) and its
   using = <template> lines, base game gui first, organization gui overriding,
   in written order. Equal values are logged as "'fontsize_min' should be
   greater than 0 and less than 12" (F12: using = tab_text_properties sets
   fontsize_min = 12 in base gui/shared/tab_bars.gui:14, then
   using = fontsize_small sets fontsize = 12 in gui/shared/defaults.gui:41).
   An element whose fontsize cannot be resolved is not judged.
Files: the organization's gui files (nesnd_congress*, nesnd_cw*, ...), plus
the gui files listed in PATHS (root-relative, e.g. git diff --name-only).
"""
from __future__ import annotations
from pathlib import Path
import re
from _international_org_nested_loc import ORG_FILE

TOKEN = re.compile(r'"(?:[^"\\\n]|\\.)*"|#[^\n]*|[{}=]|[^\s{}="#]+')
KEY = re.compile(r'[\w.\-]+')


class Block:
    __slots__ = ('header', 'items', 'line')

    def __init__(self, header, line):
        self.header, self.items, self.line = header, [], line


def tokens(text):
    line = 1
    last = 0
    for m in TOKEN.finditer(text):
        line += text.count('\n', last, m.start())
        last = m.start()
        if not m.group().startswith('#'):
            yield m.group(), line


def parse(text):
    """Blocks keep their items in order: ('set', key, value, line) or Block.

    A block header is the tokens before '{' with a trailing '=' dropped:
    textbox = {  -> ['textbox'];  template x {  -> ['template', 'x'];
    type x = base {  -> ['type', 'x', '=', 'base'].
    """
    root = Block([], 0)
    stack, pending = [root], []

    def flush(keep_last):
        nonlocal pending
        # emit every complete "key = value" from the front of PENDING
        while len(pending) >= 3 and pending[1][0] == '=' and pending[2][0] not in '{}':
            if keep_last and len(pending) == 3:
                break
            k, v = pending[0], pending[2]
            stack[-1].items.append(('set', k[0], v[0].strip('"'), k[1]))
            pending = pending[3:]

    for tok, line in tokens(text):
        if tok == '{':
            header = [t for t, _ in pending]
            if header and header[-1] == '=':
                header = header[:-1]
            b = Block(header, pending[0][1] if pending else line)
            stack[-1].items.append(b)
            stack.append(b)
            pending = []
        elif tok == '}':
            flush(False)
            pending = []
            if len(stack) > 1:
                stack.pop()
        else:
            pending.append((tok, line))
            if len(pending) >= 4 and pending[1][0] == '=':
                flush(True)
            elif len(pending) >= 2 and pending[0][0] != 'type' and pending[1][0] != '=' and pending[-1][0] != '=' and len(pending) > 3:
                pending = pending[-3:]
    flush(False)
    return root


class Fonts:
    def __init__(self, files):
        self.templates, self.types = {}, {}
        for path, rel in files:
            tree = parse(path.read_text(encoding='utf-8-sig', errors='replace'))
            self.collect(tree, rel)
        self.memo = {}

    def collect(self, block, rel):
        for item in block.items:
            if not isinstance(item, Block):
                continue
            h = item.header
            if len(h) == 2 and h[0] == 'template':
                self.templates[h[1]] = (item, f'{rel}:{item.line}')
            elif len(h) == 4 and h[0] == 'type' and h[2] == '=':
                self.types[h[1]] = (item, h[3], f'{rel}:{item.line}')
            elif len(h) == 2 and h[0] == 'types':
                self.collect(item, rel)

    def apply(self, items, props, seen):
        """Templates named by using come first, in order; values the block writes itself win.

        F12 shows the order: fontsize_small writes fontsize = 12 and then
        using = tooltip_font (fontsize 15), and the engine used 12.
        """
        for item in items:
            if not isinstance(item, Block) and item[1] == 'using' and item[2] in self.templates and item[2] not in seen:
                block, _where = self.templates[item[2]]
                self.apply(block.items, props, seen | {item[2]})
        for item in items:
            if not isinstance(item, Block) and item[1] in ('fontsize', 'fontsize_min') and re.fullmatch(r'\d+', item[2]):
                props[item[1]] = (int(item[2]), item)
        return props

    def of_type(self, name, seen=frozenset()):
        if name in seen or name not in self.types:
            return {}
        block, base, _where = self.types[name]
        props = dict(self.of_type(base, seen | {name}))
        return self.apply(block.items, props, seen | {name})

    def element(self, block):
        h = block.header
        props = dict(self.of_type(h[0])) if len(h) == 1 else {}
        return self.apply(block.items, props, frozenset())


def one_bracket(v):
    if not (v.startswith('[') and v.endswith(']')):
        return False
    depth = 0
    for i, ch in enumerate(v):
        if ch == '[':
            depth += 1
        elif ch == ']':
            depth -= 1
            if depth == 0 and i != len(v) - 1:
                return False
    return depth == 0


def walk(block):
    for item in block.items:
        if isinstance(item, Block):
            yield item
            yield from walk(item)


def scan(root, game, paths=None):
    """PATHS: None, or root-relative paths whose gui files are read besides the organization's."""
    root, game = Path(root), Path(game)
    org = [p for p in sorted((root / 'gui').rglob('*.gui'))
           if ORG_FILE.search(p.name) or (paths and p.relative_to(root).as_posix() in paths)] if (root / 'gui').is_dir() else []
    files = [(p, 'GAME/' + p.relative_to(game).as_posix()) for p in sorted((game / 'gui').rglob('*.gui'))]
    files += [(p, p.relative_to(root).as_posix()) for p in sorted((root / 'gui').rglob('*.gui'))]
    fonts = Fonts(files)
    issues, texts, sized = [], 0, 0
    for p in org:
        rel = p.relative_to(root).as_posix()
        tree = parse(p.read_text(encoding='utf-8-sig'))
        for block in walk(tree):
            for item in block.items:
                if isinstance(item, Block) or item[1] != 'text':
                    continue
                texts += 1
                v = item[2]
                if v and not KEY.fullmatch(v) and not one_bracket(v):
                    issues.append(f'{rel}:{item[3]} text 不是单个键或单个 [ ] 表达式，改用 raw_text：{v[:120]}')
            if len(block.header) != 1 or not any(not isinstance(i, Block) and i[1] in ('text', 'raw_text', 'fontsize', 'fontsize_min', 'using') for i in block.items):
                continue
            props = fonts.element(block)
            if 'fontsize' in props and 'fontsize_min' in props:
                sized += 1
                size, minimum = props['fontsize'][0], props['fontsize_min'][0]
                if minimum >= size:
                    issues.append(f'{rel}:{block.line} {block.header[0]}：最终 fontsize {size}，fontsize_min {minimum}；最小字号须小于字号，补合法的 fontsize_min（小于 {size}）')
    return {'issues': sorted(set(issues)), 'texts': texts, 'sized': sized,
            'templates': len(fonts.templates), 'types': len(fonts.types)}
