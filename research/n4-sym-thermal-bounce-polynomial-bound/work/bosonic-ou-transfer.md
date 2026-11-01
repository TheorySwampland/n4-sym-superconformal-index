# A full Minkowski heat map for the free scalar ball

For any finite number of independent four-dimensional free conformal scalars, Minkowski heat evolution satisfies the full local weighted-norm map identified in [heat-map-renyi.md](heat-map-renyi.md). At every fixed $b/R>0$ there is a nonzero interval of orders $q>1$ on which

\[
\boxed{
\|e^{-bH}Ae^{-bH}\|_\infty
\leq\|A\|_{q/(q-1),\omega}^{\mathrm{obs}},
\qquad A\in\mathcal A(B_R)_+.
}
\tag{0}
\]

The constant is one, the order interval is independent of the number of scalar species, and every global input vector is covered. An explicit interval is given in (16b)–(16f). This concerns the full noncommutative ball algebra, including both field and momentum observables.

The proof has three parts. The [finite-mode curve](qubit-boson-sharp-curve.md) combines a sharp qubit estimate with a weighted Weyl fluctuation limit, allowing different oscillator frequencies and arbitrary entangled inputs. The [continuum argument](continuum-bosonic-curve.md) preserves that estimate through modular spectral approximation and an expected ultraproduct embedding. Finally, the completed conformal one-particle estimate below factors the physical heat operator through this hypercontractive map. The sharp curve has exactly the large-frequency behavior needed to convert the symmetric norm to the required one-sided vector norm.

This is a new free-field derivation, relying in part on two recent preprints, and remains subject to independent mathematical review. It does not establish an interacting SYM heat map or the continued thermal-bounce bound.

## Exact change of embedding

First use a faithful finite-mode local vacuum density $\sigma$ and represent a global vector by its Hilbert–Schmidt coefficient matrix $C$. Put

\[
q>1,\qquad \gamma=\frac{q-1}{q},\qquad r=2q,
\qquad \Delta C=\sigma C\sigma^{-1}.
\tag{1}
\]

The desired vector norm and the symmetric target norm are

\[
\|C\|_{r,\mathrm{vec}}
=\|\sigma^{-\gamma/2}C\|_r,
\qquad
\|C\|_{r,\mathrm{sym}}
=\|\sigma^{-\gamma/4}C\sigma^{-\gamma/4}\|_r.
\tag{2}
\]

The second expression is the usual symmetric weighted-$L^r$ norm when $C=\sigma^{1/4}A\sigma^{1/4}$. Direct multiplication gives the exact identity

\[
\boxed{
\|C\|_{r,\mathrm{vec}}
=\|\Delta^{-\gamma/4}C\|_{r,\mathrm{sym}}.
}
\tag{3}
\]

For a free Bose field, $\Delta=\Gamma(\delta)$, with $k=-\log\delta$ the one-particle modular generator. Consequently, applying a symmetric hypercontractivity theorem to Minkowski heat requires controlling

\[
\Delta^{-\gamma/4}e^{-bH}
=\Gamma\!\left(e^{\gamma k/4}e^{-bp}\right).
\tag{4}
\]

This modular correction cannot be omitted. Equations (2)–(4) may be interpreted on the analytic finite-mode core, followed by closure in the stated target norm.

