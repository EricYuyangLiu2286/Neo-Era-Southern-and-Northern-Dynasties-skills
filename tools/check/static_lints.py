"""Static scans for load-time and description-time errors that Toolkit does not report.

Checks over the source folder (read only):
  bom    script or localisation file without UTF-8 BOM (engine: "should be in utf8-bom encoding")
  color  visible journal outcome with a trigger but no color (engine: "outcome N has no color")
  anyeq  any_* whose body, after expanding scripted triggers and dropping custom_tooltip blocks,
         compares against the iterated object, e.g. c:X ?= this (engine: "Scope dependent values
         in localization inside an any trigger"), reached from a place that generates descriptions:
         button/decision/journal possible, visible journal outcome trigger, event option trigger.
  deadhook a mod file appends to an on_action that nothing fires (not engine, not base game, not called).
  locsv  localisation reads ScriptValue('x') that neither the MOD nor the base game defines.
  tipctx key opened through #tooltip:[X.GetTooltipTag],key reads an object the tag does not pass,
         reads Country.MakeScope.ScriptValue inside a country tooltip, or reads SCOPE in a key fetched
         via tooltip markup, Localize, SelectLocalization or GetCustom.
  replace a localisation .yml outside localization/<language>/replace/ (author rule 2026-11-22:
         MOD localisation lives only under replace/). Any hit makes the run exit 1.

The anyeq check is a text scan. A hit is a risk to review, not proof of an error: it fires only
when the condition is actually described in the UI.

  pulseguards  country monthly children without a trigger and constant-false else on periodic paths.
  args     call of a scripted effect/trigger/modifier whose arguments differ from the $PARAM$ set of its
           definition (engine: "Compiling source for X failed for unknown arguments"; the whole definition is dropped).
  province random_/every_/ordered_/any_province (engine rejects them from a state scope).
  rmmod    remove_modifier = X with no enclosing if whose limit has has_modifier = X
           (engine: "Timed modifier X ... not found").
  barclamp a variable read by set_bar_progress changed without clamp_variable
  modicon  a static modifier with no icon line, or an icon file that exists nowhere (pink placeholder, engine logs nothing)
  concept  a loc value calling [concept_x] that no game_concepts block defines
           (engine: "Trying to set a progress bar value higher than its max value").

A check result only says the tested lines are free of that one fault. Author 2026-12-27:
检查结果仅代表受测条目代码无误，实际检查时要根据设计意图进行判断，并非A必然等于B，也不能机械规制所有设计必须按照受测条目设计。

    python tools/check/static_lints.py [--root DIR] [--checks bom,color,anyeq,locsv,tipctx,deadhook,replace,pulseguards,args,province,rmmod,barclamp,modicon,concept] [--out report.json]
"""
import argparse
import json
import re
from pathlib import Path

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[1] / 'lib'))  # shared modules: catalog, pdx
from catalog import MOD
from loc_layout import outside_replace
from _international_org_nested_loc import Scan

BOM = b'\xef\xbb\xbf'
BOM_DIRS = ['common', 'events', 'localization']
BOM_SKIP = ['common/coat_of_arms/']  # vanilla mixes BOM here and the engine does not warn
CMP = re.compile(r'c:\w+\s*\?=\s*this\b|\bthis\s*\?=\s*c:\w+|\bthis\s*=\s*scope:\w+|\bthis\s*=\s*c:\w+')


def text(p):
    return p.read_bytes().decode('utf-8', errors='replace').lstrip('\ufeff')


def block(t, i):
    """Return (start, end) of the brace block whose '{' is at or after i."""
    j = t.index('{', i) + 1
    d, k = 1, j
    while d and k < len(t):
        c = t[k]
        if c == '#':
            k = t.find('\n', k)
            if k < 0:
                break
            continue
        d += {'{': 1, '}': -1}.get(c, 0)
        k += 1
    return j, k - 1


def line_of(t, i):
    return t.count('\n', 0, i) + 1


