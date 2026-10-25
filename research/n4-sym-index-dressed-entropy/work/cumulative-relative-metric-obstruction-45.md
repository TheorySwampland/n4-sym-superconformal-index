# Relative metric and physical cutoff

Date: 2026-10-25. Batch 45, baseline `fd973bf`. The exploration entry was reread in full. This note keeps both inverse finite Cauchy metrics in a relative-source contraction. In rank one, their exact fixed-degree contraction is polynomial in the reference scalar fugacity. Nevertheless, the same family has cubic radial pressure for the actual bath-divided source. The pressure already survives a joint cutoff with symmetric degree $d=O(\tau^{-3})$ and physical height $H=O(\tau^{-4})$.

This is an obstruction to a uniform-degree estimate for that relative kernel. It is not a lower bound for a complete Fredholm sector: the rectangular matrix elements, two finite projections, and subsequent sum can still cancel these blocks. In particular, the calculation does not replace the rectangle by an auxiliary alphabet, or assert that these blocks occur independently in the original index. The companion [complete-sector obstruction](cumulative-complex-sector-obstruction-45.md) concerns a different, already assembled object. No numerical calculation is used, and the new argument awaits separate review.

## Exact contraction with both metrics

Use the [batch-43 reference](cumulative-whittaker-inverse-43.md)

$$
A_k=(1-w^k)^{-1},\qquad
\mathcal B_{m,d}=E_m\mathcal C_AE_m^*,
\qquad \mathcal C_a\mathsf p_\lambda=a_\lambda\mathsf p_\lambda.
\tag{1}
$$

Here $E_m$ restricts the ordinary Schur coordinates to length at most $m$, and all adjoints below are bilinear Hall adjoints. The canonical lift from restricted coordinates is

$$
J_{m,d}=\mathcal C_AE_m^*\mathcal B_{m,d}^{-1}.
\tag{2}
$$

For a diagonal source $c$, the relative contraction with both finite metrics retained is exactly

$$
J_{m,d}^{\mathsf T}\mathcal C_cJ_{m,d}
=\mathcal B_{m,d}^{-1}
E_m\mathcal C_{A^2c}E_m^*
\mathcal B_{m,d}^{-1}.
\tag{3}
$$

Thus a bare estimate of the middle compression omits both normalization factors. Conversely, retaining those factors does not by itself bound (3) uniformly in $d$.

At $m=1$, the restricted degree-$d$ space is one dimensional. The Cauchy identity and the $q$-binomial identity give

$$
\mathcal B_{1,d}=h_d[A]=(w;w)_d^{-1},\qquad
J_{1,d}s_{(d)}=P_{(d)}(\,\cdot\,;w,0).
\tag{4}
$$

Brackets denote plethystic evaluation: $h_d[a]$ is the coefficient of $u^d$ in $\exp(\sum_{k\ge1}u^ka_k/k)$. Consequently the scalar in (3) is

$$
\mathcal R_d(c)=(w;w)_d^2h_d[A^2c].
\tag{5}
$$

