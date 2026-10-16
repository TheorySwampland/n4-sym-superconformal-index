# Ward cluster and periodic Schur contraction

This note records two exact all-order consequences of [ward-kernel.md](ward-kernel.md): the complete rank-one contraction and the return from its periodic-Schur representation to the original interacting Schur trace. The second identity locates an obstruction to using an uncontracted free-fermion determinant as a norm estimate. Neither identity establishes a fixed positive transverse radius with subquadratic rank growth. The remaining requirement is a bound on the paired contraction before its cancellations are separated.

## Parameter convention

Use dual Macdonald parameters $(q,s)=(t,v)$ and the scalar product

$$
\langle p_\rho,p_\sigma\rangle_{q,s}
=\delta_{\rho\sigma}z_\rho
\prod_m\left(\frac{1-q^m}{1-s^m}\right)^{n_m(\rho)}.
$$

Write $h=Lz$ and keep $u,z,h$ independent during the algebra. This avoids singular intermediate powers when the physical relation $h=quz/s$ is subsequently used. The oscillator weights and scalar prefactor are

$$
w_m=u^m+\frac{(z^m-h^m)(1-u^m)}{1-h^m},
\qquad
F(z,h)=\frac{(z;z)_\infty}{(h;h)_\infty}.
$$

For $\mathsf Wp_\rho=\prod_mw_m^{n_m(\rho)}p_\rho$ and the diagonal finite-rank Macdonald correction $B_N$, the exact Ward correction is

$$
\mathcal C_N=F(z,h)\operatorname{Tr}(\mathsf W B_N).
$$

Its coherent kernel is

$$
K_N(X,Y)=\sum_{\lambda:\lambda_1\le N}
r_\lambda P_\lambda(X)Q_\lambda(Y),
\qquad
r_\lambda=\prod_{(i,j)\in\lambda}
\frac{1-q^{N-j+1}s^{i-1}}{1-q^{N-j}s^i}.
$$

The trace pairs the two alphabets with mode covariance $m(1-q^m)w_m/(1-s^m)$. Thus the relevant object is a paired kernel; a bound for either alphabet separately does not estimate this trace at the required radius.

## Exact rank-one contraction

For $N=1$, the surviving partitions are columns $\lambda=(1^k)$. Here $P_{(1^k)}=e_k$, and

$$
r_{(1^k)}=\frac{(q;s)_k}{(s;s)_k}
=\langle e_k,e_k\rangle_{q,s}.
$$

The last equality follows by expanding

$$
\sum_{k\ge0}\langle e_k,e_k\rangle_{q,s}x^k
=\exp\left(\sum_{m\ge1}\frac{1-q^m}{1-s^m}\frac{x^m}{m}\right)
=\frac{(qx;s)_\infty}{(x;s)_\infty}.
$$

Consequently the finite-rank weight cancels the column Gram norm exactly:

$$
K_1(X,Y)=\sum_{k\ge0}e_k(X)e_k(Y).
$$

Applying the Ward contraction and then setting the auxiliary degree variable to one gives

$$
\boxed{\quad
\mathcal C_1
=F(z,h)\exp\left(\sum_{m\ge1}
\frac{1-q^m}{1-s^m}\frac{w_m}{m}\right).
\quad}
$$

This is an all-order identity, including the dependence among the physical mode activities. It also has a direct coefficient-norm estimate at $|q|\le1$. For radii $|u|=U<1$, $|s|=V<1$, $|z|=R<1$, and $|h|=H<1$, put

$$
W_m=U^m+\frac{(R^m+H^m)(1+U^m)}{1-H^m}.
$$

Then

$$
\|\mathcal C_1\|
\le
\prod_{m\ge1}\frac{1+R^m}{1-H^m}
\exp\left(\sum_{m\ge1}\frac{2W_m}{m(1-V^m)}\right)<\infty.
$$

