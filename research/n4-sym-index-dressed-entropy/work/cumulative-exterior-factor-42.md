# Exterior-factor cumulative bound

Date: 2026-10-25. Batch 42. Keeping the exact exterior-algebra numerator factors in each complete Fredholm sector improves the constant in the [batch-41 original-coefficient bound](cumulative-fredholm-upper-41.md):

$$
\boxed{
\limsup_{a\downarrow0}
\frac{s_+(a,a,a,0)}{a^{5/4}}
\le\frac{6\pi}{32^{1/4}}
=\frac{3\pi}{2^{1/4}}.
}
\tag{1}
$$

The same result holds for the cumulative upper rate. The improvement is the factor $(15/16)^{1/4}$ relative to batch 41, and does not change the power $5/4$. A finite-rank bound and the all-cone grading corollary remain explicit below. Neither the gravitational $a^{3/2}$ power nor a coefficient lower bound is established. The new derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The exact physical covariance, Fredholm contour formula, cutoff $h\ge2m(N+m)$, and normalization loss $E(H)$ are those proved in [batch 41](cumulative-fredholm-upper-41.md). All coefficients remain the original signed SU($N$) coefficients. No infinite analytic sector summation is introduced.

## Physical product factor

Write $P(x)=\prod_{i=1}^3(1-x_i)^{-1}$ and $pq=x_1x_2x_3$. The physical dual covariance has the exact virtual-alphabet decomposition

$$
\gamma=\mathcal B-\mathcal F,
\qquad
\mathcal B=(1+pq)P-1,
\qquad
\mathcal F=(p+q)P.
\tag{2}
$$

Both $\mathcal B$ and $\mathcal F$ have nonnegative integer coefficients and strictly positive physical grading. At the physical radius $r_t$, define

$$
b(t)=\frac{1+e^{-6t}}{(1-e^{-2t})^3}-1,
\qquad
f(t)=\frac{2e^{-3t}}{(1-e^{-2t})^3},
\qquad \Gamma(t)=b(t)+f(t).
\tag{3}
$$

Each individual monomial $w$ with multiplicity $n$ contributes $(1-w)^{-n}$ to $\operatorname{PE}[\mathcal B]$ and $(1-w)^n$ to $\operatorname{PE}[-\mathcal F]$. For a numerator, the exact coefficient norm is bounded by $(1+|w|)^n$. Its logarithm uses

$$
\log(1+x)=\sum_{k\ge1}\frac{(-1)^{k+1}x^k}{k},
\tag{4}
$$

rather than replacing every Adams-mode coefficient by its absolute value before exponentiating. Denominator factors use $-\log(1-x)$. All relevant radii are strictly below one, so these product estimates are absolutely convergent.

## Complete sector estimate

Keep $0<\kappa<2$, $\tau>0$, and $\rho=e^{-\kappa\tau}$. Define

$$
\begin{aligned}
K^{\rm ext}_\kappa(\tau)
={}&-2\log(1-\rho)\\
&+2\sum_{k\ge1}\frac{(-1)^{k+1}b(k\tau)+f(k\tau)}k\\
&+\sum_{k\ge1}\frac{b(k\tau)+(-1)^{k+1}f(k\tau)}k
\left(\rho^k+\rho^{-k}\right).
\end{aligned}
\tag{5}
$$

Then every complete exact sector obeys

$$
\boxed{
\|G_N^{(m)}\|_\tau
\le\exp\left[-\kappa\tau m(N+m)
+m^2K^{\rm ext}_\kappa(\tau)\right]
\quad(m,N\ge1).
}
\tag{6}
$$

To prove (6), use the same two independent normalized $U(m)$ Haar integrals obtained from the Cauchy determinant in batch 41. In their covariance exponential, the two self terms carry $-\gamma$ and the two cross terms carry $+\gamma$, at cross radii $\rho$ and $\rho^{-1}$. For the self terms, $\mathcal B$ therefore supplies numerator factors and $\mathcal F$ denominator factors. Their coefficient norm is bounded by the second line of (5), multiplied by $m^2$. For each cross term, $\mathcal B$ supplies denominators and $\mathcal F$ numerators, giving the third line of (5). Each unitary trace pair is expanded as its $m^2$ eigenvalue ratios before applying (4). Their phases have modulus one.

