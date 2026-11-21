"""Generate or check an organization's document-text alias files.

Event documents (ballot, result, receipt...) cannot pick text through custom
localization: GetCustom does not see the event's saved scopes
(lookup/engine-facts.md, 自定义本地化看不到事件的保存作用域). They read the frozen
motion slot instead and localize `nesnd_<ORG>_doc_<selector>_<kind>`. This tool
writes those aliases from the registry, which stays the only mapping source:

  common/customizable_localization/nesnd_org_registry.txt
    nesnd_org_agenda_<selector>_text (or nesnd_<ORG>_agenda_<selector>_text)
    rows `text = { trigger = { scope:<ORG>_kind ?= flag:K } localization_key = KEY }`
  ->
  localization/<lang>/nesnd_<ORG>_doc_l_<lang>.yml
    nesnd_<ORG>_doc_<selector>_<K>:0 "$KEY$"   (one per selector and registered kind)

Usage (from the skill root):
  python -B tools/check/international_org_doc_aliases.py "<MOD root>" --org congress
  python -B tools/check/international_org_doc_aliases.py "<MOD root>" --org congress --check
--registry <file> reads a new organization's own selector file instead
(nesnd_<ORG>_agenda_<selector>_text blocks keyed on scope:<ORG>_kind).
--check writes nothing and exits 1 when either language file differs from what
would be generated. Structure-check gate 17 uses compare() for the same rule.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import sys

LANGS = ('simp_chinese', 'english')
SELECTORS = ('economic_title', 'ballot', 'passed', 'rejected', 'proposer_veto', 'krakow_veto',
             'target_receipt', 'signature_request', 'harmed')
REGISTRY = 'common/customizable_localization/nesnd_org_registry.txt'
ENTRY = re.compile(r'(?m)^ ([\w.]+):\d* *"(.*)"\s*$')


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


def path_for(root: Path, org: str, lang: str) -> Path:
    return root / f'localization/{lang}/nesnd_{org}_doc_l_{lang}.yml'


def render(reg, org: str, lang: str, source: str = REGISTRY) -> bytes:
    lines = [f'l_{lang}:',
             f' # 由技能 tools/check/international_org_doc_aliases.py --org {org} 依 {source} 生成，勿手改。',
             f' # 事件文书按冻结的本案槽位取议题：nesnd_{org}_doc_<选择器>_<议题> 指向登记里同一行的文字键。']
    for sel in SELECTORS:
        rows, _ = reg.get(sel, ({}, None))
        for kind in sorted(rows):
            lines.append(f' nesnd_{org}_doc_{sel}_{kind}:0 "${rows[kind]}$"')
    return b'\xef\xbb\xbf' + ('\n'.join(lines) + '\n').encode('utf-8')


def compare(root: Path, org: str, kinds=None, source: str = REGISTRY):
    """Gate 17 problems: missing file, wrong count, wrong target, language mismatch."""
    reg = registry(root, org, source)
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
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('root', type=Path, help='MOD root or exported snapshot')
    ap.add_argument('--org', default='congress', help='organization identifier, e.g. congress')
    ap.add_argument('--check', action='store_true', help='compare only; write nothing')
    ap.add_argument('--registry', default=REGISTRY, help='selector file relative to ROOT (default: the shared event-text registry)')
    args = ap.parse_args()
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    root = args.root.resolve()
    reg = registry(root, args.org, args.registry)
    if not reg:
        print(f'no selectors for {args.org} in {args.registry}', file=sys.stderr)
        return 2
    differ = []
    for lang in LANGS:
        p = path_for(root, args.org, lang)
        body = render(reg, args.org, lang, args.registry)
        if args.check:
            if not p.is_file() or p.read_bytes() != body:
                differ.append(p.relative_to(root).as_posix())
        else:
            p.write_bytes(body)
    count = sum(len(r) for r, _ in reg.values())
    if args.check:
        print(f'{args.org}: {len(reg)} selectors, {count} aliases per language; '
              + ('differs: ' + ', '.join(differ) if differ else 'files match the registry'))
        return 1 if differ else 0
    print(f'{args.org}: wrote {count} aliases per language to nesnd_{args.org}_doc_l_<lang>.yml')
    return 0


if __name__ == '__main__':
    sys.exit(main())
