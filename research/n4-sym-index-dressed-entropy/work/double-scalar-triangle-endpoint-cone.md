# Triangle endpoint cone

Date: 2026-10-20. A matched hard endpoint gives a nonzero signed singularity in the complete top outgoing triangle current. With \(m\) triangles and \(m\) bare original roots, the fixed-real-Fourier integral has order \(\delta^{-2m^2}\), and the exact original-trace integral has order \(\delta^{-2m^2-1}\). The result retains the full triangle activity, all six central triangle-pair zeros, the actual coupled analytic source and all original marks. It is a finite-\(m\) theorem as \(\delta\downarrow0\), not a uniform simultaneous large-rank asymptotic. The deduction awaits independent review.

The endpoint matching requires a scalar angular detuning of size \(O(L)\), where \([-L,L]\) is the actual hard interval in this theorem. It belongs to the prescribed \(O(\beta)\) scalar neighbourhood only when \(L=O(\beta)\). The original global compact halfwidth \(L_0\) is not silently changed to satisfy this condition. Applying the result to a smaller inherited clipped interval would require its actual incidence and the contributions on its adjacent cuts. Those may cancel the endpoint singularity.

The exact packet current and kernels are [top outgoing triangle](double-scalar-outgoing-top-triangle.md). The explicit two-root coefficient, its sign, and its Fourier interpretation are [triangle hard endpoint](double-scalar-triangle-hard-endpoint.md).

## Matched full current

Fix \(m\ge1\) and a sufficiently small \(L>0\). Set

$$
a_\delta=\omega\exp\!\left(\delta-\frac{4\pi iL}{3}\right),
\qquad t=u=a_\delta,
\qquad \omega=e^{2\pi i/3},
\qquad \eta=\frac{3\delta}{2\pi}.
\tag{1}
$$

Thus \(a_0^{-3}=e^{4\pi iL}\), the ratio between the two root endpoints. The colour-confluent complete triangle activity and kernels are regular functions of the scalar parameters; (1) is their grouped continuation, not a separate residue prescription at repeated nodes.

There are \(r=2m\) original roots, \(p=2m\) positive auxiliaries and \(q=3m\) outgoing negative auxiliaries. The complete current before the original-root normalization is

$$
\mathscr Q_{2m}(V)\mathcal J_{2m,3m}(V)
=\mathcal A_\triangle(a_\delta)^m
\sum_{|I|=m}
\prod_{i<j}K_{A_i(I),A_j(I)}(v_i/v_j)
F_{I,\delta}(V).
\tag{2}
$$

Here \(A_i(I)=\{1,a_\delta,a_\delta,a_\delta^2,a_\delta^2,a_\delta^2\}\) for a triangle root and \(A_i(I)=\{1\}\) otherwise, with multiplicities retained. The five auxiliary slots at each triangle root are still physical arguments of the original source. In the minimal realization there are \(7m\) physical slots. The original-root trace still has only \(2m\) marks.

Assume the complete evaluated source is uniformly holomorphic and bounded on a neighbourhood of the compact root box for small \(\delta\), and has a limit there. For the leading coefficient require only that its actual limiting endpoint value, defined below, be nonzero. A constant source is an admissible test for the resulting analytic-source operator norm. This is not a replacement of the physical source when applying the statement to a particular physical current.

For one fixed assignment, name its triangle roots \(x_1,\ldots,x_m\) and its bare roots \(y_1,\ldots,y_m\). Put

$$
x_i=L-P_i,
\qquad y_j=-L+Q_j,
\qquad 0\le P_i,Q_j\le2L.
\tag{3}
$$

The critical corner has \(P=Q=0\). Its actual source value is

$$
f_*=\lim_{\delta\downarrow0}
F_{I,\delta}\bigl(x_i=L,\ y_j=-L\bigr).
\tag{4}
$$

For a symmetric physical source this value does not depend on the root labels in \(I\). All original collective-statistic normalizations and all remaining arguments of that source stay in (4).

## Exact endpoint density

Define the finite nonzero scalar limits

$$
\begin{aligned}
q_*&=\lim_{U\to1}\frac{Q_{a_0}(U)}{(U-1)^2},\\
t_*&=\lim_{U\to1}\frac{K_{\triangle,\triangle}(U;a_0)}{(U-1)^2},\\
b_*&=\lim_{U\to a_0^{-3}}
(Ua_0^3-1)^4K_{\triangle,1}(U;a_0),\\
A_*&=\mathcal A_\triangle(a_0).
\end{aligned}
\tag{5}
$$

All limits are nonzero for small fixed \(L>0\). In particular, \(a_0^3\ne1\). The full shifted factors in the triangle-pair kernel occur inside \(t_*\), and the two shifted factors in the activity occur inside \(A_*\). They are not discarded.

The complete density of the chosen summand in (2), including its source, has the exact form

