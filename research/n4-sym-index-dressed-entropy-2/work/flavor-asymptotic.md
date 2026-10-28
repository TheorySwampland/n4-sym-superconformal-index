# Macroscopic flavor-singlet coefficient

Date: 2026-10-28. Status: analytic continuation of the recorded ordinary-core input, not independently reviewed. The universal entropy proposition remains unresolved.

The actual virtual flavor multiplicity of a rectangular partition has positive quadratic-rank growth at every sufficiently large equal-electric ordinary-core point. More precisely, for each point in the sufficiently small-temperature equal-angular family, at least one of two consecutive determinant powers has magnitude

\[
\boxed{
\bigl|m_N((k_N+q,k_N+q,k_N+q),0)\bigr|
\ge c_\beta N^{-9}
e^{(N^2-1)\widehat s_{\mathrm{dress}}(a_\beta,a_\beta,a_\beta,0)},
\qquad q\in\{0,1\},
}
\tag{1}
\]

where \(k_N\) is the nearest integer to \((N^2-1)a_\beta\). This holds at every sufficiently large integer gauge rank. The partition has determinant depth proportional to \(N^2\); this is an asymptotic statement about an actual signed flavor-singlet coefficient, not a fixed-charge example or a norm equivalence.

The proof imports the complete two-saddle expansion and complementary phase bound from the pinned old unit's [quantitative-core-coefficient.md](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), at commit `fa83ee2`, with its recorded evidence status. It does not independently re-establish that input. The new step is the exact flavor-singlet projection, whose vanishing Weyl denominator produces a degree-six Gaussian moment with a nonzero phase margin. Its additional suppression is polynomial, \(N^{-6}\), compared with the ordinary weight coefficient.

This result gives a concrete macroscopic character lower bound within an equality region already recorded by the source. It does not extend that region into the unresolved dressed benchmark or establish electric majorization for the full index.

## Imported contour input

Use \(L=N^2-1\) and the equal-angular interior point on the source's path,

\[
b=(b_e,b_e,b_e,b_p)
=\beta(2/3,2/3,2/3,1),
\qquad b_q=\beta,
\tag{2}
\]

with \(\beta>0\) sufficiently small and fixed before \(N\to\infty\). The formal maximizing phase is

\[
\theta_*=(\theta_e,\theta_e,\theta_e,\theta_p),
\qquad
\Delta=(1+2\tau)/3,
\qquad \operatorname{Im}\tau=\beta/(2\pi),
\tag{3}
\]

where \(\theta_e=2\pi\operatorname{Re}\Delta\), \(\theta_p=2\pi\operatorname{Re}\tau\), and

\[
\operatorname{Re}\tau=-\frac{\beta}{2\pi\sqrt3}+O(\beta^2).
\tag{4}
\]

Let \(F_*\) be the formal action at this phase, \(P=\operatorname{Re}F_*\), and

\[
\alpha_\beta=(a_\beta,a_\beta,a_\beta,0)=-\nabla_bP,
\qquad S_\beta=P+3b_ea_\beta
=\widehat s_{\mathrm{dress}}(\alpha_\beta).
\tag{5}
\]

The source gives, on either surviving fixed phase box,

\[
I_N(e^{-b+i\theta})=N e^{L F(\theta)}(1+r_N(\theta)),
\qquad
|r_N(\theta)|\le\varepsilon_\beta+C_\beta e^{-c_\beta N},
\tag{6}
\]

where \(\varepsilon_\beta\le C e^{-\gamma/\beta}\). Outside those boxes the complete original index has a fixed positive \(N^2\) action gap. The boxes are conjugate and the coefficient array is real. The local expansion in the first box is

\[
F(\theta_*+L^{-1/2}u)
=F_*+iL^{-1/2}\alpha_\beta\cdot u
-\frac1{2L}u^{\mathsf T}Hu+O_\beta(L^{-3/2}|u|^3),
\tag{7}
\]

where \(H\) is complex symmetric and \(\operatorname{Re}H>0\). The supplied expansion and phase gap control the full signed index, including the original \(SU(N)\) factor and all gauge configurations. The derivation below uses only the pointwise error (6), not derivatives of that error.

Flavor symmetry splits the four-dimensional phase space into the two-dimensional electric standard subspace

\[
E=\{(u_1,u_2,u_3,0):u_1+u_2+u_3=0\}
\]

