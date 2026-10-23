# Isometric Hall duality and a weighted Whittaker bound

Date: 2026-10-23. The complex Whittaker operator has an exact isometric Hall–Littlewood reformulation, including its boundary occupation factor and the complete physical source. A separate reproducing-kernel argument proves a rank-uniform degree bound with an explicit admissible base. Combined with the existing source certificate, this proves exponential convergence to the stable index at $\theta=2$. Its base is too large at $\theta=1.3$, where the signed source problem remains open. These deductions await independent review.

## Isometric duality

Use the operator and source of [the full Whittaker trace](one-nome-whittaker-trace-31.md). Write

$$
c_m=1-p^m,\qquad g_m=|c_m|,\qquad |p|<1.
$$

Equip the Whittaker and Hall–Littlewood power-sum spaces with the positive Hermitian norms

$$
\|p_\nu\|_{W,+}^2=z_\nu\prod_{m\in\nu}g_m,
\qquad
\|p_\nu\|_{H,+}^2=z_\nu\prod_{m\in\nu}g_m^{-1}.
\tag{1}
$$

The Macdonald duality map is

$$
\Omega_p p_m=(-1)^{m-1}c_mp_m,
\qquad
\Omega_pP_\lambda(\cdot;p,0)=Q_{\lambda'}(\cdot;0,p).
\tag{2}
$$

The algebraic identity is the specialization of [Macdonald's duality theorem](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). Its positive-norm consequence at a complex parameter follows directly from (1):

$$
\|\Omega_pp_\nu\|_{H,+}^2
=z_\nu\prod_{m\in\nu}|c_m|^2g_m^{-1}
=\|p_\nu\|_{W,+}^2.
\tag{3}
$$

Thus $\Omega_p$ extends to an isometry between the Hilbert completions. It preserves degree and commutes with every power-sum multiplier $H_hp_\nu=h_\nu p_\nu$.

Put $\mu=\lambda'$. The identities $\ell(\lambda)=\mu_1$ and $\lambda_N=m_N(\mu)$ on the sector $\ell(\lambda)\le N$ give

$$
\boxed{
\widehat D_NQ_\mu=
\begin{cases}
(p;p)_{m_N(\mu)}^{-1}Q_\mu,&\mu_1\le N,\\
0,&\mu_1>N,
\end{cases}
\qquad
\widehat D_N=\Omega_pD_N\Omega_p^{-1}.
}
\tag{4}
$$

Consequently, in every degree,

$$
\|\widehat D_N|_d\|_{H,+}=\|D_N|_d\|_{W,+},
\qquad
\operatorname{Tr}(\widehat D_NH_h)=\operatorname{Tr}(D_NH_h).
\tag{5}
$$

The exact physical index remains

$$
I_N(s)=C(s)\sum_{d\ge0}s^d
\operatorname{Tr}_{\Lambda_d}(\widehat D_NH_h),
\qquad
C(s)=\exp\!\left[-\sum_{m\ge1}\frac{s^mh_m}{mc_m}\right],
\tag{6}
$$

with the complete source

$$
h_m=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m},
\qquad q=p^{50},\quad x=i e^{-\theta}.
\tag{7}
$$

No source mode or boundary factor is removed by the duality.

## Occupation interpretation and its limitation

For Hall–Littlewood functions set

$$
b_\mu(p)=\prod_{j\ge1}(p;p)_{m_j(\mu)}.
$$

Their stable bilinear norm is $\langle Q_\mu,Q_\mu\rangle_{0,p}=b_\mu(p)$. The finite Whittaker pairing transported through (2) therefore has norm

$$
\langle Q_\mu,Q_\mu\rangle_{N,\mathrm{dual}}
=\prod_{j=1}^{N-1}(p;p)_{m_j(\mu)},
\qquad \mu_1\le N.
\tag{8}
$$

This is a finite set of occupation sites $1,\ldots,N$, with the norm factor at the final site omitted. The scalar multiplier in (4) is bounded uniformly in its occupation number because $(p;p)_k$ tends to a nonzero limit. This fact does not bound the operator in (1): the complex $Q_\mu$ basis is not orthogonal for that positive Hermitian norm.

More explicitly, let $U_p$ send an orthonormal occupation basis vector $e_\mu$ to $Q_\mu/\sqrt{|b_\mu(p)|}$. In each finite degree, $\widehat D_N=U_pM_NU_p^{-1}$ with $M_N$ diagonal. A bound for $M_N$ requires a bound for the condition number of $U_p$ before it can control $\widehat D_N$. The companion [Whittaker norm obstruction](one-nome-whittaker-norm-obstruction-32.md) rules out a degree-independent estimate of size $e^{o(N^2)}$ in the natural norm. The isometry (5) carries that obstruction unchanged to the Hall realization. It leaves degree-weighted and complete-source contractions open.

## Degree-weighted bound

Define

$$
R_*(p)=\sup_{m\ge1}
\left(\frac{|1-p^m|}{1-\operatorname{Re}p^m}\right)^{1/m}.
\tag{9}
$$

Every denominator is positive. For $R>R_*(p)$ put

$$
\alpha_m(R,p)=1-\operatorname{Re}\frac1{1-p^m}
+\frac{R^{-m}}{|1-p^m|},
\qquad
\alpha_m^+=\max(\alpha_m,0),
$$

$$
K_R(p)=\frac1{|(p;p)_\infty|}
\prod_{m\ge1}(1-\alpha_m^+)^{-1}.
\tag{10}
$$

Then $K_R(p)<\infty$, and

$$
\boxed{
\|D_N|_{\Lambda_d}\|_{W,+}
\le K_R(p)R^d
\qquad(N\ge1,\ d\ge0).
}
\tag{11}
$$

Here is a direct proof. Relative to normalized Haar measure on $U(N)$, the normalized Whittaker density equals

$$
W_{N,p}(U)=\frac1{(p;p)_\infty}
\exp\!\left[-\sum_{m\ge1}\frac{p^m}{mc_m}
|\operatorname{Tr}U^m|^2\right].
\tag{12}
$$

Indeed, factoring off the Haar Vandermonde from the constant-term density leaves $(p;p)_\infty^{N-1}\prod_{i\ne j}(pz_i/z_j;p)_\infty$. Its diagonal correction combines with the prefactor to give precisely (12). In particular, the prefactor in (12) is independent of $N$.

Let $\mathsf E$ be the degree operator. The evaluation kernel of the regularized positive Whittaker space is

$$
K_r(U,V)=\sum_\nu
\frac{r^{|\nu|}p_\nu(U)\overline{p_\nu(V)}}
{z_\nu\prod_{m\in\nu}g_m}
=\exp\!\left[\sum_{m\ge1}\frac{r^m}{mg_m}
\operatorname{Tr}U^m\overline{\operatorname{Tr}V^m}\right],
\quad 0<r<1.
\tag{13}
$$

In the positive orthonormal power-sum basis, the stable bilinear Gram matrix is the diagonal unitary with entries $\prod_{m\in\nu}c_m/g_m$. The finite Gram matrix is the evaluation pairing against (12). Multiplication by that diagonal unitary does not change an operator norm and commutes with degree. Thus the rank-one integral representation and the triangle inequality imply

$$
\begin{aligned}
\|R^{-\mathsf E/2}D_NR^{-\mathsf E/2}\|
&\le\int_{U(N)}|W_{N,p}(U)|K_{1/R}(U,U)\,dU\\
&=\frac1{|(p;p)_\infty|}
\int_{U(N)}\exp\!\left[\sum_{m\ge1}\frac{\alpha_m}{m}
|\operatorname{Tr}U^m|^2\right]dU.
\end{aligned}
\tag{14}
$$

The condition $R>R_*$ is exactly $\alpha_m<1$ for every $m$. Moreover $\alpha_m=O(|p|^m+R^{-m})$, so $\sum_m\alpha_m^+<\infty$. Increasing each $\alpha_m$ to $\alpha_m^+$ and expanding the nonnegative exponential, the Haar moment bound

$$
\int_{U(N)}|p_\nu(U)|^2dU\le z_\nu
$$

gives

$$
\int_{U(N)}\exp\!\left[\sum_m\frac{\alpha_m^+}{m}
|\operatorname{Tr}U^m|^2\right]dU
\le\sum_\nu\prod_{m\in\nu}\alpha_m^+
=\prod_m(1-\alpha_m^+)^{-1}.
\tag{15}
$$

The Haar inequality follows by expanding $p_\nu$ in Schur characters and completing the finite-rank character sum. Monotone convergence justifies the nonnegative infinite expansion. Equations (14)–(15) prove a bounded regularized operator; its degree-$d$ block is $R^{-d}D_N|_d$, proving (11).

## Application to the physical slice

On the specified branch,

$$
p=\exp\!\left(-\frac{3\theta}{51}-\frac{5\pi i}{102}\right).
\tag{16}
$$

At both parameters considered below, the maximum in (9) occurs at $m=1$. To control every other mode, the elementary disk geometry bound

$$
\frac{1-\operatorname{Re}z}{|1-z|}\ge\sqrt{1-|z|^2}
\qquad(|z|<1)
$$

implies

$$
\sup_{m\ge2}
\left(\frac{|1-p^m|}{1-\operatorname{Re}p^m}\right)^{1/m}
\le(1-|p|^4)^{-1/4}.
\tag{17}
$$

The right-hand side follows because $-\log(1-r^{2m})/(2m)$ decreases with $m$ for $0<r<1$.

| Parameter | $R_*(p)$ | Upper bound from (17) | Certified source degree weight |
| --- | ---: | ---: | ---: |
| $\theta=1.3$ | $1.95508938\ldots$ | $1.39570561\ldots$ | $7/6$ |
| $\theta=2$ | $1.50314925\ldots$ | $1.27757521\ldots$ | $12/5$ |

The numerical displays are summaries of strict rational inequalities in [the author certificate](one-nome-whittaker-hall-duality-32.py). At $\theta=2$, choose $R=8/5$. The [complete-source certificate](one-nome-source-contraction-31.md) gives

$$
\sum_{d\ge0}(12/5)^d\|H_h|_d\|_1<160.
$$

Since $D_N=I$ in degrees $d<N$, the exact trace (6) and (11) now prove

$$
\boxed{
|I_N(1)-I_\infty(1)|
\le160\,|C(1)|\bigl(K_{8/5}(p)+1\bigr)
\left(\frac23\right)^N,
\qquad \theta=2.
}
\tag{18}
$$

The stable value is the nonzero expression

$$
I_\infty(1)=C(1)\prod_{m\ge1}(1-h_m)^{-1}.
$$

This proves zero quadratic logarithmic modulus rate at $\theta=2$ while retaining the entire physical source. At $\theta=1.3$, (11) is valid, for example, with $R=2$, but the source certificate only supplies $7/6$. Thus this positive-kernel comparison cannot settle that target. Neither the isometric Hall duality nor the scalar occupation factor closes the gap between these two degree weights.

## Author certificate

Run

```sh
uv run python research/n4-sym-index-dressed-entropy/work/one-nome-whittaker-hall-duality-32.py
```

The certificate reuses the exact rational interval arithmetic of the source certificate, verifies the first-mode comparison and the all-mode bound (17), and checks $R_*(p)<8/5<12/5$ at $\theta=2$. It does not certify an operator bound below $7/6$ at $\theta=1.3$.