def check_bom():
    out = []
    for d in BOM_DIRS:
        for p in (MOD / d).rglob('*'):
            if p.suffix not in ('.txt', '.yml') or not p.is_file():
                continue
            rel = p.relative_to(MOD).as_posix()
            if any(rel.startswith(s) for s in BOM_SKIP):
                continue
            if not p.read_bytes().startswith(BOM):
                out.append({'file': rel})
    return out


def outcomes(t):
    for m in re.finditer(r'\boutcome\s*=\s*\{', t):
        j, k = block(t, m.start())
        yield m.start(), t[j:k]


def visible_with_trigger(ob):
    fl = re.search(r'\bflags\s*=\s*\{([^}]*)\}', ob)
    flags = fl.group(1) if fl else ''
    return 'hidden' not in flags and 'timeout' not in flags and re.search(r'\btrigger\s*=', ob)


def check_color():
    out = []
    for p in (MOD / 'common/journal_entries').glob('*.txt'):
        t = text(p)
        for pos, ob in outcomes(t):
            if visible_with_trigger(ob) and not re.search(r'\bcolor\s*=', ob):
                out.append({'file': p.relative_to(MOD).as_posix(), 'line': line_of(t, pos)})
    return out


def strip_tooltips(body):
    out, i = [], 0
    for m in re.finditer(r'\bcustom_tooltip\s*=\s*\{', body):
        if m.start() < i:
            continue
        j, k = block(body, m.start())
        out.append(body[i:m.start()])
        i = k + 1
    out.append(body[i:])
    return ''.join(out)


def load_triggers():
    defs = {}
    for p in (MOD / 'common/scripted_triggers').glob('*.txt'):
        t = text(p)
        for m in re.finditer(r'^(\w+)\s*=\s*\{', t, re.M):
            j, k = block(t, m.start())
            defs[m.group(1)] = (p.relative_to(MOD).as_posix(), line_of(t, m.start()), t[j:k])
    return defs


def check_anyeq():
    defs = load_triggers()
    dep_memo = {}

    def depends(body, seen):
        body = strip_tooltips(body)
        if CMP.search(body):
            return True
        for n in set(re.findall(r'\b(\w+)\s*=\s*yes\b', body)):
            if n in defs and n not in seen:
                if n not in dep_memo:
                    dep_memo[n] = depends(defs[n][2], seen | {n})
                if dep_memo[n]:
                    return True
        return False

    def bare_any(body, where, seen):
        body = strip_tooltips(body)
        hits = []
        for m in re.finditer(r'\b(any_\w+)\s*=\s*\{', body):
            j, k = block(body, m.start())
            if depends(body[j:k], seen):
                hits.append((m.group(1), where))
        for n in set(re.findall(r'\b(\w+)\s*=\s*yes\b', body)):
            if n in defs and n not in seen:
                f, ln, b = defs[n]
                hits += bare_any(b, f'{f}:{ln} ({n})', seen | {n})
        return hits

    sources = []
    for sub, key in [('common/scripted_buttons', 'possible'), ('common/decisions', 'possible'), ('common/journal_entries', 'possible')]:
        for p in (MOD / sub).glob('*.txt'):
            t = text(p)
            for m in re.finditer(r'\b' + key + r'\s*=\s*\{', t):
                j, k = block(t, m.start())
                sources.append((p, t, m.start(), key, t[j:k]))
    for p in (MOD / 'common/journal_entries').glob('*.txt'):
        t = text(p)
        for pos, ob in outcomes(t):
            if visible_with_trigger(ob):
                tm = re.search(r'\btrigger\s*=\s*\{', ob)
                j, k = block(ob, tm.start())
                sources.append((p, t, pos, 'outcome', ob[j:k]))
    for p in (MOD / 'events').rglob('*.txt'):
        t = text(p)
        for m in re.finditer(r'\boption\s*=\s*\{', t):
            j, k = block(t, m.start())
            tm = re.search(r'\btrigger\s*=\s*\{', t[j:k])
            if tm:
                a, b = block(t, j + tm.start())
                sources.append((p, t, m.start(), 'option trigger', t[a:b]))
    out, seen_keys = [], set()
    for p, t, pos, kind, body in sources:
        src = f'{p.relative_to(MOD).as_posix()}:{line_of(t, pos)}'
        for it, where in bare_any(body, src, frozenset()):
            key = (src, it, where)
            if key not in seen_keys:
                seen_keys.add(key)
                out.append({'source': src, 'kind': kind, 'iterator': it, 'at': where})
    return out