The remaining Cauchy product costs $(1-\rho)^{-2m^2}$ and gives the first line of (5). The exact radial and determinant insertion retains $\rho^{m(N+m)}$. The two Haar measures each have mass one. This proves (6) without identifying the two gauge matrices, removing a physical mode, or changing the observable. Numerator-product bounds are applied only after the complete signed sector is defined.

The apparent alternating sums in (5) are also expressible as a manifestly nonnegative series. Let

$$
g(t)=b(t)-f(t)
=\frac{(1-e^{-3t})^2}{(1-e^{-2t})^3}-1>0.
\tag{7}
$$

For $z=e^{-t}\in(0,1)$, positivity follows from

$$
g(t)=\frac{z^2(3+4z+2z^2)}{(1-z)(1+z)^3}.
$$

Setting $d_k=\rho^k+\rho^{-k}-2\ge0$ gives

$$
\begin{aligned}
K^{\rm ext}_\kappa(\tau)
={}&-2\log(1-\rho)
+4\sum_{\substack{k\ge1\\k\text{ odd}}}\frac{\Gamma(k\tau)}k\\
&+\sum_{\substack{k\ge1\\k\text{ odd}}}\frac{d_k\Gamma(k\tau)}k
+\sum_{\substack{k\ge1\\k\text{ even}}}\frac{d_kg(k\tau)}k.
\end{aligned}
\tag{8}
$$

In particular $0<K^{\rm ext}_\kappa\le K_\kappa$, where $K_\kappa$ is the batch-41 function. The difference is exactly

$$
K_\kappa-K^{\rm ext}_\kappa
=\sum_{\substack{k\ge1\\k\text{ even}}}
\frac{4b(k\tau)+2(\rho^k+\rho^{-k})f(k\tau)}k.
\tag{9}
$$

## Finite cutoff and rank limit

Retain

$$
\theta(a)=\frac{\sqrt{1+12a}-1}{2},
\qquad
M_{N,A}=\left\lfloor\frac{\sqrt{N^2+12A}-N}{2}\right\rfloor,
$$

and set

$$
U^{\rm ext}_{\kappa,\tau}(a)
=6a\tau+
\max\{0,\theta(a)^2K^{\rm ext}_\kappa(\tau)-3\kappa a\tau\}.
\tag{10}
$$

The exact physical onset leaves only $m\le M_{N,A}$ through height $6A$. Applying the finite triangle inequality and the same quadratic endpoint estimate as in batch 41 gives, for every $N\ge2$, integer $A\ge0$, $0<\kappa<2$, and $\tau>0$,

$$
\boxed{
\|T_A(R_N)\|_{\rm op}
\le(M_{N,A}+1)
e^{N^2U^{\rm ext}_{\kappa,\tau}(A/N^2)},
}
\tag{11}
$$

$$
\boxed{
1+\sum_{\substack{b\in C\cap\mathbb Z^4\\h(b)\le6A}}
|c_N^{SU}(b)|
\le2(M_{N,A}+1)
e^{E(6A)+N^2U^{\rm ext}_{\kappa,\tau}(A/N^2)}.
}
\tag{12}
$$

Here the unchanged explicit normalization loss is

$$
E(H)=\frac\pi3\sqrt{13H}
+\left(1+\frac{2\zeta(3)}3\right)(H+1)^{2/3}
+\frac{\pi^2}{9}(H+1)^{1/3}.
$$

Consequently, for every cone point $\alpha$, both its cumulative upper rate and its original local-window upper rate satisfy

$$
\boxed{
s_+(\alpha),\ S_{\rm cum}^+(\alpha)
\le\inf_{0<\kappa<2,\,\tau>0}
U^{\rm ext}_{\kappa,\tau}\bigl(h(\alpha)/6\bigr).
}
\tag{13}
$$