The constant may diverge as $U\uparrow1$, which is allowed for a fixed-radius rank-pressure problem. This solved one-column contraction does not imply a product over the $N$ columns: general Macdonald columns interact, and that interaction is the missing estimate.

## Periodic Schur identity at $s=0$

At $s=0$, let $\phi_N=(q;q)_N$. The finite-rank multiplier depends only on the width:

$$
r_\lambda=\frac{\phi_N}{\phi_{N-\lambda_1}}
\mathbf1_{\{\lambda_1\le N\}}.
$$

Theorem 1.1 of Imamura, Mucciconi, and Sasamoto identifies its complete kernel as

$$
\boxed{\quad
\frac{K_N(X,Y)}{\phi_N}
=\sum_{\substack{\lambda,\rho\\\rho\subseteq\lambda,\ \lambda_1\le N}}
q^{|\rho|}s_{\lambda/\rho}(X)s_{\lambda/\rho}(Y).
\quad}
$$

Their unrestricted auxiliary partition sum at width $N-\mu_1$ is $1/(q;q)_{N-\mu_1}$, which gives precisely the multiplier on the left. Remark 1.2 permits arbitrary symmetric-function specializations. The derivation and primary reference are also recorded in [ward-kernel.md](ward-kernel.md). [Source: Theorem 1.1 and Remark 1.2, arXiv:2106.11913v2](https://arxiv.org/html/2106.11913v2#S1.SS1).

Let $\langle\ ,\ \rangle_{\rm H}$ be the Hall scalar product and define $\Psi_a p_m=a_mp_m$. The exact contracted form is therefore

$$
\mathcal C_N
=F(z,h)\phi_N
\sum_{\lambda:\lambda_1\le N}\ \sum_{\rho\subseteq\lambda}
q^{|\rho|}
\left\langle s_{\lambda/\rho},
\Psi_a s_{\lambda/\rho}\right\rangle_{\rm H},
\qquad
a_m=(1-q^m)w_m.
$$

The factor $1-q^m$ in this covariance belongs to the contraction. It must not be discarded when estimating a periodic-Schur expression.

## Exact return to the Schur trace

For every partition $\lambda$ and every mode sequence $a_m$, the following identity is formal and exact:

$$
\boxed{\quad
\sum_{\rho\subseteq\lambda}q^{|\rho|}
\left\langle s_{\lambda/\rho},
\Psi_a s_{\lambda/\rho}\right\rangle_{\rm H}
=\left\langle s_\lambda,\Psi_b s_\lambda\right\rangle_{\rm H},
\qquad b_m=q^m+a_m.
\quad}
$$

To prove it, regard $a_m$ as the power sums of an alphabet $A$. The Schur coproduct gives

$$
s_\lambda[qX+AX]
=\sum_{\rho\subseteq\lambda}q^{|\rho|}
s_\rho(X)s_{\lambda/\rho}[AX].
$$

Pair this with $s_\lambda(X)$ and use the adjunction defining a skew Schur function. This proves the displayed identity without a positivity assumption or an estimate on a change of basis.

For the Ward covariance one obtains

$$
b_m=q^m+(1-q^m)w_m
=1-\frac{(1-q^m)(1-u^m)(1-z^m)}{1-h^m},
$$

and hence

$$
\boxed{\quad
\mathcal C_N
=F(z,h)(q;q)_N
\sum_{\lambda:\lambda_1\le N}
\left\langle s_\lambda,\Psi_b s_\lambda\right\rangle_{\rm H}.
\quad}
$$

Schur transposition changes the width restriction to a length restriction and commutes with $\Psi_b$. Expanding the Cauchy exponential therefore identifies the remaining sum with the Haar double-trace integral

$$
\sum_{\lambda:\lambda_1\le N}
\langle s_\lambda,\Psi_b s_\lambda\rangle_{\rm H}
=\int_{U(N)}
\exp\left(\sum_{m\ge1}\frac{b_m}{m}
\operatorname{Tr}U^m\operatorname{Tr}U^{-m}\right)dU.
$$

The equality can first be read as a formal series. An analytic use requires the usual convergence of its mode sum. In the physical $s\to0$, $z\to0$ scaling with $h=quz/s$ fixed, its symbol is exactly the Macdonald letter $b_m=1-(1-q^m)(1-u^m)/(1-h^m)$.

Thus the periodic-Schur representation does expose an exact fermionic structure before contraction, but summing its covariance reproduces the interacting Haar trace. The determinant alone supplies no exponential-in-rank estimate. A useful application would require a bound on the Gaussian or paired contraction that retains cancellation and survives the width cutoff. Taking absolute values of the uncontracted specializations, or treating its determinant as unchanged under covariance averaging, does not provide such a bound.

## Remaining cluster requirement

The gap-occupation majorant in [ward-semigroup.md](ward-semigroup.md) already sums to an exponential in $N$ if matched histories have one rising-factorial weight and one physical factorial denominator. The skew formula in [ward-kernel.md](ward-kernel.md) removes the independently ordered forward and return histories exactly. What is still unproved is that its thermal contraction admits that majorant.

One possible sufficient estimate is, with $\mathcal J_{N,d}$ denoting the complete thermally summed skew layer from that note,

$$
\|\mathcal J_{N,d}\|
\le M\,A(V)^N C(V,H)^d\binom{N+d-1}{d},
$$

where $M$ may depend on the fixed tangential radii but $C$ does not deteriorate as those two radii approach one. The harmless factor $A(V)^N$ permits the already proved finite-rank multiplier cost. Summing over $d$ would then give $M A(V)^N(1-RC)^{-N}$. The disconnected-skew factor $d!$ exhibited in ward-kernel.md shows why this estimate must follow thermal summation; a pointwise $C^d$ bound for each skew diagram is false. Neither the exact rank-one calculation nor the periodic-Schur identity proves the estimate.

## Denominator swap and small-base route

The physical balancing relation is $h=quz/s$. The two denominator fugacities $s$ and $h$ enter the original letter symmetrically. Thus one can formulate the Macdonald expansion with base $h$ and complementary denominator $s$, instead of using base $s$. This exact symmetry changes which fixed base controls the constants; it does not itself bound the perturbation.

In the scaling $|s|=V\to0$, $|z|=Vw$, with the two tangential radii tending to one, the other denominator radius tends to $w$. At $V=0$ the letter is the Macdonald expression

$$
1-\frac{(1-q)(1-u)}{1-quw}.
$$

Its zero rank pressure is already controlled by the Macdonald argument. The swapped formulation would need a uniform all-order neighborhood of that limit. Suppose, conditionally, that at fixed base radius $H<1$ there were a transverse radius $\delta(H)>0$ with subquadratic rank growth uniformly as the tangential radii approach one. In the swapped chart the perturbing numerator radius remains $R=Vw$, while the complementary denominator radius is $V$.

The entropy comparison motivating this route requires

$$
w>\exp\left(-\frac{\pi^2}{\log(1/V)}\right).
$$

Therefore a bound only at a fixed $w<1$ does not cross that threshold as $V\to0$. A sufficient scale for the hypothetical neighborhood would be

$$
\limsup_{H\uparrow1}(1-H)\log\frac1{\delta(H)}<\pi^2.
$$

Indeed, choose a constant $c$ strictly between this limsup and $\pi^2$, and take $1-w\sim c/\log(1/V)$. Then $w$ lies above the comparison threshold, while $\delta(w)$ is asymptotically larger than $Vw$. A polynomial deterioration of $\delta(H)$ in $1-H$ would satisfy the condition; an exponential deterioration $\delta(H)\approx\exp[-C/(1-H)]$ would require $C<\pi^2$. This is a criterion for a future analytic estimate, not an established neighborhood or a counterexample. No such all-order estimate has been proved in the present attempt.
