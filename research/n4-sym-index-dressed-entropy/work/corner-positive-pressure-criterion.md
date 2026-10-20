# A fixed-radius positive-pressure counterexample criterion

The geometric calculation below weakens the coefficient hypothesis in [the double-facet threshold](corner-threshold.md). Zero quadratic pressure on an entire approach to a boundary is sufficient, but unnecessary. A sufficiently small **positive** pressure at one fixed admissible set of radii already contradicts the proposed coefficient-window equality at a fixed interior charge. The required pressure estimate for the actual signed coefficients remains unproved.

## Exact geometric witness

Fix

\[
0<c<\pi^2,\qquad
0<a<\frac{\pi^2/c-1}{4},\qquad B=1+4a.
\tag{1}
\]

Then

\[
d=\frac{\pi}{\sqrt B}-\sqrt c>0.
\tag{2}
\]

For parameters \(\theta>0\) and \(0<\eta<c/\theta\), take the physical index radii

\[
Q=U=e^{-\eta/2},\qquad
V=e^{-\theta},\qquad
R=\exp\left(-\theta-\frac c\theta+\eta\right).
\tag{3}
\]

In particular, \(0<R<V<1\), and the second angular radius is

\[
\frac{QUR}{V}=e^{-c/\theta}<1.
\tag{4}
\]

All radii are fixed independently of rank when applying any coefficient estimate below.

Let \(x=x(\theta)>0\) be the unique positive root of

\[
\frac{x^2}{B}
+\frac{\theta+c/\theta}{2\sqrt c}\,x=a^2.
\tag{5}
\]

Define the five-charge core

\[
b=\left(a,a,0,\frac{x\sqrt c}{\theta},
                    \frac{x\theta}{\sqrt c}\right).
\tag{6}
\]

Its spins have product \(j_1j_2=x^2\). Equation (5) gives

\[
A(b)=a^2-\frac{j_1+j_2}{2}=\frac{x^2}{B},
\qquad
P(b)=\frac{x^2}{2}
=\left(2a+\frac12\right)A(b).
\tag{7}
\]

Every pairwise charge sum is strictly positive. Thus \(b\) lies on the specified regular sheet, with

\[
s_{\rm BH}(b)=\frac{2\pi x}{\sqrt B}>0.
\tag{8}
\]

The chemical cost at its projected index charge is

\[
\begin{aligned}
\ell(\pi(b))
&=-\log Q\,(a+j_2)-\log U\,(a+j_2)
  -\log R\,j_2-\log V\,(j_1-j_2)\\
&=\eta a+\theta j_1+\frac c\theta j_2\\
&=\eta a+2\sqrt c\,x.
\end{aligned}
\tag{9}
\]

Therefore the exact entropy surplus over this linear cost is

\[
G(\theta,\eta)
=s_{\rm BH}(b)-\ell(\pi(b))
=2dx-\eta a.
\tag{10}
\]

This identity uses a point of the exact algebraic sheet, not a small-charge approximation.

## One-radius coefficient hypothesis

For the exact signed \(SU(N)\) index coefficients, put

\[
Z_N(Q,U,R,V)
=\sum_{\mathbf n\in\mathbb Z^4}|c_N(\mathbf n)|
 Q^{n_1}U^{n_2}R^{n_3}V^{n_4},
\qquad
\mathcal P=\limsup_{N\to\infty}
 \frac{\log(1+Z_N)}{N^2}.
\tag{11}
\]

Assume this norm is finite at (3) and

\[
\boxed{\qquad \mathcal P<G(\theta,\eta).\qquad}
\tag{12}
\]

This is a hypothesis on the absolute norm of coefficients **after** the index's internal signs have been combined. An absolute value inside the gauge integral does not establish it with the same pressure.

For every fixed charge \(\alpha\), the weighted window estimate gives

\[
s_+(\alpha)\le \mathcal P+\ell(\alpha),
\tag{13}
\]

where \(s_+\) is the upper local rate in the question. Indeed, in a window of width \(\epsilon\),

\[
\sum_{\mathbf n\in W_{N,\epsilon}(\alpha)}
 |c_N(\mathbf n)|
\le Z_N
 \exp\left[N^2\left(
 \ell(\alpha)+\epsilon
 (|\log Q|+|\log U|+|\log R|+|\log V|)
 \right)\right].
\tag{14}
\]

At the charges used below, \(\ell(\alpha)>0\). Taking the prescribed large-rank upper limit and then \(\epsilon\downarrow0\) proves (13), including the added \(1\) in the window definition.

To put the witness strictly inside the required domain without any projection-rank assumption, choose

\[
r=t(1,1,1,1,1),\qquad t>0,\qquad
\alpha=\pi(b+r).
\tag{15}
\]

Since \(r\) is in the interior of the positive orthant and \(\pi\) is a surjective linear map, \(\alpha\) belongs to
\(\mathscr D=\operatorname{int}\pi(B_{\rm sheet}+\mathbb R_{\ge0}^5)\).
The scalar \(B\) in (1) is unrelated to the sheet notation \(B_{\rm sheet}\).
The same core remains feasible, so

