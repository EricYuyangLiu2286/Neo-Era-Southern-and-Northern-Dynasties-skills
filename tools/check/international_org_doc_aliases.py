"""Generate or check an organization's document-text selection.

Event documents (ballot, result, receipt...) pick their text in the event
script, by the frozen motion slot number scope:<ORG>_motion_index. They cannot
pick it in localization: a key reached through Localize, SelectLocalization or
GetCustom does not see SCOPE (lookup/engine-facts.md, 嵌套取到的键看不到 SCOPE).
This tool writes the three generated pieces from the registry and the slot
catalogue, which stay the only mapping sources:

  common/customizable_localization/nesnd_org_registry.txt
    nesnd_org_agenda_<selector>_text (or nesnd_<ORG>_agenda_<selector>_text)
    rows `text = { trigger = { scope:<ORG>_kind ?= flag:K } localization_key = KEY }`
  common/scripted_effects/nesnd_org_text_payload.txt
    nesnd_org_text_catalogue rows `TOPIC = K INDEX = N`
  ->
  1. localization/<lang>/replace/nesnd_<ORG>_doc_l_<lang>.yml
     (MOD localization lives only under replace/, author rule 2026-11-22)
       nesnd_<ORG>_doc_<selector>_<K>:0 "$KEY$"   (one per selector and registered kind)
  2. events/nesnd_<ORG>.txt, between the marker lines
       # 生成区开始：<selector>[ 条件：<trigger text>]（…）
       # 生成区结束：<selector>
     one row per kind, in slot order:
       triggered_desc = { trigger = { [<trigger text> ]scope:<ORG>_motion_index ?= N } desc = nesnd_<ORG>_doc_<selector>_<K> }
     The event author writes the markers inside a first_valid and the fallback after them.
  3. common/scripted_effects/nesnd_<ORG>_doc_select.txt
       nesnd_<ORG>_doc_select_<selector> for the selectors shown with custom_tooltip
       (proposer_veto, krakow_veto): an if chain on the same slot number ending in the
       registry's fallback key.

Usage (from the skill root):
  python -B tools/check/international_org_doc_aliases.py "<MOD root>" --org congress
  python -B tools/check/international_org_doc_aliases.py "<MOD root>" --org congress --check
--registry <file> reads another selector file. A new organization normally adds its
nesnd_<ORG>_agenda_<selector>_text blocks (keyed on scope:<ORG>_kind) to the shared
registry, so no new file is needed (SKILL.md §2, author 2026-12-08).
--events and --select-effects name the event file and the generated effect file
(defaults: events/nesnd_<ORG>.txt, common/scripted_effects/nesnd_<ORG>_doc_select.txt).
--check writes nothing and exits 1 when any of the three differs from what
would be generated. Structure-check gate 17 uses compare() for the same rule.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import sys

LANGS = ('simp_chinese', 'english')
SELECTORS = ('economic_title', 'ballot', 'passed', 'rejected', 'proposer_veto', 'krakow_veto',
             'target_receipt', 'signature_request', 'harmed', 'ballot_terms', 'passed_terms', 'receipt_terms')
TOOLTIP_SELECTORS = ('proposer_veto', 'krakow_veto', 'ballot_terms', 'passed_terms', 'receipt_terms')  # shown with custom_tooltip, so selected in an effect
REGISTRY = 'common/customizable_localization/nesnd_org_registry.txt'
CATALOGUE = 'common/scripted_effects/nesnd_org_text_payload.txt'
ENTRY = re.compile(r'(?m)^[ \t]*([\w.\-]+):\d*[ \t]*"(.*)"[ \t]*(?:#[^"\n]*)?$')
REGION = re.compile(r'(?m)^([ \t]*)# 生成区开始：(\w+)(?: 条件：(.*?))?（[^\n]*\n(.*?)^[ \t]*# 生成区结束：(\w+)[^\n]*\n', re.S)


def registry(root: Path, org: str, source: str = REGISTRY):
    """{selector: ({kind: key}, fallback_key)} for this organization."""
    text = (root / source).read_text(encoding='utf-8-sig')
    out = {}
    for m in re.finditer(r'(?ms)^nesnd_(?:org|' + re.escape(org) + r')_agenda_(\w+)_text = \{(.*?)^\}', text):
        rows = re.findall(r'scope:' + re.escape(org) + r'_kind \?= flag:(\w+) \} localization_key = ([\w.]+)', m[2])
        if not rows:
            continue
        fallback = re.findall(r'text = \{ localization_key = ([\w.]+) \}', m[2])
        out[m[1]] = (dict(rows), fallback[-1] if fallback else None)
    return out


def catalogue(root: Path, source: str = CATALOGUE):
    """{kind: slot number} from nesnd_org_text_catalogue."""
    p = root / source
    if not p.is_file():
        return {}
    return {k: int(n) for k, n in re.findall(r'TOPIC = (\w+) INDEX = (\d+)', p.read_text(encoding='utf-8-sig'))}


def slots(reg, cat, selector):
    """[(slot number, kind)] this selector has a row for, in slot order."""
    rows, _ = reg.get(selector, ({}, None))
    return sorted((cat[k], k) for k in rows if k in cat)


def path_for(root: Path, org: str, lang: str) -> Path:
    return root / f'localization/{lang}/replace/nesnd_{org}_doc_l_{lang}.yml'


def render(reg, org: str, lang: str, source: str = REGISTRY) -> bytes:
    lines = [f'l_{lang}:',
             f' # 由技能 tools/check/international_org_doc_aliases.py --org {org} 依 {source} 生成，勿手改。',
             f' # 事件脚本按本案槽位号选键：nesnd_{org}_doc_<选择器>_<议题> 指向登记里同一行的文字键。']
    for sel in SELECTORS:
        rows, _ = reg.get(sel, ({}, None))
        for kind in sorted(rows):
            lines.append(f' nesnd_{org}_doc_{sel}_{kind}:0 "${rows[kind]}$"')
    return b'\xef\xbb\xbf' + ('\n'.join(lines) + '\n').encode('utf-8')


def region_rows(reg, cat, org, selector, indent, condition):
    lead = (condition.strip() + ' ') if condition and condition.strip() else ''
    return ''.join(f'{indent}triggered_desc = {{ trigger = {{ {lead}scope:{org}_motion_index ?= {n} }} '
                   f'desc = nesnd_{org}_doc_{selector}_{kind} }}\n' for n, kind in slots(reg, cat, selector))


def render_events(text: str, reg, cat, org: str):
    """(event text with every generated region rewritten, selectors that have a region)."""
    seen = []

    def fill(m):
        indent, selector, condition, closing = m[1], m[2], m[3], m[5]
        seen.append(selector)
        if closing != selector or selector not in reg:
            return m[0]
        head, tail = m[0].split('\n', 1)[0] + '\n', m[0].rstrip('\n').rsplit('\n', 1)[-1] + '\n'
        return head + region_rows(reg, cat, org, selector, indent, condition) + tail

    return REGION.sub(fill, text), seen


def render_effects(reg, cat, org: str, source: str = REGISTRY) -> bytes:
    lines = ['# 层：组织接线（生成）。',
             f'# 由技能 tools/check/international_org_doc_aliases.py --org {org} 依 {source} 和 {CATALOGUE} 生成，勿手改。',
             f'# 事件里用 custom_tooltip 显示的文书按本案槽位号 scope:{org}_motion_index 选键；国家根，无参数，不写状态。',
             '# 写法见技能 nesnd-victoria3：international-org.md。']
    for sel in TOOLTIP_SELECTORS:
        if sel not in reg:
            continue
        lines.append(f'nesnd_{org}_doc_select_{sel} = {{')
        word = 'if'
        for n, kind in slots(reg, cat, sel):
            lines.append(f'\t{word} = {{ limit = {{ scope:{org}_motion_index ?= {n} }} custom_tooltip = nesnd_{org}_doc_{sel}_{kind} }}')
            word = 'else_if'
        fallback = reg[sel][1]
        lines.append(f'\telse = {{ custom_tooltip = {fallback} }}' if word == 'else_if' else f'\tcustom_tooltip = {fallback}')
        lines.append('}')
    return b'\xef\xbb\xbf' + ('\n'.join(lines) + '\n').encode('utf-8')


def targets(org, events=None, effects=None):
    return events or f'events/nesnd_{org}.txt', effects or f'common/scripted_effects/nesnd_{org}_doc_select.txt'


def compare(root: Path, org: str, kinds=None, source: str = REGISTRY, events=None, effects=None):
    """Gate 17 problems: alias files, event regions and the selection effects against registry and catalogue."""
    reg = registry(root, org, source)
    cat = catalogue(root)
    problems = []
    missing = [s for s in SELECTORS if s not in reg]
    if missing:
        problems.append(f'{source}: no {org} rows for selectors {missing}')
    kinds = set(kinds) if kinds is not None else set().union(*(set(r) for r, _ in reg.values())) if reg else set()
    expected = {f'nesnd_{org}_doc_{s}_{k}': f'${reg[s][0][k]}$' for s in reg for k in reg[s][0]}
    seen = {}
    for lang in LANGS:
        p = path_for(root, org, lang)
        rel = p.relative_to(root).as_posix()
        if not p.is_file():
            problems.append(f'{rel}: missing')
            continue
        raw = p.read_bytes()
        if not raw.startswith(b'\xef\xbb\xbf'):
            problems.append(f'{rel}: no UTF-8 BOM')
        text = raw.decode('utf-8-sig')
        if not text.lstrip().startswith(f'l_{lang}:'):
            problems.append(f'{rel}: language header is not l_{lang}:')
        found = {}
        for m in ENTRY.finditer(text):
            line = text.count('\n', 0, m.start()) + 1
            if m[1] in found:
                problems.append(f'{rel}:{line} duplicate {m[1]}')
            found[m[1]] = m[2]
            if m[1] not in expected:
                problems.append(f'{rel}:{line} {m[1]} is not a registered selector and kind')
            elif m[2] != expected[m[1]]:
                problems.append(f'{rel}:{line} {m[1]} points to {m[2]}, registry row says {expected[m[1]]}')
        for k in sorted(set(expected) - set(found)):
            problems.append(f'{rel}: missing {k}')
        want = len(SELECTORS) * len(kinds)
        if len(found) != want:
            problems.append(f'{rel}: {len(found)} keys, expected {len(SELECTORS)} selectors x {len(kinds)} kinds = {want}')
        seen[lang] = set(found)
    if len(seen) == 2 and seen[LANGS[0]] != seen[LANGS[1]]:
        problems.append(f'nesnd_{org}_doc: key sets differ between languages: {sorted(seen[LANGS[0]] ^ seen[LANGS[1]])[:10]}')
    # Every registered kind needs a slot number, or the event cannot select it.
    for k in sorted(kinds - set(cat)):
        problems.append(f'{CATALOGUE}: no slot for registered kind {k}')
    events, effects = targets(org, events, effects)
    ev = root / events
    if not ev.is_file():
        problems.append(f'{events}: missing')
    else:
        text = ev.read_bytes().decode('utf-8-sig').replace('\r\n', '\n')
        regions = {m[2]: m for m in REGION.finditer(text)}
        for sel in SELECTORS:
            if sel in TOOLTIP_SELECTORS or sel not in reg:
                continue
            m = regions.get(sel)
            if not m:
                problems.append(f'{events}: no generated region for selector {sel}')
                continue
            line = text.count('\n', 0, m.start()) + 1
            if m[5] != sel:
                problems.append(f'{events}:{line} region {sel} is closed as {m[5]}')
                continue
            have = m[4].splitlines()
            want_rows = region_rows(reg, cat, org, sel, m[1], m[3]).splitlines()
            for row in want_rows:
                if row not in have:
                    problems.append(f'{events}:{line} region {sel} lacks: {row.strip()}')
            for i, row in enumerate(have):
                if row not in want_rows:
                    problems.append(f'{events}:{line + 1 + i} region {sel} has a line the generator would not write: {row.strip()}')
            if have != want_rows and sorted(have) == sorted(want_rows):
                problems.append(f'{events}:{line} region {sel} rows are not in slot order')
        for sel in regions:
            if sel not in reg or sel in TOOLTIP_SELECTORS:
                problems.append(f'{events}: generated region for {sel}, which is not an event selector')
        for sel in TOOLTIP_SELECTORS:
            if sel in reg and not re.search(r'\bnesnd_' + re.escape(org) + '_doc_select_' + sel + r'\s*=\s*yes\b', text):
                problems.append(f'{events}: no call of nesnd_{org}_doc_select_{sel}')
    ef = root / effects
    if not ef.is_file():
        problems.append(f'{effects}: missing')
    else:
        have = ef.read_bytes()
        want_body = render_effects(reg, cat, org, source)
        if not have.startswith(b'\xef\xbb\xbf'):
            problems.append(f'{effects}: no UTF-8 BOM')
        if have.replace(b'\r\n', b'\n') != want_body:
            have_lines = have.decode('utf-8-sig').replace('\r\n', '\n').splitlines()
            want_lines = want_body.decode('utf-8-sig').splitlines()
            for i, row in enumerate(want_lines):
                if row not in have_lines:
                    problems.append(f'{effects}: lacks: {row.strip()}')
            for i, row in enumerate(have_lines, 1):
                if row not in want_lines:
                    problems.append(f'{effects}:{i} has a line the generator would not write: {row.strip()}')
            if sorted(have_lines) == sorted(want_lines):
                problems.append(f'{effects}: lines are not in generated order')
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('root', type=Path, help='MOD root or exported snapshot')
    ap.add_argument('--org', default='congress', help='organization identifier, e.g. congress')
    ap.add_argument('--check', action='store_true', help='compare only; write nothing')
    ap.add_argument('--registry', default=REGISTRY, help='selector file relative to ROOT (default: the shared event-text registry)')
    ap.add_argument('--events', help='event file relative to ROOT (default: events/nesnd_<ORG>.txt)')
    ap.add_argument('--select-effects', help='generated effect file relative to ROOT (default: common/scripted_effects/nesnd_<ORG>_doc_select.txt)')
    args = ap.parse_args()
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    root = args.root.resolve()
    reg = registry(root, args.org, args.registry)
    if not reg:
        print(f'no selectors for {args.org} in {args.registry}', file=sys.stderr)
        return 2
    cat = catalogue(root)
    events, effects = targets(args.org, args.events, args.select_effects)
    differ = []
    for lang in LANGS:
        p = path_for(root, args.org, lang)
        body = render(reg, args.org, lang, args.registry)
        if args.check:
            if not p.is_file() or p.read_bytes() != body:
                differ.append(p.relative_to(root).as_posix())
        else:
            p.write_bytes(body)
    ev = root / events
    regions = []
    if ev.is_file():
        raw = ev.read_bytes()
        bom = raw.startswith(b'\xef\xbb\xbf')
        old = raw.decode('utf-8-sig')
        crlf = '\r\n' in old
        new, regions = render_events(old.replace('\r\n', '\n'), reg, cat, args.org)
        if crlf:
            new = new.replace('\n', '\r\n')
        if new != old:
            if args.check:
                differ.append(events)
            else:
                ev.write_bytes((b'\xef\xbb\xbf' if bom else b'') + new.encode('utf-8'))
    else:
        differ.append(events + ' (missing)')
    body = render_effects(reg, cat, args.org, args.registry)
    ef = root / effects
    if args.check:
        if not ef.is_file() or ef.read_bytes().replace(b'\r\n', b'\n') != body:
            differ.append(effects)
    else:
        ef.write_bytes(body)
    count = sum(len(r) for r, _ in reg.values())
    summary = (f'{args.org}: {len(reg)} selectors, {count} aliases per language, '
               f'{len(regions)} event regions ({", ".join(regions) or "none"}), '
               f'{sum(1 for s in TOOLTIP_SELECTORS if s in reg)} selection effects')
    if args.check:
        problems = compare(root, args.org, None, args.registry, args.events, args.select_effects)
        for item in problems:
            print('- ' + item)
        print(summary + '; ' + ('differs: ' + ', '.join(differ) if differ or problems else 'all match the registry and catalogue'))
        return 1 if differ or problems else 0
    print(summary + '; written')
    return 0


if __name__ == '__main__':
    sys.exit(main())
