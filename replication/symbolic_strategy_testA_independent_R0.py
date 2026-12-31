"""Independent numerical spot-check of the symbolic strategy Proposition 1.
This does NOT reproduce CREA's run. Python 3 stdlib only.
Deterministic seed: 20261017. Test cases: 20,000 strict PD payoff quadruples.
"""
import math, random, json, sys
rng=random.Random(20261017)
N=20000
fail={'strict_domination':0,'matrix_minimax':0,'boundary_agreement':0,'finite_derivative':0,'inverse_formula':0,'endpoint_at_1':0}
max_abs_derivative_error=0.0
for k in range(N):
    S=rng.uniform(-3,3)
    P=S+rng.uniform(0.2,5)
    R=P+rng.uniform(0.2,5)
    T=R+rng.uniform(0.2,5)
    lam=rng.random()
    discount=rng.random()
    # Independent stage-game matrix, rows cooperate/defect, cols C/D.
    c_c=R-lam*R
    c_d=S-lam*T
    d_c=T-lam*S
    d_d=P-lam*P
    if not (d_c>c_c and d_d>c_d):fail['strict_domination']+=1
    matrix_minimax=min(max(c_c,d_c),max(c_d,d_d))
    if not math.isclose(matrix_minimax,P*(1-lam),abs_tol=1e-10,rel_tol=1e-10):fail['matrix_minimax']+=1
    thresh=(T-R+lam*(R-S))/(T-P+lam*(P-S))
    value_coop=c_c/(1-discount)
    value_deviate=d_c + discount*matrix_minimax/(1-discount)
    # Guard the comparison with a threshold margin to avoid floating equality.
    if abs(discount-thresh)>1e-9 and ((value_coop>=value_deviate)!=(discount>=thresh)):
        fail['boundary_agreement']+=1
    dh=1e-6
    dnum=((T-R+(lam+dh)*(R-S))/(T-P+(lam+dh)*(P-S))-(T-R+(lam-dh)*(R-S))/(T-P+(lam-dh)*(P-S)))/(2*dh)
    dexact=(R-P)*(T-S)/(T-P+lam*(P-S))**2
    err=abs(dnum-dexact)
    max_abs_derivative_error=max(max_abs_derivative_error,err)
    if err>2e-7:fail['finite_derivative']+=1
    # Use threshold of sampled lambda as input; back-solve lambda.
    linv=(thresh*(T-P)-(T-R))/((R-S)-thresh*(P-S))
    if abs(linv-lam)>2e-9:fail['inverse_formula']+=1
    edge=(T-R+R-S)/(T-P+P-S)
    if not math.isclose(edge,1,abs_tol=1e-12):fail['endpoint_at_1']+=1
out={'test':'SERA independent implementation, not CREA reproduction','seed':20261017,'N':N,'failures':fail,'max_abs_finite_derivative_error':max_abs_derivative_error,'python':sys.version.split()[0],'rng':'random.Random (Mersenne Twister)', 'payoff_generation':'S ~ U(-3,3); P-S,R-P,T-R iid U(0.2,5)', 'tolerances':{'matrix':1e-10,'threshold_margin':1e-9,'finite_derivative':2e-7,'inverse_formula':2e-9,'endpoint':1e-12}}
with open('/mnt/data/symbolic_strategy_testA_independent_R0.json','w',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False,indent=2))
