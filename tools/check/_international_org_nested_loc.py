"""Gate 18: a localization key reached through a nested lookup must not read SCOPE.

Top-level keys (event title/desc/option name, custom_tooltip keys, GUI text)
and text inlined with $key$ can read SCOPE. A key fetched by Localize('k'),
by a key-name argument of SelectLocalization, by Localize(Concatenate(...)) or
by GetCustom is evaluated in a fresh environment where SCOPE is null
(lookup/engine-facts.md, 嵌套取到的键看不到 SCOPE; T7: every such read logged
"Promote 'SCOPE' returned nullptr" and the text came out empty).

Sites: every value in the organization's localization files and every quoted
string in its gui/ and data_binding/ files. For each site the gate collects
the keys it can fetch:
  Localize('k'), Localize(<expr>)                  -> the keys <expr> can name
  SelectLocalization(cond, A, B)                   -> A and B when they name keys
  GetCustom('name')                                -> that definition's localization_key rows
<expr> is evaluated over literals, Concatenate, Select_CString,
SelectLocalization/Localize (the text of the chosen key, when that text is a
bare token or one bracketed expression) and X.GetFlagName (every registered
motion and catalogue topic). Each fetched key is expanded through $k$ inlines;
if the expansion contains SCOPE. (directly or through a data_binding macro) the
site is reported with the fetched keys that read it.
"""
from __future__ import annotations
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
import pdx

LANGS = ('simp_chinese', 'english')
ORG_FILE = re.compile(r'nesnd_(congress|org|agenda|cw)[_.]')
# Any leading blanks: some base files write keys unindented (localization/english/
# ip4_misc_01_l_english.yml:973 je_iberia_union_button), and a one-space pattern
# dropped 17327 English keys from the gate-21 precedent table (S14).
ENTRY = re.compile(r'^[ \t]*([\w.\-]+):\d*[ \t]*"(.*)"[ \t]*(?:#[^"]*)?$')
INLINE = re.compile(r'\$([\w.]+)\$')
CALL = re.compile(r'\b(Localize|SelectLocalization|GetCustom)\s*\(')
ANY = '\x00'  # an argument part the gate cannot name


def split_args(text, start):
    """Arguments of the call whose '(' ends at START; returns (args, end)."""
    depth, quote, pieces, begin = 0, None, [], start
    for i in range(start, len(text)):
        ch = text[i]
        if quote:
            if ch == quote:
                quote = None
        elif ch == "'":
            quote = ch
        elif ch == '(':
            depth += 1
        elif ch == ')' and not depth:
            return pieces + [text[begin:i].strip()], i + 1
        elif ch == ')':
            depth -= 1
        elif ch == ',' and not depth:
            pieces.append(text[begin:i].strip())
            begin = i + 1
    return None, len(text)


def load_loc(root):
    loc = {lang: {} for lang in LANGS}
    for lang in LANGS:
        for p in sorted((root / 'localization' / lang).rglob('*.yml')):
            rel = p.relative_to(root).as_posix()
            for i, line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(), 1):
                m = ENTRY.match(line)
                if m:
                    loc[lang][m[1]] = (rel, i, m[2])
    return loc


def load_macros(root):
    """{name: body} for data_binding macros, and the set whose body reaches SCOPE."""
    macros = {}
    for p in sorted((root / 'data_binding').glob('*.txt')) if (root / 'data_binding').is_dir() else []:
        text = p.read_text(encoding='utf-8-sig')
        for m in re.finditer(r'definition\s*=\s*"(\w+)(?:\([^"]*\))?"\s*replace_with\s*=\s*"([^"]*)"', text):
            macros[m[1]] = m[2]
    scoped = {n for n, body in macros.items() if 'SCOPE.' in body}
    grown = True
    while grown:
        grown = False
        for n, body in macros.items():
            if n not in scoped and any(re.search(r'\b' + re.escape(s) + r'\s*\(', body) for s in scoped):
                scoped.add(n)
                grown = True
    return macros, scoped


def load_custom(root):
    """{definition: [localization_key, ...]} for every customizable_localization file."""
    out = {}
    folder = root / 'common/customizable_localization'
    for p in sorted(folder.glob('*.txt')) if folder.is_dir() else []:
        try:
            tree = pdx.parse(p.read_text(encoding='utf-8-sig'))
        except ValueError:
            continue
        for n in tree.children or []:
            if n.key and n.children:
                out[n.key] = [c.value for t in n.all('text') for c in (t.children or []) if c.key == 'localization_key' and c.value]
    return out


