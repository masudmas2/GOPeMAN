import csv
from pathlib import Path
import numpy as np
from scipy import stats

CSV = Path(__file__).with_name("gwtc_full_raw.csv")
rows = []
with open(CSV, newline="") as f:
    for row in csv.DictReader(f):
        try:
            m1 = float(row["mass_1_source"])
            m2 = float(row["mass_2_source"])
            chi = float(row["chi_eff"])
            mf = float(row["final_mass_source"])
        except (ValueError, KeyError, TypeError):
            continue
        if m2 <= 3.0:
            continue
        rows.append((m1, m2, chi, mf))

m1 = np.array([r[0] for r in rows]); m2 = np.array([r[1] for r in rows])
chi = np.array([r[2] for r in rows]); mf = np.array([r[3] for r in rows])
M = m1 + m2
eta = m1*m2/M**2
y = (M-mf)/M
delta = (m1-m2)/M
P = eta * delta**2 * chi**2
X = np.column_stack([eta, eta**2, chi, eta*chi])

beta = np.linalg.lstsq(X, y, rcond=None)[0]
res = y - X @ beta
r2 = 1 - np.sum(res**2)/np.sum((y-y.mean())**2)

print(f"n={len(y)}")
print(f"baseline R^2={r2:.4f}")

for name, h in [("mass asymmetry", delta), ("chi_eff^2", chi**2),
                ("chi_eff", chi), ("P_GOP", P)]:
    r, p = stats.pearsonr(h, res)
    print(f"{name:20s} r={r:+.3f} p={p:.4f}")

Xa = np.column_stack([X, P])
ba = np.linalg.lstsq(Xa, y, rcond=None)[0]
r_aug = y - Xa @ ba
n = len(y); k = Xa.shape[1]
s2 = np.sum(r_aug**2)/(n-k)
se = np.sqrt(s2*np.linalg.inv(Xa.T@Xa)[-1,-1])
t = ba[-1]/se
p_t = 2*stats.t.sf(abs(t), n-k)
F = ((np.sum(res**2)-np.sum(r_aug**2))/(k-X.shape[1]))/(np.sum(r_aug**2)/(n-k))
p_F = stats.f.sf(F, k-X.shape[1], n-k)
print(f"P_GOP coefficient={ba[-1]:.6g} SE={se:.6g} t={t:.3f} p={p_t:.4f}")
print(f"Nested-model F={F:.4f} p={p_F:.4f}")
print("NOTE: P_GOP was introduced after this archived pilot existed; all P_GOP statistics above are exploratory, not confirmatory.")
