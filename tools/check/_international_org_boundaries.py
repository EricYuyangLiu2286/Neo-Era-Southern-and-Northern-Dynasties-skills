"""Check organization independence, call direction and variable ownership."""
from collections import Counter,defaultdict
from pathlib import Path
import re
from _international_org_structure import pdx
def layer(path):
    n=Path(path).stem
    if 'window' in n or n.startswith('nesnd_cw_') or '/scripted_guis/' in path:return '界面'
    if n.startswith('nesnd_agenda_'):return '议题'
    for suffix,label in [('session','会期'),('ballot','表决'),('registry','登记'),('flow','调度'),('measures','发出物')]:
        if n.endswith('_'+suffix):return label
    if path.split('/')[1] not in ('scripted_effects','scripted_triggers','script_values'):return '调度'
    return '组织'
writes=set('set_variable change_variable remove_variable clamp_variable add_to_variable_list remove_list_variable clear_variable_list set_global_variable change_global_variable remove_global_variable clamp_global_variable add_to_global_variable_list remove_list_global_variable clear_global_variable_list'.split())
def scan(data):
    active={};writers=defaultdict(lambda:defaultdict(list));props=Counter();tags=[];bad=[];deps=[];cc=Counter();hooks=defaultdict(set)
    for p,s in data.items():
        if p.split('/')[1] in ('script_values','scripted_effects','scripted_triggers'):
            for n in pdx.parse(s).children:active[n.key]=p
    tuning={n.key for n in pdx.parse(data['common/script_values/nesnd_congress_tuning.txt']).children}
    numeric_runtime=[]
    for p,s in data.items():
        group=p.split('/')[1];stem=Path(p).stem
        if '/customizable_localization/' in p:continue
        generic=stem.startswith(('nesnd_org_','nesnd_agenda_'))
        for n in pdx.parse(s).children:
            if not n.key:continue
            raw=re.sub(r'(?m)#.*','',s[n.start:n.end])
            if group in ('scripted_effects','scripted_triggers') and generic:
                family='议题' if stem.startswith('nesnd_agenda_') else '公用'
                props[family]+=raw.count('congress')
                for m in re.finditer(r'\bc:([A-Z0-9]{3})\b',raw):
                    country=m[1];tags.append((p,n.key,country,s.count('\n',0,n.start)+raw.count('\n',0,m.start())+1))
                    if (p,n.key,country) not in whitelist:bad.append(tags[-1])
                cc.update(re.findall(r'\bcc_\w+',raw))
                for token in re.findall(r'\bnesnd_\$ORG\$_[\w]+',raw):
                    key=token.replace('$ORG$','congress')
                    if key in active:hooks[key].add(n.key)
            if group=='script_values' and stem.startswith('nesnd_agenda_'):
                for offset,line in enumerate(raw.splitlines()):
                    leftovers=re.sub(r'(?<![\w:])nesnd_congress_\w+',lambda m:'' if m[0] in tuning else m[0],line)
                    if 'congress' in leftovers:
                        numeric_runtime.append((p,n.key,s.count('\n',0,n.start)+offset+1,line.strip()))
            if group=='script_values' and stem.startswith('nesnd_org_'):props['公用数值']+=raw.count('nesnd_congress_')
            for sub in n.walk():
                if sub is n:continue
                if sub.key in writes:
                    field=(sub.scalar('name') or sub.value or '').replace('$ORG$','congress')
                    if field:writers[('全局 ' if 'global' in sub.key else '作用域 ')+field][layer(p)].append(p+':'+str(s.count('\n',0,sub.start)+1))
                for tok in (sub.key,sub.value):
                    if not tok:continue
                    name=tok.replace('$ORG$','congress');dest=active.get(name)
                    if not dest:continue
                    if (layer(p),layer(dest)) in [('会期','表决'),('表决','会期')] or stem=='nesnd_org_core' and layer(dest)!='组织':
                        deps.append((n.key,name,p,s.count('\n',0,sub.start)+1))
    multi={v:d for v,d in writers.items() if len(d)>1}
    return dict(numeric_runtime=numeric_runtime,counts=props,countries=tags,unexpected_countries=bad,cc=cc,dependencies=deps,writers=writers,multi=multi,hooks={k:sorted(v) for k,v in hooks.items()})

