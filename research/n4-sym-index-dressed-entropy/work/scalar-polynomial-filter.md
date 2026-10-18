# Local polynomial obstruction

Date: 2026-10-18. The new endpoint and retained-residue theorems do not make the scalar polynomial part negligible under a filter supported on a local charge window. A correction built from the **actual complete selected-root sequence** can cancel that sequence on the entire window. It preserves every scalar principal part, the selected retained-rank amplitude, and the first $\lfloor N/d\rfloor$ root jets of the rank-$N$ interaction polynomial. Its inward size is smaller than every fixed exponential rank-error allowance, and its global norm fits the sharp rank-pressure bound at sufficiently high density. This is an obstruction to a deduction from the stated estimates, not a counterexample to the fixed physical index.

## Completion of a local block

Fix the onset, selected root $\zeta$, order $d$, and transverse label $\mathbf q_N$ of [scalar-retained-residue.md, equations (34)–(37)](scalar-retained-residue.md). Write

$$
R_L=\mathscr R_{N,\zeta}(L,\mathbf q_N),\qquad
W=\{L_0,\ldots,L_0+M-1\},\qquad L_0\ge0,
$$

where $L_{\max}=L_0+M-1=O(N^2)$ and $M\le2\varepsilon N^2+O(1)$. Let

$$
D_N(t)=(t;t)_N,\qquad
f(t)=-\sum_{j=0}^{M-1}R_{L_0+j}t^j,\qquad
C(t)=T_{<M}\!\left(\frac{f(t)}{D_N(t)}\right),
\tag{1}
$$

where $T_{<M}$ retains degrees below $M$. Define

$$
A(t)=t^{L_0}D_N(t)C(t),\qquad
B(t)=\frac{A(t)}{1-t}
=t^{L_0}\prod_{j=2}^N(1-t^j)C(t).
\tag{2}
$$

These are polynomials. Since $D_N(0)=1$, their defining truncation gives

$$
\boxed{[t^L]A=-R_L\quad(L\in W).}
\tag{3}
$$

Moreover, $A$ vanishes at every scalar root to its full multiplicity in $D_N$. The construction works for any prescribed block $f$, not only for the leading exponential approximation to $R_L$.

## Exact rank and abelian normalization

Use $b_N=N(N-1)/2$ and $\overline Q_N=I_{U(1)}^{-1}Q_N$. A perturbation

$$
\Delta\overline Q_N
=t^{b_N}A(t)\,\mathbf z^{\mathbf q_N},
\qquad
\Delta\overline Q_r=0\quad(r<N),
\tag{4}
$$

has, by the exact finite rank convolution,

$$
\Delta I_{SU(N)}
=A(t)\,\mathbf z^{\mathbf q_N}.
\tag{5}
$$

Thus it changes no scalar principal part at rank $N$, while (3) cancels the complete selected-root contribution throughout $W$. The coefficients and endpoint amplitude at rank $N-d$ are unchanged.

This prescription also respects polynomiality of the original $U(N)$ quotient. Write $I_{U(1)}=(1-t)^{-1}e^{R_1}$. Lift (4) by

$$
\Delta Q_N
=t^{b_N}e^{R_1}B(t)\,\mathbf z^{\mathbf q_N}.
\tag{6}
$$

Each transverse grading-$h$ coefficient of $e^{R_1}$ is a polynomial of degree at most $2h$. For $h>0$, this follows directly from $Q_{1,\mathbf q}=I_{U(1),\mathbf q}$ and $\deg Q_{1,\mathbf q}\le2h-1$; multiply by $1-t$. The grading-zero coefficient is one. In particular,

$$
\deg\Delta\overline Q_{N,\mathbf q_N}
\le N^2+L_{\max},\qquad
\deg\Delta Q_{N,\mathbf q_N}
\le N^2+L_{\max}-1.
\tag{7}
$$

An additional transverse grading $h$ in (6) adds at most $2h$ to the degree. These bounds lie below the established degree allowance at $H(\mathbf q_N)=\Theta(N^2)$. They also leave the actual $O(N^3)$ highest-degree term unchanged. The corresponding $J_N$ is changed through the exact identity $\Xi=\Xi_0Q$; it is not held fixed while changing $Q_N$.

## Quantitative invisibility of the correction

Put $R_{\max}=\max_{L\in W}|R_L|$. The coefficients of $D_N^{-1}$ are restricted partition numbers, bounded by $p(j)\le\exp(\pi\sqrt{2j/3})$. The elementary derivation is in [scalar-pole-observation.md](scalar-pole-observation.md). Consequently

$$
\|C\|_1\le M^2R_{\max}p(M-1),\qquad
\|A\|_1\le2^NM^2R_{\max}p(M-1).
\tag{8}
$$

If $M/N^2\to\alpha$, this is

