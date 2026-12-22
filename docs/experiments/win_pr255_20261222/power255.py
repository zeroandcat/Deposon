# 队255 跑前功效/判死线可达性预分析（非读数·0 预写第2轮结果）
# d＝v2 §四.1 原文式 mean(ΔD)/sd(ΔD)＝t/√n；CI95(d)＝非中心 t 反演（df=n-1）：
#   δ_L 使 nct_cdf(t_obs; df, δ_L)=0.975；δ_U 使 nct_cdf(t_obs; df, δ_U)=0.025；d_CI=[δ_L/√n, δ_U/√n]
# 判死线可达：d_up<0.5 ⇔ δ_U<0.5√n ⇔ t_obs ≤ nct.ppf(0.025, df, 0.5√n)
import json, math
from scipy.stats import nct, t as tdist
def d_ci(n, t_obs, conf=0.95):
    df=n-1; a=(1-conf)/2
    def root(p):
        lo,hi=-50.0,50.0
        for _ in range(300):
            mid=(lo+hi)/2
            if nct.cdf(t_obs,df,mid)>p: lo=mid
            else: hi=mid
        return (lo+hi)/2
    return [root(1-a)/math.sqrt(n), root(a)/math.sqrt(n)]
def t_star(n, d_bound=0.5): return nct.ppf(0.025, n-1, d_bound*math.sqrt(n))
def power_b(n, d, alpha=0.05):
    df=n-1; tc=tdist.ppf(1-alpha/2, df); nc=d*math.sqrt(n)
    return 1 - (nct.cdf(tc, df, nc) - nct.cdf(-tc, df, nc))
rows=[]
for n in range(20, 131, 10):
    ts=t_star(n)
    rows.append({"n":n,"t_star":round(float(ts),4),"P(up<0.5|d=0)":round(float(nct.cdf(ts,n-1,0.0)),4),"P(up<0.5|d=0.1)":round(float(nct.cdf(ts,n-1,0.1*math.sqrt(n))),4),
                 "P(up<0.5|d=0.2)":round(float(nct.cdf(ts,n-1,0.2*math.sqrt(n))),4),"P(up<0.5|d=0.5)":round(float(nct.cdf(ts,n-1,0.5*math.sqrt(n))),4),
                 "pow_b(d=0.8)":round(power_b(n,0.8),4),"pow_b(d=0.5)":round(power_b(n,0.5),4)})
for r in rows: print(r)
print("规则最小 n (P(up<0.5|d=0)>=0.80 且 pow_b(d=0.8)>=0.90):", [r["n"] for r in rows if r["P(up<0.5|d=0)"]>=0.80 and r["pow_b(d=0.8)"]>=0.90][:1])
print("v2 复算 pow_b(20,0.8)=",round(power_b(20,0.8),4), "| 非配对参照 v2 载≈0.69 (两样本 n=20/臂·本脚本不重算)")
# 自检：点估计须落在 CI 内
for t in (0.5, 2.0, 3.578):
    ci=d_ci(20,t); print("n=20 t=%.3f d_hat=%.4f d_CI=%s" % (t, t/math.sqrt(20), [round(x,4) for x in ci]))
json.dump(rows,open("power255_rows.json","w"),ensure_ascii=False,indent=1)