# Explicit story-country exceptions; generic topics need none.
whitelist = {
    ('common/scripted_effects/nesnd_agenda_claim_exchange.txt', 'nesnd_agenda_claim_exchange_candidates', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_family_bilateral.txt', 'nesnd_agenda_family_bilateral_candidates', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_family_polish_result.txt', 'nesnd_agenda_family_polish_result_after_result', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_family_polish_result.txt', 'nesnd_agenda_family_polish_result_after_result', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_family_polish_result.txt', 'nesnd_agenda_family_polish_result_close', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_family_polish_result.txt', 'nesnd_agenda_family_polish_result_snapshot', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_kars.txt', 'nesnd_agenda_kars_enact', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_register', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_candidates', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_enact', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_note_opposition', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_poland_land.txt', 'nesnd_agenda_poland_land_note_opposition', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_candidates', 'AUS'),
    ('common/scripted_effects/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_candidates', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_candidates', 'PRU'),
    ('common/scripted_effects/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_candidates', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_note_opposition', 'RUS'),
    ('common/scripted_effects/nesnd_agenda_poland_sanction.txt', 'nesnd_agenda_poland_sanction_after_result', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_poland_sanction.txt', 'nesnd_agenda_poland_sanction_candidates', 'KRA'),
    ('common/scripted_effects/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_register', 'FRM'),
    ('common/scripted_triggers/nesnd_agenda_claim_exchange.txt', 'nesnd_agenda_claim_exchange_offer_shown', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_claim_exchange.txt', 'nesnd_agenda_claim_exchange_terms', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_claim_exchange.txt', 'nesnd_agenda_claim_exchange_ui_state_terms', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_kars.txt', 'nesnd_agenda_kars_author', 'RUS'),
    ('common/scripted_triggers/nesnd_agenda_kars.txt', 'nesnd_agenda_kars_partner', 'TUR'),
    ('common/scripted_triggers/nesnd_agenda_kars.txt', 'nesnd_agenda_kars_still_valid', 'AUS'),
    ('common/scripted_triggers/nesnd_agenda_kars.txt', 'nesnd_agenda_kars_still_valid', 'FRA'),
    ('common/scripted_triggers/nesnd_agenda_kars.txt', 'nesnd_agenda_kars_still_valid', 'RUS'),
    ('common/scripted_triggers/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_author', 'FRA'),
    ('common/scripted_triggers/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_partner', 'RUS'),
    ('common/scripted_triggers/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_still_valid', 'AUS'),
    ('common/scripted_triggers/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_still_valid', 'FRA'),
    ('common/scripted_triggers/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_still_valid', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_mazovia.txt', 'nesnd_agenda_mazovia_still_valid', 'RUS'),
    ('common/scripted_triggers/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_eligible_guarantor', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_filing_terms', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_in_force', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_guarantee.txt', 'nesnd_agenda_poland_guarantee_offer_shown', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_land.txt', 'nesnd_agenda_poland_land_filing_terms', 'AUS'),
    ('common/scripted_triggers/nesnd_agenda_poland_land.txt', 'nesnd_agenda_poland_land_filing_terms', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_land.txt', 'nesnd_agenda_poland_land_filing_terms', 'PRU'),
    ('common/scripted_triggers/nesnd_agenda_poland_land.txt', 'nesnd_agenda_poland_land_filing_terms', 'RUS'),
    ('common/scripted_triggers/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_filing_terms', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_offer_shown', 'AUS'),
    ('common/scripted_triggers/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_offer_shown', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_offer_shown', 'PRU'),
    ('common/scripted_triggers/nesnd_agenda_poland_migration.txt', 'nesnd_agenda_poland_migration_offer_shown', 'RUS'),
    ('common/scripted_triggers/nesnd_agenda_poland_sanction.txt', 'nesnd_agenda_poland_sanction_filing_terms', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_poland_sanction.txt', 'nesnd_agenda_poland_sanction_offer_shown', 'KRA'),
    ('common/scripted_triggers/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_author', 'FRA'),
    ('common/scripted_triggers/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_partner', 'FRA'),
    ('common/scripted_triggers/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_still_valid', 'AUS'),
    ('common/scripted_triggers/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_still_valid', 'FRA'),
    ('common/scripted_triggers/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_still_valid', 'FRM'),
    ('common/scripted_triggers/nesnd_agenda_rhine_withdrawal.txt', 'nesnd_agenda_rhine_withdrawal_still_valid', 'RUS'),
}
