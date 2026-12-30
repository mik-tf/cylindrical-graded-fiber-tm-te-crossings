"""
Pure-Python (stdlib + numpy + mpmath; zero scipy/matplotlib) high-precision
verification of Theorems 1 and 2 for:
  Active-Core Fundamental Splitting and Exact All-Index 2m - 2 Cutoff Crossings
  in Cylindrical Graded-Index Optical Fibers.
"""
import json
import time
from pathlib import Path

import mpmath as mp
import numpy as np

mp.mp.dps = 30

REPO_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = REPO_ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def two_step_det(V, a, sc, h):
    """
    Exact matching determinant F(V; a, c, h) = 0 for two-step core:
      f(r) = 1 on [0, a], f(r) = c on (a, 1], sc = sqrt(c),
      p = 1 on [0, a], p = h on (a, 1] (TE: h = 1; TM: h = (b+d)/(b+dc)).
    Equation: h * w * J_1(V a) * D_0(w, a) - V * J_0(V a) * D_1(w, a) = 0, w = V * sc.
    """
    w = V * sc
    j0w = mp.besselj(0, w)
    y0w = mp.bessely(0, w)
    d0 = y0w * mp.besselj(0, w * a) - j0w * mp.bessely(0, w * a)
    d1 = y0w * mp.besselj(1, w * a) - j0w * mp.bessely(1, w * a)
    return h * w * mp.besselj(1, V * a) * d0 - V * mp.besselj(0, V * a) * d1


