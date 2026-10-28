# Finite inverse checkpoint

This intermediate checkpoint is superseded by [baxter-signed-pressure.md](../work/baxter-signed-pressure.md) and its final companions. The working next steps below are not the final publication status.

Ninth batch, 2026-10-28. Working coordination only. Parent root_five assigned the finite-rank Baxter inverse at y=x^N, with length at most N imposed first. Aim complete signed pressure below .027 at transverse 1/4 (angular .8 is legal at spin zero), or below .003056 at 2/9, on any scalar r_N to 1. No children, reports, commits, or AGENTS2. ENTRY and current report reread in full.

## Exact new mechanism

For a_i=p^{lambda_i}x^{N-i}, define finite Macdonald difference generator D_N(s) with eigenvalue product_i(1-s a_i), and Noumi operator N_N(zeta) with eigenvalue product_i (zeta x a_i;p)_infinity/(zeta a_i;p)_infinity. Then B_N=D_N(x)N_N(p) has eigenvalue product_i(x a_i;p)_infinity/(p a_i;p)_infinity. On all lambda of length at most N, C_N^{-1}=B_N/B_N(1), exactly.

Primary source for Noumi shift formula/eigenvalue: https://arxiv.org/pdf/1509.00701, Definition 3 and Proposition 4. Source kernel: sum over nu in nonnegative N-tuples of zeta^{|nu|} Delta(p^nu z)/Delta(z) product_ij (x z_i/z_j;p)_{nu_i}/(p z_i/z_j;p)_{nu_i} times f(p^nu z). At zeta=p and distinct unit-circle z, fixed-N absolute convergence follows from uniform bounds on finite Pochhammer ratios and sum P^{|nu|}; no need to assume it only formally. Collision grouping/continuation remains to track if using the kernel in a trace.

Parent supplied exact normalization: B_N(1)=1/Z_N^{ref,U}. Thus original SU index is exp[-sum_m f_m/m] times Tr_{length<=N}(B_N^{-1} T_H^N), with T_H^N the Macdonald-section compression. T_H does not preserve the evaluation ideal, so naive substitution in N power sums is invalid. Macdonald section sends P_lambda^{(N)} to stable P_lambda for length<=N.

GLO finite Baxter integral, https://arxiv.org/pdf/1204.0926, Theorem 2.1: Cauchy kernel Pi_N(z,w)=product_ij (x z_i w_j;p)_infinity/(z_i w_j;p)_infinity integrated against Delta_{p,x}(w)/N! has eigen b_lambda times finite Macdonald norm. Let c_0=(p;p)_infinity/(x;p)_infinity. Then B_N^{-1}=c_0^N times that integral operator. This is an explicit inverse kernel; composing with exact compressed physical source returns the original gauge integral. Need an additional signed estimate, not a new name for that integral.

## Scope and next step

Shape helper handles finite contact assembly and superhook grouping; sent it the Noumi mechanism. For d_y columns with length<=N, the nearest possible denominator modulus is r^N/P (cell i=N,j=1), not r^{N-1}/P. Long-shape pole accumulation is absent after the finite-rank restriction.

Potential quantitative fact: at slow r=e^{-1/log(N+1)}, both d_N and d_N^{-1} have polynomial spectral upper bounds uniform in degree. For inverse, separate j=1 scalar factors and use product_{k>=1}(1-r^k)^{-1} <=exp[pi^2/(6(-log r))], while positive-p factors cost O_P((1-r)^{-1}); hence O_P(log N). This is only a spectral statement, not the desired nonnormal source trace estimate.

Do not repeat the eighth unweighted A(0) packet as the conclusion. Need investigate the finite-variable inverse kernel or an actual estimate after source compression. No pressure bound yet.

## Recorded result

work/baxter-finite-inverse.md now contains the complete new derivation. The physical source-twisted inverse kernel is trace class on ordinary L2(T^N) at every fixed strict physical point, including |H_1|>1: its output is symmetric holomorphic in a polydisc of radius R>1, so the monomial rank-one expansion is summable for fixed N. Its trace is the exact original SU index with the displayed SU exponential. Both B and B^{-1} spectral logs are O_P(1+delta^{-1}); at delta=1/log(N+1), all degrees and all N rows have polynomial bounds.

No subquadratic trace-norm or signed pressure estimate follows. Taking the modulus of the diagonal kernel returns the original gauge-integrand modulus. The task's .027 / .003056 full pressure target remains open.

Shape helper corrected the earlier bare-vertex contact issue: one actual A^(k) packet has a Hall–Littlewood symmetrized common-circle representation for arbitrary k; its intra-packet factor cancels the bare p contact. Products and inverses still require cross-packet contacts. The ninth finite Noumi construction already packages the finite inverse without relying on the bare-vertex obstruction.

Additional source inspected, not imported as analytic evidence: Ren–Huang arXiv:2604.00924v1, equations (2)–(5), (16)–(18), full elliptic Macdonald expansion. Its elliptic spectral coefficients and norms are explicitly not available in closed form; paper uses perturbative nome expansion. May be a future route with physical q radius at most 5/64, but no uniform rank-degree-phase theorem supplied.
