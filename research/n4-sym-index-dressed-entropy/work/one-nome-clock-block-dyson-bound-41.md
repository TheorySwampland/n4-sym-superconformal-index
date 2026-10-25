# Clock-block period and a uniform signed Dyson bound

Date: 2026-10-25. For $N=KM$ particles arranged in $M$ translated real $K$-clocks, the complete center integral has an exact positive-Dyson reference. Its physical normalization simplifies to

$$
\mathcal P_{M,K}
=\frac1{\mathcal C}\frac{K^N}{(K!)^M}\,(1+\varepsilon_{M,K}),
\qquad
\varepsilon_{M,K}=O_\theta\!\left(e^{-K\theta/17}+Ne^{-N\theta/17}\right).
$$

The error is uniform in $M$, and the explicit bound below proves eventual nonvanishing whenever $K\to\infty$. In particular, every condition $K\ge c\log N$ with fixed $c>0$ suffices along integer factorizations $N=KM$. This controls the complete signed source over all block centers, rather than only one center configuration.

This is a restricted period with a specified center measure. It is not the full index: the restriction removes $N-M$ particle directions. At its equally spaced center saddle it retains only full-clock Fourier modes divisible by $K$, so it omits the first unstable mode when that mode occurs in the unrestricted problem. The entry was reread in full. This new analytic derivation awaits separate review.

## Physical source and normalization

Keep the actual one-nome parameters

$$
p=e^{-\theta/17-5\pi i/102},\qquad q=p^{50},\qquad
\xi=ie^{-\theta},\qquad \xi^3=pq,
\qquad\theta>0.
$$

Write

$$
f_r=1-\frac{(1-\xi^r)^3}{(1-p^r)(1-q^r)},\qquad
H(v)=|1-e^{2\pi iv}|^2=4\sin^2\pi v.
\tag{1}
$$

On the real circle the exact physical pair weight has the absolutely convergent factorization

$$
W(v)=H(v)\exp\left[
\sum_{r\ge1}\frac{f_r}{r}
\left(e^{2\pi irv}+e^{-2\pi irv}\right)\right].
\tag{2}
$$

Let $W^{[K]}$ denote the pair weight with $(p,q,\xi)$ replaced by $(p^K,q^K,\xi^K)$, and put

$$
\mathcal C_K=(p^K;p^K)_\infty(q^K;q^K)_\infty
\Gamma_e(\xi^K;p^K,q^K)^3,
\qquad\mathcal C=\mathcal C_1.
$$

Expanding the convergent products and using $\xi^3=pq$ gives the exact branch-normalized identity

$$
\boxed{\log\mathcal C_K=\sum_{r\ge1}\frac{f_{Kr}}r.}
\tag{3}
$$

For example, the numerator of the $r$th summand of $\log\mathcal C$ is
$-p^r-q^r+2(pq)^r+3\xi^r-3\xi^{2r}$, exactly the numerator of $f_r$. All these constants are finite and nonzero on the specified physical path.

## Exact block restriction and internal factor

Fix a labeled block configuration

$$
u_{a,j}=s_a+\frac jK,
\qquad a=1,\ldots,M,\quad j=0,\ldots,K-1.
\tag{4}
$$

Common translation is removed, for example by anchoring $s_M=0$. Put $v_a=Ks_a$ modulo one. The roots-of-unity gamma multiplication identity proved in [batch 39](one-nome-clock-insertion-collapse-39.md) gives

$$
\prod_{j,l=0}^{K-1}W\!\left(s_a-s_b+\frac{j-l}{K}\right)
=W^{[K]}(v_a-v_b)^K.
\tag{5}
$$

The complete within-block factor is also exact:

$$
D_K:=\prod_{0\le j<l<K}W\!\left(\frac{j-l}{K}\right)
=\boxed{\left(\frac{K\mathcal C_K}{\mathcal C}\right)^K.}
\tag{6}
$$

To prove (6) without choosing a fractional power, the Haar Vandermonde product at the $K$th roots of unity is $K^K$. The logarithm of the remaining factor in (2) is

$$
\sum_{r\ge1}\frac{f_r}{r}
\left(\left|\sum_{j=0}^{K-1}e^{2\pi irj/K}\right|^2-K\right)
=K\log\mathcal C_K-K\log\mathcal C.
$$

This retains the physical complex phase, including at $3\mid K$ where the associated Bethe description can have constant fibers.

Define the restricted period using probability Haar measure on the $M-1$ independent block-center circles:

$$
\mathcal P_{M,K}:=
\frac{\mathcal C^{N-1}}{N!}
D_K^M
\int_{\mathbb T^{M-1}}
\prod_{a<b}W^{[K]}(v_a-v_b)^K\,d^{M-1}v,
\qquad N=KM.
\tag{7}
$$

The original full-index prefactor is included by definition in (7). No additional count of embeddings, block labelings, or transverse volume is implicit in this restricted observable.

## Measure and Jacobian convention

The substitution $v_a=Ks_a$ has Jacobian $K^{M-1}$. If each $s_a$ is integrated over $[0,1)$, the integrand in (5) has period $1/K$, so its $K^{M-1}$ identical cells cancel that Jacobian. This gives exactly the probability Haar convention in (7). If instead one integrates a single fundamental $s$ cell with literal Lebesgue measure, its value is $K^{-(M-1)}$ times (7).

A different factor is relevant when the restricted class is later thickened inside the full SU hyperplane. In orthonormal coordinates write

$$
u_{a,j}=s_a+\frac jK+\eta_{a,j},\qquad
\sum_j\eta_{a,j}=0,\qquad \sum_as_a=\mathrm{constant}.
$$

The center and internal directions are orthogonal, and the center metric is $K\sum_a|ds_a|^2=K^{-1}\sum_a|dv_a|^2$. Thus the local full-volume Jacobian is

$$
\boxed{d^{N-1}u=K^{-(M-1)/2}\,d^{M-1}v\,d^{M(K-1)}\eta}
\tag{8}
$$

in these orthonormal hyperplane coordinates. Equation (8) is a transverse-coordinate Jacobian, not an extra factor in the chosen probability measure of (7). A lower-dimensional restriction of the full top-degree integration form does not itself define a full-index contribution.

## Positive Dyson reference and exact cancellation

Let

$$
P_r(v)=\sum_{a=1}^M e^{2\pi irv_a},\qquad
Z_{M,K}=\int_{\mathbb T^{M-1}}\prod_{a<b}H(v_a-v_b)^K\,dv.
$$

The Dyson constant-term identity gives

$$
\boxed{Z_{M,K}=\frac{(KM)!}{(K!)^M}=\frac{N!}{(K!)^M}.}
\tag{9}
$$