$$
\log\frac{\|A\|_1}{R_{\max}}
\le\left(\log2+\pi\sqrt{\frac{2\alpha}{3}}\right)N+o(N).
\tag{9}
$$

The selected-root theorem and endpoint upper bound give

$$
R_{\max}\le N^{O_\beta(1)}
\exp\!\left[((N-d)^2-1)P_0+
\boldsymbol\beta_\perp\cdot\mathbf q_N\right].
\tag{10}
$$

The transverse monomial cancels the last term on the chosen transverse torus. Thus the perturbation remains exponentially below the rank-$N$ sharp upper bound provided

$$
2dP_0>\log2+\pi\sqrt{\frac{2\alpha}{3}}.
\tag{11}
$$

This condition holds at sufficiently large integer onsets, and for the stated window it suffices to replace the last term by $\pi\sqrt{4\varepsilon/3}$. The fixed abelian factors in (6) are bounded near $\zeta$ and add no rank-dependent exponential cost.

On the actual inward interval, the bound is much smaller. Let $m=\lfloor N/d\rfloor$ and $t=\zeta(1-\delta)$, with $\delta\le N^{-K}$ and $K>2$. Each resonant factor has modulus at most $N\delta$, while every other factor has modulus at most 2. Hence

$$
\left|\prod_{j=2}^N(1-t^j)\right|
\le2^{N-1}(N\delta)^m,
$$

and (8) implies

$$
\boxed{
|B(\zeta(1-\delta))|
\le R_{\max}
\exp\!\left[-\frac{K-1}{d}N\log N+O_{\beta,\varepsilon}(N)\right].
}
\tag{12}
$$

The same estimate holds for $A$, up to a fixed factor. It fits every fixed inward allowance $e^{-c_\beta N}$ relative to the rank-$N$ pressure scale; no identification of the unspecified constant $c_\beta$ is needed.

At $\zeta$, $A$ and $B$ have a zero of order $m$. Thus all Taylor coefficients of (4) and (6) through order $m-1$ vanish, including after transverse extraction. These root jets are preserved exactly. Higher jets have at most the allowed $N^{O(k)}$ cost: the correction has degree $O(N^2)$ in the relevant charge range and the coefficient norm (8). The same argument preserves all scalar-root jets through the respective denominator multiplicities, with the usual one-factor adjustment at $t=1$ for (6).

## Local filter

For any weights supported on $W$,

$$
\mathcal L_w(a)=\sum_{L\in W}w_La_L,
\qquad
\mathcal L_w([t^\bullet]A)=-\mathcal L_w(R).
\tag{13}
$$

The cancellation holds for every supported filter simultaneously. More generally, (1)–(3) show that restricting polynomial multiples of $D_N$ to the coefficient block $W$ is surjective. Therefore a local linear filter annihilating all such analytic corrections must have every weight equal to zero. Smooth weights and finite differences do not change this conclusion. Polynomial degree in the generating variable $t$ imposes no low-degree polynomial dependence of its coefficients on the charge $L$.

The obstruction is quantitatively at the relevant scale: (8)–(12) place a correction that cancels the actual selected-root signal inside the available rank-pressure and inward error bounds. Merely knowing that the remaining factor is polynomial, or knowing its endpoint value and the tested jets, cannot show that its filtered contribution is smaller than that signal.

## Compatible rank family and scope

The selected labels can be used at all sufficiently large ranks without changing the already proved source coefficients. Let

$$
\eta_r=((r^2-1)B,(r^2-1)B,0),
$$

and make (4) at rank $n$ only at label $\eta_{n-d}$. The map $r\mapsto\eta_r$ is injective. In the $SU$ rank convolution, every lower-rank perturbation has a different transverse label from $\eta_{n-d}$. Thus the only change at rank $n$ and that label is the analytic polynomial $A_n$, so every scalar residue on the selected slice remains unchanged. Conversely, the only perturbation carrying the source label $\eta_r$ starts at rank $r+d>r$. Both $\overline Q_{r,\eta_r}$ and $t^{b_r}I_{SU(r),\eta_r}$ therefore remain exactly unchanged. The lift (6) supplies polynomial original quotients, and the same rank-convolution estimates control the remaining rank norms after allowing the unspecified constants to weaken.

This construction addresses the extracted scalar interface: rank-sensitive inward comparison, sharp rank-pressure upper bounds, nonzero retained endpoint amplitude, polynomial degree, and polynomial jet bounds. It need not preserve every earlier matrix-integral identity or the full off-saddle phase gap. It also does not assert that all other-root contributions vanish. The complete proper rational part may already have a nonzero local filtered coefficient; the separate issue is whether the actual analytic polynomial part cancels that coefficient. A bound or identity controlling that polynomial contribution remains necessary.
