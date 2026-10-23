# Full-source Fredholm completion on the common graph

Date: 2026-10-23. Batch 29. The pole-free common graph from [the triangular-cycle construction](finite-beta-triangular-product-cycle-28.md) supports exact integral operators for the entire physical population sum. Its independent one-particle geometry removes the off-diagonal pole that obstructed direct transport of the elliptic kernel to the earlier coupled cycle.

Two complete representations are obtained below. The elliptic operator is trace class and preserves every Fredholm coefficient during the common-graph homotopy. A second construction expresses the physical canonical integral as a Gaussian average of a five-component Fredholm coefficient on the quotient curve \(Z=z^5\). Its scalar nome is the real number \(t^5=e^{-5\delta_N}\), while a full source matrix retains every rotated sector and connector. A contour-adapted Gaussian field replaces the divergent original Laurent field on the wide graph.

These are exact signed finite-rank completions, not estimates of their large-rank traces. The strict excess witness in [the companion note](finite-beta-product-cycle-modulus-witness-29.md) shows that a trace-norm estimate of the remaining contribution cannot close the pressure argument on this graph. The new derivations await separate independent review.

## Complete contour and physical parameter

Use the original physical values

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
\zeta=e^{2i\gamma},\qquad
\delta=\delta_N=\frac{\beta}{N^2},
\]
\[
p=e^{-\beta-i\gamma},\qquad
t=e^{-\delta}\zeta,\qquad
v=e^{-\beta+\delta/2+3i\gamma},\qquad tv^2=p^2.
\tag{1}
\]

Let \(h\) be a smooth real \(2\gamma\)-periodic function satisfying

\[
B_h:=\sup_\theta|h(\theta+\gamma)-h(\theta)|
<\beta-\delta/2.
\tag{2}
\]

The piecewise linear graphs already constructed may be smoothed in the stated strict margins, leaving their retained linear arcs unchanged. Write

\[
z_u(\theta)=e^{u h(\theta)+i\theta},\qquad
\Gamma_u=z_u(\mathbb T),\qquad
j_u(\theta)=1-iu h'(\theta),\qquad 0\le u\le1.
\tag{3}
\]

Thus \(dz_u/(2\pi iz_u)=j_u(\theta)d\theta/(2\pi)\). Every pair of points on the same \(\Gamma_u\) avoids the full chiral pole families

\[
x=(tp^k)^{\pm1},\quad (vp^k)^{\pm1},\qquad k\ge0,
\tag{4}
\]

by the full half-period criterion. This assertion applies equally when the two points belong to different independently varying configurations. It is stronger than absence of poles on the diagonal of a configuration-space kernel.

The complete pair density is

