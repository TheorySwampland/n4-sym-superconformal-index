# Scalar window filter

Date: 2026-10-18. A normalized binomial filter supported strictly inside a prescribed scalar window isolates the actual selected-root contribution of the index's proper rational component. The complete contributions of all other roots are smaller by \(\exp[-cN^{4/3}]\) after filtering. The estimate retains both their scalar frequency and their exact rank deficit, including the cost of every Laurent jet. The polynomial quotient remains a separate contribution and can still cancel the filtered proper component.

The inputs are the global onset/source-amplitude bounds, the polynomial endpoint transfer in [scalar-endpoint-amplitude.md](scalar-endpoint-amplitude.md), the nonzero complete selected-root contribution in [scalar-retained-residue.md](scalar-retained-residue.md), and the uniform root algebra in [scalar-pole-rank.md](scalar-pole-rank.md). These deductions await independent review.

## Selected sector

Fix the sufficiently large integer onset parameter of scalar-endpoint-amplitude.md. Its scalar phase is a fixed primitive root \(\zeta\) of order \(d\geq2\), with \(\zeta\ne\overline\zeta\). Keep the notation \(P_0>0\), \(\boldsymbol\beta_\perp\), \(B\), and

\[
b_n=\frac{n(n-1)}2,\qquad
\mathbf q_N=\bigl(((N-d)^2-1)B,((N-d)^2-1)B,0\bigr).
\tag{1}
\]

Define

\[
C_N(t)=[z^{q_{N,2}}w^{q_{N,3}}p^{q_{N,4}}]I_{SU(N)}(t,z,w,p).
\]

The scalar module theorem gives a rational function with denominator dividing \(E_N(t)=\prod_{j=2}^N(1-t^j)\). Its unique decomposition is

\[
C_N(t)=H_N(t)+R_N(t),
\tag{2}
\]

where \(H_N\) is a polynomial and \(R_N\) is proper rational. For each scalar root \(\xi\), let

\[
\mathscr R_{N,\xi}(L)
=-\operatorname{Res}_{t=\xi}
\bigl[t^{-L-1}C_N(t)\,dt\bigr].
\tag{3}
\]

For every \(L\geq0\),

\[
[t^L]R_N(t)=\sum_\xi\mathscr R_{N,\xi}(L).
\tag{4}
\]

The complete selected-root theorem supplies, uniformly for \(0\leq L\leq C_LN^2\),

\[
\mathscr R_{N,\zeta}(L)
=\zeta^{-L}A_N
\bigl[1+O_\beta(e^{-c_\beta N+O_\beta(\log N)})\bigr],
\quad
A_N=\frac{\zeta^{-b_N+b_d}}{d^2}
\overline Q_{N-d,\mathbf q_N}(\zeta),
\tag{5}
\]

and

