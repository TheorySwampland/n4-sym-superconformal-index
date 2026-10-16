# Ward kernel and exact plethystic trace

This note gives an exact all-order representation of the Ward correction from [ward-bound.md](ward-bound.md) and [ward-semigroup.md](ward-semigroup.md). A trace over two symmetric-function spaces becomes a single paired skew Macdonald kernel. Its skew diagram is removed directly from a partition of width at most $N$; intermediate widths $N+h$ and independent forward/return ordering labels disappear from the formula. The representation does not yet prove a fixed-radius $\exp(O(N))$ bound. It identifies a thermally summed skew-kernel estimate sufficient for such a bound, and a factorial obstruction to bounding each skew diagram separately. These derivations await independent review.

## Convention

Use dual Macdonald parameters $(q,s)=(t,v)$ and

$$
\chi_m^\vee=\frac{1-q^m}{1-s^m},
\qquad
\langle p_\rho,p_\sigma\rangle_{q,s}
=\delta_{\rho\sigma}z_\rho\prod_m(\chi_m^\vee)^{n_m(\rho)}.
$$

The bases $P_\lambda,Q_\lambda$ are dual for this bilinear scalar product. All pairings below are bilinear, not Hermitian. Define skew functions by coproduct and adjunction, for example

$$
P_\lambda[X+Y]=\sum_\alpha P_\alpha[X]P_{\lambda/\alpha}[Y],
\qquad
\langle Q_{\lambda/\alpha},F\rangle
=\langle Q_\lambda,P_\alpha F\rangle.
$$