LOC_LINE = re.compile(r'^\s*([\w.\-]+):\d*\s*"(.*)"\s*$')
TIP = re.compile(r'[#;]tooltip:\[([^\]]+)\.GetTooltipTag\],([\w.-]+)')
SV_READ = re.compile(r"ScriptValue\('(\w+)'\)")
# Data roots a tooltip target may use, by the object its tag passes. ROOT, SCOPE and the other
# objects are not passed into the target key.
TAG_ROOT = {'ROOT.GetCountry': 'Country', 'Country': 'Country', 'GetPlayer': 'Country', 'JournalEntry': 'JournalEntry',
            'State': 'State', 'Character': 'Character', 'Building': 'Building', 'InterestGroup': 'InterestGroup'}
DATA_ROOT = re.compile(r'\[(?:[^\[\]]*?[(,]\s*)?(ROOT|SCOPE|JournalEntry|Country|State|Character|Building|InterestGroup)\.')


def load_loc(lang='simp_chinese'):
    keys = {}
    for p in (MOD / 'localization' / lang).rglob('*.yml'):
        t = text(p)
        for n, line in enumerate(t.split('\n'), 1):
            m = LOC_LINE.match(line)
            if m:
                keys[m.group(1)] = (p.relative_to(MOD).as_posix(), n, m.group(2))
    return keys


def expand(keys, k, seen=()):
    v = keys.get(k, ('', 0, ''))[2]
    for s in re.findall(r'\$(\w+)\$', v):
        if s in keys and s not in seen:
            v += ' ' + expand(keys, s, seen + (s,))
    return v


def check_locsv():
    """Localisation reads ScriptValue('x') but no script value x exists in the MOD or the base game."""
    from catalog import GAME
    defined = set()
    for root in (MOD, GAME):
        for p in (root / 'common/script_values').glob('*.txt'):
            defined |= set(re.findall(r'^(\w+)\s*=', text(p), re.M))
    out = []
    for lang in ('simp_chinese', 'english'):
        for k, (f, n, v) in load_loc(lang).items():
            for sv in sorted(set(SV_READ.findall(v)) - defined):
                out.append({'file': f, 'line': n, 'key': k, 'missing': sv})
    return out


def check_tipctx():
    """Check both tooltip markup forms and keys fetched by localization functions."""
    scan = Scan(MOD, ())
    issues = {}
    for lang, where, caller, value in scan.sites(all_files=True):
        keys = scan.loc[lang]

        def report(target, problem):
            path, line, _ = keys[target]
            issues.setdefault((path, target, problem), {
                'file': path, 'line': line, 'key': target, 'opened_from': caller,
                'problem': problem,
            })

        for tag, target in TIP.findall(value):
            if target not in keys:
                continue
            for key in scan.offenders(lang, target):
                report(key, f'{target} reads SCOPE in a tooltip opened by {tag}')
            want = 'Country' if tag.endswith('.GetCountry') else TAG_ROOT.get(tag)
            if want:
                body = expand(keys, target)
                bad = sorted(set(DATA_ROOT.findall(body)) - {want, 'SCOPE'})
                if bad:
                    report(target, f'reads {"/".join(bad)}; tag passes {want}')
                if want == 'Country' and 'Country.MakeScope.ScriptValue(' in body:
                    report(target, 'Country.MakeScope.ScriptValue in a country tooltip; use Country.MakeScope.Var or move the number out')

        for how, targets in scan.fetched(lang, value):
            for target in sorted(targets):
                for key in scan.offenders(lang, target):
                    report(key, f'{how} fetches {target}, which reads SCOPE')
    return list(issues.values())