and a two-dimensional trivial subspace. On \(E\), \(H=h_E I\) for a complex number \(h_E\) with positive real part; there is no mixing between the two subspaces. The source's small-temperature Hessian has

\[
\frac{\operatorname{Re}h_E}{|h_E|}=\frac{\sqrt3}{2}+O(\beta),
\qquad
\left(\frac{\det\operatorname{Re}H}{|\det H|}\right)^{1/2}
=\frac34+O(\beta).
\tag{8}
\]

The first relation follows from its electric Gaussian block, whose phase is \(\pi/6+O(\beta)\); the second is the recorded four-dimensional Gaussian phase ratio.

## Exact singlet insertion

The ordinary multiplicity \(m_N(\lambda,v)\) is defined in [flavor-character.md](flavor-character.md). For \(\lambda=(k,k,k)\), it extracts the \(SU(3)\) singlet at electric degree \(3k\). In the original four-fugacity Cauchy integral it has the Weyl insertion

\[
D(x)=\prod_{i<j}(1-x_j/x_i).
\tag{9}
\]

All scalar radii in (2) are equal. The exact index and the rectangular coefficient-extraction factor are invariant under their permutations. Averaging (9) over those permutations therefore gives the exact replacement

\[
\frac16\sum_{\sigma\in S_3}D(\sigma x)
=\frac16D(x)D(x^{-1})
=\frac16|D(x)|^2.
\tag{10}
\]

The last equality uses only \(|x_1|=|x_2|=|x_3|\), so all ratios have unit modulus. Consequently

\[
\boxed{
m_N((k,k,k),0)
=\frac{e^{3b_ek}}{(2\pi)^4}
\int_{\mathbb T^4}
\frac{|D(e^{i\theta_1},e^{i\theta_2},e^{i\theta_3})|^2}{6}
I_N(e^{-b+i\theta})
e^{-ik(\theta_1+\theta_2+\theta_3)}\,d^4\theta.
}
\tag{11}
\]

This positive flavor insertion multiplies the already evaluated signed gauge integral. It does not turn that gauge integral into a positive integral and does not remove either conjugate saddle.

At either symmetric phase, the insertion vanishes. Its first nonzero scaled term is

\[
\frac{|D(e^{i\theta})|^2}{6}
=\frac{L^{-3}}6\,\mathcal V(u)^2
\left[1+O_\beta(|u|^2/L)\right],
\qquad
\mathcal V(u)=\prod_{1\le i<j\le3}(u_i-u_j).
\tag{12}
\]

The determinant factor depends only on \(E\), which is exactly the subspace on which the Hessian is scalar.

## Nonzero Gaussian moment

The complex Gaussian with Hessian \(H\) has

\[
\boxed{
\int_{\mathbb R^4}\mathcal V(u)^2e^{-u^{\mathsf T}Hu/2}\,du
=12h_E^{-3}(2\pi)^2(\det H)^{-1/2}.
}
\tag{13}
\]

The square-root branch is the same continuous Gaussian branch as in the imported coefficient theorem. A direct check uses orthonormal coordinates

\[
y=(u_1-u_2)/\sqrt2,\qquad
z=(u_1+u_2-2u_3)/\sqrt6,
\qquad
\mathcal V^2=\tfrac12y^2(3z^2-y^2)^2.
\]

The normalized independent \(y,z\) Gaussian has variance \(h_E^{-1}\). Its sixth moment is

\[
\tfrac12(9\cdot3-6\cdot3+15)h_E^{-3}=12h_E^{-3}.
\]

The polynomial-weighted phase margin is therefore

\[
\kappa_{\mathrm{fl}}(\beta)
:=\frac{\left|\int\mathcal V^2e^{-u^{\mathsf T}Hu/2}du\right|}
{\int\mathcal V^2e^{-u^{\mathsf T}(\operatorname{Re}H)u/2}du}
=\left(\frac{\operatorname{Re}h_E}{|h_E|}\right)^3
\left(\frac{\det\operatorname{Re}H}{|\det H|}\right)^{1/2}.
\tag{14}
\]

In particular,

\[
\boxed{\kappa_{\mathrm{fl}}(\beta)=\frac{9\sqrt3}{32}+O(\beta)>0.}
\tag{15}
\]

