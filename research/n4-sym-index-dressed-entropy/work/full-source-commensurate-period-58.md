# Full-source commensurate period obstruction

Date: 2026-10-27. Batch 58, baseline \(4d1f018\). The full exploration entry and the earlier [Bethe-pressure obstruction](bethe-pressure.md) and [one-nome cancellation analysis](one-nome-bethe-cancellation-30.md) were read. This note keeps the complete elliptic source at the strict scale-one moduli. It classifies the flavor specializations that reduce the pair kernel to a finite theta product, identifies a residual obstruction for equal cubic-root flavors, and distinguishes an exact multiplicative period identity from the arithmetic average required by the original integral. No numerical worker, pure-first-mode calculation, old certificate, report edit, or commit is used.

## Full pair kernel

Fix

\[
 |p|=e^{-1/17},\qquad q=p^{50},\qquad s=p^{17},\qquad
 x_j=\epsilon_js,\quad |\epsilon_j|=1,\quad
 \epsilon_1\epsilon_2\epsilon_3=1.
 \tag{1}
\]

Then \(|x_j|=e^{-1}\) and \(x_1x_2x_3=pq=p^{51}\). Write

\[
 \theta(z;q)=(z;q)_\infty(q/z;q)_\infty,\qquad
 K_{\epsilon}(z)=
 \frac{\prod_{j=1}^3\Gamma(x_jz;p,q)\Gamma(x_j/z;p,q)}
 {\Gamma(z;p,q)\Gamma(1/z;p,q)}.
 \tag{2}
\]

This includes the full vector and all three chiral factors. If
\(C=(p;p)_\infty(q;q)_\infty\prod_j\Gamma(x_j;p,q)\), the physical singlet-removed index can be written

\[
 \mathcal I_{SU(N)}
 =\frac{C^{N-1}}{N!}
 \oint_{\mathbb T^N}\prod_i\frac{dz_i}{2\pi iz_i}
 \prod_{i<j}K_\epsilon(z_i/z_j).
 \tag{3}
\]

The extra common \(U(1)\) integration equals one because the integrand depends only on ratios. Thus (3) retains the physical scalar normalization.

Gamma reflection and the two shift identities imply

\[
 \frac1{\Gamma(z)\Gamma(1/z)}
 =-z^{-1}\theta(z;p)\theta(z;q),
 \qquad
 \Gamma(\epsilon s/z)=\Gamma(\epsilon^{-1}p^{34}z)^{-1}.
 \tag{4}
\]

All suppressed gamma nomes in this note are \((p,p^{50})\).

## Exact finite-theta criterion

The kernel (2) is a finite product and quotient of theta functions with monomial arguments, up to a monomial factor, if and only if the multiset \(\{\epsilon_1,\epsilon_2,\epsilon_3\}\) is invariant under inversion. For three balanced phases, this is exactly

\[
 \{\epsilon_1,\epsilon_2,\epsilon_3\}
 =\{1,e^{i\beta},e^{-i\beta}\}.
 \tag{5}
\]

For sufficiency, reorder the reflected denominators in (4) and apply seventeen \(p\)-shifts:

\[
 \boxed{\displaystyle
 K_\epsilon(z)=
 \frac{-z^{-1}\theta(z;p)\theta(z;p^{50})}
 {\prod_{j=1}^3\prod_{k=17}^{33}
       \theta(\epsilon_jp^kz;p^{50})}.
 }
 \tag{6}
\]

For necessity, let \(n_\delta\) be the multiplicity of \(\delta\) among the flavor phases. Along \(z=\delta p^k\), as \(k\to+\infty\), the chiral divisor order is

\[
 n_{\delta^{-1}}
 \left(\left\lfloor\frac{k-34}{50}\right\rfloor+1\right)
 -
 n_\delta
 \left(\left\lfloor\frac{k-17}{50}\right\rfloor+1\right)
 =\frac{n_{\delta^{-1}}-n_\delta}{50}k+O(1).
 \tag{7}
\]

Here a positive order means a zero. This follows directly from the gamma product: the number of representations of a nonnegative integer \(r\) as \(a+50b\) is \(\lfloor r/50\rfloor+1\). Distinct unit phases have disjoint \(p\)-orbits because \(|p|<1\). The vector factor in (4) has bounded local orders and cannot cancel the slope in (7).

Every fixed finite product of theta functions with nonconstant monomial arguments has bounded local divisor order on \(\mathbb C^\times\): each theta zero is simple before its fixed integer multiplicity is applied. Hence a nonzero slope in (7) excludes such a representation. All slopes vanish precisely when the multiset is inverse-closed, proving necessity. This is a statement about reducing the original kernel; multiplying it by other kernels changes the object and is addressed separately below.

## Equal cubic-root flavor

