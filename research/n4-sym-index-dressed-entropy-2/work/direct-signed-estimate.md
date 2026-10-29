# Direct signed estimate admission test

Date: 2026-10-28. Status: the proposed facet perturbation estimate is **not admitted**. An explicit fixed interior family has a square-root gravitational lower rate, but the proposed original signed \(O(\delta\log(1/\delta))\) upper bound is unproved. The normalized one-box Macdonald insertion already has an exponential \(1/\beta\) floor at independent complex phases. This closes the attempted improvement by a polynomial worst-case insertion norm; it does not estimate the complete signed thermal sum. The new derivation awaits independent review.

## Proposed comparison

Let \(s_+\) denote the original four-charge local upper entropy, with the all-integer rank limit preceding the shrinking-window limit. The candidate estimate was

\[
s_+(2,3,\delta,3)
\leq C\delta\log(1/\delta),\qquad 0<\delta<\delta_0,
\tag{1}
\]

with constants independent of \(\delta\). The charge \(\delta\) would be fixed before either original limit. Equation (1) is a target, not a result.

The existing [normalized Pieri estimate](../../n4-sym-index-dressed-entropy/work/normalized-pieri.md) gives only

\[
s_+(2,3,\delta,3)
\leq2\pi\sqrt{2\delta}
+O\!\left(\delta\log(1/\delta)\right).
\tag{2}
\]

The positive-real [Macdonald cycle comparison](../../n4-sym-index-dressed-entropy/work/macdonald-cycle.md) already has a partially resummed bound of the scale sought in (1). It takes an absolute value after summing two independent charge directions and therefore does not imply (1). The test below retains independent complex Macdonald phases and includes the exact hook normalization.

## Fixed interior gravity witness

For \(0<\delta<1\), define

\[
\alpha(\delta)=(2,3,\delta,3),\qquad
b(\delta)=\left(
1,1,\frac\delta4,
\frac{80+30\delta+3\delta^2}{40+8\delta},
\frac\delta4\right).
\]

Every component of \(b\) is positive. Direct substitution in the fixed sheet equation gives

\[
A(b)=\frac{\delta(16+3\delta)}{16(5+\delta)}>0,
\qquad
P(b)=\left(\frac52+\frac\delta4\right)A(b)>0.
\]

Thus \(b\in B\). The dressing vector

\[
r=\left(
1-\frac\delta4,
2-\frac\delta4,
\frac\delta2,
1-\frac{\delta(\delta+4)}{8(\delta+5)},
0\right)
\]

satisfies \(r\geq0\) and \(\pi(b+r)=\alpha(\delta)\). Its first four entries are strictly positive. Their four projection directions form a basis of \(\mathbb R^4\), so a neighborhood of \(\alpha(\delta)\) lies in \(\pi(B+\mathbb R_{\geq0}^5)\). In particular \(\alpha(\delta)\in\mathscr D\), and

\[
\boxed{
\widehat s_{\rm dress}(\alpha(\delta))
\geq2\pi\sqrt{\frac{\delta(16+3\delta)}{16(5+\delta)}}
=\frac{2\pi}{\sqrt5}\sqrt\delta+O(\delta^{3/2}).}
\tag{3}
\]

Consequently (1), if proved for the original coefficients, would contradict the fixed comparison for every sufficiently small fixed positive \(\delta\).

## Normalized insertion floor