def bisect_mp(fn, lo, hi, tol=mp.mpf("1e-26"), max_iter=120):
    flo = fn(lo)
    fhi = fn(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        raise ValueError("Bracket has same sign")
    for _ in range(max_iter):
        mid = mp.mpf("0.5") * (lo + hi)
        if abs(hi - lo) < tol:
            return mid
        fmid = fn(mid)
        if fmid == 0:
            return mid
        if flo * fmid <= 0:
            hi, fhi = mid, fmid
        else:
            lo, flo = mid, fmid
    return mp.mpf("0.5") * (lo + hi)


def two_step_cutoffs_mp(a, c, h, m_max=4, dps=30, tol=mp.mpf("1e-25")):
    """Find first m_max positive cutoff roots V_c: mp(dps=12) bracket + mp(dps) bisect."""
    old_dps = mp.mp.dps
    try:
        mp.mp.dps = 12
        a_mp = mp.mpf(a)
        sc = mp.sqrt(mp.mpf(c))
        h_mp = mp.mpf(h)
        j0_max = mp.besseljzero(0, m_max)
        vmax = float(j0_max / sc) + 0.5
        n_grid = max(95, int(vmax * 5.2))
        vs = np.linspace(0.5, vmax, n_grid)
        vals = [float(two_step_det(mp.mpf(float(v)), a_mp, sc, h_mp)) for v in vs]
        brackets = []
        for i in range(len(vs) - 1):
            if vals[i] == 0.0:
                brackets.append((vs[i], vs[i]))
            elif vals[i] * vals[i + 1] < 0.0:
                if not brackets or abs(vs[i] - brackets[-1][1]) > 1e-3:
                    brackets.append((vs[i], vs[i + 1]))
            if len(brackets) >= m_max:
                break
        assert len(brackets) == m_max, f"Expected {m_max} roots at a={a}, c={c}, h={h}, got {len(brackets)}"

        mp.mp.dps = dps
        a_mp = mp.mpf(a)
        sc = mp.sqrt(mp.mpf(c))
        h_mp = mp.mpf(h)
        roots = []
        for lo_f, hi_f in brackets:
            if lo_f == hi_f:
                roots.append(mp.mpf(lo_f))
            else:
                roots.append(bisect_mp(lambda v: two_step_det(v, a_mp, sc, h_mp), mp.mpf(lo_f), mp.mpf(hi_f), tol=tol))
        return roots
    finally:
        mp.mp.dps = old_dps


def fem_cutoffs(fq_vals, delta, n_modes=4, M=120):
    """
    Pure-NumPy piecewise-linear finite-element solver on [0, 1] with 4-point Gauss-Legendre quadrature.
    fq_vals has shape (M, 4) on quadrature nodes.
    """
    r = np.linspace(0.0, 1.0, M + 1)
    h = 1.0 / M
    xg, wg = np.polynomial.legendre.leggauss(4)
    K_te = np.zeros((M, M))
    M_te = np.zeros((M, M))
    K_tm = np.zeros((M, M))
    M_tm = np.zeros((M, M))
    for i in range(M):
        ra, rb = r[i], r[i + 1]
        rm = 0.5 * (ra + rb)
        rh = 0.5 * (rb - ra)
        rq = rm + rh * xg
        wq = rh * wg
        b0 = (rb - rq) / h
        b1 = (rq - ra) / h
        # (r * phi_a)' = phi_a + r * phi_a'
        D0 = b0 - rq / h
        D1 = b1 + rq / h
        fq = fq_vals[i]
        eq = 1.0 + delta * fq
        for a_idx, ba, Da in ((0, b0, D0), (1, b1, D1)):
            ia = i + a_idx - 1
            if ia < 0:
                continue
            for b_idx, bb, Db in ((0, b0, D0), (1, b1, D1)):
                ib = i + b_idx - 1
                if ib < 0:
                    continue
                K_te[ia, ib] += np.sum(wq * Da * Db / rq)
                M_te[ia, ib] += np.sum(wq * fq * rq * ba * bb)
                K_tm[ia, ib] += np.sum(wq * Da * Db / (rq * eq))
                M_tm[ia, ib] += np.sum(wq * (fq / eq) * rq * ba * bb)

    def gen_eigs(K, Mmat):
        # Symmetric generalized eigenvalue K v = lam Mmat v via Cholesky of Mmat
        # Use tiny Tikhonov guard ONLY if f vanishes identically on outer bins;
        # otherwise restrict to active support where Mmat is strictly SPD.
        active = np.diag(Mmat) > 1e-14
        if not np.all(active):
            # Static condensation of zero-mass outer DOFs (where f = 0)
            idx_a = np.where(active)[0]
            idx_z = np.where(~active)[0]
            Kaa = K[np.ix_(idx_a, idx_a)]
            Kaz = K[np.ix_(idx_a, idx_z)]
            Kzz = K[np.ix_(idx_z, idx_z)]
            Kred = Kaa - Kaz @ np.linalg.solve(Kzz, Kaz.T)
            Mred = Mmat[np.ix_(idx_a, idx_a)]
            K_use, M_use = Kred, Mred
        else:
            K_use, M_use = K, Mmat
        L = np.linalg.cholesky(M_use)
        Linv = np.linalg.inv(L)
        S = Linv @ K_use @ Linv.T
        S = 0.5 * (S + S.T)
        ev, vec = np.linalg.eigh(S)
        return np.sqrt(np.maximum(0.0, ev[:n_modes])), (Linv.T @ vec[:, :n_modes])

    te, te_vec = gen_eigs(K_te, M_te)
    tm, _ = gen_eigs(K_tm, M_tm)
    return te, tm, te_vec


def build_rq(M=120):
    r = np.linspace(0.0, 1.0, M + 1)
    h = 1.0 / M
    xg, wg = np.polynomial.legendre.leggauss(4)
    rq = np.array([0.5 * (r[i] + r[i + 1]) + 0.5 * h * xg for i in range(M)])
    return r, h, xg, wg, rq


def main():
    t0 = time.time()
    lines = []
    def log(msg):
        print(msg, flush=True)
        lines.append(msg)

    log("=== High-Precision Pure-Python Verification ===")
    r_nodes, h_fem, xg, wg, rq = build_rq(M=140)

    # 1. Step-index and truncated step-index checks (active-core equality)
    log("\n--- 1. Step-index and Truncated Step-index Checks ---")
    j0 = [float(mp.besseljzero(0, m)) for m in range(1, 5)]
    fq_step = np.ones_like(rq)
    te_s, tm_s, _ = fem_cutoffs(fq_step, delta=1.0, n_modes=4, M=140)
    max_err_step = max(abs(te_s[m] - j0[m]) for m in range(4))
    max_diff_step = max(abs(tm_s[m] - te_s[m]) for m in range(4))
    assert max_err_step < 5e-3 and max_diff_step < 1e-10
    log(f"Step f=1: max |TE - j0| = {max_err_step:.3e}, max |TM - TE| < 1e-10 (PASS)")

    for a_cut in (0.3, 0.5, 0.8):
        # Match element boundary cleanly by choosing M divisible by 10
        fq_tr = np.where(rq <= a_cut, 1.0, 0.0)
        te_t, tm_t, _ = fem_cutoffs(fq_tr, delta=1.0, n_modes=3, M=140)
        err_t = max(abs(te_t[m] - j0[m] / a_cut) for m in range(3))
        diff_t = max(abs(tm_t[m] - te_t[m]) for m in range(3))
        log(f"Truncated step 1_[0,{a_cut}]: max |TE - j0/a| = {err_t:.3e}, max |TM - TE| = {diff_t:.3e}")
        assert err_t < 5e-2 and diff_t < 1e-4

    # 2. Theorem 1.1: 150 random decreasing profiles + smooth profiles + Stieltjes identity
    log("\n--- 2. Theorem 1.1: Active-Core Splitting (m=1) ---")
    smooth_profiles = {
        "parabolic 1-r^2": np.maximum(0.0, 1.0 - rq**2),
        "quartic 1-r^4": np.maximum(0.0, 1.0 - rq**4),
        "linear 1-r": np.maximum(0.0, 1.0 - rq),
        "gaussian exp(-2r^2)-exp(-2)": np.exp(-2.0 * rq**2) - np.exp(-2.0),
        "truncated parabolic (support [0,0.6])": np.maximum(0.0, 1.0 - (rq / 0.6) ** 2),
    }
    for name, fq in smooth_profiles.items():
        te, tm, _ = fem_cutoffs(fq, delta=1.0, n_modes=2, M=140)
        log(f"  {name:38s}: TE_01={te[0]:.6f}, TM_01={tm[0]:.6f}, TM_01-TE_01={tm[0]-te[0]:+.6f}")
        assert tm[0] < te[0]

    # Check Stieltjes Rayleigh quotient identity on parabolic 1-r^2
    fq_par = np.maximum(0.0, 1.0 - rq**2)
    te_par, _, te_vec_par = fem_cutoffs(fq_par, delta=1.0, n_modes=1, M=140)
    # Reconstruct y_1 and y_1' on quadrature nodes
    y_full = np.concatenate(([0.0], te_vec_par[:, 0]))
    if y_full[1] < 0:
        y_full = -y_full
    # Evaluate Rayleigh quotient R_TM(y_1) and RHS Stieltjes integral
    num_tm = 0.0
    den_tm = 0.0
    rhs_num = 0.0
    for i in range(140):
        ra, rb = r_nodes[i], r_nodes[i + 1]
        rm = 0.5 * (ra + rb)
        rh = 0.5 * (rb - ra)
        rq_i = rm + rh * xg
        wq_i = rh * wg
        b0 = (rb - rq_i) / h_fem
        b1 = (rq_i - ra) / h_fem
        yq = y_full[i] * b0 + y_full[i + 1] * b1
        ypq = (y_full[i + 1] - y_full[i]) / h_fem
        # Remember u(r) = y(r)/r in FEM! Wait: in FEM basis phi_a represents y(r) = r * phi_a!
        # Let's reconstruct y_actual = rq_i * uq, y_actual' = uq + rq_i * uq'
        y_act = rq_i * yq
        yp_act = yq + rq_i * ypq
        fq_i = np.maximum(0.0, 1.0 - rq_i**2)
        eq_i = 1.0 + 1.0 * fq_i
        deq_inv_dr = 2.0 * rq_i / (eq_i**2)  # d/dr (1 / (1 + 1 - r^2)) = 2r / (2 - r^2)^2
        num_tm += np.sum(wq_i * (yp_act**2) / (rq_i * eq_i))
        den_tm += np.sum(wq_i * fq_i * (y_act**2) / (rq_i * eq_i))
        rhs_num += np.sum(wq_i * y_act * (yp_act / rq_i) * deq_inv_dr)
    lhs_diff = (num_tm / den_tm) - te_par[0] ** 2
    rhs_diff = -rhs_num / den_tm
    rel_err = abs(lhs_diff - rhs_diff) / abs(lhs_diff)
    log(f"  Stieltjes identity check (parabolic): LHS={lhs_diff:.8f}, RHS={rhs_diff:.8f}, rel_err={rel_err:.3e}")
    assert rel_err < 1e-4

    rng = np.random.default_rng(7)
    max_ratio_rand = 0.0
    for _ in range(150):
        jumps = np.sort(rng.uniform(0.0, 1.0, size=10))[::-1]
        bins = np.minimum(9, np.floor(rq * 10).astype(int))
        fq = jumps[bins] + 0.01
        te, tm, _ = fem_cutoffs(fq, delta=rng.uniform(0.1, 3.0), n_modes=1, M=140)
        ratio = tm[0] / te[0]
        if ratio > max_ratio_rand:
            max_ratio_rand = ratio
        assert tm[0] < te[0]
    log(f"  150 random 10-bin nonincreasing profiles: ALL satisfy TM_01 < TE_01 (max TM_01/TE_01 = {max_ratio_rand:.8f})")

    # 3. Theorem 1.2: High-precision mpmath two-step sweeps & contrast-independence
    log("\n--- 3. Theorem 1.2: Exact 2m - 2 Crossings & Contrast Independence (mpmath 30 digits) ---")
    c_val = mp.mpf("0.3")
    contrasts = [mp.mpf("0.2"), mp.mpf("1.0"), mp.mpf("4.0")]  # d/b values
    # Precompute Bessel zeros j_{0,1}, j_{1,1}, j_{0,2}, j_{1,2}, j_{0,3}, j_{1,3}, j_{0,4}
    bessel_targets = [
        ("j0,1", mp.besseljzero(0, 1)),
        ("j1,1", mp.besseljzero(1, 1)),
        ("j0,2", mp.besseljzero(0, 2)),
        ("j1,2", mp.besseljzero(1, 2)),
        ("j0,3", mp.besseljzero(0, 3)),
        ("j1,3", mp.besseljzero(1, 3)),
    ]
    # Find exact crossing radii a_{m,k} from x_m(a) = z_k (V = z_k / a)
    exact_crossings = {}
    for m in (2, 3, 4):
        exact_crossings[m] = []
        for k in range(2 * m - 2):
            label, z_k = bessel_targets[k]
            sc = mp.sqrt(c_val)
            # At a crossing x_m(a) = z_k, V = z_k / a satisfies D_0(w, a) = 0 (even k: j0)
            # or D_1(w, a) = 0 (odd k: j1) with w = (z_k / a) * sqrt(c).
            # Use the (m-1)-th root? Even simpler: scan a in [0.02, 0.98] for sign changes of
            # two_step_det(z_k / a, a, sc, 1) and verify mode index m!
            def cross_res(a_try, z_target=z_k, is_j1=(k % 2 == 1)):
                w_try = (z_target / a_try) * sc
                j0w = mp.besselj(0, w_try)
                y0w = mp.bessely(0, w_try)
                if not is_j1:
                    return y0w * mp.besselj(0, w_try * a_try) - j0w * mp.bessely(0, w_try * a_try)
                return y0w * mp.besselj(1, w_try * a_try) - j0w * mp.bessely(1, w_try * a_try)

            a_lo = max(0.01, float(z_k * sc / mp.besseljzero(0, m)) - 1e-3)
            a_hi = min(0.99, float(z_k / mp.besseljzero(0, m)) + 1e-3)
            a_scan = np.linspace(a_lo, a_hi, 32)
            r_scan = [float(cross_res(mp.mpf(float(av)))) for av in a_scan]
            a_star = None
            for i in range(len(a_scan) - 1):
                if r_scan[i] * r_scan[i + 1] <= 0.0:
                    cand = bisect_mp(
                        cross_res,
                        mp.mpf(float(a_scan[i])),
                        mp.mpf(float(a_scan[i + 1])),
                        tol=mp.mpf("1e-22"),
                    )
                    te_check = two_step_cutoffs_mp(cand, c_val, mp.mpf(1), m_max=m, dps=24, tol=mp.mpf("1e-18"))
                    if abs(cand * te_check[m - 1] - z_k) < mp.mpf("1e-10"):
                        a_star = cand
                        break
            assert a_star is not None, f"Failed to locate crossing m={m}, k={k+1}"
            exact_crossings[m].append((label, z_k, a_star))
            # Verify Delta_m(a_star) == 0 at all three contrasts d/b!
            v_te_exact = z_k / a_star
            max_res_contrast = mp.mpf(0)
            old_dps = mp.mp.dps
            mp.mp.dps = 28
            a_s28 = mp.mpf(a_star)
            sc_28 = mp.sqrt(mp.mpf(c_val))
            v_te_28 = mp.mpf(z_k) / a_s28
            for db in contrasts:
                h_tm = (mp.mpf(1) + db) / (mp.mpf(1) + db * c_val)
                # Bracket v_tm directly around v_te_28
                v_tm_28 = bisect_mp(
                    lambda v: two_step_det(v, a_s28, sc_28, h_tm),
                    v_te_28 - mp.mpf("0.01"),
                    v_te_28 + mp.mpf("0.01"),
                    tol=mp.mpf("1e-22"),
                )
                res = abs(v_tm_28 - v_te_28)
                if res > max_res_contrast:
                    max_res_contrast = res
            mp.mp.dps = old_dps
            assert max_res_contrast < mp.mpf("1e-18")
            log(f"  m={m}, k={k+1} ({label}): a* = {mp.nstr(a_star, 16)}, max|TM - z_k/a| across d/b in {{0.2,1,4}} = {mp.nstr(max_res_contrast, 3)}")

    # Dense grid sweep across a in [0.02, 0.98] for plotting & sign verification
    # Compute TE once, then TM for each contrast via local continuation brackets around TE/prev roots
    a_sweep = np.linspace(0.02, 0.98, 33)
    sweep_data = {"a": a_sweep.tolist(), "c": 0.3, "contrasts": {}}

    def sweep_roots_mp(h_val, a_list, te_ref=None):
        old_dps = mp.mp.dps
        arr = np.zeros((len(a_list), 4))
        try:
            sc_12 = mp.sqrt(mp.mpf("0.3"))
            h_12 = mp.mpf(h_val)
            arr[0, :] = [float(v) for v in two_step_cutoffs_mp(a_list[0], 0.3, h_val, m_max=4, dps=12, tol=mp.mpf("1e-9"))]
            mp.mp.dps = 12
            for idx in range(1, len(a_list)):
                av = mp.mpf(float(a_list[idx]))
                for m_idx in range(4):
                    if idx >= 2:
                        v_est = max(0.2, 2.0 * arr[idx - 1, m_idx] - arr[idx - 2, m_idx])
                        lo_try, hi_try = max(0.2, v_est - 0.4), v_est + 0.4
                    else:
                        v_est = arr[idx - 1, m_idx]
                        lo_try, hi_try = max(0.2, v_est - 1.2), v_est + 0.2
                    flo = float(two_step_det(mp.mpf(lo_try), av, sc_12, h_12))
                    fhi = float(two_step_det(mp.mpf(hi_try), av, sc_12, h_12))
                    if flo * fhi <= 0.0:
                        found = float(bisect_mp(
                            lambda v: two_step_det(v, av, sc_12, h_12),
                            mp.mpf(lo_try),
                            mp.mpf(hi_try),
                            tol=mp.mpf("1e-8"),
                        ))
                    else:
                        found = float(two_step_cutoffs_mp(float(a_list[idx]), 0.3, h_val, m_max=4, dps=12, tol=mp.mpf("1e-8"))[m_idx])
                    arr[idx, m_idx] = found
            return arr
        finally:
            mp.mp.dps = old_dps

    te_arr = sweep_roots_mp(1.0, a_sweep)
    xm_arr = a_sweep[:, None] * te_arr
    log("  TE sweep complete.")
    for db in (0.2, 1.0, 4.0):
        h_tm = (1.0 + db) / (1.0 + db * 0.3)
        tm_arr = sweep_roots_mp(h_tm, a_sweep, te_ref=te_arr)
        log(f"  TM sweep d/b={db} complete.")
        diff_arr = tm_arr - te_arr
        for m in range(1, 5):
            d = diff_arr[:, m - 1]
            n_cross = sum(1 for i in range(len(d) - 1) if d[i] * d[i + 1] < 0)
            assert n_cross == 2 * m - 2, f"db={db}, m={m}: n_cross={n_cross}"
            assert d[0] < 0 and d[-1] < 0
        sweep_data["contrasts"][str(db)] = {
            "te": te_arr.tolist(),
            "tm": tm_arr.tolist(),
            "diff": diff_arr.tolist(),
            "xm": xm_arr.tolist(),
        }
    log("  Sweep across a in [0.02, 0.98] for d/b in {0.2, 1.0, 4.0}: exact counts (0, 2, 4, 6) and alternating (-,+,-,...) signs verified!")

    # 4. Smooth mollifier sign persistence at interior points of each window
    log("\n--- 4. Smooth Monotone Profile Sign Persistence (m=2, 3, 4) ---")
    _, _, _, _, rq220 = build_rq(M=220)
    for m in (2, 3, 4):
        pts = [0.0] + [float(item[2]) for item in exact_crossings[m]] + [1.0]
        mids = [0.5 * (pts[i] + pts[i + 1]) for i in range(len(pts) - 1)]
        expected_signs = [(-1) ** (i + 1) for i in range(len(mids))]  # starts -1, alternates
        # Smooth strictly decreasing tanh profile with steepness delta = 0.004
        delta_sm = 0.004
        observed_signs = []
        diffs_sm = []
        for a_mid, exp_s in zip(mids, expected_signs):
            fq_sm220 = 0.5 * (1.0 + 0.3) - 0.5 * (1.0 - 0.3) * np.tanh((rq220 - a_mid) / delta_sm)
            te_sm, tm_sm, _ = fem_cutoffs(fq_sm220, delta=1.0, n_modes=m, M=220)
            d_sm = float(tm_sm[m - 1] - te_sm[m - 1])
            s_obs = 1 if d_sm > 0 else -1
            assert s_obs == exp_s, f"m={m}, a_mid={a_mid:.3f}: expected {exp_s}, got d={d_sm}"
            observed_signs.append(s_obs)
            diffs_sm.append(d_sm)
        log(f"  m={m} smooth (delta=0.004) at window midpoints {[round(x,3) for x in mids]}: signs={observed_signs}, diffs={[round(x,5) for x in diffs_sm]}")

    # 5. Rational witness a = 1/2, c = 99/100, b = d = 1
    log("\n--- 5. Rational Reversal Witness (a=1/2, c=99/100, b=d=1) ---")
    te_w = two_step_cutoffs_mp(mp.mpf("0.5"), mp.mpf("0.99"), mp.mpf("1"), m_max=3)
    tm_w = two_step_cutoffs_mp(mp.mpf("0.5"), mp.mpf("0.99"), mp.mpf("2") / mp.mpf("1.99"), m_max=3)
    x2_w = mp.mpf("0.5") * te_w[1]
    assert tm_w[0] < te_w[0] and tm_w[1] > te_w[1] and tm_w[2] < te_w[2]
    assert mp.mpf("2.5") < x2_w < mp.mpf("3") / mp.sqrt(mp.mpf("0.99")) < mp.mpf("3.1")
    for m in range(1, 4):
        log(f"  m={m}: TE={mp.nstr(te_w[m-1], 12)}, TM={mp.nstr(tm_w[m-1], 12)}, TM-TE={mp.nstr(tm_w[m-1]-te_w[m-1], 9)}")
    log(f"  x_2(1/2) = {mp.nstr(x2_w, 16)} in (2.5, 3/sqrt(0.99)={mp.nstr(3/mp.sqrt(mp.mpf('0.99')), 12)} < 3.1)")

    # Save JSON data for plotting
    sweep_data["exact_crossings"] = {
        str(m): [{"label": lbl, "z": float(zk), "a": float(ak)} for lbl, zk, ak in items]
        for m, items in exact_crossings.items()
    }
    sweep_data["witness"] = {
        "te": [float(v) for v in te_w],
        "tm": [float(v) for v in tm_w],
        "x2": float(x2_w),
    }
    (RESULTS_DIR / "verify_data.json").write_text(json.dumps(sweep_data, indent=2) + "\n")
    log("\nALL VERIFICATION CHECKS PASSED")
    (RESULTS_DIR / "verify.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