Let \(\omega=e^{2\pi i/3}\), and take all three \(\epsilon_j=\omega\). The equal-\(\omega^2\) case is analogous. Reflection gives

\[
 K_\omega(z)=
 -z^{-1}\theta(z;p)\theta(z;q)
 \left[\frac{\Gamma(\omega p^{17}z)}
 {\Gamma(\omega^2p^{34}z)}\right]^3.
 \tag{8}
\]

At \(z=\omega p^k\), \(k\ge17\), its pole order is

\[
 M_k=3\left(\left\lfloor\frac{k-17}{50}\right\rfloor+1\right).
 \tag{9}
\]

At \(z=\omega^2p^k\), \(k\ge34\), its zero order is
\(3(\lfloor(k-34)/50\rfloor+1)\). These are genuine growing multiplicities on disjoint flavor orbits. They prevent a finite-theta reduction of this equal-root kernel for every allowed phase of \(p\).

There is nevertheless a useful exact product identity. Gamma triplication, obtained by grouping its defining product, is

\[
 \prod_{a=0}^2\Gamma(\omega^az;p,q)
 =\Gamma(z^3;p^3,q^3).
 \tag{10}
\]

Consequently,

\[
 \boxed{\displaystyle
 \prod_{a=0}^2 K_\omega(\omega^az;p,q)
 =K_1(z^3;p^3,q^3),
 }
 \tag{11}
\]

where the right-hand side has all three chiral fugacities equal to
\(s^3=p^{51}=(p^3)^{17}\). It is balanced at nomes \((p^3,p^{150})\), so (6) applies to it.

Equation (11) controls a multiplicative orbit product. It does not simplify the arithmetic orbit trace

\[
 A_2(z)=\frac13\sum_{a=0}^2K_\omega(\omega^az).
 \tag{12}
\]

Indeed, at \(z=\omega p^k\), \(k\ge34\), only the \(a=0\) summand has the pole of order \(M_k\). The \(a=1\) summand has a chiral zero; the \(a=2\) summand lies on the vector orbit and has a zero of order \(1+\mathbf1_{50\mid k}\). Thus no leading pole cancels in (12). Its unbounded local orders exclude a finite-theta representation even after this arithmetic three-phase completion.

At arbitrary rank define \(R_N(z)=\prod_{i<j}K_\omega(z_i/z_j)\). Independent rotations of the integration variables in (3) give the exact full-source identity

\[
 \oint R_N(z)\prod_i\frac{dz_i}{2\pi iz_i}
 =
 \oint
 \left[
 \frac1{3^N}\sum_{a_1,\ldots,a_N\in\mathbb Z/3}
 \prod_{i<j}K_\omega(\omega^{a_i-a_j}z_i/z_j)
 \right]\prod_i\frac{dz_i}{2\pi iz_i}.
 \tag{13}
\]

This is a finite three-state sum with complex pair weights, including every source mode. Common shifts of all \(a_i\) leave the summand unchanged. The product identity (11) fixes a product of these weights, whereas (13) requires their signed sum. Already (12) shows that the actual arithmetic operation retains the gamma obstruction. Neither the finite number \(3^{N-1}\) of distinct spin assignments nor their multiplicative product supplies a lower bound for the sum.

## What commensurate period completion retains

A single shift does not give a shorter scalar Bethe period for free. For the equal-root pair let

\[
 S(z)=\frac{K_\omega(z/p)}{K_\omega(z)}.
 \tag{14}
\]

It is a theta quotient with \(q\)-periodicity. It is not \(p\)-periodic: (9) shows that it has order \(+3\) at \(z=\omega p^{17+50n}\), but order zero at \(z=\omega p^{18+50n}\), for large \(n\). The full period product is

\[
 \prod_{r=0}^{49}S(z/p^r)
 =\frac{K_\omega(z/p^{50})}{K_\omega(z)}.
 \tag{15}
\]

The \(q=p^{50}\) periodicity of \(S\) makes this product \(p\)-periodic. The standard scalar Bethe contour argument requires the corresponding shift-invariance of its quasi-periodicity factors. Replacing the full period by a single \(p\)-step without retaining its fifty translated components therefore does not preserve that argument.

There is one exact cancellation mechanism available before any asymptotic estimate. In the unequal-angular Bethe formula, a regular root of \(Q_i/Q_N=1\) has a common \(Q_i=Q\), with \(Q^N=1\). Completing the center-shift orbit produces the character projector

\[
 \sum_{\ell=0}^{N-1}
 \bigl((-1)^{N-1}Q\bigr)^\ell
 =
 \begin{cases}
 N,&Q=(-1)^{N-1},\\
 0,&Q\ne(-1)^{N-1}.
 \end{cases}
 \tag{16}
\]

