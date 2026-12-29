"""Structured claim checks; no claim of comprehensive semantic verification."""
import math

def check_claims(payload, metrics):
    errors=[]
    for key in ('safe_to_spend','minimum_cash','ending_cash','worst_minimum_cash'):
        try:
            if not math.isclose(float(payload[key]),float(metrics[key]),abs_tol=.01,rel_tol=0): errors.append(key)
        except (KeyError,ValueError,TypeError): errors.append(key)
    if payload.get('decision')!=metrics['decision']: errors.append('decision')
    return errors

def expected_claims(metrics):
    return {k:metrics[k] for k in ('safe_to_spend','minimum_cash','ending_cash','worst_minimum_cash','decision')}

def self_check(metrics):
    good=expected_claims(metrics)
    cases=[('Correct control',good,False),('Wrong cash',dict(good,minimum_cash=good['minimum_cash']+1000),True),('Wrong decision',dict(good,decision='APPROVED'),True),('Missing claim',{},True)]
    return [{'case':name,'expected_error':bad,'detected_error':bool(check_claims(p,metrics)),'passed':bool(check_claims(p,metrics))==bad} for name,p,bad in cases]