DOCS = Path(r'D:\Users\Eric Liu\Documents\Paradox Interactive\Victoria 3\docs')


def check_deadhook():
    """A mod file appends to an on_action that nothing fires: not 'From Code: Yes' in docs/on_actions.log,
    not defined by the base game, and not listed in any on_actions block or trigger_on_action in the MOD.
    on_weekly_pulse_country was such a hook until 2026-11-17."""
    from catalog import GAME
    code = set()
    p = DOCS / 'on_actions.log'
    if p.exists():
        code = set(re.findall(r'\n(\w+):\nFrom Code: Yes', p.read_text('utf-8', errors='replace')))
    vanilla = set()
    for q in (GAME / 'common/on_actions').glob('*.txt'):
        vanilla |= set(re.findall(r'^(\w+)\s*=\s*\{', text(q), re.M))
    called = set()
    for root in ('common', 'events'):
        for q in (MOD / root).rglob('*.txt'):
            t = text(q)
            for m in re.finditer(r'\bon_actions\s*=\s*\{([^}]*)\}', t):
                called |= set(m.group(1).split())
            called |= set(re.findall(r'trigger_on_action\s*=\s*(\w+)', t))
    out = []
    for q in (MOD / 'common/on_actions').glob('*.txt'):
        t = text(q)
        for m in re.finditer(r'^(on_\w+)\s*=\s*\{', t, re.M):
            k = m.group(1)
            if k not in code and k not in vanilla and k not in called:
                out.append({'file': q.relative_to(MOD).as_posix(), 'line': line_of(t, m.start()), 'on_action': k})
    return out



def check_pulse_guards():
    """Find unguarded country hooks and constant-false else branches on periodic paths."""
    from collections import defaultdict, deque
    import pdx

    actions = defaultdict(list)
    scripts = defaultdict(list)
    timers = []
    monthly_hooks = []
    periods = {'on_daily_pulse', 'on_weekly_pulse', 'on_monthly_pulse', 'on_yearly_pulse',
               'daily_progress', 'weekly_progress', 'monthly_progress', 'yearly_progress'}
    for folder in ('on_actions', 'journal_entries', 'scripted_progress_bars',
                   'scripted_effects', 'scripted_triggers', 'script_values'):
        for path in sorted((MOD / 'common' / folder).glob('*.txt')):
            source, root = pdx.read(path)
            rel = path.relative_to(MOD).as_posix()
            for node in root.children or ():
                if not node.key or node.children is None:
                    continue
                name = node.key.removeprefix('REPLACE:')
                entry = (rel, source, node, name)
                if folder == 'on_actions':
                    actions[name].append(entry)
                    if re.match(r'^on_\w+_pulse(?:_|$)', name):
                        timers.append(entry)
                    if name == 'on_monthly_pulse_country':
                        for group in node.all('on_actions'):
                            monthly_hooks.extend(group.values())
                elif folder in ('journal_entries', 'scripted_progress_bars'):
                    timers.extend((rel, source, child, name) for child in node.children if child.key in periods)
                else:
                    scripts[name].append(entry)

    issues = []
    for name in sorted(set(monthly_hooks)):
        for rel, source, node, owner in actions[name]:
            if node.get('trigger') is None:
                issues.append({'file': rel, 'line': line_of(source, node.start), 'key': owner,
                               'rule': 'country-monthly-without-trigger'})

    queue = deque(timers)
    seen = set()
    while queue:
        rel, source, node, owner = queue.popleft()
        identity = (rel, node.start)
        if identity in seen:
            continue
        seen.add(identity)
        for child in node.walk():
            if child.key == 'trigger_else' and len(child.children or ()) == 1 and child.scalar('always') == 'no':
                issues.append({'file': rel, 'line': line_of(source, child.start), 'key': owner,
                               'rule': 'pulse-constant-false-else'})
            if child.key == 'on_actions':
                for target in child.values():
                    queue.extend(actions.get(target, ()))
            elif child.key == 'trigger_on_action':
                queue.extend(actions.get(child.value or child.scalar('on_action'), ()))
            if child is not node:
                queue.extend(scripts.get(child.key, ()))
                queue.extend(scripts.get(child.value, ()))
    return sorted(issues, key=lambda hit: (hit['file'], hit['line'], hit['rule']))


