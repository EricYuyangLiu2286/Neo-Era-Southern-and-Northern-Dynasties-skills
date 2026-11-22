"""Where MOD localization files may live.

Author rule, 2026-11-22 (S16): every MOD localization .yml sits in
localization/simp_chinese/replace/ or localization/english/replace/ - new,
renamed and generated files alike. Nothing goes in localization/<language>/
outside replace/. Used by tools/check/static_lints.py (check "replace") and
tools/check/international_org_check.py (gate 24); deploy/deploy.ps1 in the
source folder makes the same check in PowerShell.
"""
from __future__ import annotations
from pathlib import Path


def outside_replace(root) -> list[str]:
    """Root-relative paths of .yml files under ROOT/localization that are not inside <language>/replace/."""
    base = Path(root) / 'localization'
    out = []
    for p in sorted(base.rglob('*.yml')) if base.is_dir() else []:
        parts = p.relative_to(base).parts
        if len(parts) < 3 or parts[1] != 'replace':
            out.append(p.relative_to(root).as_posix())
    return out