Let $B_N=\mathsf P_N^\vee$ have eigenvalue $r_\lambda=r_N(\lambda')$, including its zero value for $\lambda_1>N$. The Ward correction, without its already explicit scalar prefactors, is

$$
\mathcal C_N
=\operatorname{Tr}\left[u^D\exp\left(\sum_{m\ge1}\log(1+b_m)G_m\right)B_N\right],
\qquad
G_m(B)=\partial_{p_m}[B,p_m],
$$

where

$$
b_m=\frac{z^m(1-L^m)}{1-z^m},
\qquad
r_m^{\mathrm{osc}}=1+b_m=\frac{1-(Lz)^m}{1-z^m}.
$$

The notation $r_m^{\mathrm{osc}}$ distinguishes the oscillator rescaling from the partition eigenvalue $r_\lambda$. The formulas can first be read with $u,z,L$ independent. Substituting $L=tu/v$ recovers the index variables and their original Laurent grading.

## Coherent kernel

For an operator $B$ on the symmetric-function algebra, use the kernel characterized by

$$
K_B(X,Y)=\sum_\lambda (BP_\lambda)[X]Q_\lambda[Y].
$$

In a single power-sum mode write $x=p_m(X)$, $y=p_m(Y)$, and $c=m\chi_m^\vee$. Left differentiation is $\partial_x$, left multiplication is $x$, and right multiplication by $p_m$ is $c\partial_y$. Hence the generator acts on the kernel as

$$
G_m= c\partial_x\partial_y-x\partial_x-1.
$$

For $r=\exp(\tau)$ its exact semigroup is

$$
\boxed{\quad
(e^{\tau G_m}K)(x,y)
=r^{-1}\left[\exp\left(c(1-r^{-1})\partial_x\partial_y\right)K\right](x/r,y).
\quad}
$$

Indeed $A=-x\partial_x-1$ and $H=c\partial_x\partial_y$ satisfy $[A,H]=H$, giving $e^{\tau(A+H)}=e^{\tau A}e^{(1-e^{-\tau})H}$. This formula includes every commutator order and pairs the two sides through one heat contraction.

The weighted trace of a kernel is obtained by applying $\exp(cu^m\partial_x\partial_y)$ and evaluating at $x=y=0$. Thus the semigroup replaces the contraction weight $u^m$ by

$$
w_m=1-(r_m^{\mathrm{osc}})^{-1}+u^m(r_m^{\mathrm{osc}})^{-1}
=u^m+\frac{z^m(1-u^m)(1-L^m)}{1-(Lz)^m}.
$$

With $\mathsf Wp_\rho=\prod_mw_m^{n_m(\rho)}p_\rho$, this recovers

$$
\mathcal C_N=\prod_m(r_m^{\mathrm{osc}})^{-1}\operatorname{Tr}(\mathsf W B_N).
$$

The next representation keeps the correlated mode weights intact and makes a finite-width skew diagram visible.

## Two-copy identity

Let $\Gamma_C$ be the algebra homomorphism on two symmetric-function copies defined mode by mode by

$$
\begin{aligned}
p_m(X)&\longmapsto u^mp_m(X)+(1-u^m)p_m(Y),\\
p_m(Y)&\longmapsto z^m(1-L^m)p_m(X)+(Lz)^mp_m(Y).
\end{aligned}
$$

Equivalently, it makes the plethystic substitutions

$$
X\longmapsto uX+Y-uY,
\qquad
Y\longmapsto zX-LzX+LzY.
$$

Then

$$
\boxed{\quad
\mathcal C_N=(z;z)_\infty
\operatorname{Tr}_{\Lambda_X\otimes\Lambda_Y}
\left[\Gamma_C(B_N\otimes1)\right].
\quad}
$$

Here $(a;a)_\infty=\prod_{m\ge1}(1-a^m)$. The identity is formal in $u,z$; an analytic use still requires convergence of the indicated trace or a bound for its regrouped coefficients.

To prove it, consider any $2\times2$ scalar matrix $A$ and the substitution $(x,y)\mapsto(A_{11}x+A_{12}y,A_{21}x+A_{22}y)$. Its diagonal coefficient on $x^ky^l$ is

$$
\sum_{j\ge0}\binom kj\binom lj
A_{11}^{k-j}(A_{12}A_{21})^j A_{22}^{l-j}.
$$

Summing $l\ge0$ gives

$$
\frac1{1-A_{22}}
\left(A_{11}+\frac{A_{12}A_{21}}{1-A_{22}}\right)^k.
$$

The partial trace in the second variable is therefore a scalar factor times a diagonal rescaling in the first. For the matrix defining $\Gamma_C$,

$$
A_{22}=(Lz)^m,
\qquad
A_{11}+\frac{A_{12}A_{21}}{1-A_{22}}=w_m.
$$

Multiplying over the modes yields

$$
\operatorname{Tr}_{Y}\Gamma_C=(Lz;Lz)_\infty^{-1}\mathsf W.
$$

Since $\prod_m(r_m^{\mathrm{osc}})^{-1}=(z;z)_\infty/(Lz;Lz)_\infty$, the claimed identity follows. It holds for any degree-preserving $B$ for which the formal traces make sense, not just $B_N$.

The identity check $B=1$ is exact: mode by mode,

$$
\det(1-C_m)=(1-u^m)(1-z^m).
$$

Thus the double trace is $Z(u)Z(z)$, and its prefactor $(z;z)_\infty$ leaves $Z(u)$, as required because every $G_m$ annihilates the identity.

## Paired skew expression

Expand the two-copy trace in the $P_\lambda(X)P_\mu(Y)$ basis. Coproduct and adjunction give

$$
\begin{aligned}
&\operatorname{Tr}_{X,Y}\left[\Gamma_C(B_N\otimes1)\right]\\
&=\sum_{\lambda,\mu}\ \sum_{\alpha\subseteq\lambda,\,\beta\subseteq\mu}
r_\lambda u^{|\alpha|}z^{|\mu|}L^{|\beta|}\\
&\hspace{1.2cm}\times
\left\langle Q_{\lambda/\alpha},
P_{\mu/\beta}[(1-L)X]\right\rangle
\left\langle Q_{\mu/\beta},
P_{\lambda/\alpha}[(1-u)X]\right\rangle.
\end{aligned}
$$

Both factors vanish unless $d=|\lambda|-|\alpha|=|\mu|-|\beta|$. In particular, $\lambda/\alpha$ is a deletion from the initial width-$N$ partition. There is no sum over independently ordered forward and return box histories.

The auxiliary skew pair can also be summed exactly. For homogeneous symmetric functions $F,G$ of degree $d$, and plethystic alphabets $A,B$, one has

$$
\begin{aligned}
&\sum_{\mu,\beta}h^{|\beta|}
\langle F,P_{\mu/\beta}[AX]\rangle
\langle Q_{\mu/\beta},G[BX]\rangle\\
&\qquad=Z(h)
\left\langle F,G\left[\frac{AB}{1-h}X\right]\right\rangle.
\end{aligned}
$$

To verify this, the left side is the thermal trace of an adjoint multiplication followed by a multiplication. Check $F=p_\rho$, $G=p_\sigma$ and use linearity. The trace vanishes for $\rho\ne\sigma$; for equal partitions it is $Z(h)z_\rho\chi_\rho^\vee\prod_m(1-h^m)^{-n_m(\rho)}$, with the two alphabet specializations multiplying the respective power sums. This proves the identity without positivity or a change-of-basis estimate.

Apply it with $F=Q_{\lambda/\alpha}$, $G=P_{\lambda/\alpha}$, $A=1-L$, $B=1-u$, and $h=Lz$. Since $z^{|\mu|}L^{|\beta|}=z^d h^{|\beta|}$, the exact single-skew result is

$$
\boxed{\quad
\mathcal C_N=
\frac{(z;z)_\infty}{(Lz;Lz)_\infty}
\sum_{\lambda:\lambda_1\le N}r_\lambda
\sum_{\alpha\subseteq\lambda}u^{|\alpha|}
\left\langle Q_{\lambda/\alpha},
P_{\lambda/\alpha}[\Xi X]\right\rangle,
\quad}
$$

where

$$
p_m(\Xi)=\frac{z^m(1-L^m)(1-u^m)}{1-(Lz)^m}=w_m-u^m.
$$

The covariance alphabet $\Xi$ includes the factor $1-u^m$ before any norm is taken. The formula is all-order, but replacing that factor immediately by its independent coefficient norm would discard exactly the remaining thermal cancellation.

## Width count and remaining estimate

At fixed $\lambda_1\le N$, the number of $\alpha\subseteq\lambda$ with $|\lambda/\alpha|=d$ obeys

$$
\#\{\alpha\subseteq\lambda:|\lambda/\alpha|=d\}
\le\binom{N+d-1}{d}.
$$

Indeed the column deletions $c_i=\lambda_i'-\alpha_i'$ form a weak composition of $d$ into $N$ parts. The partition inequalities restrict these compositions further. This count is independent of the height and degree of $\lambda$.

It is false, however, that the paired skew kernel itself has a bound $C^d$ uniformly over these shapes. Already in the Schur specialization, a skew diagram consisting of $d$ mutually disconnected boxes has skew function $p_1^d$. Therefore

$$
\left\langle s_{\lambda/\alpha},
s_{\lambda/\alpha}[\Xi X]\right\rangle
=d!\,p_1(\Xi)^d.
$$

Such diagrams occur among deletions of separated removable corners of a staircase. Bounding each shape first reproduces a factorial loss. The thermal sum and the factors $1-u^m$ must remain coupled.

A precise sufficient replacement can be stated by introducing an independent variable $h$ and the alphabet

$$
p_m(\mathcal A)=\frac{(1-L^m)(1-u^m)}{1-h^m}.
$$

Define the complete thermal layer of skew degree $d$ by

$$
\mathcal J_{N,d}(u,L,h;q,s)
=\sum_{\lambda:\lambda_1\le N}r_\lambda
\sum_{\substack{\alpha\subseteq\lambda\\|\lambda/\alpha|=d}}
u^{|\alpha|}
\left\langle Q_{\lambda/\alpha},
P_{\lambda/\alpha}[\mathcal A X]\right\rangle.
$$

Then $\mathcal C_N$ is the scalar product factor above times $\sum_{d\ge0}z^d\mathcal J_{N,d}(u,L,Lz;q,s)$. It would suffice to prove, in independent coefficient norms after this thermal summation,

$$
\boxed{\quad
\|\mathcal J_{N,d}\|
\le M(T,U,V,L_0,H)\,C(V,L_0,H)^d
\binom{N+d-1}{d},
\quad}
$$

with $M$ independent of $N,d$ and $C$ independent of $T,U<1$. Here $L_0$ and $H<1$ are the radii of $L$ and $h$. The physical substitution is controlled by taking $L_0\ge TU/V$ and $H\ge L_0R$. If $RC<1$, summing the displayed majorant gives

$$
M(1-RC)^{-N},
$$

and the explicit scalar factor has finite norm when $R,H<1$. The resulting $\exp(O(N))$ cost would be sufficient for zero $N^2$ pressure. Neither the width count nor the coherent-kernel identity proves the boxed layer estimate. Its content is the cancellation of the disconnected-skew factorial after the thermal sum; treating the two pairings or the factor $1-u^m$ independently would miss it.

## Terminating spectral kernel

For possible comparison with hypergeometric or transfer-kernel identities, the diagonal kernel itself has a useful exact form. For $\lambda_1\le N$, the dual eigenvalue is

$$
r_\lambda=
\prod_{(i,j)\in\lambda}
\frac{1-q^{N-j+1}s^{i-1}}{1-q^{N-j}s^i}.
$$

Outside this width cutoff the eigenvalue is defined to be zero. The evaluation product

$$
P_\lambda[(1-a)/(1-s)]
=\frac{\prod_{(i,j)\in\lambda}(s^{i-1}-a q^{j-1})}
{\prod_{\square\in\lambda}(1-q^{a(\square)}s^{\ell(\square)+1})}
$$

rewrites the eigenvalue, for generic nonzero parameters, as

$$
r_\lambda=
\left(\frac qs\right)^{|\lambda|}
\frac{P_\lambda[(1-q^{-N})/(1-s)]}
{P_\lambda[(1-q^{1-N}/s)/(1-s)]}.
$$

This is an algebraic rewriting, not a coefficient-norm estimate: its negative parameter powers are inappropriate for taking absolute coefficients before cancellation. The original product is the regular definition. Its numerator terminates at $\lambda_1=N+1$, so

$$
K_{B_N}(X,Y)=\sum_{\lambda:\lambda_1\le N}
r_\lambda P_\lambda[X]Q_\lambda[Y]
$$

is a terminating Macdonald hypergeometric kernel in the width direction.

At $s=0$, the weight depends only on $W=\lambda_1$:

$$
r_\lambda=\frac{(q;q)_N}{(q;q)_{N-W}}\,\mathbf1_{\{W\le N\}}.
$$

Consequently the exact grand-rank identity is

$$
\sum_{N\ge0}\frac{\xi^N}{(q;q)_N}B_N
=\frac{\xi^{\mathsf W_{\rm width}}}{(\xi;q)_\infty},
$$

where $\mathsf W_{\rm width}P_\lambda=\lambda_1P_\lambda$. It follows directly by setting $N=W+k$ in the geometric $q$-binomial sum. Combining it with the two-copy formula gives

$$
\sum_{N\ge0}\frac{\xi^N}{(q;q)_N}\mathcal C_N
=\frac{(z;z)_\infty}{(\xi;q)_\infty}
\operatorname{Tr}_{X,Y}
\left[\Gamma_C\left(\xi^{\mathsf W_{\rm width}}\otimes1\right)\right].
$$

This retains all correlated mode activities. No determinant evaluation or uniform analytic estimate for this width-weighted trace is asserted here. For $s>0$ the separate column-height factors in $r_\lambda$ must also be retained.

## Periodic Schur identification at s=0

There is an exact established identification of the terminating kernel with a finite-width periodic Schur kernel. [Imamura–Mucciconi–Sasamoto, arXiv:2106.11913v2, Theorem 1.1](https://arxiv.org/html/2106.11913v2#S1.SS1) proves

$$
\sum_{\mu,\nu:\,\mu_1+\nu_1\le N}
q^{|\nu|}P_\mu[X;q,0]Q_\mu[Y;q,0]
=
\sum_{\lambda_1\le N}\ \sum_{\rho\subseteq\lambda}
q^{|\rho|}s_{\lambda/\rho}[X]s_{\lambda/\rho}[Y].
$$

Their Remark 1.2 permits arbitrary symmetric-function specializations. Summing $\nu$ at fixed $\mu$ gives $1/(q;q)_{N-\mu_1}$, since partitions of width at most $k$ have generating function $(q;q)_k^{-1}$. Hence their theorem gives precisely

$$
\boxed{\quad
K_{B_N}(X,Y)
=(q;q)_N
\sum_{\lambda_1\le N}\ \sum_{\rho\subseteq\lambda}
q^{|\rho|}s_{\lambda/\rho}[X]s_{\lambda/\rho}[Y],
\qquad s=0.
\quad}
$$

Thus this branch is an exact periodic-Schur transfer problem, rather than merely an analogy with a particle process. It is important to use the entire weighted restricted sum: applying a width cutoff to an unrestricted Cauchy product would not produce this identity.

There is also an elementary particle normalization. Put $g_0=N-\lambda_1$ and $g_i=\lambda_i-\lambda_{i+1}$ for $i\ge1$. Since $b_\lambda(q,0)=\prod_{i\ge1}(q;q)_{g_i}^{-1}$,

$$
r_\lambda b_\lambda
=\frac{(q;q)_N}{\prod_{i\ge0}(q;q)_{g_i}}
=\begin{bmatrix}N\\g_0,g_1,\ldots\end{bmatrix}_q.
$$

The $N$ column particles, including $g_0$ particles of height zero, therefore enter through a Gaussian multinomial polynomial. This cancellation occurs before introducing any kernel norm.

The theorem does not by itself bound the Ward trace. The trace functional contracts the two alphabets with covariance $m(1-q^m)w_m$. This contraction is not evaluation at two fixed nonnegative specializations, so the probabilistic normalization of the periodic Schur measure cannot immediately be used as an absolute coefficient bound. The needed continuation is a bound for this contracted finite-width periodic kernel that preserves the factor $1-q^m$ and the correlated $w_m$. A norm of the two skew Schur factors taken before this contraction can reintroduce the disconnected-skew factorial already displayed above.

### Degree-two fermion obstruction

The power-sum multiplier $\mathcal W$ is generically not a charge-preserving fermionic Gaussian operator under the usual boson–fermion correspondence. Here a fermionic Gaussian operator means a scalar multiple of the exterior lift of a linear one-particle map, equivalently an appropriate exponential of a charge-preserving fermion bilinear. Such an operator sends every decomposable semi-infinite wedge to a decomposable wedge or zero.

The Schur vectors $s_{(2)}$ and $s_{(1,1)}$ correspond to decomposable wedges. Since

$$
s_{(2)}=\frac{p_1^2+p_2}{2},
\qquad
s_{(1,1)}=\frac{p_1^2-p_2}{2},
$$

the exact multiplier $\mathcal W p_\rho=\prod_m w_m^{n_m(\rho)}p_\rho$ gives

$$
\mathcal W s_{(2)}
=A\,s_{(2)}+B\,s_{(1,1)},
\qquad
A=\frac{w_1^2+w_2}{2},
\quad
B=\frac{w_1^2-w_2}{2}.
$$

After removing their common tail $e_{-5/2}\wedge e_{-7/2}\wedge\cdots$, these two Schur wedges are

$$
e_{3/2}\wedge e_{-3/2},
\qquad
e_{1/2}\wedge e_{-1/2}.
$$

Their supports are disjoint in a four-dimensional quotient. The square of their linear combination in the exterior algebra is a nonzero four-vector times $2AB$. Thus this combination is decomposable only if $AB=0$. A necessary condition for $\mathcal W$ to be fermionic Gaussian is therefore

$$
w_2^2=w_1^4.
$$

For the Ward activities,

$$
w_m=u^m+
\frac{z^m(1-u^m)(1-L^m)}{1-(Lz)^m},
$$

one has

$$
w_1=u+(1-u)(1-L)z+O(z^2),
\qquad
w_2=u^2+O(z^2),
$$

and consequently

$$
\boxed{\quad
w_1^4-w_2^2
=4u^3(1-u)(1-L)z+O(z^2).
\quad}
$$

For generic $u\notin\{0,1\}$ and $L\ne1$, the necessary condition already fails at first transverse order. Multiplying $\mathcal W$ by the scalar Pochhammer prefactor leaves this obstruction intact. At $z=0$, $\mathcal W=u^D$ does satisfy the condition, as expected.

This rules out identifying the Ward multiplier itself with an ordinary free-fermion transfer operator. It leaves open interacting $q$-boson representations, enlarged auxiliary spaces, and determinant identities for particular matrix elements or traces. In particular, the periodic Schur identity above remains exact, but its subsequent covariance contraction requires an additional estimate; free-fermion Gaussianity does not survive that operation in general.