_TOK = re.compile(r'"[^"\n]*"|#[^\n]*|[{}]|[<>!?]?=|[<>]|[^\s{}=<>"#]+')
_SCRIPT_DIRS = ['common', 'events']


def _script_files(root, subs):
    for sub in subs:
        d = root / sub
        if d.exists():
            yield from sorted(d.rglob('*.txt'))


def _tokens(p):
    """(token, line, offset) for every token that is not a comment."""
    t = text(p)
    ln, last, out = 1, 0, []
    for m in _TOK.finditer(t):
        ln += t.count('\n', last, m.start())
        last = m.start()
        if m.group()[0] != '#':
            out.append((m.group(), ln, m.start()))
    return out, t


def _tok_end(T, i):
    d = 0
    while i < len(T):
        if T[i][0] == '{':
            d += 1
        elif T[i][0] == '}':
            d -= 1
            if d == 0:
                return i
        i += 1
    return i


def check_args():
    """Calls of scripted effects, triggers and modifiers whose arguments differ from the $PARAM$ set
    in the definition. An extra argument makes the engine drop the whole definition at load
    ("Compiling source for X failed for unknown arguments")."""
    from catalog import GAME
    defs = {}
    for root in (GAME, MOD):
        for q in _script_files(root, ['common/scripted_effects', 'common/scripted_triggers', 'common/scripted_modifiers']):
            T, _ = _tokens(q)
            i = 0
            while i + 2 < len(T):
                if T[i + 1][0] == '=' and T[i + 2][0] == '{':
                    e = _tok_end(T, i + 2)
                    body = ' '.join(x[0] for x in T[i + 2:e + 1])
                    defs[re.sub(r'^[A-Z_]+:', '', T[i][0])] = set(re.findall(r'\$(\w+)\$', body))
                    i = e + 1
                else:
                    i += 1
    out = []
    for q in _script_files(MOD, _SCRIPT_DIRS):
        T, _ = _tokens(q)
        d = 0
        for i in range(len(T) - 2):
            tok = T[i][0]
            if tok == '{':
                d += 1
            elif tok == '}':
                d -= 1
            elif d > 0 and tok in defs and T[i + 1][0] in ('=', '?='):  # depth 0 is a definition, not a call
                want, got = defs[tok], set()
                if T[i + 2][0] == '{':
                    e, j, dd = _tok_end(T, i + 2), i + 3, 0
                    while j < e:
                        if T[j][0] == '{':
                            dd += 1
                        elif T[j][0] == '}':
                            dd -= 1
                        elif dd == 0 and T[j + 1][0] == '=':
                            got.add(T[j][0])
                        j += 1
                if got != want:
                    out.append({'file': q.relative_to(MOD).as_posix(), 'line': T[i][1], 'call': tok,
                                'extra': ','.join(sorted(got - want)) or '-', 'missing': ','.join(sorted(want - got)) or '-'})
    return out


def check_province():
    """random_/every_/ordered_/any_province: the engine rejects them from a state scope
    ("Wrong scope for effect: state, expected province"). Every use is listed for review."""
    out = []
    for q in _script_files(MOD, _SCRIPT_DIRS):
        t = text(q)
        for m in re.finditer(r'^[^#\n]*?\b((?:random|every|ordered|any)_province)\s*=', t, re.M):
            out.append({'file': q.relative_to(MOD).as_posix(), 'line': line_of(t, m.start(1)), 'iterator': m.group(1)})
    return out