Thus the vanishing flavor denominator does not make the leading signed Gaussian vanish. The uniform amplitude error in (6) is bounded directly by the denominator of (14), and remains a small relative error when \(\beta\) is sufficiently small.

## Two consecutive determinant powers

Let \(k_N\) be the nearest integer to \(La_\beta\), and take \(k=k_N\) or \(k_N+1\). The charge offset is bounded uniformly in rank. The complete Cauchy integral (11), (6)–(7), and (12)–(15) give

\[
\begin{aligned}
m_N((k,k,k),0)
={}&\frac{2NL^{-5}}{(2\pi)^2}
e^{3b_ek+LP}|B_\beta|\\
&\times\left[
\cos\Phi_{N,k} + O\!\left(\frac{\varepsilon_\beta}{\kappa_{\mathrm{fl}}(\beta)}\right)
+ o_\beta(1)\right],
\end{aligned}
\tag{16}
\]

where

\[
B_\beta=2h_E^{-3}(\det H)^{-1/2}\ne0,
\qquad
\Phi_{N,k}=L\operatorname{Im}F_*-3k\theta_e+\arg B_\beta.
\tag{17}
\]

The \(o_\beta(1)\) is uniform over the two choices of \(k\). Ordinary polynomial-weighted Gaussian dominated convergence proves (16): the phase-box complement retains the imported exponential gap, the insertion is uniformly bounded on the torus, and the amplitude error is controlled with (14). No expansion or convergence of \(r_N\) is assumed.

Increasing \(k\) by one changes the phase by exactly \(-3\theta_e\). Equations (3)–(4) give

\[
3\theta_e=2\pi+4\pi\operatorname{Re}\tau
=2\pi-\frac{2\beta}{\sqrt3}+O(\beta^2).
\tag{18}
\]

For every sufficiently small fixed \(\beta>0\), this is not a multiple of \(\pi\). The elementary two-cosine inequality therefore supplies

\[
\max_{q\in\{0,1\}}|\cos\Phi_{N,k_N+q}|
\ge\left(\frac{1-|\cos(3\theta_e)|}{2}\right)^{1/2}
\ge c\beta.
\tag{19}
\]

The exponentially small \(\varepsilon_\beta\) is smaller than this margin after fixing a sufficiently small temperature. Then take \(N\) sufficiently large to control the remaining \(o_\beta(1)\). Since

\[
3b_ek+LP=LS_\beta+3b_e(k-La_\beta)=LS_\beta+O_\beta(1),
\qquad NL^{-5}\asymp N^{-9},
\]

equation (16) proves (1). The successful determinant power may depend on rank; no single prescribed coefficient is asserted to avoid cancellation at every \(N\).

## Entropy consequence and limit

Ordinary highest-weight multiplicity windows are bounded above by nearby original coefficient windows through their exact six-term Weyl difference. The imported ordinary-core upper theorem therefore gives the matching entropy upper bound at \(\alpha_\beta\). Combined with (1), both local multiplicity rates there equal \(S_\beta\). The same conclusion holds even for the restricted family of rectangular partitions at spin difference exactly zero, with a small window in their determinant depth.

This supplies an extensive flavor-singlet sector with a controlled signed lower rate. Its sign can oscillate with \(N\) and determinant depth; no common-sign theorem has been used or obtained. The key noncancellation mechanism is the nonzero Vandermonde Gaussian together with the neighboring determinant power, and it survives the original all-integer-rank requirement.

The imported global two-saddle control is presently available only in the recorded small-temperature ordinary-core region. At the finite scalar-dressed benchmark there is no corresponding complete contour estimate to insert into (11). Flavor singlet projection consequently does not by itself remove the remaining global signed-assembly problem or propagate the lower rate along a dressed electric direction.

The separate [positive-sector investigation](flavor-positive-sector.md) proves that the commuting scalar chiral ring has only \(\exp[O(N\log N)]\) states through quadratic charge. Thus the flavor-singlet rate in (1) cannot be attributed to that commuting positive sector; it uses the complete signed index and its established contour asymptotic.

## Algebra check

One exact inline SymPy calculation, executed with `uv run --no-project --with sympy python -`, verified the six-permutation Laurent identity (10) and the Gaussian polynomial moment in (13) by Wick's even moments. Its output was `PASS: exact Weyl averaging identity and Vandermonde Gaussian moment 12 v^3.` There was no numerical optimization. The imported full-contour estimate was not independently rechecked.