\[
\widehat s_{\rm dress}(\alpha)\ge s_{\rm BH}(b).
\tag{16}
\]

Here \(\pi(r)=(2t,2t,2t,0)\), and hence

\[
\ell(\pi(r))
=2t\left(\theta+\frac c\theta\right).
\tag{17}
\]

Choose \(t\) so small that

\[
0<2t\left(\theta+\frac c\theta\right)
<G(\theta,\eta)-\mathcal P.
\tag{18}
\]

Equations (10), (13), and (16) then give

\[
\boxed{
\widehat s_{\rm dress}(\alpha)-s_+(\alpha)
\ge G(\theta,\eta)-\mathcal P
-2t\left(\theta+\frac c\theta\right)>0.
}
\tag{19}
\]

Thus (12) at one fixed radius tuple is enough for a fixed interior counterexample. The choices of \(\theta,\eta,t,\alpha\) all precede the limit in \(N\).

## Polynomial approach to the tangent boundary

The exact root in (5) can be written without cancellation as

\[
L_\theta=\frac{\theta+c/\theta}{2\sqrt c},
\qquad
x=\frac{2a^2}{L_\theta+\sqrt{L_\theta^2+4a^2/B}}.
\tag{20}
\]

For large \(\theta\),

\[
x=\frac{2a^2\sqrt c}{\theta}+O(\theta^{-3}).
\tag{21}
\]

Fix any \(\kappa>1\), and set

\[
\eta=\theta^{-\kappa}.
\tag{22}
\]

For sufficiently large \(\theta\), the admissibility condition \(\eta<c/\theta\) holds, and

\[
G(\theta,\theta^{-\kappa})
=\frac{4a^2\sqrt c\,d}{\theta}
-a\theta^{-\kappa}+O(\theta^{-3})
\sim \frac{4a^2\sqrt c\,d}{\theta}>0.
\tag{23}
\]

Consequently, any actual coefficient-norm pressure estimate along (3) of the form

\[
\mathcal P(\theta,\theta^{-\kappa})
=o(\theta^{-1})
\tag{24}
\]

would give (12) for one sufficiently large finite \(\theta\). For example,
\(\mathcal P\le C\theta^M e^{-\theta}\), with fixed finite \(C,M\), is more than sufficient. The estimate need only hold along an unbounded sequence of \(\theta\)'s. It need not establish zero pressure at any of them.

Both angular gaps now approach their limits at polynomial rates:

\[
1-Q\asymp\theta^{-\kappa},\qquad
1-\frac{QUR}{V}\asymp\theta^{-1}.
\tag{25}
\]

This matters for estimates whose constants deteriorate with distance to the tangent boundary. Polynomial deterioration is compatible with (24). A generic factor such as \(\exp(C\eta^{-3})\) in the thermal growth constant is not controlled by this argument.

## A sufficient signed thermal estimate

Write \(z=vw\) and expand the exact index as

\[
\mathcal I_N(t,u,vw,v)
=\sum_{r\ge0}v^r H_{N,r}(t,u,w).
\tag{26}
\]

The positive \(v\)-grading follows directly from the single-letter expression

\[
f(t,u,vw,v)
=1-\frac{(1-t)(1-u)(1-vw)}
 {(1-v)(1-tuw)}.
\tag{27}
\]

At (3),

\[
W=R/V=e^{\eta-c/\theta}<1.
\tag{28}
\]

Changing monomial coordinates is a bijection, so

\[
Z_N(Q,U,VW,V)
=\sum_{r\ge0}V^r
 \|H_{N,r}\|_{Q,U,W}.
\tag{29}
\]

Suppose the **fully signed** thermal coefficients satisfy, for all \(r\ge0\) and all integer ranks,

\[
\|H_{N,r}\|_{Q,U,W}
\le A_{\theta,N}\,C_\theta^r
 \binom{N^2+r-1}{r},
\qquad
\limsup_{N\to\infty}N^{-2}\log A_{\theta,N}\le0.
\tag{30}
\]

If \(C_\theta V<1\), summing the binomial series gives

\[
\mathcal P
\le-\log(1-C_\theta e^{-\theta}).
\tag{31}
\]

In particular, a bound \(C_\theta\le C\theta^M\) along (22) proves (24), and would refute the universal proposition by (19).

The binomial in (30) deliberately permits \(N^2\) independent thermal degrees of freedom and a positive quadratic pressure. Rank-independent source norms or zero-pressure Ward estimates would be stronger than required. The difficulty is retaining the cancellations in \(H_{N,r}\) while keeping \(C_\theta\) polynomial along the coupled approach (25). Neither a bound on an unsigned letter partition function nor the available restricted-bidisk source estimates prove (30). The obstruction to an absolute-bath approach is recorded in [ward-node-absolute-bath-pressure.md](ward-node-absolute-bath-pressure.md).

## Status

The witness construction, interior dressing, and implications (12)–(19) are unconditional algebraic and coefficient-norm statements. The pressure estimate (24), or a thermal estimate such as (30) with suitable constants, remains the missing analytic input. This note changes the quantitative target for the character route; it does not establish a counterexample.