This is the equal-exponent case of the multinomial constant term; see [Sills, equation (1.1)](https://arxiv.org/pdf/1812.05557), which states the identity and its proof history. Let $\mathbb E_{M,K}$ denote expectation under this positive circular Dyson measure with parameter $\beta=2K$.

Using (2) at powered parameters, the center source is

$$
K\sum_{r\ge1}\frac{f_{Kr}}r\left(|P_r|^2-M\right)
=T_{M,K}-N\log\mathcal C_K,
$$

$$
T_{M,K}:=K\sum_{r\ge1}\frac{f_{Kr}}r|P_r|^2.
\tag{10}
$$

Combine (6), (7), (9), and (10). Every powered normalization $\mathcal C_K$ cancels:

$$
\boxed{
\mathcal P_{M,K}
=\frac1{\mathcal C}\frac{K^N}{(K!)^M}
\mathbb E_{M,K}e^{T_{M,K}}.
}
\tag{11}
$$

This cancellation is exact. It removes the potentially extensive constant source before estimating its signed fluctuations.

## Dimension-independent power-sum concentration

For a rotation-invariant observable such as $e^{T_{M,K}}$, quotient common rotation and work in the convex ordered alcove. The permutation, central-cover, and linear-coordinate factors are constant and cancel in normalized expectations, so this gives the same expectation as the circular Dyson law:

$$
\mathfrak A_M=\{v_1<\cdots<v_M<v_1+1,\ \sum_av_a=0\}.
\tag{12}
$$

The negative logarithm of its positive density is

$$
V(v)=-K\sum_{a<b}\log H(v_a-v_b).
$$

For $h$ with $\sum_ah_a=0$,

$$
\nabla^2V[h,h]
=2\pi^2K\sum_{a<b}\csc^2\!\bigl(\pi(v_a-v_b)\bigr)(h_a-h_b)^2
\ge2\pi^2KM\|h\|^2.
\tag{13}
$$

Hence the alcove law is $\kappa$-strongly log-concave, with $\kappa=2\pi^2KM$. The standard Gaussian concentration inequality for an $L$-Lipschitz real function $F$ is

$$
\mathbb E e^{t(F-\mathbb EF)}\le e^{t^2L^2/(2\kappa)}.
\tag{14}
$$

One route to (14) is the Gaussian contraction theorem, as stated and proved in [Kim--Milman](https://arxiv.org/pdf/1002.0373), followed by Gaussian concentration. It applies here by extending $V-\kappa\|v\|^2/2$ as a convex function with value $+\infty$ outside the alcove and approximating by smooth convex potentials. The bounded power sums allow passage to the limit. This justifies the convex-domain and singular-boundary use of the inequality, rather than assuming a flat torus has positive curvature.

For the constant in (14), contraction transfers the Gaussian logarithmic Sobolev inequality $\operatorname{Ent}(g^2)\le(2/\kappa)\mathbb E|\nabla g|^2$ to the alcove law; the normalization is also recorded in [Courtade--Fathi, §1.2](https://arxiv.org/pdf/1807.09845). Put $g=e^{tF/2}$ and $\psi(t)=\log\mathbb E e^{tF}$. The inequality becomes $t\psi'(t)-\psi(t)\le t^2L^2/(2\kappa)$. Integration of $(\psi(t)/t)'$, starting from $\mathbb EF$ at zero, proves exactly (14).

Put $\mu_r=\mathbb E_{M,K}P_r$ on this alcove and $Y_r=P_r-\mu_r$. For any complex $c$, $\operatorname{Re}(cP_r)$ has Lipschitz constant at most $2\pi r\sqrt M\,|c|$. Thus (14) gives

$$
\mathbb E e^{t\operatorname{Re}(cY_r)}
\le\exp\left(\frac{t^2r^2|c|^2}{K}\right).
\tag{15}
$$

Integrating (15) against an auxiliary two-dimensional standard Gaussian proves

$$
\boxed{
\mathbb E e^{s|Y_r|^2}
\le\frac1{1-4sr^2/K},\qquad 0\le s<K/(4r^2).
}
\tag{16}
$$

The alcove has an exact cyclic symmetry

$$
(v_1,\ldots,v_M)\mapsto
(v_2-1/M,\ldots,v_M-1/M,v_1+(M-1)/M).
$$

It preserves the measure and sends $P_r$ to $e^{-2\pi ir/M}P_r$. Consequently

$$
\boxed{\mu_r=0\text{ unless }M\mid r,\qquad |\mu_r|\le M.}
\tag{17}
$$

This removes an apparent factor of the number of blocks from the fluctuation bound. For $M=1$, the law is a point mass and the same estimates below hold directly.

## Uniform signed source bound

Define the two nonnegative source norms

$$
A_K=\sum_{r\ge1}r|f_{Kr}|,\qquad
B_N=\sum_{r\ge1}\frac{|f_{Nr}|}{r}.
\tag{18}
$$

From $|P_r|^2\le2|Y_r|^2+2|\mu_r|^2$ and (17),

$$
|T_{M,K}|\le
2K\sum_{r\ge1}\frac{|f_{Kr}|}{r}|Y_r|^2+2NB_N.
\tag{19}
$$

If $A_K>0$, choose the Hölder weights $\alpha_r=r|f_{Kr}|/A_K$. Their sum is one. Apply generalized Hölder to the first exponential in (19), and apply (16) with $s=2KA_K/r^2$ to each factor. For $8A_K<1$ this gives the dimension-independent bound

$$
\boxed{\mathbb E_{M,K}e^{|T_{M,K}|}
\le\frac{e^{2NB_N}}{1-8A_K}.}
\tag{20}
$$

The $A_K=0$ case follows directly. Infinite Hölder sums follow by truncation and monotone convergence for their nonnegative majorants. In particular,

$$
\boxed{
\left|\mathbb E_{M,K}e^{T_{M,K}}-1\right|
\le\epsilon_{M,K}:=\frac{e^{2NB_N}}{1-8A_K}-1.
}
\tag{21}
$$

Equation (21) controls the complete complex expectation. Its reference measure is positive, but the actual source is not replaced by its real part. Whenever $\epsilon_{M,K}<1$, the entire expectation and the restricted period (11) are nonzero. A convenient sufficient condition is $8A_K\le1/2$ and $16A_K+2NB_N<\log2$.

## Explicit physical decay and growing rank

Let $t=e^{-K\theta/17}$. From the numerator of $f_{Kr}$ in (3),

$$
|f_{Kr}|\le
\frac{t^r+t^{50r}+2t^{51r}+3t^{17r}+3t^{34r}}
{(1-t)(1-t^{50})}.
$$

Therefore

$$
A_K\le\frac1{(1-t)(1-t^{50})}
\left[
\frac{t}{(1-t)^2}+\frac{t^{50}}{(1-t^{50})^2}
+\frac{2t^{51}}{(1-t^{51})^2}
+\frac{3t^{17}}{(1-t^{17})^2}
+\frac{3t^{34}}{(1-t^{34})^2}
\right].
\tag{22}
$$

With $u=e^{-N\theta/17}$, one likewise has

$$
B_N\le\frac{
-\log(1-u)-\log(1-u^{50})-2\log(1-u^{51})
-3\log(1-u^{17})-3\log(1-u^{34})}
{(1-u)(1-u^{50})}.
\tag{23}
$$

Thus $A_K=O_\theta(e^{-K\theta/17})$ and $B_N=O_\theta(e^{-N\theta/17})$. Equations (11) and (21) prove, uniformly in every integer $M\ge1$,

$$
\boxed{
\mathcal P_{M,K}
=\frac1{\mathcal C}\frac{K^N}{(K!)^M}
\left[1+O_\theta\!\left(e^{-K\theta/17}+Ne^{-N\theta/17}\right)\right]
\quad(K\to\infty).
}
\tag{24}
$$

The constants can be chosen uniformly for $\theta$ bounded away from zero. The theorem has no residue-class restriction on $K$ or $N$. For $K\ge c\log N$ with any fixed $c>0$, its relative error is $O_\theta(N^{-c\theta/17}+Ne^{-N\theta/17})$. In fact the weaker condition $K\to\infty$ is enough. For a sufficiently large fixed $K$, the explicit disk bound also gives nonvanishing uniformly for all $M$.

Indeed, $N\ge K$ and $Ne^{-N\theta/17}$ decreases for $N\ge17/\theta$, so the supremum of the relative-error bound over $M$ is $O_\theta(Ke^{-K\theta/17})$.

Stirling's formula records the scale of this restricted period:

$$
\log|\mathcal P_{M,K}|
=N-\frac{N}{2K}\log(2\pi K)
-\frac{N}{12K^2}+O\!\left(\frac{N}{K^4}\right)
-\log|\mathcal C|+o(1).
\tag{25}
$$

In particular, along $K\to\infty$, $N^{-1}\log|\mathcal P_{M,K}|\to1$ and $N^{-2}\log|\mathcal P_{M,K}|\to0$. Its phase tends to the phase of $\mathcal C^{-1}$. These statements refer to the measure normalization (7); multiplying by a chosen fundamental-cell or block-label factor must be done explicitly.

## Center saddle and the omitted transverse sector

The equally spaced centers $v_a=a/M$ form a critical configuration because the pair potential is even. Its Haar Hessian on the sum-zero center space has Fourier eigenvalues

$$
\lambda^{\mathrm{Haar}}_\ell
=4\pi^2K\ell(M-\ell),\qquad \ell=1,\ldots,M-1.
\tag{26}
$$

The powered source changes that Hessian by an operator of norm at most $8\pi^2KM A_K$. Hence the perturbation relative to the smallest Haar eigenvalue is at most $4A_K$ for $M\ge2$. In the regime used by (20), the center Hessian has positive real part and remains nondegenerate. This is a stability statement for the center variables only.

At this center configuration, the particle positions are the full $N$-clock,

$$
u_{a,j}=\frac{a+Mj}{N}.
$$

A center tangent displacement is $\delta u_{a,j}=\delta v_a/K$, constant in $j$. Its full-clock Fourier mode $k$ must therefore satisfy $K\mid k$. The restricted period retains precisely the modes $k=K\ell$ and removes every other mode, including $k=\pm1$ when $K>1$. The induced metric factor $1/K$ converts the full Haar eigenvalue at $k=K\ell$ into (26), consistently with the Jacobian discussion.

The [full-clock Hessian calculation](one-nome-clock-hessian-41.md) proves that the omitted modes $k=\pm1$ are exactly the two real unstable directions at $\theta=1.3$ for every $N\ge256$. The positive-Dyson estimate therefore controls a genuine growing-dimensional signed block-center integral, but cannot establish stability or dominance in the $N-M$ omitted directions. No localization statement makes (7) a contribution with a determined incidence to the full physical contour. A full-index pressure conclusion requires transverse control and the actual global contour assembly in addition to the uniform source bound proved here.
