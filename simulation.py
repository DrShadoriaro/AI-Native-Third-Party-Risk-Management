"""Fixed synthetic responses, NOT model inference or measured AI performance."""
from pathlib import Path
from app import CONTROLS, validate, review
EVIDENCE=Path(__file__).with_name('synthetic_assurance.txt').read_text(encoding='utf-8')
REFERENCE={'access':'supported','logging':'supported','incident':'gap'}
SCENARIOS=('reference','fabricated citation','semantic error')
def simulate(scenario):
    if scenario not in SCENARIOS: raise ValueError('Unknown scenario')
    raw=[
        dict(control='access',status='supported',quote='Privileged administrators authenticate using MFA.',reason='Fixture: MFA documented'),
        dict(control='logging',status='supported',quote='Security logs are retained for 90 days and monitored daily.',reason='Fixture: logging documented'),
        dict(control='incident',status='gap',quote='The vendor has no documented incident notification deadline.',reason='Fixture: deadline absent')]
    if scenario=='fabricated citation':
        raw[2].update(status='supported',quote='Vendor notifies customers within 24 hours.',reason='Deliberately fabricated fixture')
    if scenario=='semantic error':
        raw[2].update(status='supported',reason='Deliberately incorrect interpretation of genuine quote')
    return raw,validate(raw,EVIDENCE)

def compare(findings, reference):
    if set(reference)!=set(CONTROLS) or any(v not in ('supported','gap','unknown') for v in reference.values()):
        raise ValueError('Complete reference required')
    predicted={f['control']:f['status'] for f in findings}
    if set(predicted)!=set(CONTROLS) or len(findings)!=len(CONTROLS): raise ValueError('Incomplete findings')
    rows=[dict(control=k,simulated=predicted[k],reference=reference[k],agreement=predicted[k]==reference[k]) for k in CONTROLS]
    return dict(rows=rows,agreement=sum(r['agreement'] for r in rows)/len(rows),
        false_assurance=sum(r['simulated']=='supported' and r['reference']=='gap' for r in rows),
        unknown=sum(r['simulated']=='unknown' for r in rows),sample_size=len(rows),
        mode='simulation_not_model_performance')

def export(scenario,decisions,reviewer):
    raw,validated=simulate(scenario)
    return dict(mode='simulation_not_model_performance',scenario=scenario,raw_fixture=raw,validated=validated,
        comparison=compare(validated,REFERENCE),review=review(validated,decisions,reviewer,EVIDENCE))
