import csv
from pathlib import Path
import numpy as np
from scipy import stats

CSV = Path(__file__).with_name("gwtc_full_raw.csv")
rows = []
with open(CSV, newline="") as f:
    for row in csv.DictReader(f):
        try:
            m1 = float(row["mass_1_source"]); m2 = float(row["mass_2_source"])
            chi = float(row["chi_eff"]); mf = float(row["final_mass_source"])
        except (ValueError, KeyError, TypeError):
            continue
        if m2 <= 3.0:
            continue
        rows.append((m1,m2,chi,mf))

m1=np.array([r[0] for r in rows]); m2=np.array([r[1] for r in rows])
chi=np.array([r[2] for r in rows]); mf=np.array([r[3] for r in rows])
M=m1+m2; eta=m1*m2/M**2; y=(M-mf)/M; delta=(m1-m2)/M
X=np.column_stack([eta,eta**2,chi,eta*chi]); P=eta*delta**2*chi**2

pred=np.zeros(len(y)); pred_aug=np.zeros(len(y))
for i in range(len(y)):
    mask=np.arange(len(y))!=i
    beta=np.linalg.lstsq(X[mask],y[mask],rcond=None)[0]
    pred[i]=X[i]@beta
    Xa=np.column_stack([X,P])
    ba=np.linalg.lstsq(Xa[mask],y[mask],rcond=None)[0]
    pred_aug[i]=Xa[i]@ba

res=y-pred
r2=1-np.sum(res**2)/np.sum((y-y.mean())**2)
res_aug=y-pred_aug
r2_aug=1-np.sum(res_aug**2)/np.sum((y-y.mean())**2)
r,p=stats.pearsonr(P,res)
print(f"n={len(y)}")
print(f"baseline LOOCV R^2={r2:.4f}")
print(f"augmented LOOCV R^2={r2_aug:.4f}")
print(f"Exploratory P_GOP = eta*delta^2*chi_eff^2: r={r:+.3f}, p={p:.4f}")
print("NOTE: P_GOP was introduced after this archived pilot existed; this is an exploratory diagnostic, not a confirmatory test.")
