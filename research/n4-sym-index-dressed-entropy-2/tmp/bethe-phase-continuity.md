# Vanishing physical phase shift in the numerator theorem

Date: 2026-10-28. Thirteenth analytic batch. Status: a continuity extension of the all-label numerator and basic-sector inputs. It imposes no new determinant or incidence claim.

Keep the prime radial regulator and angular nome fixed as in the [all-label numerator calculation](tall-standard-numerator.md), and vary the balanced physical phases by
\[
\alpha_N=\frac{\log a_N}{2\pi i}\longmapsto\alpha_N+s_N,
\qquad
x_N\longmapsto x_Ne^{4\pi i s_N},\qquad
u_N=v_N\longmapsto u_Ne^{-2\pi i s_N},
\qquad p_N=q_N\text{ fixed}.
\tag{1}
\]
Here $s_N$ is real and tends to zero. The physical radii, original strict chamber, and balance $xuv=p^2$ are unchanged.

Then the complete nonbasic numerator conclusion remains
\[
\boxed{
\lim_NN^{-2}\log\left(
1+\sum_{H\ne H_{1,N,0}}|\mathcal Z_H(s_N)|
\right)=0.}
\tag{2}
\]
No condition such as $Q_N|s_N|\to0$ is needed.

For a sequence with $m_N\to\infty$, the original all-label product estimate was uniform in all equal-flavor physical phases:
\[
\left|\log|\mathcal Z_{m,n,r}|-N\log m\right|
\le\frac{\delta_NN^2}{2}+C\frac{N^2}{m^2}
+CN\log(Q_NN+1).
\]
It therefore applies unchanged.

For fixed $m$, compare the regulated pair product to its boundary value at the **same** phase $s_N$. The proof of the radial comparison uses only radial gamma and theta clearances, so its constants are uniform in phase. The boundary Cartan term remains $O_m(N\log\delta_N^{-1})$, even if the phase approaches a scalar root arbitrarily quickly.

In the exact boundary Fourier formula, replace $a_0$ by $a_0e^{2\pi is_N}$. For each fixed Fourier index, its two coefficients converge to the original ones. Their bounds
\[
|E_\ell|\le4,\qquad |D_\ell|\le8
\]
and the entire $\ell^{-2}$ and $\ell^{-3}$ tail estimate are independent of phase. Consequently every fixed-$m$ shear subsequence has exactly the previously classified limiting rate: zero away from a fixed rational cusp, and $P_{C,d}$ on such a cusp. The only positive exception remains the basic label. This proves (2) by the same exhaustive compactness argument, now with the new phase sequence retained throughout.

The complete basic residue also retains its old rate:
\[
\boxed{\lim_NN^{-2}\log|\mathcal B_N(s_N)|=P_0.}
\tag{3}
\]
Indeed its modular transformed arguments lie in a strict compact annular box at the rational supporting point. A fixed sufficiently small phase neighborhood preserves that box, the full Fourier-product lower bound, and a uniform geometric error. Its complete action is evaluated at $(s_N,\delta_N)$ before the limit, and tends to the old action. One may enlarge the geometric error constant from $2^{-N}$ to $\rho^N$ for a fixed $\rho<1$; the phase limit is unchanged.

In particular $s_N=1/Q_N$ followed by any further vanishing real selection is permitted by these two inputs. Whether a chosen phase also supplies a quantitative full determinant bound is a separate theorem. The small phase shift does not identify the original incidence of an isolated standard root or remove continuous/common-zero components.