The source supplied by the unprojected bath division in [batch 44](cumulative-corner-bath-factorization-44.md#physical-pairing-and-remaining-step) is

$$
c_k=w^k-f_k=(1-w^k)r_k,
\qquad
r_k=\frac{(1-x_2^k)(1-x_3^k)}{(1-p^k)(1-q^k)}-1.
\tag{6}
$$

It follows that the actual relative-source block under consideration is

$$
\boxed{\mathcal R_d=(w;w)_d^2h_d[Ar].}
\tag{7}
$$

Equation (7) does not assert that the actual projected self kernel can be replaced by the unprojected bath. The distinction made in batch 44 remains necessary when embedding (3) into a complete sector.

## Fixed-degree polynomial cancellation

Before imposing $pq=wx_2x_3$, treat $r_k$ as a coefficient independent of $w$. The power-sum expansion gives

$$
\mathcal R_d
=\sum_{\lambda\vdash d}\frac{r_\lambda}{z_\lambda}
\frac{(w;w)_d^2}
{\prod_{j\ge1}(1-w^j)^{m_j(\lambda)}}.
\tag{8}
$$

Every displayed quotient is a polynomial in $w$. For a primitive $\ell$th root, the denominator multiplicity is
$\sum_{\ell\mid j}m_j(\lambda)\le\lfloor d/\ell\rfloor$, whereas even one copy of $(w;w)_d$ has multiplicity $\lfloor d/\ell\rfloor$. Thus all scalar denominators cancel at fixed $d$; the remaining degree is at most $d^2$. The spin denominators in the coefficients $r_\lambda$ remain.

This is an exact cancellation before taking a norm. Polynomiality alone does not give a useful uniform bound as $d$ varies. The next calculation makes that limitation quantitative.

## Balanced phase and positive product

Take an admissible physical phase point

$$
Q=e^{-2\tau},\quad T=e^{-3\tau},\qquad
w=Q,\quad x_2=x_3=-Q,\quad p=q=T.
\tag{9}
$$

The balance relation holds because $T^2=Q^3$. Define

$$
\mathcal H(u;\tau)
=\sum_{d\ge0}H_d(\tau)u^d
=\exp\left[\sum_{k\ge1}\frac{u^k}{k}t_k(\tau)\right],
\quad
t_k(\tau)=\frac1{1-Q^k}
\left[\frac{(1-(-Q)^k)^2}{(1-T^k)^2}-1\right].
\tag{10}
$$

Thus $H_d$ is the value of $h_d[Ar]$ at (9). Its product representation is

$$
\boxed{
\mathcal H(u;\tau)
=\frac{
\displaystyle\prod_{i,a,b\ge0}
(1+uQ^{i+1}T^{a+b})^2}
{\displaystyle
\prod_{\substack{i,a,b\ge0\\a+b\ge1}}
(1-uQ^iT^{a+b})
\prod_{i,a,b\ge0}
(1-uQ^{i+2}T^{a+b})}.
}
\tag{11}
$$

The omitted $a=b=0$ factors in the first denominator cancel the factor $\operatorname{PE}[-uA]$ in (10). Every coefficient in $u$ and in the positive radial monomials in (11) is nonnegative, and the product is finite at $u=1$, $\tau>0$.

There is a stronger coefficient statement behind this positivity. The physical sign character

$$
\varepsilon(x_2)=\varepsilon(x_3)=-1,
\qquad
\varepsilon(w)=\varepsilon(p)=\varepsilon(q)=1
\tag{12}
$$

is compatible with the balance relation. Applying it to the formal product for $\sum_d u^dh_d[Ar]$ turns every numerator into $1+$ a monomial and leaves positive reciprocal denominators. Therefore $h_d[Ar]$ has this single sign character, including after charge collisions under balancing. Its physical Wiener norm is exactly

$$
\boxed{\|h_d[Ar]\|_\tau=H_d(\tau).}
\tag{13}
$$

## Cubic pressure despite both inverse metrics

For odd $k$ and even $k$, respectively,

$$
\tau^3t_k(\tau)\longrightarrow
\frac{2}{9k^3},\qquad 0.
\tag{14}
$$

The expressions $s^3t_{\rm odd}(s)$ and $s^3t_{\rm even}(s)$ are bounded on $s>0$, and decay at infinity. Dominated convergence consequently gives

$$
\boxed{
\log\mathcal H(1;\tau)
=\frac{C}{\tau^3}+o(\tau^{-3}),
\qquad
C=\frac29\sum_{k\ {m odd}}\frac1{k^4}
=\frac{\pi^4}{432}.
}
\tag{15}
$$

At (9), equation (7) is a positive number:

$$
\mathcal R_d\big|_{(9)}=(Q;Q)_d^2H_d(\tau).
\tag{16}
$$

Writing $Z(Q)=(Q;Q)_\infty$, the pointwise value and the physical Wiener norm satisfy

$$
Z(Q)^2H_d
\le |\mathcal R_d\big|_{(9)}|
\le\|\mathcal R_d\|_\tau
\le\prod_{j\ge1}(1+Q^j)^2\,H_d.
\tag{17}
$$

The logarithms of both product losses are $O(\tau^{-1})$, uniformly in $d$. Normalize the positive coefficients of (11) at $u=1$ to a probability distribution in $d$. Its mean is

$$
\mu_\tau
=\left.u\partial_u\log\mathcal H(u;\tau)\right|_{u=1}
=\sum_{k\ge1}t_k(\tau)
=\frac{7\zeta(3)}{36\tau^3}+o(\tau^{-3}).
\tag{18}
$$

At least half its mass has $d\le\lceil2\mu_\tau\rceil$. One such coefficient is at least $\mathcal H(1;\tau)$ divided by twice the number of those degrees. Equations (15)–(18), together with $H_d\le\mathcal H(1;\tau)$, prove

$$
\boxed{
\lim_{\tau\downarrow0}\tau^3
\log\sup_{d\ge0}\|\mathcal R_d\|_\tau
=\lim_{\tau\downarrow0}\tau^3
\log\sup_{d\ge0}|\mathcal R_d\big|_{(9)}|
=\frac{\pi^4}{432}.
}
\tag{19}
$$

The lower bound can already be realized with $d=O(\tau^{-3})$. Thus no estimate uniform in $d$ with logarithmic cost $O(\tau^{-2})$ can hold for (3), even in rank one with both inverse metrics retained and the actual effective source (6).

## Physical cutoff

The degree $d$ in (18) is symmetric-function degree. It must not be identified with physical height. The positive product (11) also defines a joint distribution of $d$ and physical height. Its mean physical height is

$$
\nu_\tau
=-\partial_\tau\log\mathcal H(1;\tau)
=\frac{3C}{\tau^4}+o(\tau^{-4}).
\tag{20}
$$

This follows directly by differentiating the convergent product; dominated convergence applies to the differentiated mode sum, since the corresponding fourth-power bounds are uniform. In particular, the height scale of this positive generating series is $\tau^{-4}$, although its symmetric degree scale is $\tau^{-3}$.

Set

$$
D_\tau=\lceil4\mu_\tau\rceil,
\qquad H_\tau=\lceil4\nu_\tau\rceil.
\tag{21}
$$

Markov's inequality in each coordinate shows that at least half the total mass lies in $d\le D_\tau$ and $h\le H_\tau$. By (13), some $d\le D_\tau$ therefore satisfies

$$
\|T_{H_\tau}h_d[Ar]\|_\tau
\ge\frac{\mathcal H(1;\tau)}{2(D_\tau+1)}.
\tag{22}
$$

Here $T_H$ truncates at physical height $H$. To transfer this statement through the signed metric polynomial, use the exact identity

$$
h_d[Ar]=(w;w)_d^{-2}\mathcal R_d.
\tag{23}
$$

All factors are supported in the physical cone, and
$\|(w;w)_d^{-2}\|_\tau\le Z(Q)^{-2}$. Truncated convolution therefore gives

$$
\|T_Hh_d[Ar]\|_\tau
\le Z(Q)^{-2}\|T_H\mathcal R_d\|_\tau.
\tag{24}
$$

Combining (15), (21)–(24), and the upper bound in (17) proves the cutoff version

$$
\boxed{
D_\tau=O(\tau^{-3}),\qquad
H_\tau=O(\tau^{-4}),\qquad
\lim_{\tau\downarrow0}\tau^3
\log\max_{0\le d\le D_\tau}
\|T_{H_\tau}\mathcal R_d\|_\tau
=\frac{\pi^4}{432}.
}
\tag{25}
$$

This is a finite-physical-cutoff statement about a relative source block. It does not use an infinite-degree tail as a substitute for a physical jet. Each individual block also has the elementary onset $\mathcal R_d=O_h(2d)$; that onset is compatible with the larger height scale in (20).

## Scope for the mixed-leg problem

Both finite Cauchy metrics cancel all scalar denominators at every fixed degree in this example. Equations (19) and (25) show exactly why that algebraic fact is insufficient for a uniform relative-source pressure estimate. The coefficients of the resulting polynomials, coupled to the spin source and summed through growing degree, regenerate cubic pressure.

The mixed-leg identity from batch 44 remains valid, as do its finite correction and inverse bounds. A stronger estimate for the original finite sectors must use additional joint information: the two actual projections, the rectangle-selected matrix elements, or a cancellation among the blocks. Equation (25) supplies no lower bound for that complete contraction and no new entropy conclusion for the original index.