class Scan:
    def __init__(self, root, kinds):
        self.root = root
        self.loc = load_loc(root)
        self.macros, self.scoped_macros = load_macros(root)
        self.custom = load_custom(root)
        self.flags = sorted(set(kinds) | self.catalogue_topics())
        self.memo = {}

    def catalogue_topics(self):
        p = self.root / 'common/scripted_effects/nesnd_org_text_payload.txt'
        return set(re.findall(r'TOPIC = (\w+) INDEX = \d+', p.read_text(encoding='utf-8-sig'))) if p.is_file() else set()

    def reads_scope(self, text):
        return 'SCOPE.' in text or any(re.search(r'\b' + re.escape(m) + r'\s*\(', text) for m in self.scoped_macros)

    def offenders(self, lang, key):
        """Keys in the $k$ expansion of KEY whose own text reads SCOPE."""
        memo_key = (lang, key)
        if memo_key in self.memo:
            return self.memo[memo_key]
        found, seen, todo = [], set(), [key]
        while todo:
            k = todo.pop()
            if k in seen or k not in self.loc[lang]:
                continue
            seen.add(k)
            text = self.loc[lang][k][2]
            if self.reads_scope(text):
                found.append(k)
            todo.extend(INLINE.findall(text))
        self.memo[memo_key] = sorted(found)
        return self.memo[memo_key]

    def text_values(self, lang, key, depth):
        """What the localized text of KEY can be, as key-name material."""
        if key not in self.loc[lang] or depth > 6:
            return {ANY}
        text = self.loc[lang][key][2]
        if re.fullmatch(r'[\w.]*', text):
            return {text}
        if text.startswith('[') and text.endswith(']') and text.count('[') == 1:
            return self.values(lang, text[1:-1].split('|')[0], depth + 1)
        return {ANY}

    def values(self, lang, expr, depth=0):
        """Strings EXPR can evaluate to; ANY marks a part the gate cannot name."""
        expr = expr.strip()
        if re.fullmatch(r"'[^']*'", expr):
            return {expr[1:-1]}
        m = re.match(r'(\w+)\s*\(', expr)
        if m:
            args, end = split_args(expr, m.end())
            if args is not None and end == len(expr):
                name = m[1]
                if name == 'Concatenate' and len(args) == 2:
                    return {a + b for a in self.values(lang, args[0], depth) for b in self.values(lang, args[1], depth)}
                if name == 'Select_CString' and len(args) == 3:
                    return self.values(lang, args[1], depth) | self.values(lang, args[2], depth)
                if name in ('SelectLocalization', 'Localize'):
                    out = set()
                    for arg in args[1:] if name == 'SelectLocalization' else args:
                        for k in self.values(lang, arg, depth):
                            out |= {ANY} if ANY in k else self.text_values(lang, k, depth)
                    return out
        if expr.endswith('.GetFlagName'):
            return set(self.flags)
        return {ANY}

    def keys_named(self, lang, expr):
        """Existing keys EXPR can name. A value that is only ANY names nothing."""
        out = set()
        for v in self.values(lang, expr):
            if ANY not in v:
                if v in self.loc[lang]:
                    out.add(v)
            elif v.strip(ANY):
                pattern = re.compile('[\\w.]+'.join(re.escape(part) for part in v.split(ANY)))
                out |= {k for k in self.loc[lang] if pattern.fullmatch(k)}
        return out

    def fetched(self, lang, text):
        """[(how, {keys})] for every nested lookup written in TEXT."""
        out = []
        for m in CALL.finditer(text):
            args, _ = split_args(text, m.end())
            if not args:
                continue
            if m[1] == 'Localize':
                how = 'Localize(Concatenate)' if args[0].startswith('Concatenate') else 'Localize'
                out.append((how, self.keys_named(lang, args[0])))
            elif m[1] == 'SelectLocalization' and len(args) == 3:
                out.append(('SelectLocalization', self.keys_named(lang, args[1]) | self.keys_named(lang, args[2])))
            elif m[1] == 'GetCustom' and re.fullmatch(r"'\w+'", args[0]):
                rows = self.custom.get(args[0][1:-1], [])
                out.append((f"GetCustom({args[0]})", {k for k in rows if k in self.loc[lang]}))
        return out

    def sites(self, *, all_files=False):
        """(lang, where, label, text) for localization values and UI strings (organization files by default)."""
        for lang in LANGS:
            for key, (rel, line, text) in self.loc[lang].items():
                if all_files or ORG_FILE.search(rel.rsplit('/', 1)[-1]):
                    yield lang, f'{rel}:{line}', key, text
        ui = [*(self.root / 'gui').rglob('*.gui'), *(self.root / 'data_binding').glob('*.txt')]
        for p in sorted(ui):
            rel = p.relative_to(self.root).as_posix()
            if not all_files and not ORG_FILE.search(p.name):
                continue
            for i, line in enumerate(p.read_text(encoding='utf-8-sig').splitlines(), 1):
                for quoted in re.findall(r'"([^"]*)"', line):
                    if CALL.search(quoted) or (all_files and 'GetTooltipTag' in quoted):
                        for lang in LANGS:
                            yield lang, f'{rel}:{i}', rel.rsplit('/', 1)[-1], quoted


def scan(root, kinds):
    s = Scan(Path(root), kinds)
    issues, seen, sites, fetched_keys = [], set(), 0, set()
    for lang, where, label, text in s.sites():
        looked = s.fetched(lang, text)
        if looked:
            sites += 1
        for how, keys in looked:
            fetched_keys |= keys
            bad = {k: s.offenders(lang, k) for k in sorted(keys)}
            bad = {k: v for k, v in bad.items() if v}
            if not bad:
                continue
            ident = (label, how, tuple(bad))
            if ident in seen:  # the other language says the same thing
                continue
            seen.add(ident)
            names = list(bad)
            shown = '、'.join(k if bad[k] == [k] else f'{k}（经 {bad[k][0]}）' for k in names[:4])
            more = f' 等 {len(names)} 个' if len(names) > 4 else ''
            issues.append(f'{where} {label}：{how} 取到的键读 SCOPE：{shown}{more}')
    return {'issues': sorted(issues), 'sites': sites, 'keys': len(fetched_keys)}
