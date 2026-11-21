"""Gate 19: no timed variable on the venue journal entry.

A variable set with days/weeks/months/years on the venue journal (context =
none) never counts down: T7 saves kept the same tick for months while the
member-country and global copies ran (lookup/engine-facts.md, 会场日志上的限时变量不倒数).
Timers the organization needs go on a global variable (set_global_variable
with a duration) or on member countries.

Venue scope is: a block opened with global_var:nesnd_<ORG>_venue or
scope:<ORG>_venue (= or ?=) in an organization file, and the effect blocks of
the venue journal file common/journal_entries/nesnd_<ORG>.txt. Inside it the
gate follows control flow (if, else, hidden_effect, random...) and stops at
blocks that change scope (iterators, links such as owner or c:TAG, other saved
scopes). From an explicit venue block it also follows calls to organization
scripted effects; from the journal file it reads only what is written there,
because the pulses reach the whole organization through country scopes the
gate cannot resolve. Every set_variable found this way that carries a
duration is reported.
"""
from __future__ import annotations
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lib'))
import pdx

ORG_FILE = re.compile(r'nesnd_(congress|org|agenda|cw)[_.]')
VENUE = re.compile(r'(global_var:nesnd_[\w$]+_venue|scope:[\w$]+_venue)$')
DURATIONS = {'days', 'weeks', 'months', 'years'}
FLOW = {'if', 'else_if', 'else', 'hidden_effect', 'random', 'random_list', 'show_as_tooltip', 'switch', 'while', 'custom_tooltip'}
JOURNAL_EFFECTS = {'immediate', 'effect', 'on_complete', 'on_fail', 'on_timeout', 'on_invalid'}


def line_of(text, off):
    return text.count('\n', 0, off) + 1


def scan(root):
    root = Path(root)
    files = {}
    for sub in ('common/scripted_effects', 'common/on_actions', 'common/journal_entries', 'common/scripted_guis',
                'common/scripted_buttons', 'common/decisions', 'events'):
        for p in sorted((root / sub).glob('*.txt')) if (root / sub).is_dir() else []:
            if ORG_FILE.search(p.name):
                text = p.read_text(encoding='utf-8-sig')
                try:
                    files[p.relative_to(root).as_posix()] = (text, pdx.parse(text))
                except ValueError:
                    continue
    effects = {n.key: (rel, text, n) for rel, (text, tree) in files.items() if '/scripted_effects/' in rel
               for n in tree.children or [] if n.key}
    issues = set()

    def inside(rel, text, node, chain, seen, calls=True):
        """NODE's children run in venue scope."""
        for c in node.children or []:
            key = c.key or ''
            if key == 'set_variable' and c.children and any(x.key in DURATIONS for x in c.children):
                name = c.scalar('name') or '?'
                unit = next(x.key for x in c.children if x.key in DURATIONS)
                issues.add(f'{rel}:{line_of(text, c.start)} set_variable {name}（{unit}）写在会场日志上；入口 {chain}')
            elif key in FLOW or re.fullmatch(r'\d+', key) or VENUE.fullmatch(key):
                inside(rel, text, c, chain, seen, calls)
            elif calls and key in effects and key not in seen:
                callee_rel, callee_text, callee = effects[key]
                inside(callee_rel, callee_text, callee, chain, seen | {key})

    def find_venue(rel, text, node):
        for c in node.children or []:
            if c.key and VENUE.fullmatch(c.key) and c.children is not None:
                inside(rel, text, c, f'{rel}:{line_of(text, c.start)}', set())
            find_venue(rel, text, c)

    for rel, (text, tree) in files.items():
        find_venue(rel, text, tree)
        if re.fullmatch(r'common/journal_entries/nesnd_[a-z]+\.txt', rel):
            for je in tree.children or []:
                for n in je.walk():
                    if n.key in JOURNAL_EFFECTS and n.children is not None:
                        inside(rel, text, n, f'{rel}:{line_of(text, n.start)} {je.key}.{n.key}', set(), calls=False)
    return {'issues': sorted(issues), 'files': len(files)}
