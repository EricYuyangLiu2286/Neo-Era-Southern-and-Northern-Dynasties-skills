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

    python tools/check/static_lints.py [--root DIR] [--checks bom,color,anyeq,locsv,tipctx,deadhook,replace,pulseguards] [--out report.json]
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


def check_replace():
    return [{'file': rel, 'rule': '本地化 yml 必须放在 localization/<语言>/replace/ 下'} for rel in outside_replace(MOD)]


def main():
    global MOD
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', type=Path, help='MOD tree to scan (default: catalog.MOD, the source folder)')
    ap.add_argument('--checks', default='bom,color,anyeq,locsv,tipctx,deadhook,replace,pulseguards')
    ap.add_argument('--out', type=Path)
    a = ap.parse_args()
    if a.root:
        MOD = a.root.resolve()
    fns = {'bom': check_bom, 'color': check_color, 'anyeq': check_anyeq, 'locsv': check_locsv, 'tipctx': check_tipctx, 'deadhook': check_deadhook, 'replace': check_replace, 'pulseguards': check_pulse_guards}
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