This is a genuine finite-rank exclusion of the nonreduced sector. The derivation, including unequal nomes, is in [Aharony–Mamroud–Nowik–Weissman, §3](https://arxiv.org/html/2402.03977#S3). For a surviving regular root at \(q=p^{50}\), the remaining shift sum still has \(50^{N-1}\) terms. The paper studies some large contributions and cancellations but does not evaluate that complete sum uniformly in rank. Its discrete formula explicitly sets aside continuous families. These facts do not yield a lower bound from a surviving standard root.

The generalized residue construction likewise retains contour-dependent residue data and contributing points from continuous sectors; its unequal-nome and low-rank checks do not provide the missing all-rank signed bound. See [Cabo-Bizet–Li, §2.2, §3.4, and §6](https://arxiv.org/html/2411.12018v2). Neither source licenses dropping these terms at the strict scale-one point.

## A completely controlled cubic-orbit family

The different flavor choice

\[
 (x_1,x_2,x_3)=s(1,\omega,\omega^2)
 \tag{17}
\]

does give a full signed limit uniformly over the phase of \(p\). For every \(m\) not divisible by three,

\[
 f_m=-\frac{p^m}{1-p^m}-\frac{q^m}{1-q^m}.
 \tag{18}
\]

In particular, with \(P=|p|\) and \(Q=|q|\),

\[
 \operatorname{Re}f_1\le
 \frac{P}{1+P}+\frac{Q}{1+Q}
 =1-\frac{1-PQ}{(1+P)(1+Q)}<1.
 \tag{19}
\]

All modes \(m\ge2\) already have the uniform strict gap in [the full phase-torus bath theorem](one-nome-phase-torus-stable-bath-56.md). Its full-source convergence criterion therefore proves

\[
 \mathcal I_{SU(N)}\longrightarrow
 \prod_{j=1}^3
 [\Gamma(x_j;p,q)(x_j;x_j)_\infty]^{-1}\ne0
 \tag{20}
\]

uniformly on the entire phase circle in (17). This is an actual zero-pressure family at the new strict moduli. Triplication and elementary grouping of Pochhammer factors further give the explicit limit

\[
 \boxed{\displaystyle
 \mathcal I_\infty=
 \frac{(p^{153};p^{153})_\infty}
 {\Gamma(p^{51};p^3,p^{150})
       (p^{51};p^{51})_\infty^4}.
 }
 \tag{21}
\]

For the Pochhammer identity, the product over the three flavors at each \(m\) equals \(1-s^{3m}\) when \(3\nmid m\), and \((1-s^m)^3\) otherwise. Thus their full product is
\((s^3;s^3)_\infty^4/(s^9;s^9)_\infty\). Every factor in (21) is finite and nonzero.

This controlled family does not cover the equal-root family (8). At positive real \(p\), that equal-root family is also confined because, for \(0<a<1\),

\[
 \operatorname{Re}(1-\omega a)^3
 =(1-a)(1+\tfrac52a+a^2)>0.
 \tag{22}
\]

However, it enters the strict unstable sector at another phase. For example take \(p=P e^{i\pi/17}\), so \(q=-Qe^{-i\pi/17}\) and \(x_j=-\omega e^{-1}\). Writing \(X=e^{-1}\) and \(\alpha=\pi/17\),

\[
 A=(1+\omega X)^3,\quad
 \operatorname{Re}A=(1+X)(1-\tfrac52X+X^2),\quad
 \operatorname{Im}A=\tfrac{3\sqrt3}{2}(X-X^2),
\]
\[
 D=(1-p)(1-q)
 =1-PQ-(P-Q)\cos\alpha-i(P+Q)\sin\alpha.
 \tag{23}
\]

The elementary bounds
\(0.94<P<0.95\), \(0.05<Q<0.06\), \(0.36<X<0.37\),
\(\sin\alpha>0.18\), and \(\cos\alpha>0.98\) imply
\(\operatorname{Re}(A\bar D)<0\). For example the possible positive term is below \(0.315\cdot0.091\), while the negative term exceeds \(0.567\cdot0.178\). Hence \(\operatorname{Re}f_1>1\) there. This sign statement merely locates a genuine full-source exception; no pressure is inferred from it.

## Consequence for the pressure target

The exact multiplicative simplifications do not select a contributing positive-pressure saddle. The cubic-orbit family (17) is fully confined, while the equal-root family retains both an infinite gamma divisor and a nontrivial arithmetic period sum. The available Bethe character projector supplies an exact exclusion rule, not a surviving-sector lower bound.

The fixed-modulus canonical target concerns the complete four-phase norm, with gravitational pressure in \((0.30682646,0.306827)\). A controlled zero-pressure subfamily cannot establish an upper bound for that norm. Conversely, an actual lower bound above the target at any admissible commensurate point would suffice for the corresponding overshoot test, but none is produced here. The new exact obstruction identifies the arithmetic completion that a future period-based argument must control, rather than replacing it by a product or an individual Bethe action.
