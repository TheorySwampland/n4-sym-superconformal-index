# Sharp slab normalized norm floor

Date: 2026-10-28. Status: a new anisotropic, centrally placed one-box insertion gives a larger lower constant than the earlier bottom-corner witness. It obstructs the proposed sharp constant in the uniform degree-block Pieri norm transfer. It is not a lower bound for the complete signed thermal sum or the original index coefficients. This derivation awaits independent review.

## Exact central corner

Use the exact Macdonald insertion and hook conventions of the [slab estimate](../../n4-sym-index-dressed-entropy/work/slab.md#macdonald-insertion). Write

\[
p_1P_\nu=\sum_\kappa a_{1,\nu}^{\kappa}P_\kappa,
\qquad
b_\nu=\prod_{s\in\nu}
\frac{1-v^{a_\nu(s)}t^{l_\nu(s)+1}}
{1-v^{a_\nu(s)+1}t^{l_\nu(s)}}.
\]

For \(L\geq1\), take

\[
\nu=(2L,2L-1,\ldots,1),\qquad
j=L+1,\qquad
\kappa=\nu+e_j.
\]

The added box is at row \(L+1\), column \(L+1\). There are \(L\) old boxes above it in its column and \(L\) old boxes to its left in its row. Define

\[
\begin{aligned}
A_d&=1-v^dt^{d-1},&
B_d&=1-v^{d-1}t^{d+1},&
C_d&=1-(tv)^d,\\
D_d&=1-v^{d-1}t^d,&
E_d&=1-v^{d+1}t^{d-1},&
\chi_1&=\frac{1-v}{1-t}.
\end{aligned}
\]

The one-box Pieri coefficient is

\[
a:=a_{1,\nu}^{\kappa}
=\prod_{d=1}^{L}\frac{A_dB_d}{C_dD_d}.
\tag{1}
\]

For an old box above the new one, both its old arm and old leg are \(d-1\). Its leg increases to \(d\). The corresponding old/new hook ratio is \(C_dD_d/(A_dB_d)\). These column changes contribute \(a^{-1}\) to \(b_\nu/b_\kappa\).

For an old box to the left, both its old arm and old leg are \(d-1\). Its arm increases to \(d\). The corresponding old/new hook ratio is \(D_dE_d/(A_dC_d)\). Finally the reciprocal of the new box's hook factor is \(\chi_1\). Thus the complete hook quotient is

\[
\frac{b_\nu}{b_\kappa}
=\chi_1\,a^{-1}
\prod_{d=1}^{L}\frac{D_dE_d}{A_dC_d}.
\tag{2}
\]

Combining (1) and (2), before taking any modulus, gives

\[
\boxed{
\left(a_{1,\nu}^{\kappa}\right)^2\frac{b_\nu}{b_\kappa}
=\chi_1\prod_{d=1}^{L}\frac{B_dE_d}{C_d^2}.}
\tag{3}
\]

Both the changed row and changed column are essential. The earlier bottom-corner example had only the column contribution.

## Anisotropic constant

Let

\[
t=i e^{-\beta},\qquad v=-i e^{-\eta},\qquad
\beta,\eta>0,\qquad h:=\beta+\eta\downarrow0.
\]

Set \(\xi=\beta-\eta\) and \(L=\lceil h^{-2}\rceil\). These are lawful points of the two independent complex parameter disks. No restriction on the ratio \(\eta/\beta\) is needed; in particular the bound includes the slab regime \(\eta\asymp\beta^2\).

At this point,

\[
\left|\left(a_{1,\nu}^{\kappa}\right)^2
\frac{b_\nu}{b_\kappa}\right|
=|\chi_1|
\prod_{d=1}^{L}
\frac{(1+e^{-hd-\xi})(1+e^{-hd+\xi})}
{(1-e^{-hd})^2}.
\tag{4}
\]

The prefactor satisfies \(\log|\chi_1|=O(1)\). The mean-value inequality for \(\log(1+e^{-x})\) gives

\[
\sum_{d=1}^{L}
\left|
\log(1+e^{-hd-\xi})+\log(1+e^{-hd+\xi})
-2\log(1+e^{-hd})
\right|
\leq
\frac{2|\xi|e^{|\xi|}}{e^h-1}
=O(1).
\tag{5}
\]

The last bound is uniform in the aspect ratio because \(|\xi|\leq h\). Consequently the logarithm of (4) equals

\[
2\sum_{d=1}^{L}\log\coth(hd/2)+O(1).
\]

The positive decreasing summand has an integrable logarithmic singularity at zero and exponential decay at infinity. Integral comparison, together with \(hL\to\infty\), gives

\[
2\sum_{d=1}^{L}\log\coth(hd/2)
=\frac1h\int_0^\infty2\log\coth(x/2)\,dx
+O(\log(1/h))
=\frac{\pi^2}{2h}+O(\log(1/h)).
\tag{6}
\]

It follows that

\[
\boxed{
\log\left|
\left(a_{1,\nu}^{\kappa}\right)^2\frac{b_\nu}{b_\kappa}
\right|
=\frac{\pi^2}{2(\beta+\eta)}
+O(\log(1/h)),
\qquad
\lim_{h\downarrow0}h
\log\left|
\left(a_{1,\nu}^{\kappa}\right)^2\frac{b_\nu}{b_\kappa}
\right|
=\frac{\pi^2}{2}.}
\tag{7}
\]

The coefficient/Wiener norm at radii \(T=e^{-\beta}\), \(V=e^{-\eta}\) is at least this pointwise modulus. Thus (7) is also a lower bound for the actual complete normalized one-box entry in that norm.

The unnormalized coefficient in (1) has

\[
\log|a|=\frac{\pi^2}{4(\beta+\eta)}
+O(\log(1/h)).
\tag{8}
\]

Indeed its modulus is the product of

\[
\frac{\sqrt{1+e^{-2hd+2\beta}}}
{\sqrt{1+e^{-2hd+2\eta}}}
\frac{1+e^{-hd-\xi}}{1-e^{-hd}},
\]

whose first factor changes the total logarithm by \(O(1)\); the remaining sum has integral \(\int_0^\infty\log\coth(x/2)\,dx=\pi^2/4\).

## Finite rank factor

The exact finite-rank insertion contains

\[
R_{N,\kappa}
=\prod_{i=1}^{\ell(\kappa)}
\frac{(t^{N-i+1};v)_{\kappa_i}}
{(t^{N-i}v;v)_{\kappa_i}}.
\]

Pad the rank to \(N=\lceil h^{-3}/\beta\rceil\). Here \(\ell(\kappa)=2L\), \(|\kappa|=L(2L+1)+1=O(h^{-4})\), and every monomial entering a numerator or denominator has modulus at most

\[
\exp[-\beta(N-2L)].
\]

Since \(\beta(N-2L)\geq h^{-3}-2h^{-1}-2h\), the elementary logarithm bound therefore gives

\[
\left|\log|R_{N,\kappa}|\right|
\leq4|\kappa|e^{-\beta(N-2L)}
=o(h^{-1}).
\tag{9}
\]

Thus retaining \(R_{N,\kappa}\) does not change (7). The common finite-rank prefactor is separate from the normalized entry and remains a rank-independent prefactor in the existing transfer. The diagnostic rank padding is not a change to the original order of rank and charge-window limits.

## Transfer limitation

The old [normalized Pieri estimate](../../n4-sym-index-dressed-entropy/work/normalized-pieri.md) uses the precise [degree-block estimate](../../n4-sym-index-dressed-entropy/work/corner-insertion.md#increasing-mode-order)

\[
\|\mathsf A_m^{(d)}\|_{2\to2}
\leq K^m\sqrt{d+m+1},
\qquad
(\mathsf A_m^{(d)})_{\kappa\nu}
=\|[P_\kappa](p_mP_\nu)\|_{T,V},
\tag{10}
\]

and then uses \(Q=e^\zeta K^2\), with arbitrary fixed \(\zeta>0\), in the complete thermal tube. The bound in (10) has no rank-dependent prefactor. Here \(d=|\nu|=L(2L+1)=O(h^{-4})\); an operator norm bounds each matrix entry. Thus (8) forces

\[
\log K\geq\frac{\pi^2}{4h}-O(\log(1/h)),
\qquad
\boxed{\log Q\geq\frac{\pi^2}{2h}-O(\log(1/h)).}
\tag{11}
\]

The normalized entry (7) gives the same floor for a version of (10) that first incorporates the exact hook normalization. All constants in these lower estimates are uniform in the aspect ratio. In the attempted regime \(\eta=o(\beta)\), (11) exceeds the proposed \(\pi^2/4\) coefficient of \(1/\beta\) in \(\log Q\).

At the target \((2,3,\delta,3)\), the direct torus cost includes \(2\beta+3\eta+\delta\log Q\). The second electric radius has a nonnegative additional cost. For any fixed sufficiently small \(h_0>0\), \(2\beta+3\eta\geq2h\) gives

\[
\inf_{\substack{\beta,\eta>0\\\beta+\eta<h_0}}\left(
2\beta+3\eta+\frac{\pi^2\delta}{2(\beta+\eta)}
-O(\delta\log(1/(\beta+\eta)))\right)
\geq2\pi\sqrt{\delta}
-O(\delta\log(1/\delta)).
\tag{12}
\]

For the leading term this is the exact minimization \(\inf_{h>0}(2h+\pi^2\delta/(2h))=2\pi\sqrt\delta\). The logarithmic error changes it only by the displayed order: outside a fixed multiple of \(h\asymp\sqrt\delta\), the positive \(h+\delta/h\) excess dominates that error. The empty-partition one-box coefficient equals one, so (10) also gives \(K\geq1/\sqrt2\) and \(Q\geq e^\zeta/2\). Consequently \(h\geq h_0\) has cost at least \(2h_0-O(\delta)\), which cannot improve the vanishing leading cost. Thus varying both tangential radii cannot restore the requested \(\pi\sqrt{2\delta}\) coefficient within this degree-block transfer.

Equation (12) is a lower obstruction for this upper-bound estimator. It is not a lower bound for the original coefficient entropy. An isolated insertion can be absorbed by a very large parameter-dependent thermal prefactor if a different theorem estimates the complete signed thermal sum directly. Equations (7)–(12) do not rule out such a theorem. They do rule out the proposed sharp constant through the stated uniform degree-block Pieri norm transfer, so that specific improvement is stopped without extending the unknown thermal sum into another representation.