def check_rmmod():
    """remove_modifier = X that nothing around it shows to be present: no enclosing block (if, else_if,
    an iterator) with has_modifier = X in its own limit, and no possible/trigger/visible/is_shown of
    the same button, decision or option that requires it. When the modifier is absent the engine logs
    "Timed modifier X ... not found", again every time the effect is described. A hit is a risk to
    review, not proof of an error."""
    conds = ('limit', 'possible', 'trigger', 'visible', 'is_shown', 'is_valid')
    out = []
    for q in _script_files(MOD, _SCRIPT_DIRS):
        T, t = _tokens(q)
        stack = []  # [key before the brace, offset of the brace, text of closed condition children]
        for i, (tok, ln, off) in enumerate(T):
            if tok == '{':
                key = T[i - 2][0] if i >= 2 and T[i - 1][0] in ('=', '?=') else ''
                stack.append([key, off, []])
            elif tok == '}':
                if stack:
                    key, start, _ = stack.pop()
                    if key in conds and stack:
                        stack[-1][2].append(t[start:off])
            elif tok == 'remove_modifier' and i + 2 < len(T) and T[i + 1][0] == '=' and T[i + 2][0] != '{':
                name = T[i + 2][0]
                has = re.compile(r'\bhas_modifier\s*=\s*' + re.escape(name) + r'(?![\w$])')
                if not any(has.search(c) for _, _, cs in stack for c in cs):
                    out.append({'file': q.relative_to(MOD).as_posix(), 'line': ln, 'modifier': name})
    return out


def check_barclamp():
    """One line per variable that set_bar_progress reads, when some change_variable of it has no
    clamp_variable right after and the block that sets the bar does not clamp it first. Above the
    bar's max the engine logs "Trying to set a progress bar value higher than its max value".
    The check cannot follow call order: where a separate effect clamps before the bar is set, the
    hit is fine. It lists the open changes and the clamps so the path can be read."""
    files = {q: text(q) for q in _script_files(MOD, _SCRIPT_DIRS)}
    rel = lambda q: q.relative_to(MOD).as_posix()
    fed = {}
    for q, t in files.items():
        for m in re.finditer(r'\bset_bar_progress\s*=\s*\{([^{}]*)\}', t):
            head = max(t.rfind('\n}', 0, m.start()), 0)  # end of the previous top-level block
            for v in re.findall(r'\bvar:(\w+)', m.group(1)):
                if v.endswith('_'):  # name built from a $PARAM$
                    continue
                clamped = re.search(r'\bclamp_variable\s*=\s*\{\s*name\s*=\s*' + re.escape(v) + r'\b', t[head:m.start()])
                fed.setdefault(v, []).append(bool(clamped))
    out = []
    for v in sorted(v for v, sites in fed.items() if not all(sites)):
        clamp = re.compile(r'\bclamp_variable\s*=\s*\{\s*name\s*=\s*' + re.escape(v) + r'\b')
        reset = re.compile(r'\bset_variable\s*=\s*\{\s*name\s*=\s*' + re.escape(v) + r'\s+value\b')  # capped by hand
        opened, clamps = [], []
        for q, t in files.items():
            clamps += [f'{rel(q)}:{line_of(t, m.start())}' for m in clamp.finditer(t)]
            for m in re.finditer(r'\bchange_variable\s*=\s*\{\s*name\s*=\s*' + re.escape(v) + r'\b[^{}]*\}', t):
                if re.search(r'\bmultiply\s*=\s*0?\.\d', m.group(0)):  # scaling down cannot leave the range
                    continue
                if not (clamp.search(t[m.end():m.end() + 300]) or reset.search(t[m.end():m.end() + 300])):
                    opened.append(f'{rel(q)}:{line_of(t, m.start())}')
        if opened:
            out.append({'variable': v, 'unclamped_changes': len(opened), 'at': ' '.join(opened[:6]),
                        'clamps': ' '.join(clamps[:4]) or 'none'})
    return out