\[
|A_N|\geq c_\beta N^{-2}
\exp\!\left[((N-d)^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q_N\right].
\tag{6}
\]

The bar denotes multiplication by \(I_{U(1)}^{-1}\) before transverse extraction, exactly as in the source notes.

## Compact filter

Let \(W_N\) be any prescribed scalar window of width proportional to \(\epsilon N^2\), at a fixed scalar intensive charge. Choose integers \(K_N,M_N\) so that

\[
[K_N,K_N+M_N]\subset\operatorname{int}W_N,\qquad
c_\epsilon N^2\leq M_N\leq C_\epsilon N^2,\qquad
0\leq K_N<K_N+M_N\leq C_LN^2.
\tag{7}
\]

For example, leave a fixed positive fraction of the window unused at both ends. Define

\[
\boxed{
\mathcal L_N(f)=
\sum_{j=0}^{M_N}
2^{-M_N}\binom{M_N}{j}
\zeta^{K_N+j}f(K_N+j).
}
\tag{8}
\]

Its weights have total absolute value one. Consequently

\[
|\mathcal L_N(f)|
\leq\max_{L\in W_N}|f(L)|
\leq\sum_{L\in W_N}|f(L)|.
\tag{9}
\]

Equations (5) and (8) immediately give

\[
\mathcal L_N(\mathscr R_{N,\zeta})
=A_N\bigl[1+O_\beta(e^{-c_\beta N+O_\beta(\log N)})\bigr].
\tag{10}
\]

This preserves the actual signed endpoint amplitude. No positivity is assigned to an index coefficient.

## Polynomial frequency response

For \(J\sim\operatorname{Bin}(M,\tfrac12)\), \(z=e^{i\theta}\), and a polynomial \(p\) of degree \(n<M\), the Newton expansion gives the exact identity

\[
\mathbb E[z^Jp(K+J)]
=\sum_{r=0}^n\binom Mr
\left(\frac z2\right)^r
\left(\frac{1+z}{2}\right)^{M-r}
\Delta^rp(K).
\tag{11}
\]

In particular, if \(\vartheta=\operatorname{dist}(\theta,2\pi\mathbb Z)\),

\[
\left|\mathbb E[z^Jp(K+J)]\right|
\leq e^{-(M-n)\vartheta^2/8}
\sum_{r=0}^n\binom Mr2^{-r}|\Delta^rp(K)|.
\tag{12}
\]

This remains valid at the opposite phase; when \(z=-1\), the response vanishes exactly because \(n<M\).

For a Laurent pole of order \(n+1\), the scalar coefficient polynomial is \(p(L)=\binom{L+n}{n}\). Since

\[
\Delta^rp(K)=\binom{K+n}{n-r}\geq0,
\]

the auxiliary basis satisfies

\[
\left|\mathbb E[z^Jp(K+J)]\right|
\leq |\cos(\theta/2)|^{M-n}\mathbb E[p(K+J)]
\leq |\cos(\theta/2)|^{M-n}\binom{K+M+n}{n}.
\tag{13}
\]

Thus \(K,M=O(N^2)\) and \(n\leq N/d'\) give a logarithmic response bound

\[
-\frac{M\vartheta^2}{8}
+O\!\left(\frac{N}{d'}\log N\right).
\tag{14}
\]

The complete principal part at a root of order \(d'\) is a polynomial-exponential sequence of this type for every scalar index. It has no coefficient cutoff inside the window. The next argument estimates its actual rank-grouped amplitude without replacing it by arbitrary polynomial coefficients.

## Uniform polynomial envelope

The endpoint disk bound needed below is uniform in the scalar phase, including roots whose orders grow with \(N\). Here is the extension of the existing endpoint argument.

Choose \(K_0>2\), then sufficiently small fixed \(\varepsilon_0>0\), and consider

\[
t=e^{i\theta}(1-\delta),\qquad
e^{-\varepsilon_0N}\leq\delta\leq N^{-K_0}.
\tag{15}
\]

For the uniform estimate, apply the abelian inverse before the rank convolution: put \(\overline J_k=I_{U(1)}^{-1}J_k=t^{b_k}I_{SU(k)}\) for \(k\geq1\), and \(\overline J_0=I_{U(1)}^{-1}\). Then \(\overline Q_r=\sum_{j=0}^r(-1)^j\overline J_{r-j}/(t;t)_j\). The explicit sparse and diffuse estimates in scalar-onset.md, together with the source-amplitude rank threshold, give the whole-torus upper bound

\[
|\overline J_k(t)|\leq C_\beta N^{C_\beta}
e^{(k^2-1)P_0}
\tag{16}
\]

uniformly for \(k\) above any fixed positive fraction of \(N\), after \(\varepsilon_0\) is chosen sufficiently small relative to that fraction. The condition is the explicit comparison of the scalar cost \(\log(1/(1-|t|))\leq\varepsilon_0N\) with the rank in the sparse and diffuse gaps. The formal pressure changes by \(O_\beta(\delta)\), and \(N^2\delta=o(1)\). This uses the quantitative global upper estimates, rather than only their fixed-radius limsup formulation.

The finite rank convolution defining \(\overline Q_r\) can now be bounded without a root-dependent constant. Since \(N\delta=o(1)\),

\[
|(t;t)_j|^{-1}
\leq\prod_{a=1}^j[1-(1-\delta)^a]^{-1}
\leq\frac{(2/\delta)^j}{j!}.
\tag{17}
\]

For ranks \(r\geq\nu N\), split the convolution at \(r-j=\theta_0r\), with a sufficiently small fixed \(\theta_0>0\). On its high-rank portion, (16) and (17) give the loss

\[
-P_0j(2r-j)+\varepsilon_0Nj+O(j+\log N),
\tag{18}
\]

which is negative of order \(Nj\) when \(\varepsilon_0\) is small. On the remaining portion, the crude determinant bound gives

\[
\log|\overline J_{r-j}(t)|
\leq C_\beta(r-j)^2+\varepsilon_0N(r-j)
+O_\beta(N\log N).
\]

After (17), its exponent is at most

\[
C_\beta\theta_0^2r^2+\varepsilon_0Nr
+O_\beta(N\log N),
\tag{19}
\]

which lies strictly below the high-rank scale after choosing \(\theta_0\) and \(\varepsilon_0\). The abelian inverse is uniformly bounded on this full torus: \(I_{U(1)}^{-1}=(1-t)e^{-R_1}\), with uniformly bounded \(R_1\). Multiplication by it precedes transverse extraction.

It follows that the extracted polynomials \(\overline Q_{r,\mathbf q_N}\) have the sharp interval upper bound

\[
C_\beta N^{C_\beta}
\exp\!\left[(r^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q_N\right],
\qquad r\geq\nu N,
\tag{20}
\]

uniformly in \(\theta\). For \(r<\nu N\), the same convolution gives the crude interval exponent

\[
C_\beta r^2+\varepsilon_0Nr+
O_\beta(N\log N)+
\boldsymbol\beta_\perp\cdot\mathbf q_N.
\tag{21}
\]

Choose \(\nu\) and then \(\varepsilon_0\) so that \(C_\beta\nu^2+\varepsilon_0\nu<P_0/4\).

Every polynomial has degree \(O_\beta(N^3)\). The Chebyshev endpoint-disk lemma in scalar-endpoint-amplitude.md therefore transfers these bounds uniformly in \(\theta\) to disks of radius

\[
\rho_N=N^{-A},\qquad A>K_0+6.
\tag{22}
\]

More explicitly, for every \(|\xi|=1\),

\[
\boxed{
\sup_{|u|\leq\rho_N}
|\overline Q_{r,\mathbf q_N}(\xi(1-u))|
\leq
\begin{cases}
C_\beta N^{C_\beta}
e^{(r^2-1)P_0+\boldsymbol\beta_\perp\cdot\mathbf q_N},
&r\geq\nu N,\\
e^{(P_0/3)N^2+\boldsymbol\beta_\perp\cdot\mathbf q_N},
&r<\nu N,
\end{cases}
}
\tag{23}
\]

for all sufficiently large \(N\). The harmless \(P_0/3\) absorbs the polynomial disk cost in the low-rank bound. The case \(r=0\), where \(\overline Q_0=I_{U(1)}^{-1}\), is covered by the same coefficientwise polynomial and torus bounds.

## Rank and phase together

Fix a root \(\xi\ne\zeta\) of exact order \(d'\), and let

\[
\vartheta_\xi=\operatorname{dist}(\arg(\zeta/\xi),2\pi\mathbb Z).
\]

Finite support allows the filter to pass through the residue:

\[
\boxed{
\mathcal L_N(\mathscr R_{N,\xi})
=-\operatorname{Res}_{t=\xi}
\left[
\zeta^{K_N}t^{-K_N-1}
\left(\frac{1+\zeta/t}{2}\right)^{M_N}
C_N(t)\,dt
\right].
}
\tag{24}
\]

On \(t=\xi(1-u)\), \(|u|\leq\rho_N\leq1/2\),

\[
\left|\frac{1+\zeta/t}{2}\right|
\leq|\cos(\vartheta_\xi/2)|+3\rho_N
\leq1-\frac{\vartheta_\xi^2}{2\pi^2}+3\rho_N.
\]

Consequently

\[
\left|\frac{1+\zeta/t}{2}\right|^{M_N}
\leq
\exp\!\left[-\frac{M_N\vartheta_\xi^2}{2\pi^2}
+3M_N\rho_N\right].
\tag{25}
\]

This estimate never divides by a cosine and is uniform at the conjugate or opposite phase.

Use the actual finite rank convolution

\[
C_N(t)=
\sum_{\ell=0}^N
\frac{t^{-b_N+b_\ell}\overline Q_{N-\ell,\mathbf q_N}(t)}
{(t;t)_\ell}.
\tag{26}
\]

Only \(\ell\geq d'\) contributes at \(\xi\). Write \(\ell=kd'+a\), \(0\leq a<d'\), and \(V_a=\prod_{j=1}^a(1-\xi^j)\). The uniform pole-clearing estimate from scalar-pole-rank.md gives

\[
\sup_{|u|\leq\rho_N}
\left|\frac{u^k}{(t;t)_\ell}\right|
\leq\frac{C}{d'^{\,2k}k!\,|V_a|},
\qquad |V_a|^{-1}\leq2^{d'}.
\tag{27}
\]

The radius (22) is smaller than the uniform allowed radius there. The other scalar powers in (24) and (26) cost only \(e^{O(N^2\rho_N)}\). Cauchy's estimate for the coefficient of \(u^{k-1}\) therefore bounds the filtered \(\ell\)-term by

\[
\frac{C\rho_N^{-(k-1)}}{d'^{\,2k}k!\,|V_a|}
\exp\!\left[-cM_N\vartheta_\xi^2+O(N^2\rho_N)\right]
\sup_{|u|\leq\rho_N}
|\overline Q_{N-\ell,\mathbf q_N}(\xi(1-u))|.
\tag{28}
\]

Set

\[
\mathcal B_N=
e^{(N^2-1)P_0+\boldsymbol\beta_\perp\cdot\mathbf q_N}.
\]

For \(N-\ell\geq\nu N\), the pressure difference in (23) is

\[
-P_0\ell(2N-\ell)\leq-P_0N\ell.
\]

The full Laurent cost in (28) is at most

\[
A(k-1)\log N+O(d'+\log N)
\leq A\ell\log N+O(\ell+\log N).
\tag{29}
\]

It is absorbed by a fixed fraction of \(P_0N\ell\), uniformly in \(d'\) and \(\ell\). Summing these terms retains

\[
C_\beta N^{C_\beta}\mathcal B_N
\exp[-c_\beta Nd'-cM_N\vartheta_\xi^2].
\tag{30}
\]

For \(N-\ell<\nu N\), (23) gives a fixed \(N^2\) gap. Even the total Laurent cost is only \(O_\beta(N\log N)\), so all such terms together are bounded by \(\mathcal B_Ne^{-c_\beta N^2}\).

Distinct roots of exact orders \(d,d'\) satisfy

\[
\vartheta_\xi\geq\frac{2\pi}{dd'}.
\tag{31}
\]

Combining (7), (30), and (31) gives the high-rank suppression

\[
\exp\!\left[-a_\beta Nd'-b_{\epsilon,d}\frac{N^2}{d'^2}\right].
\]

The elementary minimization

\[
aNx+bN^2x^{-2}
\geq\frac{3}{2^{2/3}}a^{2/3}b^{1/3}N^{4/3},
\qquad x>0,
\tag{32}
\]

and the \(O(N^2)\) number of scalar roots prove

\[
\boxed{
\left|
\sum_{\xi\ne\zeta}\mathcal L_N(\mathscr R_{N,\xi})
\right|
\leq\mathcal B_N e^{-c_{\beta,\epsilon,d}N^{4/3}}.
}
\tag{33}
\]

The absolute sum obeys the same bound. In particular the conjugate maximum is suppressed; no separate pressure gap between the two conjugate saddles is assumed.

## Filtered proper component

Since \(\mathcal B_N/|A_N|\leq N^{O_\beta(1)}e^{O_{\beta,d}(N)}\), equations (10) and (33) give the actual nonzero filtered amplitude

\[
\boxed{
\mathcal L_N\bigl([t^L]R_N(t)\bigr)
=A_N\bigl[1+O_{\beta,\epsilon,d}(e^{-c_{\beta,\epsilon,d}N})\bigr].
}
\tag{34}
\]

Here the exponential constant may be reduced to absorb the polynomial factors in the selected-root error. Thus the proper rational component itself carries rate \(S_0\) in every such target window. The lower bound follows from (6), (9), and (34). Its matching upper bound follows from (28) with the filter factor omitted: the rank loss still absorbs all Laurent costs, and there are only polynomially many roots and window indices. Since \(\mathbf q_N/N^2\to(B,B,0)\), the limiting exponent is \(P_0+\boldsymbol\beta_\perp\cdot(B,B,0)=S_0\).

For the complete coefficient, the exact remaining identity is

\[
\mathcal L_N\bigl([t^L]C_N(t)\bigr)
=\mathcal L_N\bigl([t^L]H_N(t)\bigr)
+A_N(1+o(1)).
\tag{35}
\]

The coefficient sequence of the polynomial quotient \(H_N(t)\) is not a low-degree polynomial in the index \(L\). Therefore (11) does not suppress it merely because \(H_N\) has polynomial degree in \(t\). Controlling the first term of (35), or excluding its cancellation with the displayed actual amplitude, remains necessary for a lower bound on the full dressed index.