Use the exact [Macdonald insertion formula](../../n4-sym-index-dressed-entropy/work/slab.md#macdonald-insertion), with \(P_\nu(X;v,t)\), \(Q_\nu=b_\nu P_\nu\), and

\[
p_1P_\nu=\sum_\kappa a_{1,\nu}^{\kappa}P_\kappa.
\]

For an integer \(L\geq1\), take

\[
\nu=(L,L-1,\ldots,1),\qquad
\kappa=(L,L-1,\ldots,1,1).
\]

The coefficient adds a single box in row \(L+1\). In the exact Pieri product every earlier row has row gap equal to row distance. Hence

\[
a_{1,\nu}^{\kappa}
=\prod_{d=1}^L
\frac{(1-v^dt^{d-1})(1-v^{d-1}t^{d+1})}
{(1-v^dt^d)(1-v^{d-1}t^d)}.
\tag{4}
\]

Set

\[
\rho=e^{-\beta},\qquad t=i\rho,\qquad v=-i\rho,
\qquad\beta>0.
\]

Both Macdonald parameters remain strictly inside their disks, with independent phases. Each factor in (4) is

\[
\frac{1+i\rho^{2d-1}}{1-i\rho^{2d-1}}
\frac{1+\rho^{2d}}{1-\rho^{2d}},
\]

so

\[
\left|a_{1,\nu}^{\kappa}\right|
=\prod_{d=1}^L\coth(\beta d).
\tag{5}
\]

The hook quotient is essential here. Use the exact hook product

\[
b_\nu=\prod_{s\in\nu}
\frac{1-v^{a_\nu(s)}t^{l_\nu(s)+1}}
{1-v^{a_\nu(s)+1}t^{l_\nu(s)}}.
\]

Only the first-column hooks and the new box change. The old first-column box indexed by \(d\) has arm and leg \(d-1\). Its old hook factor has modulus one, whereas its new factor, whose leg has increased to \(d\), has modulus \(\coth(\beta d)\). The new box also has a modulus-one hook factor. Therefore

\[
\left|\frac{b_\nu}{b_\kappa}\right|
=\prod_{d=1}^L\coth(\beta d)^{-1}.
\tag{6}
\]

Combining (5) and (6) evaluates the actual normalized algebraic-square term:

\[
\boxed{
\left|\left(a_{1,\nu}^{\kappa}\right)^2
\frac{b_\nu}{b_\kappa}\right|
=\prod_{d=1}^L\coth(\beta d).}
\tag{7}
\]

This is not a bound obtained by omitting the hook ratio. In the absolute coefficient norm at radii \(T=V=e^{-\beta}\), evaluation inside the corresponding closed torus gives the additional exact inequality

\[
\left\|\left(a_{1,\nu}^{\kappa}\right)^2
\frac{b_\nu}{b_\kappa}\right\|_{T,V}
\geq\prod_{d=1}^L\coth(\beta d).
\tag{8}
\]

Take \(L=\lceil\beta^{-2}\rceil\). Since \(\log\coth x\) is positive, decreasing, integrable at zero, and exponentially decaying at infinity, a monotone Riemann-sum comparison gives

\[
\lim_{\beta\downarrow0}
\beta\sum_{d=1}^{\lceil\beta^{-2}\rceil}
\log\coth(\beta d)
=\int_0^\infty\log\coth x\,dx
=\frac{\pi^2}{8}.
\tag{9}
\]

The last value follows by integrating

\[
\log\coth x
=2\sum_{n\geq0}\frac{e^{-2(2n+1)x}}{2n+1}.
\]

Thus the normalized squared entry has growth

\[
\exp\!\left[\frac{\pi^2}{8\beta}
+o(\beta^{-1})\right].
\tag{10}
\]

Equivalently, the corresponding entry of the matrix normalized by the square root of the hook ratio has logarithmic floor \(\pi^2/(16\beta)+o(\beta^{-1})\).

The finite-rank norm factor does not remove this test. For fixed \(\nu,\kappa\), the exact factor

\[
R_{N,\kappa}
=\prod_{i=1}^{\ell(\kappa)}
\frac{(t^{N-i+1};v)_{\kappa_i}}
{(t^{N-i}v;v)_{\kappa_i}}
\]

tends to one as \(N\to\infty\). One may, for example, choose \(N=\lceil\beta^{-3}\rceil\) in the diagnostic above; then \(\log|R_{N,\kappa}|=o(\beta^{-1})\), by bounding each factor with its geometrically small monomial and using \(N-L\gg\beta^{-1}\). This choice of \(N\) is only an operator-norm diagnostic, not a replacement of the original fixed-charge rank limit.

## Scope and stopping decision

Equation (10) disproves a polynomial-in-\(1/\beta\), uniform worst-case one-box insertion bound in either of the stated entrywise norms. The selective source check found upper \(1/\beta\) constants in the existing normalized Pieri argument, but not the explicit normalized lower witness (7)–(10).

This result does not give a lower bound for the complete thermal sum: other partition terms have complex signs, the algebraic square is not a Hermitian square, and their cancellation remains present. It also does not exclude an estimate with a very large rank-independent prefactor, a summation that controls correlated paths before taking a norm, or an estimate of the complete original signed coefficient. No bound of the form (1) follows, and no new upper ceiling or original counterexample is established.

The attempted polynomial per-insertion upgrade is stopped here. Further work on the same signed thermal sum would require a new quantitative cancellation estimate; another exact representation would not change this admission decision.