def check_modicon():
    """common/static_modifiers: a modifier block with no icon line. The engine logs nothing and draws
    the pink placeholder face in the modifier list (author 2026-12-31, 59 Greek modifiers shipped so).
    Vanilla writes icon = "gfx/interface/icons/timed_modifier_icons/modifier_<theme>_<positive|negative>.dds"
    on every modifier it shows to the player. An icon path that exists in neither the MOD nor the game
    is reported too (2027-01-01: modifier_trade_positive.dds does not exist; vanilla has only coins,
    documents, fire, fist, flag, gear, lightbulb, rifle, statue)."""
    from catalog import GAME
    out = []
    for q in sorted((MOD / 'common' / 'static_modifiers').glob('*.txt')):
        t = text(q)
        for m in re.finditer(r'^(?:REPLACE:|INJECT:)?([A-Za-z0-9_]+)\s*=\s*\{', t, re.M):
            s = m.end(); d = 1; i = s
            while d and i < len(t):
                d += (t[i] == '{') - (t[i] == '}'); i += 1
            ic = re.search(r'^\s*icon\s*=\s*"?([^"\s]+)"?', t[s:i], re.M)
            if not ic:
                out.append({'file': q.relative_to(MOD).as_posix(), 'line': line_of(t, m.start()), 'modifier': m.group(1)})
            elif not ((MOD / ic.group(1)).exists() or (GAME / ic.group(1)).exists()):
                out.append({'file': q.relative_to(MOD).as_posix(), 'line': line_of(t, m.start()), 'modifier': m.group(1),
                            'missing_icon': ic.group(1)})
    return out


def check_concept():
    """Loc values that call a concept that no game_concepts file defines: [concept_x] or
    [Concept('concept_x','word')]. The engine logs "Could not find data system function" and
    shows the raw text (author 2026-12-31, concept_gdp_short in nesnd_gre_common_market_status).
    A loc key such as concept_radicals is not a concept unless a block of that name exists."""
    import glob as _g
    from catalog import GAME
    defined = set()
    roots = [GAME / 'common' / 'game_concepts', MOD / 'common' / 'game_concepts']
    for r in roots:
        for q in _g.glob(str(r / '*.txt')):
            defined |= set(re.findall(r'^(concept_[A-Za-z0-9_]+)\s*=\s*\{', text(Path(q)), re.M))
    out = []
    for q in sorted((MOD / 'localization').rglob('*.yml')):
        t = text(q)
        for m in re.finditer(r'^ ([A-Za-z0-9_.]+)(?::0|:) "(.*)"', t, re.M):
            used = re.findall(r'\[(concept_[A-Za-z0-9_]+)\]', m.group(2)) + re.findall(r"\[Concept\('(concept_[A-Za-z0-9_]+)'", m.group(2))
            for c in used:
                if c not in defined:
                    out.append({'file': q.relative_to(MOD).as_posix(), 'line': line_of(t, m.start()), 'key': m.group(1), 'concept': c})
    return out


def check_replace():
    return [{'file': rel, 'rule': '本地化 yml 必须放在 localization/<语言>/replace/ 下'} for rel in outside_replace(MOD)]


def main():
    global MOD
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', type=Path, help='MOD tree to scan (default: catalog.MOD, the source folder)')
    ap.add_argument('--checks', default='bom,color,anyeq,locsv,tipctx,deadhook,replace,pulseguards,args,province,rmmod,barclamp,modicon,concept')
    ap.add_argument('--out', type=Path)
    a = ap.parse_args()
    if a.root:
        MOD = a.root.resolve()
    fns = {'bom': check_bom, 'color': check_color, 'anyeq': check_anyeq, 'locsv': check_locsv, 'tipctx': check_tipctx, 'deadhook': check_deadhook, 'replace': check_replace, 'pulseguards': check_pulse_guards, 'args': check_args, 'province': check_province, 'rmmod': check_rmmod, 'barclamp': check_barclamp, 'modicon': check_modicon, 'concept': check_concept}
    res = {c: fns[c]() for c in a.checks.split(',')}
    for c, items in res.items():
        print(f'{c}: {len(items)}')
        for x in items[:30]:
            print('  ', ' '.join(str(v) for v in x.values()))
        if len(items) > 30:
            print(f'   ... {len(items) - 30} more')
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(res, ensure_ascii=False, indent=2), 'utf-8')
    return 1 if res.get('replace') else 0


if __name__ == '__main__':
    raise SystemExit(main())
