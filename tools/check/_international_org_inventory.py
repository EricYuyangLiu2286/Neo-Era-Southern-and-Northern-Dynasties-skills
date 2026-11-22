"""Definition/localization inventory adapted from the original structure audit."""
import re,collections
from pathlib import Path
from types import SimpleNamespace
from _international_org_structure import pdx

def load(root):
    SNAP = root
    ENTRIES = ['nesnd_org_file', 'nesnd_org_cast_vote', 'nesnd_org_answer_signature', 'nesnd_org_set_voting_mode',
               'nesnd_org_withdraw', 'nesnd_org_support']
    LAYERS = ['调度', '界面', '会期', '表决', '登记', '议题', '发出物', '组织']

    # ---------------------------------------------------------------- 文件集合
    def rel(p: Path) -> str:
        return str(p.relative_to(SNAP)).replace('\\', '/')

    ALL_FILES = [p for p in SNAP.rglob('*') if p.is_file() and p.suffix in ('.txt', '.gui', '.yml')]

    def is_congress_file(r: str) -> bool:
        name = r.rsplit('/', 1)[-1]
        if r.startswith('localization/'):
            return bool(re.match(r'nesnd_congress(_window)?_l_', name))
        if r.startswith('data_binding/'):
            return name.startswith('nesnd_cw_')
        if r.startswith('gui/'):
            return 'nesnd_congress' in name
        if r.startswith('events/'):
            return name == 'nesnd_congress.txt'
        return bool(re.match(r'nesnd_(org|agenda|congress|cw)_|nesnd_congress\.txt', name))

    CONGRESS = sorted([p for p in ALL_FILES if is_congress_file(rel(p))], key=rel)

    KIND_BY_DIR = {
        'scripted_effects': '效果', 'scripted_triggers': '触发器', 'script_values': '数值', 'scripted_buttons': '按钮',
        'scripted_guis': '界面脚本', 'events': '事件', 'journal_entries': '日志', 'customizable_localization': '自定义本地化',
        'data_binding': '数据绑定宏', 'decisions': '决议', 'on_actions': 'on_action', 'diplomatic_actions': '外交行动',
        'diplomatic_plays': '外交博弈', 'war_goal_types': '战争目标', 'messages': '消息', 'static_modifiers': '修正',
        'named_colors': '颜色', 'scripted_progress_bars': '进度条', 'gui': '界面窗口', 'scripted_widgets': '界面注册',
    }
    def file_kind(r: str) -> str:
        parts = r.split('/')
        if parts[0] == 'common':
            return KIND_BY_DIR.get(parts[1], parts[1])
        if parts[0] == 'gui':
            return '界面注册' if 'scripted_widgets' in r else '界面窗口'
        return KIND_BY_DIR.get(parts[0], parts[0])

    def file_layer(r: str) -> str:
        name = r.rsplit('/', 1)[-1]
        if 'nesnd_org_flow' in name: return '调度'
        if 'nesnd_org_registry' in name: return '登记'
        if r.startswith(('gui/', 'data_binding/')) or 'nesnd_congress_window' in name or 'customizable_localization' in r \
                or 'scripted_guis' in r or name.startswith('nesnd_cw_'):
            return '界面'
        if r.startswith('localization/'):
            return '界面'
        if 'nesnd_org_session' in name: return '会期'
        if 'nesnd_org_ballot' in name: return '表决'
        if 'nesnd_org_registry' in name: return '登记'
        if name.startswith('nesnd_agenda_'): return '议题'
        if 'nesnd_org_measures' in name or 'nesnd_congress_measures' in name: return '发出物'
        if 'nesnd_org_core' in name: return '组织'
        if r == 'common/journal_entries/nesnd_congress.txt': return '调度'
        k = file_kind(r)
        if k in ('事件', '按钮', '决议', 'on_action', '外交行动', '外交博弈', '战争目标', '进度条'):
            return '调度'
        return '组织'   # nesnd_congress 的效果、触发器、数值、数值表、修正、消息、颜色

    def read(p: Path) -> str:
        return p.read_text(encoding='utf-8-sig')

    def strip_comments(text: str) -> str:
        out = []
        for line in text.split('\n'):
            q = False
            for i, ch in enumerate(line):
                if ch == '"': q = not q
                elif ch == '#' and not q:
                    line = line[:i]; break
            out.append(line)
        return '\n'.join(out)

    def line_of(text: str, off: int) -> int:
        return text.count('\n', 0, off) + 1

    # ---------------------------------------------------------------- 定义
    class Def:
        __slots__ = ('name', 'kind', 'file', 'start', 'end', 'layer', 'flayer', 'params', 'body', 'node', 'comment', 'refs')
        def __init__(s, **kw):
            for k, v in kw.items(): setattr(s, k, v)
            s.refs = []
        @property
        def lines(s): return s.end - s.start + 1
        @property
        def loc(s): return f'{s.file}:{s.start}–{s.end}'

    DEFS: dict[str, Def] = {}
    DUP_DEFS = []
    TEXT: dict[str, str] = {}
    NOC: dict[str, str] = {}
    TREES = {}

    def comment_above(lines: list[str], start: int) -> str:
        i = start - 2
        got = []
        while i >= 0 and lines[i].strip().startswith('#'):
            got.append(lines[i].strip()); i -= 1
        return '\n'.join(reversed(got))

    def add_def(name, kind, r, s, e, body, node=None):
        lines = TEXT[r].split('\n')
        d = Def(name=name, kind=kind, file=r, start=s, end=e, flayer=file_layer(r), layer=file_layer(r),
                params=sorted(set(re.findall(r'\$([A-Z][A-Z0-9_]*)\$', strip_comments(body)))), body=body, node=node,
                comment=comment_above(lines, s))
        if name in ENTRIES:
            d.layer = '调度'
        if name in DEFS:
            DUP_DEFS.append((name, DEFS[name].loc, d.loc))
        DEFS[name] = d

    for p in ALL_FILES:
        r = rel(p)
        TEXT[r] = read(p)
        NOC[r] = TEXT[r] if p.suffix == '.yml' else strip_comments(TEXT[r])

    for p in CONGRESS:
        r = rel(p)
        text = TEXT[r]
        if p.suffix == '.yml':
            continue
        k = file_kind(r)
        if k == '界面注册':
            for i, ln in enumerate(text.split('\n'), 1):
                m = re.match(r'\s*\S+\s*=\s*(\S+)', ln)
                if m:
                    add_def(f'{m.group(1)}@注册', k, r, i, i, ln)
            continue
        tree = pdx.parse(text)
        TREES[r] = tree
        for n in tree.children:
            s, e = line_of(text, n.start), line_of(text, n.end)
            body = text[n.start:n.end]
            if k == '数据绑定宏':
                m = re.search(r'definition\s*=\s*"([A-Za-z_]\w*)', body)
                add_def(m.group(1), k, r, s, e, body, n); continue
            if k == '界面窗口':
                nm = n.scalar('name') if n.children else None
                add_def(nm or f'{n.key}@{s}', k, r, s, e, body, n); continue
            if k == '颜色' and n.key == 'colors':
                for c in n.children:
                    add_def(c.key, k, r, line_of(text, c.start), line_of(text, c.end), text[c.start:c.end], c)
                continue
            if n.key in ('namespace',):
                continue
            if k == 'on_action' and n.key.startswith('on_'):
                continue  # 引擎钩子（原版同名 on_action 的追加），不是本 MOD 的定义
            add_def(n.key, k, r, s, e, body, n)

    # 本地化键
    LOC: dict[str, dict[str, tuple[str, int]]] = {'english': {}, 'simp_chinese': {}}
    LOCRE = re.compile(r'^[ \t]*([A-Za-z0-9_.\-]+):\d*[ \t]*"')
    for p in ALL_FILES:
        r = rel(p)
        if p.suffix != '.yml': continue
        lang = 'english' if '/english/' in r else 'simp_chinese' if '/simp_chinese/' in r else None
        if not lang: continue
        for i, ln in enumerate(TEXT[r].split('\n'), 1):
            m = LOCRE.match(ln)
            if m: LOC[lang].setdefault(m.group(1), (r, i))

    # ---------------------------------------------------------------- 引用
    TOKRE = re.compile(r'[A-Za-z_][A-Za-z0-9_]*(?:\.\d+(?![\w]|\.\w))?')
    NOTCALL_BEFORE = re.compile(r'(?:[:]|\bname\s*=\s*|_variable\s*=\s*|_variable_list\s*=\s*|\blist\s*=\s*|'
                                r'\bvariable\s*=\s*|save_scope_as\s*=\s*|save_temporary_scope_as\s*=\s*|'
                                r'has_global_variable\s*=\s*|is_target_in_(?:global_)?variable_list\s*=\s*\{\s*name\s*=\s*)$')

    def enclosing(r: str, line: int):
        best = None
        for d in BYFILE.get(r, []):
            if d.start <= line <= d.end:
                if best is None or d.lines < best.lines: best = d
        return best

    BYFILE = collections.defaultdict(list)
    for d in DEFS.values(): BYFILE[d.file].append(d)

    GUI_SCOPES = collections.defaultdict(set)
    for p in ALL_FILES:
        r = rel(p)
        raw = NOC[r]
        norm = raw.replace('$ORG$', 'congress')
        yml = p.suffix == '.yml'
        source_lines = raw.split('\n')
        lines = norm.split('\n')
        for li, ln in enumerate(lines, 1):
            if yml:
                m = LOCRE.match(ln)
                body_from = m.end() if m else 0
            else:
                body_from = 0
            # 本地化与界面文件：只有 [...] 里的数据绑定才是调用；$key$、text = "key" 是本地化键
            spans = [(a.start(), a.end()) for a in re.finditer(r'\[[^\[\]]*(?:\[[^\[\]]*\][^\[\]]*)*\]', ln)] \
                if (yml or p.suffix == '.gui') else None
            for m in TOKRE.finditer(ln, body_from):
                t = m.group()
                if spans is not None and not any(a <= m.start() < b for a, b in spans):
                    continue
                if t not in DEFS: continue
                d = DEFS[t]
                if d.file == r and d.start == li and ln[:m.start()].strip() == '' and not yml:
                    continue  # 定义本身
                before = ln[max(0, m.start() - 60):m.start()]
                if NOTCALL_BEFORE.search(before):
                    continue
                caller = enclosing(r, li) if is_congress_file(r) else None
                if is_congress_file(r):
                    clayer = caller.layer if caller else ('界面' if yml else file_layer(r))
                else:
                    clayer = '外部'
                d.refs.append({'file': r, 'line': li, 'caller': caller.name if caller else None, 'layer': clayer,
                               'via_param': '$ORG$' in source_lines[li - 1]})

    return SimpleNamespace(
        CONGRESS=CONGRESS, DEFS=DEFS, DUP_DEFS=DUP_DEFS, ENTRIES=ENTRIES,
        LAYERS=LAYERS, LOC=LOC, TEXT=TEXT, line_of=line_of, rel=rel,
        strip_comments=strip_comments,
    )