$$
\boxed{
H_{m,\delta}(P,Q)
\frac{\Delta(P)^2\Delta(Q)^2}
{\displaystyle\prod_{i,j=1}^m(P_i+Q_j+i\eta)^4}.
}
\tag{6}
$$

The function \(H_{m,\delta}\) is uniformly bounded on the whole box in (3), has a holomorphic continuation to a fixed neighbourhood for sufficiently small \(\delta\), and converges there. Its corner value is

$$
\boxed{
h_m:=H_{m,0}(0,0)
=(2\pi)^{-2m^2-2m}
A_*^m b_*^{m^2}
(t_*q_*)^{m(m-1)/2}f_*.
}
\tag{7}
$$

To see (6), the only triangle–bare central denominator is

$$
Ua_\delta^3-1
=e^{3\delta-2\pi i(P_i+Q_j)}-1.
\tag{8}
$$

It is \(-2\pi i(P_i+Q_j+i\eta)\) times a nonvanishing analytic factor on this small box. The four cubic denominators coincide at equal colour. Triangle–triangle and bare–bare equality zeros give the two Vandermonde squares. All their other factors, including the shifted triangle zeros, remain in \(H_{m,\delta}\). Those shifted zeros can vanish elsewhere in the box; only their corner value is asserted to be nonzero. The off-phase denominators stay separated when \(L\) is small.

Equation (6) is consequently an identity for the entire assigned-packet box, rather than a replacement of that box by a selected local sector. The full kernel has no other return pole inside this small box. The factors \((-2\pi i)^2\) from the two equality-zero sets and \((-2\pi i)^4\) from each return denominator give exactly (7).

## Nonzero signed cone constant

Let

$$
\begin{aligned}
B_m&=\int_{\mathbb R_+^{2m}}
\frac{\Delta(p)^2\Delta(q)^2}
{\prod_{i,j}(1+p_i+q_j)^4}\,dp\,dq,\\
B_m^{\rm tr}&=\int_{\mathcal C_m}
\frac{\Delta(p)^2\Delta(q)^2}
{\prod_{i,j}(1+p_i+q_j)^4}\,dH_{2m-1}(p,q),\\
\mathcal C_m&=\{p,q\ge0:\ \sum_i p_i=\sum_jq_j\}.
\end{aligned}
\tag{9}
$$

Both constants are finite and strictly positive. A direct bound is

$$
\frac{\Delta(p)^2\Delta(q)^2}
{\prod_{i,j}(1+p_i+q_j)^4}
\le
\prod_i(1+p_i)^{-2}\prod_j(1+q_j)^{-2}.
\tag{10}
$$

Indeed, \(|p_i-p_j|\le(1+p_i)(1+p_j)\), and
\((1+p_i+q_j)^2\ge(1+p_i)(1+q_j)\). Thus \(B_m\le1\). On the trace cone, eliminate \(q_m\); the induced measure is \(\sqrt{2m}\) times the remaining coordinate measure, so \(B_m^{\rm tr}\le\sqrt{2m}\). Positivity follows from any open set of pairwise distinct positive coordinates, subject to the trace equation when applicable.

The corresponding complex integrals have exact phases:

$$
\boxed{
\begin{aligned}
\int_{\mathbb R_+^{2m}}
\frac{\Delta(p)^2\Delta(q)^2}
{\prod_{i,j}(p_i+q_j+i)^4}\,dp\,dq
&=(-1)^m B_m,\\
\int_{\mathcal C_m}
\frac{\Delta(p)^2\Delta(q)^2}
{\prod_{i,j}(p_i+q_j+i)^4}\,dH_{2m-1}
&=i^{2m^2-1}B_m^{\rm tr}.
\end{aligned}
}
\tag{11}
$$

For a proof, separate a common positive radial coordinate from the compact cone section. For interior section points every denominator has the form \(c\tau+i\), with \(c>0\). Its pole is in the lower half-plane, so rotate \(\tau\) to \(i\tau\) through the upper quadrant. The radial numerator degree, including the measure, is \(2m^2-1\) in the full orthant and \(2m^2-2\) on the trace cone. The resulting phases are \(i^{2m^2}=(-1)^m\) and \(i^{2m^2-1}\); the denominator contributes \(i^{4m^2}=1\). The arc at infinity vanishes. The section boundary has measure zero, and absolute convergence permits integration over the section.

For that last step,

$$
|s+i|\ge(1+s)/\sqrt2,\qquad s\ge0,
\tag{12}
$$

bounds the absolute complex integrand by \(4^{m^2}\) times the integrable positive density in (9). This proves nonvanishing of the signed cone integral, not just its absolute size or formal homogeneous degree.

One can also choose coordinates near \(p_i=q_i=i/(m+1)\), with intervals of width \(c/m^2\), and eliminate the last coordinate on the trace cone. The factorial Vandermonde product gives

