# Sharp slab gravity witness

Date: 2026-10-28. Status: exact algebraic gravity estimate and conditional transfer to a fixed interior counterexample. The required original signed coefficient ceiling is not proved here. This note uses the fixed sheet, projection, domain, and order of limits in the [specified question](../input/81-n4-sym-index-dressed-entropy.md).

## Exact core

Set
\[
\alpha_\delta=(2,3,\delta,3),\qquad
r=\frac{61}{50},\qquad
k=\frac{99}{200},\qquad
s=k\delta,\qquad
B=2r+\frac12=\frac{147}{50}.
\]
Define the physical core by
\[
q_1=q_2=r,\qquad q_3=j_2=s,\qquad
j_1=\frac{2\{r^2B+s(B+s)(B-1)\}}{B+2s}.
\tag{1}
\]
Here \(B-1=2r-1/2>0\), so every physical component is strictly positive whenever \(\delta>0\). Substitution into the fixed invariants gives
\[
\begin{aligned}
A&=r^2+(B-1)s-\frac{j_1}{2}
  =\frac{2sr^2+s^2(B-1)}{B+2s},\\
P&=r^2s+\frac{j_1s}{2}=(B+s)A.
\end{aligned}
\tag{2}
\]
The electric sum plus \(1/2\) is \(B+s\). Thus (2) is the exact sheet equation, and \(A,P>0\). All pairwise physical charge sums are positive, so this core belongs to the prescribed regular sheet \(\mathcal B\).

## Explicit interior interval

Choose the dressing vector
\[
\mathbf d_\delta=
\left(2-r-s,\ 3-r-s,\ \delta-2s,\ 3-j_1+s,\ 0\right).
\tag{3}
\]
It satisfies \(\pi(b+\mathbf d_\delta)=\alpha_\delta\). For
\[
0<\delta\le\frac1{20},
\tag{4}
\]
one has \(s<1/40\), so the first two dressing components exceed \(151/200\) and \(351/200\), respectively. The third is \(\delta/100>0\). For the fourth,
\[
3-j_1+s=\frac{F(s)}{B+2s},\qquad
F(s)=\frac{4263}{62500}-\frac{1542}{625}s-\frac{47}{25}s^2.
\tag{5}
\]
The polynomial \(F\) is strictly decreasing for \(s\ge0\), and
\[
F(s)>F(1/40)=\frac{5353}{1000000}>0.
\tag{6}
\]
Consequently the first four components of (3) are strictly positive throughout (4). Varying those components while holding the fifth at zero varies the four projected coordinates independently. A full neighborhood of \(\alpha_\delta\) therefore lies in \(\pi(\mathcal B+\mathbb R_{\ge0}^5)\), proving
\[
\alpha_\delta\in\mathscr D\qquad(0<\delta\le1/20).
\tag{7}
\]

## Strict entropy margin

The exact limiting coefficient is
\[
\lim_{\delta\downarrow0}\frac{A}{\delta}
=\frac{2kr^2}{B}
=\frac{122793}{245000}
=\frac12+\frac{293}{245000}>\frac12.
\tag{8}
\]
There is also an explicit uniform margin. Equation (2) yields
\[
\frac{A}{\delta}-\frac12
=\frac{\displaystyle\frac{879}{250000}
 -\displaystyle\frac{39303}{2000000}\delta}
 {\displaystyle\frac{147}{50}+\frac{99}{100}\delta}.
\tag{9}
\]
On (4), the numerator is greater than
\[
\frac7{2000}-\frac1{50}\frac1{20}=\frac1{400},
\]
and the denominator is less than \(3\). Thus
\[
\frac{A}{\delta}>\frac12+\frac1{1200},
\qquad
\boxed{\widehat s_{\rm dress}(\alpha_\delta)
>\pi\sqrt{2+\frac1{300}}\sqrt\delta}
\qquad(0<\delta\le1/20).
\tag{10}
\]
The exact core entropy has the sharper asymptotic
\[
s_{\rm BH}(b_\delta)
=2\pi\sqrt{\frac{122793}{245000}}\sqrt\delta
 +O(\delta^{3/2}).
\tag{11}
\]
No maximization of the gravitational functional is required for (10).