\[
W(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{5}
\]

Set

\[
I_1=(p;p)_\infty^2\Gamma_e(t;p,p)\Gamma_e(v;p,p)^2,
\qquad
Z_N=\frac1{N!}\int_{\Gamma_1^N}
\prod_{i<j}W(z_i/z_j)\prod_i\frac{dz_i}{2\pi iz_i}.
\tag{6}
\]

The homotopy preserves this whole integral. Since its pair integrand depends only on ratios, the original normalized \(U(N)\) and \(SU(N)\) torus integrals agree before the Cartan factor is attached. Accordingly the physical observable is exactly

\[
\mathcal I_N^{SU}=I_1^{\,N-1}Z_N.
\tag{7}
\]

The auxiliary full product integral in (6) introduces no extra physical \(U(1)\). Equation (7), with the original \(N-1\) Cartan exponent, will be retained throughout. The direct determinant-one representative is separately supplied by the common-graph theorem.

## Legal elliptic trace transport

Use \(\Gamma=\Gamma_1\), and abbreviate \(\Gamma_e(z;p,p)\) by \(\Gamma_e(z)\). Define

\[
\begin{aligned}
\omega_{t,N}(\boldsymbol x)
&=\prod_{i\ne j}\frac{\Gamma_e(tx_i/x_j)}{\Gamma_e(x_i/x_j)},\\
\mathcal K_{v,N}(\boldsymbol y,\boldsymbol x)
&=\prod_{i,j=1}^N\Gamma_e(vy_j/x_i)\Gamma_e(vx_i/y_j),\\
c_\delta&=(p;p)_\infty^2\Gamma_e(t).
\end{aligned}
\tag{8}
\]

These are the complete physical weight and elliptic Cauchy kernel of [the original-torus trace representation](finite-beta-elliptic-trace-complement.md). Reflection and \(tv^2=p^2\) also give
\(\mathcal K_{v,N}=\prod_{i,j}\Gamma_e(vy_j/x_i)/\Gamma_e(tvy_j/x_i)\).

On the fixed positive-measure Hilbert space \(L^2(\mathbb T^N,d^N\theta/(2\pi)^N)\), define

\[
a_u(\boldsymbol\eta,\boldsymbol\theta)
=\frac{c_\delta^N}{N!}
\mathcal K_{v,N}(\boldsymbol z_u(\boldsymbol\eta),
\boldsymbol z_u(\boldsymbol\theta))
\omega_{t,N}(\boldsymbol z_u(\boldsymbol\theta))
\prod_i j_u(\theta_i).
\tag{9}
\]

Every \(a_u\) is smooth on the complete product of parameter tori. For the weight, pair the two vector factors to use

\[
\frac1{\Gamma_e(x)\Gamma_e(x^{-1})}
=-x^{-1}\theta_p(x)^2.
\tag{10}
\]

Thus its coincidences are zeros and not singularities. For the off-diagonal kernel, (4) excludes all \(v\)-chiral poles between any output and input particle. Smoothness on the compact parameter product gives an absolutely summable Fourier matrix after enough derivatives; hence the operator \(\mathsf A_u\) with kernel (9) is trace class.

Its trace is the exact diagonal integral,

\[
\operatorname{Tr}\mathsf A_u
=I_1^N Z_N,\qquad
\mathcal I_N^{SU}=I_1^{-1}\operatorname{Tr}\mathsf A_u.
\tag{11}
\]

There is a stronger identity:

\[
\boxed{\det(I+s\mathsf A_u)=\det(I+s\mathsf A_0)
\quad\text{for all }s\in\mathbb C,\ 0\le u\le1.}
\tag{12}
\]

To prove it, use the \(k\)-th Fredholm coefficient on the fixed parameter Hilbert space. In its determinant, each configuration-space input Jacobian in (9) factors from one column. The coefficient is therefore an integral of a holomorphic \(kN\)-form over \(\Gamma_u^{kN}\):

\[
\frac1{k!}\left(\frac{c_\delta^N}{N!}\right)^k
\int_{\Gamma_u^{kN}}
\det\!\left[\mathcal K_{v,N}
(\boldsymbol z_a,\boldsymbol z_b)\right]_{a,b=1}^k
\prod_{b=1}^k\omega_{t,N}(\boldsymbol z_b)
\prod_{b,i}\frac{dz_{b,i}}{2\pi iz_{b,i}}.
\tag{13}
\]

The same one-particle pole criterion excludes every singularity in every term of this determinant during the whole homotopy. Stokes' theorem preserves (13) coefficient by coefficient. The determinants are entire by trace class, proving (12). In particular the nonzero spectra, with algebraic multiplicity, agree. No bounded similarity with a rank-uniform condition number is inferred.

The obstruction from the earlier coupled cycle is therefore absent here: that cycle allowed an input particle and an independently chosen output particle to form a cross-kernel pole despite each configuration being physically legal. On a common graph all such pairs are covered by (2). This repairs the operator's definition; it does not bound the modulus of its trace.

## A nonvanishing regular source on the whole graph

Separate the scalar Cauchy factor

\[
S_t(x)=\frac{(1-x)(1-x^{-1})}{(1-tx)(1-t/x)},\qquad
\mathscr R(x)=\frac{W(x)}{S_t(x)}.
\tag{14}
\]

On the original unit torus,

\[
\log\mathscr R(x)=
\sum_{m\ge1}c_m(x^m+x^{-m}),\qquad
c_m=\frac{1-t^m}{m}
\left[1-\frac{(1-v^m)^2}{(1-p^m)^2}\right],
\qquad G=\sum_{m\ge1}c_m.
\tag{15}
\]

The series is normally convergent on a fixed annulus about that torus. It is generally not convergent on the wide graph, whose logarithmic radial span approaches \(2\beta\). We do not use that series there.

Instead \(\mathscr R\) continues as a finite, nonzero function on a neighborhood of every \(\Gamma_u\times\Gamma_u\) ratio. Its possible poles are already controlled by (4). Apart from the removable diagonal at \(x=1\), its possible zeros lie in

\[
x=p^k\ (k\in\mathbb Z\setminus\{0\}),\qquad
x=(v^2p^k)^{\pm1},\quad (tvp^k)^{\pm1}\ (k\ge0).
\tag{16}
\]

The first family consists of the remaining vector zeros. The second and third follow from the chiral elliptic-gamma zero condition and \(p^2/t=v^2,\ p^2/v=tv\).

Every family in (16) is excluded by (2) and fifth-periodicity. At phase zero modulo \(2\gamma\), a graph-height difference is zero. At half period its absolute value is at most \(B_h\). The smallest positive radial cost among the half-period zeros in (16) is \(\beta\) for \(p\); it is \(\beta+\delta/2\) for \(tv\), and at least \(3\beta-\delta\) for \(v^2p\). All exceed \(B_h\). The \(x=1\) quotient is regular and nonzero, with

\[
\mathscr R(1)=e^{2G}.
\tag{17}
\]

Starting from the explicit logarithm (15), continue along \(u\). Since there is no zero or pole, this fixes a smooth periodic logarithm

\[
B_u(\theta,\phi)=
\log\mathscr R\!\left(z_u(\theta)/z_u(\phi)\right).
\tag{18}
\]

The homotopy also fixes its branches around the parameter torus; no arbitrary logarithm is selected point by point. It satisfies

\[
B_u(\theta,\phi)=B_u(\phi,\theta),\qquad
B_u(\theta,\theta)=2G,\qquad
B_u(\theta+2\gamma,\phi+2\gamma)=B_u(\theta,\phi).
\tag{19}
\]

These are inherited from the unit-circle logarithm by continuation. In particular the branch remains consistent on all five rotated sectors and the connectors.

## Contour-adapted Gaussian field

At \(u=1\), expand the actual smooth two-point kernel in parameter Fourier modes:

\[
B(\theta,\phi)=
\sum_{m,n\in\mathbb Z}b_{mn}e^{im\theta+in\phi}.
\tag{20}
\]

Then \(b_{mn}=b_{nm}\), and (19) implies \(b_{mn}=0\) unless \(m+n\equiv0\pmod5\). Smoothness gives

\[
\sum_{m,n}\sqrt{|b_{mn}|}<\infty.
\tag{21}
\]

For example, enough mixed integrations by parts bound \(|b_{mn}|\) by a constant times \((1+|m|)^{-6}(1+|n|)^{-6}\). The constant is allowed to depend on the physical rank and the selected graph.

Let \(\xi_{mn}\) be independent standard circular complex Gaussian variables, omitting zero coefficients. Define the complex field

\[
X(\theta)=
\sum_{m,n}
\sqrt{\frac{|b_{mn}|}{2}}
\left[\xi_{mn}e^{im\theta}
+\frac{b_{mn}}{|b_{mn}|}\overline{\xi_{mn}}e^{in\theta}\right].
\tag{22}
\]

The sum is over ordered pairs. Its bilinear covariance is exactly

\[
\mathbb E[X(\theta)X(\phi)]
=\sum_{m,n}\frac{b_{mn}}2
\left[e^{im\theta+in\phi}+e^{in\theta+im\phi}\right]
=B(\theta,\phi).
\tag{23}
\]

No Hermitian positivity of \(B\) is assumed. Moreover the series converges almost surely uniformly, and

\[
\sup_\theta|X(\theta)|
\le Y:=\sqrt2\sum_{m,n}\sqrt{|b_{mn}|}\,|\xi_{mn}|,
\qquad \mathbb E e^{aY}<\infty\quad(a<\infty).
\tag{24}
\]

The exponential integrability follows from (21) and the Gaussian tail: the logarithm of each factor in the product moment is bounded by a constant times its argument plus its square.

With \(F(z_1(\theta))=e^{X(\theta)}\), the complete regular pair source is

\[
\boxed{
\prod_{i<j}\mathscr R(z_i/z_j)
=e^{-NG}\,\mathbb E\prod_{i=1}^N F(z_i),
\qquad z_i\in\Gamma.}
\tag{25}
\]

This uses the entire continued source (18), rather than the original Laurent series outside its annulus. The diagonal covariance in (19) produces exactly the factor \(e^{-NG}\).

## Complete canonical Fredholm coefficient

On the parameter Hilbert space of the whole common curve, define the scalar Cauchy operator by the complex contour measure

\[
(\mathsf D_{t,\Gamma}f)(z)
=\int_\Gamma\frac{f(w)}{1-tz/w}\frac{dw}{2\pi iw}.
\tag{26}
\]

Equivalently its parameter kernel is
\((1-tz_1(\theta)/z_1(\phi))^{-1}j_1(\phi)\).
It is smooth and trace class for each actual \(\delta_N>0\). Indeed \(\Gamma\) is invariant under \(\zeta\), so \(t\Gamma=e^{-\delta}\Gamma\) is strictly nested inside \(\Gamma\). The operator is a Cauchy projection followed by the interior evaluation \(z\mapsto tz\).

The Cauchy determinant identity is

\[
\prod_{i<j}S_t(z_i/z_j)
=(1-t)^N t^{-N(N-1)/2}
\det\!\left[\frac1{1-tz_i/z_j}\right]_{i,j=1}^N.
\tag{27}
\]

Combining it with (6) and (25) proves

\[
\boxed{
\mathcal I_N^{SU}
=I_1^{N-1}(1-t)^N t^{-N(N-1)/2}e^{-NG}
\mathbb E\left([s^N]
\det[I+sM_F\mathsf D_{t,\Gamma}]\right).}
\tag{28}
\]

Every coordinate is integrated over the complete closed common curve. Thus all rotated sectors, all connectors, and all mixed populations are included, with the exact full source and original regulator.

The canonical coefficient is extracted before the Gaussian expectation. Indeed

\[
\left|[s^N]\det[I+sM_F\mathsf D_{t,\Gamma}]\right|
\le\frac{\|\mathsf D_{t,\Gamma}\|_1^N}{N!}e^{NY}.
\tag{29}
\]

This is integrable by (24), so Gaussian field truncations may be removed by dominated convergence at each fixed physical rank. It does not give integrability of the entire random grand determinant. Nor is the rank dependence of \(\|\mathsf D_{t,\Gamma}\|_1\) or of the field majorant in (24) asserted to be small enough for a pressure estimate.

## Five-component quotient with real scalar nome

The entire curve is invariant under \(z\mapsto\zeta z\). Its quotient

\[
\Sigma=\{Z=z^5:z\in\Gamma\}
\tag{30}
\]

is a simple closed radial graph. A single period of the original graph maps once onto \(\Sigma\), including its connector. Put

\[
\lambda=t^5=e^{-5\delta}\in(0,1).
\tag{31}
\]

Every square-integrable function on \(\Gamma\) decomposes uniquely as

\[
f(z)=\sum_{b=0}^4z^b g_b(z^5),\qquad
g_b(Z)=z^{-b}\frac15\sum_{k=0}^4\zeta^{-bk}f(\zeta^kz).
\tag{32}
\]

The right side is independent of the chosen fifth root \(z\) on \(\Gamma\). This is a bounded invertible decomposition into five copies of the quotient parameter Hilbert space; the factors \(z^b\) and their inverses are bounded on the compact curve.

The finite geometric identity

\[
\frac1{1-tz/w}
=\sum_{a=0}^4\frac{(tz/w)^a}{1-\lambda z^5/w^5}
\tag{33}
\]

and averaging over \(w,\zeta w,\ldots,\zeta^4w\) give the exact block action

\[
\boxed{
\mathsf D_{t,\Gamma}\,[z^b g_b(z^5)]
=t^b z^b(\mathsf D_{\lambda,\Sigma}g_b)(z^5).}
\tag{34}
\]

Here \(\mathsf D_{\lambda,\Sigma}\) uses the same Cauchy formula as (26), with the entire quotient contour and its logarithmic measure. The measure change is exact: a single original sector contributes one fifth of \(dZ/(2\pi iZ)\), and the five rotated sectors cancel that factor.

For the arbitrary full random source \(F\) of (25), multiplication becomes the matrix

\[
\mathsf M_{ab}(Z)
=z^{b-a}\frac15\sum_{k=0}^4
\zeta^{(b-a)k}F(\zeta^kz),\qquad 0\le a,b\le4.
\tag{35}
\]

Every entry is single valued on \(\Sigma\). It retains all five source values; dropping its off-diagonal entries would change the physical integral. Pointwise,
\(\det\mathsf M(Z)=\prod_{k=0}^4F(\zeta^kz)\).

Let the five-component trace-class operator be

\[
\mathsf T_{ab}(Z,W)
=\mathsf M_{ab}(Z)\,
\frac{t^b}{1-\lambda Z/W},
\tag{36}
\]

with the complex measure \(dW/(2\pi iW)\) included as in (26). Equations (32)--(35) prove bounded similarity, at each fixed rank and source realization, and hence

\[
\boxed{
\det[I+sM_F\mathsf D_{t,\Gamma}]
=\det[I+s\mathsf T].}
\tag{37}
\]

Thus (28) is an exact full-source canonical coefficient of a five-component operator with a real scalar nome. The root-of-unity phases remain in the finite factors \(t^b\) and in the source matrix; they have not been replaced by their absolute values.

Expanding its Fredholm coefficient sums every occupation vector \((n_0,\ldots,n_4)\) with \(\sum n_a=N\), with the inherited factors \(1/\prod_a n_a!\). These labels are Fourier characters of the five-sector rotation, not unsigned physical sector populations. The determinant retains their interactions. The quotient contour remains closed throughout, so this expansion requires no separate connector or cap current.

For the zero regular source, \(F=1\), the matrix is the identity and (37) reduces to

\[
\det(I+s\mathsf D_{t,\Gamma})
=\prod_{b=0}^4(-st^b;t^5)_\infty
=(-s;t)_\infty.
\tag{38}
\]

Consequently \(Z_N^{\rm scalar}=(1-t)^N/(t;t)_N\), which checks the color factors, canonical degree, and original scalar normalization.

## Remaining signed estimate

The representations (12), (28), and (37) include the full physical cycle and source. They remove two prior defects: the off-diagonal chiral pole of a directly transported elliptic operator, and use of a Laurent Gaussian field beyond its convergence annulus. The five-component formula also sums the complete rotation structure before taking a modulus.

The [complete conditional-trace identity](finite-beta-common-graph-conditional-trace-29.md) supplies a complementary finite operation on the same independent graph. Under the slightly stronger margin \(\beta-B_h>2\delta_N\), satisfied by the constructed graphs for sufficiently large rank, an entire coordinate integral equals a grouped degree-\(3(N-1)\) Bethe trace. Its physical simple and double poles cancel in the completed quotient \(f/(1-Q)\); the remaining trace keeps its full spectator-dependent insertion. This operation and the Fredholm coefficient above both retain the complete contour, while organizing its signed cancellation differently.

The new [positive-density witness](finite-beta-product-cycle-modulus-witness-29.md) gives an actual diagonal total variation with rate at least

\[
P_*+\chi,\qquad
P_*=\frac{\pi\sqrt{15}}{10},\qquad
\chi=8.2496084606935122\ldots\times10^{-9}>0.
\tag{39}
\]

In particular, the legal elliptic operator (9) has the same strict trace-norm excess on this contour. The excess survives subtracting any trace-class contribution with trace norm of rate at most \(P_*\). Thus regularity of the transported operator does not restore an absolute complementary bound.

A useful next estimate must control the signed canonical coefficient in (28) or (37), or the actual nonzero spectrum in (12), after the complete source contraction. The real scalar nome in (31) alone does not supply positivity: the source matrix is complex and the canonical coefficient is still averaged only after extraction. No all-rank lower bound or equality with the gravitational entropy follows from the exact completions established here.