The rank limit is first, at fixed charge and fixed admissible contours, and uses all integer ranks. The finite normalization error is uniform on bounded physical-height sets. The local-window proof uses $h(b)/N^2\le h(\alpha)+9\epsilon$ before shrinking the window.

## Small-height constant

The leading limit is

$$
\boxed{
\lim_{\tau\downarrow0}\tau^3K^{\rm ext}_\kappa(\tau)
=2\sum_{\substack{k\ge1\\k\text{ odd}}}\frac1{k^4}
=\frac{\pi^4}{48}
\quad(0<\kappa<2).
}
\tag{14}
$$

For each fixed $k$, $b(k\tau)$ and $f(k\tau)$ are both asymptotic to $[4(k\tau)^3]^{-1}$. Thus the even-mode leading terms in (5) cancel and the odd-mode leading terms remain. The summands are dominated by the batch-41 $k^{-4}$ majorant after multiplication by $\tau^3$, for each fixed $\kappa<2$. Dominated convergence proves (14).

Use the same balancing choice as before, with $C_{\rm ext}=\pi^4/48$:

$$
\tau_a=\left[\frac{3C_{\rm ext}}\kappa(1+\delta)a\right]^{1/4},
\qquad \delta>0.
$$

The maximum in (10) vanishes for all sufficiently small positive $a$. Taking the rank limsup, then $a\downarrow0$, then $\delta\downarrow0$ and $\kappa\uparrow2$, proves (1). No contour is placed at the inadmissible endpoint $\kappa=2$.

For any fixed $v\in C$ with $h(v)>0$, the corresponding uniform grading form is

$$
\boxed{
\limsup_{\lambda\downarrow0}
\frac{s_+(\lambda v)}{\lambda^{5/4}}
\le\frac{\pi}{192^{1/4}}h(v)^{5/4},
}
\tag{15}
$$

and the same holds for the cumulative upper rate. The bound still has an $a^{5/4}$ power, while the established gravitational prediction has leading term $2\pi\sqrt2\,a^{3/2}$. It therefore does not separate the original index from that prediction. The actual upper-rate nonconcavity corollary of batch 41 remains valid with the stronger constant.

## Projected parity obstruction

One possible further shortcut would identify the coefficient norm of a complete projected sector with its value at the angular parity phase. That shortcut fails already for the first sector. Set

$$
x_1=x_2=x_3=z^2,\qquad p=z^3v,\qquad q=z^3/v.
$$

The exact one-sector formula is

$$
G_N^{(1)}
=-\operatorname{CT}_u\frac{u^{N+1}}{(1-u)^2}
\operatorname{PE}\!\left[\gamma(z,v)(u+u^{-1}-2)\right],
\tag{16}
$$

with the Cauchy denominator expanded in nonnegative powers of $u$. An exact finite coefficient calculation gives

$$
\boxed{
[z^6v^0]G_2^{(1)}=-10,
\qquad [z^{10}v^0]G_2^{(1)}=15.
}
\tag{17}
$$

These coefficients have the same angular parity and opposite signs. If all fully refined coefficients had one sign determined by that parity, their electric specializations could not produce (17). Since the second sector begins at height $2\cdot2(2+2)=16$, these are also coefficients of $R_2$ at the displayed grades. This is a finite-rank sign obstruction, not a statement about the large-rank entropy.

The [exact finite-jet script](cumulative_sector_jet_42.py) derives (17) from (16) using the logarithmic-derivative recurrence for the plethystic exponential; its [output](cumulative-sector-jet-42.json) records the two coefficients. All Adams modes and central terms that can contribute through the prescribed physical height are included. No gauge quadrature or asymptotic assumption is used. The obstruction rules out a parity-evaluation transfer of a smaller positive-radius bound; it does not rule out a stronger estimate obtained after joint physical-degree projection or cancellation between complete sectors.