## Conditional fixed target

Suppose a separate signed coefficient argument proves that there are constants \(C\ge0\) and \(\delta_1>0\), independent of \(\delta\), such that the original local upper rate obeys
\[
s_+(\alpha_\delta)
\le\pi\sqrt{2\delta}+C\delta\log(1/\delta)
\qquad(0<\delta<\delta_1).
\tag{12}
\]
Here \(s_+\) must already use every integer rank, the rank limit before the shrinking-window limit, and the absolute value of each original signed coefficient. A bound for a selected contribution does not meet this hypothesis.

Let
\[
\Delta=\pi\left(\sqrt{2+\frac1{300}}-\sqrt2\right)>0.
\]
Since \(\sqrt\delta\log(1/\delta)\to0\), one can choose a single fixed number
\[
0<\delta<\min\{1/20,\delta_1\},\qquad
C\sqrt\delta\log(1/\delta)<\Delta.
\tag{13}
\]
Equations (10), (12), and (13) imply
\[
s_+(\alpha_\delta)<\widehat s_{\rm dress}(\alpha_\delta).
\tag{14}
\]
This would refute the specified universal equality at one fixed interior point. The choice (13) is made before the rank limit and introduces no rank-dependent target. The unproved ingredient remains the full original signed estimate (12).

## Upper comparison

The entire fixed gravitational supremum also has a useful upper bound on (4). Use the already-proved [global maximizing-core theorem](../work/geometry-structure.md#global-maximizing-core), without re-estimating its proof. It states that for every \(\alpha\in\mathscr D\) the fixed supremum is attained with positive entropy; its equation (10) proves that every global maximizer has \(q_i>0\) and \(j_1,j_2\geq A/H>0\). Membership (7) supplies the theorem's domain hypothesis. Choose an actual global maximizer of that unchanged supremum. Feasibility at \(\alpha_\delta\) then implies
\[
q_1\le2,\qquad q_2\le3,\qquad
q_3+j_2\le\delta,\qquad j_1\le3+\delta.
\tag{15}
\]
Write \(p=q_1q_2\) and \(S=q_1+q_2+q_3+1/2\). Initially \(p\le6\), \(j_1/2<6\), and \(S\ge1/2\). The exact sheet equation therefore gives
\[
A=\frac{pq_3+j_1j_2/2}{S}
\le12(q_3+j_2)\le12\delta.
\tag{16}
\]
Rearranging the definition of \(A\) improves the product bound:
\[
p=A-(q_1+q_2)q_3+\frac{j_1+j_2}{2}
\le A+\frac32+\delta
\le\frac32+13\delta<\frac94.
\tag{17}
\]
The same definition also gives
\[
\frac{j_1}{2}
=p+(q_1+q_2)q_3-\frac{j_2}{2}-A
\le p+5\delta.
\]
Together with \(S\ge2\sqrt p+1/2\) and \(q_3+j_2\le\delta\), this proves
\[
\frac{A}{\delta}
\le\frac{p+5\delta}{2\sqrt p+1/2}.
\tag{18}
\]
Set \(u=\sqrt p\). Equations (4) and (17) imply \(0<u<3/2\), \(u^2\le(3/2)u\), and \(5\delta\le1/4\). Hence
\[
\frac{A}{\delta}
\le\frac{(3/2)u+1/4}{2u+1/2}
=\frac34-\frac{1}{8(2u+1/2)}
\le\frac57<\frac34.
\tag{19}
\]
This bounds the maximizing core itself, so
\[
\boxed{\widehat s_{\rm dress}(2,3,\delta,3)
\le2\pi\sqrt{\frac{5\delta}{7}}
<2\pi\sqrt{\frac{3\delta}{4}}
<2\pi\sqrt\delta}
\qquad(0<\delta\le1/20).
\tag{20}
\]
Consequently an estimator class whose optimized leading floor is \(2\pi\sqrt\delta\) lies above the actual fixed gravitational supremum on this interval, and not merely above the lower witness (10). This comparison does not assign any rate to the original signed coefficients.