$$
B_m,\ B_m^{\rm tr}\ge e^{-C m^2}
\tag{13}
$$

for one absolute constant \(C\). This elementary lower bound concerns the cone constants only. It is not a uniform error estimate for the finite-\(\delta\) physical asymptotic.

## Full-box and trace asymptotic

Let \(J_{m,\lambda}(\delta)\) be the integral of the single chosen summand over the full original cube, with its original real Fourier multiplier

$$
\exp\!\left(2\pi i\lambda\left[\sum_i x_i+\sum_jy_j\right]\right)
=
\exp\!\left(2\pi i\lambda\left[\sum_jQ_j-\sum_iP_i\right]\right).
\tag{14}
$$

For every fixed real \(\lambda\), scaling \(P=\eta p\), \(Q=\eta q\) in (6) and using dominated convergence gives

$$
\boxed{
J_{m,\lambda}(\delta)
=h_m(-1)^m B_m\,\eta^{-2m^2}
+o\!\left(\eta^{-2m^2}\right).
}
\tag{15}
$$

The Fourier phase tends to one under this scaling. It has not been omitted, altered or assigned to an auxiliary coordinate. The expansion is not asserted uniform in \(\lambda\), and its leading term must not be integrated termwise over the entire Fourier line.

The actual original trace is

$$
\sum_i x_i+\sum_jy_j=0
\quad\Longleftrightarrow\quad
\sum_iP_i=\sum_jQ_j.
\tag{16}
$$

It uses one mark per original root, including a triangle anchor. The five auxiliary slots of that triangle do not change its coefficient in (16). With the actual Hausdorff measure on this trace, the single-assignment integral satisfies

$$
\boxed{
J_m^{\rm tr}(\delta)
=h_m i^{2m^2-1}B_m^{\rm tr}\,
\eta^{-(2m^2+1)}
+o\!\left(\eta^{-(2m^2+1)}\right).
}
\tag{17}
$$

The additional inverse power compared with (15) is the exact loss of one scaling dimension on the trace slice. It is not an estimate obtained by exchanging the Fourier limit with its integral.

For completeness, the domination used in (15)–(17) is global after scaling. The bounded regular factor in (6) is multiplied by the integrable kernel controlled in (10)–(12), while the scaled boxes increase to the full orthant or trace cone. This proves the displayed asymptotics for each fixed \(m,L\) and supplied source, without discarding any other part of the original interval.

If the physical source is symmetric in its original root labels and auxiliary evaluations, every root-subset assignment in (2) has the same integral by a permutation of original coordinates. There are \(\binom{2m}{m}\) assignments. They therefore add exactly. The complete top-current versions of (15) and (17) have this binomial multiplier, rather than a cancellation between the opposite hard corners.

The original normalization \(\sqrt{2m}\,c^N/[(2m)!\,\mathcal A_{\rm ab}]\), or the precise inherited common coefficient multiplying this outgoing block, is retained outside these formulas. None is changed by the cone analysis. At \(m=1\), (9) gives \(B_1=1/6\) and \(B_1^{\rm tr}=\sqrt2/6\), reproducing the explicit two-root formulas in the companion note.

## Consequence and limit

When \(f_*\ne0\), (7) and (11) show that both leading coefficients are nonzero. A bound for this class of analytic-source hard-endpoint operators with regulator exponent \(C m\), where \(C\) is independent of \(m\), cannot hold uniformly as \(\delta\downarrow0\): choose a fixed \(m\) with \(2m^2>Cm\), and use (15). Arbitrary finite factors depending on \(m,L\) cannot remove that exponent mismatch. The trace operator has the still stronger exponent in (17).

This obstruction is already source preserving. For any particular physical source satisfying the stated analytic limit hypothesis, the coefficient is its actual endpoint value \(f_*\). If that value vanishes, the displayed leading term vanishes and its order must be determined from that source's endpoint jet. No nonzero lower bound for the collective filter is assumed.

The scope is deliberately finite. The error term has not been controlled uniformly for \(m\to\infty\) with \(\delta\asymp N^{-2}\), and the minimal packet realization has \(N=7m\), \(D=5m\). The theorem does not establish a sparse-deficit large-rank counterexample or a nonzero contribution to the final full index. Its immediate implication is that one-sided cubic return poles, even with every triangle zero retained, do not by themselves give a uniform linear-gap norm for a matched hard-endpoint current.

Finally, for the physical small-temperature question, matching requires \(L=O(\beta)\). A fixed global interval of halfwidth \(L_0\) cannot be replaced by such an interval without changing the current. If an actual clipped sector supplies the matching endpoints, its boundary incidence and neighbouring sectors must be assembled before inferring a singularity of the completed physical current. The present full-interval theorem identifies exactly what that completion would have to cancel.