The same calculation is intrinsic in the standard Haagerup realization. Set $h=D_\omega$ and $\alpha=\gamma/4$. The one-sided vector realization is $h^{2\alpha}L^r(M)$ and the symmetric realization is $h^\alpha L^r(M)h^\alpha$, with both norms equal to $\|Y\|_r$ for the corresponding $Y\in L^r(M)$. Hölder places both realizations in $L^2(M)$. The modular operator maps $h^{2\alpha}Y$ to $h^\alpha Yh^\alpha$ under $\Delta^{-\alpha}$, with the actual modular domain included, and $\Delta^\alpha$ gives the inverse. Thus (3) is an onto isometry of these realizations. The precise weighted-vector and modular-domain identifications are [Jenčová, arXiv:1707.00047, Propositions 2.1 and 2.4](https://arxiv.org/html/1707.00047#S2) and [Jenčová, arXiv:1609.08462, Appendix A.1, equations (A.3)–(A.4)](https://arxiv.org/html/1609.08462#A1.SS1). No type-III density matrix in the original vacuum Hilbert space is assumed.

## Integration of the one-oscillator constant

Consider a thermal oscillator with $\sigma_\beta=(1-e^{-\beta})e^{-\beta N}$. Let $c>0$ be the decay rate of the first chaos, so the standard Hilbert-space Ornstein–Uhlenbeck implementation is $\Gamma(e^{-ct}I)$ on the doubled one-particle space. [Beigi and Rahimi-Keshari, arXiv:2311.09572v2, Theorem 4](https://arxiv.org/html/2311.09572v2#S4) gives, after rescaling its generator,

\[
\alpha_u(\beta,c)
=\frac{c}{\sinh(\beta/2)}
\frac{u u'}{4\beta}e^{\beta/2}
(1-e^{-\beta/u})(1-e^{-\beta/u'}),
\qquad u' =\frac{u}{u-1}.
\tag{5}
\]

The theorem states the formula for $u>1$; its symmetry under $u\leftrightarrow u'$ also makes the $u>2$ range explicit. The same paper's hypercontractivity differentiation argument uses the weaker bound $\alpha_u\geq\alpha_2$. Keeping the actual function instead gives the sufficient time

\[
t_{2\to r}(\beta,c)
=\int_2^r\frac{du}{4(u-1)\alpha_u(\beta,c)}.
\tag{6}
\]

Indeed, in the derivative of the weighted $u$-norm choose $t'(u)=[4(u-1)\alpha_u]^{-1}$; its entropy term is then dominated by the $u$-Dirichlet form. The compact-operator core and extension argument used in that source apply unchanged. Positivity of the channel extends the bound from positive inputs to all inputs by the usual $2\times2$ positive-block argument.

The integral can be evaluated without an approximation. Set $x=\beta(1/2-1/u)$ and use

\[
e^{\beta/2}(1-e^{-\beta/u})(1-e^{-\beta/u'})
=2\bigl[\cosh(\beta/2)-\cosh x\bigr].
\]

It follows that

\[
t_{2\to 2q}
=\frac{\sinh(\beta/2)}{2c}
\int_0^{\gamma\beta/2}
\frac{dx}{\cosh(\beta/2)-\cosh x}
=\frac1c\operatorname{artanh}
\left[\coth(\beta/4)\tanh(\gamma\beta/4)\right].
\tag{7}
\]

The argument of $\operatorname{artanh}$ is strictly below one for $0<\gamma<1$. Therefore the one-oscillator sufficient damping is

\[
\boxed{
d_\gamma(\beta)
=e^{-ct_{2\to2q}}
=\left[
\frac{\sinh((1-\gamma)\beta/4)}
{\sinh((1+\gamma)\beta/4)}
\right]^{1/2},
\qquad
d_\gamma(0)=\sqrt{\frac{1-\gamma}{1+\gamma}}.
}
\tag{8}
\]

This is a proved sufficient one-oscillator curve. No claim that the integrated curve is the exact optimal finite-time curve is needed. Its two limits are

\[
d_\gamma(0)=(2q-1)^{-1/2},
\qquad
d_\gamma(\beta)\sim e^{-\gamma\beta/4}
\quad(\beta\to\infty).
\tag{9}
\]

The first agrees with the classical Gaussian threshold; the second will cancel the negative modular tail in (4).

## The continuum noncommutative bound

For the ball standard subspace, define the even function $d_\gamma(|k|)$ by (8). The continuum theorem in [continuum-bosonic-curve.md](continuum-bosonic-curve.md) is

\[
\boxed{
\|\Gamma(d_\gamma(|k|))\eta\|_{2q,\mathrm{sym}}
\leq\|\eta\|_{\mathcal H}
\quad\text{for every global vector }\eta.
}
\tag{10}
\]

The even function commutes with the modular conjugation and preserves the real standard subspace, so its second quantization is the standard implementation of a vacuum-preserving quasifree Ornstein–Uhlenbeck map. The noncommutative norm improvement in (10) is proved by the two linked notes, rather than inferred from second quantization alone.

Sharp $u$-logarithmic Sobolev tensorization would be one alternative route to the finite-mode part: vary $u$ and run the generator in mode $j$ at instantaneous rate $[4(u-1)\alpha_u(\beta_j,c_j)]^{-1}$. A tensorized inequality for these weighted sums would make the derivative of the full weighted $u$-norm nonpositive. The proof used here obtains the all-mode curve directly from qubits, so that additional tensorization statement is not an assumption.

[Beigi and Mehrabi, arXiv:2610.28902v1, Theorem 15](https://arxiv.org/html/2610.28902v1#S4.SS2) proves sharp $2$-logarithmic Sobolev tensorization for equal-temperature bosonic modes and the associated Gross hypercontractive curve. That theorem alone does not state (10) or sharp tensorization of (5) for every $u$. A different combination supplies the finite-mode result: [qubit-boson-sharp-curve.md](qubit-boson-sharp-curve.md) combines the sharp product-qubit estimate in [Wu, arXiv:2610.33686v1, section 3](https://arxiv.org/html/2610.33686v1#S3) with Beigi and Mehrabi's weighted Weyl convergence theorem. Its direct block induction permits different frequencies, and the displayed channel limit gives precisely (8).

For the continuum, the modular generator is approximated by bounded, finitely valued odd functions. Every approximating standard CCR algebra is exhausted by expected finite oscillator subalgebras. Uniform modular analyticity of Gaussian-smoothed Weyl operators permits the general Nou ultraproduct theorem to construct a state-preserving expected embedding. The Caspers–Raynaud $L^u$ ultraproduct identification preserves the symmetric density sandwiches and transfers the inequality. [The continuum note](continuum-bosonic-curve.md) supplies the construction, support-corner argument, and standard-core completion. This is a new application of general ultraproduct results, not an invocation of a $q$-Araki–Woods theorem at an excluded deformation endpoint.

## All-vector factorization

Using (10), it suffices to prove that the one-particle operator

\[
B_{\gamma,b}
=d_\gamma(|k|)^{-1}e^{\gamma k/4}e^{-bp}
\tag{11}
\]

extends to a contraction. The next section proves this on the explicit interval (16f). Second quantization and (3) then give

\[
\begin{aligned}
\|e^{-bH}\xi\|_{2q,\mathrm{vec}}
&=\|\Gamma(e^{\gamma k/4}e^{-bp})\xi\|_{2q,\mathrm{sym}}\\
&=\|\Gamma(d_\gamma(|k|))\Gamma(B_{\gamma,b})\xi\|_{2q,\mathrm{sym}}\\
&\leq\|\Gamma(B_{\gamma,b})\xi\|\leq\|\xi\|.
\end{aligned}
\tag{12}
\]

The factorization is first made on an analytic core and then uses the bounded closures supplied by the two contraction estimates and the onto modular-norm identity (3). Thus (10) and (11) imply the full local heat-map inequality with constant one,

\[
\boxed{
\|e^{-bH}Ae^{-bH}\|_\infty
\leq\|A\|_{q/(q-1),\omega}^{\mathrm{obs}},
\qquad A\in\mathcal A(B)_+.
}
\tag{13}
\]

This is the two-sided map of [heat-map-renyi.md](heat-map-renyi.md), with no coherent-state restriction and no sum over the global Fock character.

For a normalized vector $\psi\in\operatorname{Dom}e^{bH}$, applying (12) to $\xi=e^{bH}\psi$ gives the corresponding local Rényi estimate

\[
\boxed{
\widetilde D_q^{B_R}(\psi\Vert\omega)
\leq\frac1\gamma
\log\langle\psi,e^{2bH}\psi\rangle.
}
\tag{13a}
\]

In particular, a vector of Minkowski energy at most $E$ has $\widetilde D_q^{B_R}\leq2bE/\gamma$. These vectors need not be localized in the ball.

The one-particle contraction has a useful exact equivalent form. Put

\[
W_\gamma(k)=e^{\gamma k/4}d_\gamma(|k|)^{-1},
\qquad
F_\gamma(k)=W_\gamma(k)^2-1
=\frac{e^{\gamma k}-1}{1-e^{-(1-\gamma)k/2}},
\tag{14}
\]

with $F_\gamma(0)=2\gamma/(1-\gamma)$. This function is positive. Writing $S=e^{-bp}$, condition (11) is

\[
S F_\gamma(k)S\leq I-S^2.
\]

The quadratic-form version of Douglas factorization makes this equivalent to

\[
\boxed{
\|F_\gamma(k)^{1/2}n_{2b}(p)F_\gamma(k)^{1/2}\|\leq1,
\qquad n_{2b}(p)=\frac1{e^{2bp}-1}.
}
\tag{15}
\]

In contrast to a symmetric modular cutoff, the weight has the useful tails

\[
F_\gamma(k)\sim e^{\gamma k}\quad(k\to+\infty),
\qquad
F_\gamma(k)\sim e^{(1-\gamma)k/2}\quad(k\to-\infty).
\tag{16}
\]

These allow the same one-sided conformal modular smoothing used in the free thermal covariance estimate. The next section proves a quantitative interval on which (15) holds, completing the factorization.

## A completed one-particle estimate

For $0<\gamma\leq a\leq1/8$ the elementary spectral bound

\[
\boxed{F_\gamma(k)\leq\gamma(3+a^{-1})e^{2ak},\qquad k\in\mathbb R}
\tag{16a}
\]

holds. To prove it, take $x\geq0$ and use

\[
e^{\gamma x}-1\leq\gamma x e^{\gamma x},
\qquad
\frac1{1-e^{-(1-\gamma)x/2}}
\leq1+\frac{2}{(1-\gamma)x}.
\]

For $k=x$ this gives

\[
F_\gamma(x)e^{-2ax}
\leq\gamma\left(x+\frac{2}{1-\gamma}\right)
e^{-(2a-\gamma)x}
\leq\gamma\left(\frac1{ae}+\frac{16}{7}\right)
\leq\gamma(3+a^{-1}).
\]

For $k=-x$, the exact identity $F_\gamma(-x)=e^{-(1+\gamma)x/2}F_\gamma(x)$ shows that the corresponding decay exponent is $(1-\gamma)/2-2a\geq3/16$. The same bound is then at most $\gamma[16/(3e)+16/7]$, which is smaller than $\gamma(3+a^{-1})$. Continuity gives the estimate at zero.

For the free four-dimensional scalar ball, put

\[
z=\frac bR>0,\qquad
a=\frac{\arctan(\min\{z,1\})}{2\pi}\in(0,1/8],
\qquad
x_1=\cos(2\pi a)+z\sin(2\pi a),\quad
v=z\sin(2\pi a).
\tag{16b}
\]

Then $x_1>1$ and $v>0$. The conformal semigroup identity in [local-modular-renyi.md](local-modular-renyi.md), applied to the one-particle representation, yields

\[
\|e^{ak}e^{-jb p}\|_{\mathrm{HS}}^2
=\chi_1(2s_j)
=\frac{x_j}{4(x_j^2-1)^{3/2}},
\qquad
x_j=x_1+(j-1)v,\quad j\geq1.
\tag{16c}
\]

Here $\chi_1(t)=e^{-t}(1+e^{-t})/(1-e^{-t})^3$ is the one-particle scalar character. Since $x/(x^2-1)^{3/2}$ decreases on $(1,\infty)$, summing the first term and the remaining integral gives

\[
\sum_{j\geq1}\|e^{ak}e^{-jb p}\|_{\mathrm{HS}}^2
\leq L(a,z):=
\frac{x_1}{4(x_1^2-1)^{3/2}}
+\frac1{4v\sqrt{x_1^2-1}}<\infty.
\tag{16d}
\]

Equations (16a) and (16d), together with $n_{2b}(p)=\sum_{j\geq1}e^{-2jb p}$, prove the trace-class estimate

\[
\boxed{
\operatorname{Tr}_{\mathfrak h}
\bigl[F_\gamma(k)^{1/2}n_{2b}(p)F_\gamma(k)^{1/2}\bigr]
\leq\gamma(3+a^{-1})L(a,z),
\quad0<\gamma\leq a.
}
\tag{16e}
\]

The trace is over the complex one-particle Hilbert space. Each summand is the squared Hilbert–Schmidt norm of $F_\gamma(k)^{1/2}e^{-jb p}$, so the estimate includes its domain closure and does not presume that $n_{2b}(p)$ is bounded globally.

Thus the one-particle factor (11) is a contraction whenever

\[
\boxed{
0<\gamma\leq\gamma_0(z):=
\min\left\{a,\frac1{(3+a^{-1})L(a,z)}\right\}.
}
\tag{16f}
\]

For any number of independent scalar species the operator in (15) is a direct sum of identical one-species operators. The norm bound and the interval (16f) remain unchanged; one must use the one-species trace estimate before taking this direct sum.

Combining (10) with this estimate proves the full free-scalar Minkowski heat map (13), with constant one and an order interval independent of the species number, at every fixed $b/R>0$. For example, the displayed constants allow $0<\gamma\leq1/8$, equivalently $1<q\leq8/7$, whenever $b\geq R$. At small $b/R$, the sufficient endpoint behaves as $\gamma_0(b/R)\sim\pi^{-1}(b/R)^4$. These are intentionally nonoptimal bounds.

## Why the established Gross curve is too expensive

The equal-temperature tensorized $2$-logarithmic Sobolev result supplies the sufficient first-chaos damping

\[
d^{\mathrm G}_\gamma(\beta)
=\exp\left[-\frac{\beta\,\operatorname{artanh}\gamma}
{4\tanh(\beta/4)}\right].
\tag{17}
\]

If substituted for (8), the required multiplier in (11) would grow on the negative modular tail as

\[
\frac{e^{-\gamma|k|/4}}{d^{\mathrm G}_\gamma(|k|)}
\sim\exp\left[\frac{\operatorname{artanh}\gamma-\gamma}{4}|k|\right].
\tag{18}
\]

The exponent is strictly positive for every $\gamma>0$. The sharp $2$-logarithmic Sobolev theorem therefore still demands extra damping in the commutant direction when translated into the one-sided vector norm. Equation (8) removes precisely this residual exponential. This calculation explains why retaining the full $u$-dependence is substantive, rather than merely improving a constant. It does not prove failure of the desired Minkowski heat map.

The one-oscillator estimates of [Sun, Xu and Zhang, arXiv:2602.16329v1, Theorem 1.1 and Corollary 1.2](https://arxiv.org/html/2602.16329v1#S1) concern a broader family of Ornstein–Uhlenbeck generators, with temperature-dependent constants and separate mean-zero and unrestricted-input bounds. They provide neither the sharp damping (8) nor the tensorization and continuum assertion (10).

## Limit of a termwise form comparison

The sharp $u$-constant cannot be recovered from the sharp $2$-constant by simply improving the usual termwise Stroock–Varopoulos inequality. In an eigenbasis of an arbitrary density $\rho$, one contribution associated with a matrix element $a_{ij}$ has the form

\[
\frac{u u'}4
\bigl(X^{1/u}-Y^{1/u}\bigr)
\bigl(X^{1/u'}-Y^{1/u'}\bigr)|a_{ij}|^2,
\qquad
X=e^{-\beta/2}\rho_i,\quad Y=e^{\beta/2}\rho_j.
\tag{19}
\]

At $u=2$ its scalar coefficient is $(\sqrt X-\sqrt Y)^2$. For every $u>1$,

\[
\lim_{X/Y\to1}
\frac{\frac{u u'}4
(X^{1/u}-Y^{1/u})(X^{1/u'}-Y^{1/u'})}
{(\sqrt X-\sqrt Y)^2}=1.
\tag{20}
\]

For $u\ne2$ and $\beta>0$, the ratio $\alpha_u(\beta,c)/\alpha_2(\beta,c)$ from (5) is strictly greater than one. Thus no scalar inequality improving every term in (19) by this ratio is available. This rules out that particular shortcut from the established tensorized $2$-constant to the sharp $u$-constants. The finite-qubit and continuum arguments used above instead prove the hypercontractive curve (10) directly.

## Scope of the thermal application

The theorem controls every global heat-damped vector, with a finite exponential-energy budget as in (13a). Applying it to a global canonical mixture still incurs the partition ratio derived in [heat-map-renyi.md](heat-map-renyi.md); the theorem does not make that ratio uniform in spatial volume. The separate free local thermal Rényi theorem avoids that loss by exploiting the Gaussian thermal covariance. Neither argument transfers automatically to interacting SYM, whose full field algebra and physical Hamiltonian are not the free CCR second quantization used here.
