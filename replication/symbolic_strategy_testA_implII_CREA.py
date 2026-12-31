"""Independent numerical check of Lemma 2, Proposition 1 and Corollary 1 (implementation II, CREA).
NumPy, default_rng(0), 20,000 random strict PDs (4 values ~ U(-10,10), sorted S<P<R<T).
Minimax is computed from the utility matrix, not assumed.
"""
import numpy as np
rng=np.random.default_rng(0); N=20000
dom=mm=mis=mono=der=inv=0
for _ in range(N):
    S,P,R,T=np.sort(rng.uniform(-10,10,4))
    lam=rng.uniform(0,0.999); dl=rng.uniform(0,0.999)
    pi=np.array([[(R,R),(S,T)],[(T,S),(P,P)]])      # [my act][their act] -> (mine, theirs), 0=C 1=D
    U=pi[:,:,0]-lam*pi[:,:,1]
    dom+= not (U[1,0]>U[0,0] and U[1,1]>U[0,1])
    minmax=min(U[:,j].max() for j in range(2))       # computed from the matrix, not assumed
    mm+= not np.isclose(minmax,U[1,1])
    vc=U[0,0]/(1-dl); vd=U[1,0]+dl*minmax/(1-dl)
    f=lambda x:(T-R+x*(R-S))/(T-P+x*(P-S))
    ds=f(lam)
    if abs(dl-ds)>1e-9: mis+= (vc>=vd)!=(dl>=ds)
    h=1e-6; num=(f(lam+h)-f(lam-h))/(2*h); ana=(R-P)*(T-S)/(T-P+lam*(P-S))**2
    der+= not np.isclose(num,ana,rtol=1e-5); mono+= ana<=0
    lc=(dl*(T-P)-(T-R))/((R-S)-dl*(P-S))
    if 0<=lc<=1: inv+= not np.isclose(f(lc),dl)
import json, sys, platform
log={"test":"CREA implementation II (independent of SERA implementation I)","rng":"numpy.random.default_rng","seed":0,"N":N,
 "payoff_generation":"4 values ~ U(-10,10), sorted S<P<R<T","lambda_delta":"U(0,0.999)","threshold_margin":1e-9,
 "failures":{"strict_domination":int(dom),"matrix_minimax":int(mm),"boundary_agreement":int(mis),"finite_derivative":int(der),"non_positive_slope":int(mono),"inverse_formula":int(inv)},
 "python":platform.python_version(),"numpy":np.__version__}
json.dump(log,open("symbolic_strategy_testA_implII_CREA.json","w"),indent=2)
print(f"random PDs: {N}")
print(f"  defection not dominant: {dom}")
print(f"  minmax != mutual defection: {mm}")
print(f"  V_C>=V_D vs delta>=delta* mismatch: {mis}")
print(f"  analytic vs numeric derivative mismatch: {der}, non-positive slope: {mono}")
print(f"  corollary lambda*(delta) fails to invert: {inv}")
g=lambda lam,T,R,P,S:(T-R+lam*(R-S))/(T-P+lam*(P-S))
print("delta*(1) on SERA's 3 tables:",[g(1,*x) for x in [(5,3,1,0),(7,4,2,0),(10,8,2,0)]])
print("lambda*(0.9), (5,3,1,0):",round((0.9*4-2)/(3-0.9*1),4))
