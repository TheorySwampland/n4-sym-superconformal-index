# Physical complex Gaussian contour for the complete Fredholm determinant

Date: 2026-10-23. Batch 35. At the fixed target $\theta=13/10$, one explicit Gaussian contour makes the complete averaged Hardy-complement determinant an absolutely convergent representation of the actual finite-rank index. The same contour works along the entire complete-source activity segment from the normalized pure-vector reference to the physical source. Only the first Gaussian mode requires a rotation. An $L^{101/100}$ estimate justifies passage to infinitely many modes and analytic continuation along this segment. This closes a fixed-rank analytic-continuation issue in the previously formal complex-covariance representation. It does not justify averaging the Fredholm expansion term by term or give a decaying large-rank defect. The derivation and new interval certificate await separate review.

The exploration entry was read in full. The Gaussian/free-fermion method is established background, already recorded in [the scalar Gaussian note](gaussian-fredholm.md), [the fermion note](fermion.md), and [the grand Ward note](ward-grand-fermion.md). The new result here is the physical contour and its all-mode integrability, with the exact normalization of [the complete Whittaker trace](one-nome-whittaker-trace-31.md).

## Complete normalization

Keep every mode of the physical source. At the target, put

$$
p=\exp\left(-\frac{\theta}{17}-\frac{5\pi i}{102}\right),
\qquad q=p^{50},\qquad x=i e^{-\theta},\qquad \theta=\frac{13}{10},
$$

$$
h_m=\frac{3x^m-3x^{2m}-q^m(1-p^m)}{1-q^m},
\qquad
f_m(s)=\frac{s^m h_m-p^m}{1-p^m},\qquad 0\le s\le1.
\tag{1}
$$

Let $Z_N(f)=\int_{U(N)}\exp[\sum_m f_m|p_m(U)|^2/m]dU$. The exact ratio to the stable index is

$$
R_N(s):=\frac{I_N(s)}{I_\infty(s)}
=Z_N(f(s))\prod_{m\ge1}(1-f_m(s))
=\left[\prod_{m\ge1}(1-s^m h_m)\right]
\sum_{d\ge0}s^d\operatorname{Tr}_{\Lambda_d}(D_NH_h).
\tag{2}
$$

Here $D_NP_\lambda=(p;p)_{\lambda_N}^{-1}P_\lambda$ for $\ell(\lambda)\le N$ and is zero otherwise. In particular, (2) contains its complete bottom-part norm correction. The equality follows from the normalized Whittaker density and

$$
1-f_m(s)=\frac{1-s^m h_m}{1-p^m},
\qquad
\exp\sum_{m\ge1}\frac{p^m}{m(1-p^m)}
=\prod_{m\ge1}(1-p^m)^{-1}.
$$

The Cartan factor cancels in the ratio. It is recovered in the physical value by $I_N(1)=I_\infty(1)R_N(1)$. For $N\ge1$, the exact pure-vector normalization gives $R_N(0)=1$.

Define the dual covariance

$$
\gamma_m(s)=\frac{f_m(s)}{1-f_m(s)}
=\frac{s^m h_m-p^m}{1-s^m h_m},
\qquad
1+\gamma_m(s)=\frac{1-p^m}{1-s^m h_m}.
\tag{3}
$$

The map $f\mapsto f/(1-f)$ in Gaussian-averaged Fredholm formulas is established in [Murthy, sections 3–5](https://arxiv.org/html/2202.06897). His power-series convergence statement alone does not supply an analytic averaging prescription at the present physical covariance. Indeed,

$$
\gamma_1(1)=-1.0413365259\ldots+0.1421669507\ldots i.
\tag{4}
$$

Thus the usual unrotated Gaussian tilt has a negative real quadratic coefficient in its first mode after the Szegő factor is combined with its density.

## Gaussian contour

Let $\xi_m$ be independent standard circular complex Gaussians, so $\mathbb E|\xi_m|^2=1$. Fix

$$
\boxed{\kappa_1=1-i,\qquad \kappa_m=1\quad(m\ge2),}
\qquad
t_m(s)=\kappa_m\gamma_m(s),
\tag{5}
$$

and define

$$
V_+(z)=\sum_{m\ge1}\sqrt{\frac{t_m(s)}m}\,\xi_m z^m,
\qquad
V_-(z)=\sum_{m\ge1}\sqrt{\frac{t_m(s)}m}\,\overline{\xi_m} z^{-m}.
\tag{6}
$$

Either square-root branch gives the same average. Put $\phi=e^{V_++V_-}$, $b=e^{V_--V_+}$, $c=b^{-1}$, and $\widetilde c(z)=c(z^{-1})$. On $\ell^2(\mathbb Z_{\ge0})$, use

$$
H(b)_{ij}=b_{i+j+1},\qquad
H(\widetilde c)_{ij}=c_{-i-j-1},\qquad
Q_N=\mathbf1_{\{N,N+1,\ldots\}},
$$

$$
\mathcal K_N(\xi;s)=Q_NH(b)H(\widetilde c)Q_N.
\tag{7}
$$

The claimed complete signed kernel is

$$
\boxed{
R_N(s)=\mathbb E\left[
(1-i)e^{i|\xi_1|^2}\det\bigl(1-\mathcal K_N(\xi;s)\bigr)
\right],\qquad 0\le s\le1.
}
\tag{8}
$$

The expectation in (8) is absolutely convergent for every fixed $N$. In particular, since $\mathbb E[(1-i)e^{i|\xi_1|^2}]=1$, the actual finite-rank defect has the exact form

$$
\boxed{
R_N(s)-1=\mathbb E\left[
(1-i)e^{i|\xi_1|^2}
\left\{\det(1-\mathcal K_N(\xi;s))-1\right\}
\right].
}
\tag{9}
$$

All source phases remain inside one determinant and one bounded phase weight. There is no average of absolute character coefficients in (8)–(9).

## Fixed-mode proof

First retain finitely many modes. The [Borodin–Okounkov identity](https://arxiv.org/abs/math/9907165) for an exponential Laurent symbol gives

$$
\det[(\phi)_{i-j}]_{i,j=0}^{N-1}
=\exp\left(\sum_m t_m|\xi_m|^2\right)
\det(1-\mathcal K_N).
\tag{10}
$$

Its left side is the unitary integral of $\prod_j\phi(z_j)$. This is the Hardy-complement determinant identity; its two Hankel factors are the ones specified in (7).

For one mode, let $P=p_m(U)$, $t=\kappa\gamma$, and

$$
a=\Re(\kappa+t)=\Re[\kappa(1+\gamma)].
$$

When $\Re\kappa>0$ and $a>0$, direct integration gives

$$
\int_{\mathbb C}\frac{\kappa\,d^2\xi}{\pi}
\exp\left[-(\kappa+t)|\xi|^2
+\sqrt{t/m}(\xi P+\overline\xi\,\overline P)\right]
=\frac1{1+\gamma}
\exp\left[\frac{\gamma}{1+\gamma}\frac{|P|^2}{m}\right].
\tag{11}
$$

For example, write $\xi=u+iv$ and integrate the two real Gaussian variables. The squares of the two linear coefficients sum to $4t|P|^2/m$, proving (11) for any allowed complex $t$. Compactness of $U(N)$ and $a>0$ justify the interchange with its Haar integral.

Multiply (11) over the modes and insert (10). Since $\gamma/(1+\gamma)=f$ and $(1+\gamma)^{-1}=1-f$, this proves (8) for finitely many modes. The density $\prod_m\kappa_m e^{-\kappa_m|\xi_m|^2}$ differs from the standard Gaussian density only by $(1-i)e^{i|\xi_1|^2}$.

A general one-mode contour of this form exists exactly when $1+\gamma$ is outside the nonpositive real axis. Indeed, if $w=1+\gamma\notin(-\infty,0]$, choose $\kappa=e^{-i\arg(w)/2}$; then both $\Re\kappa$ and $\Re(\kappa w)$ are positive. If $w<0$ is real, these two inequalities are incompatible. This criterion describes the paired Gaussian contour used here; it is not a singularity criterion for the original finite-dimensional Haar integral.

## Uniform physical margin

The fixed choice (5) works simultaneously in every mode and throughout $0\le s\le1$. More precisely,

$$
\boxed{
a_m(s):=\Re[\kappa_m(1+\gamma_m(s))]>\frac3{100}
\quad(m\ge1,\ 0\le s\le1).
}
\tag{12}
$$

To prove this, put $u=s^m\in[0,1]$. Then

$$
a_m(s)=
\frac{\Re[\kappa_m(1-p^m)(1-u\overline h_m)]}{|1-u h_m|^2}.
\tag{13}
$$

The numerator is affine in $u$. The new interval calculation gives the following strict bounds; the displayed decimals summarize the certified intervals.

| Mode | Numerator at $u=0$ | Numerator at $u=1$ | Bound on $|h_m|$ | Uniform lower bound for $a_m$ |
| --- | ---: | ---: | ---: | ---: |
| $1$, $\kappa_1=1-i$ | $0.22668209\ldots$ | $0.12579072\ldots$ | $0.851$ | $0.03671434\ldots$ |
| $2$, $\kappa_2=1$ | $0.18220404\ldots$ | $0.22574358\ldots$ | $0.240$ | $0.11849898\ldots$ |

For the infinite tail, write $r=|p|$, $a=|x|$, and $Q=|q|$. Since all these moduli lie in $(0,1)$, for $m\ge3$,

$$
|h_m|\le B_3,
\qquad
B_3:=\frac{3a^3+3a^6+Q^3(1+r^3)}{1-Q^3}
=0.0619743121\ldots.
\tag{14}
$$

Consequently the numerator in (13) is at least

$$
1-r^3-(1+r^3)B_3=0.0937549281\ldots>0,
$$

and division by $(1+B_3)^2$ gives $a_m(s)>0.08313158\ldots$. This proves (12). In particular, at the physical endpoint,

$$
a_1(1)=0.1008304247\ldots>0.
\tag{15}
$$

There is a uniform open neighborhood of the compact real activity segment on which these strict inequalities persist. The tail has geometric bounds independent of the mode. Thus the same Gaussian cycle provides analytic continuation through that neighborhood, from $s=0$ to $s=1$.

## Infinite-mode passage

Uniformly for $s\in[0,1]$, one has $\gamma_m(s)=O(r^m)$, because $|h_m|=O(a^m)$ and $a<r<1$. Hence the random series (6) converges absolutely almost surely on each closed annulus

$$
r^{1/2}<|z|<r^{-1/2}.
$$

For example, the certified choice $50/51\le|z|\le51/50$ is allowed: $r(51/50)^2<0.964$. Its expected coefficient absolute sum is finite. The resulting $b,c$ are analytic there, their Hankel operators are Hilbert–Schmidt, and (7) is trace class. Mode truncation converges almost surely in trace norm, so the Fredholm determinants converge almost surely.

Absolute convergence of their expectations requires additional control. Let $\eta=101/100$ and put

$$
a_{m,\eta}(s)=1+\eta\Re t_m(s),
\qquad
d_m(s)=\bigl(\Re\sqrt{t_m(s)}\bigr)^2
=\frac{|t_m(s)|+\Re t_m(s)}2.
$$

Because $\Re\kappa_m=1$, (12) implies

$$
a_{m,\eta}(s)
>1-\frac{101}{100}\frac{97}{100}
=\frac{203}{10000}>0.
\tag{16}
$$

Use (10), take the absolute value of its Haar integral, and apply Jensen's inequality for the power $\eta$. The real Gaussian integral then yields, for any mode cutoff $M\ge1$,

$$
\mathbb E\left|
(1-i)e^{i|\xi_1|^2}\det(1-\mathcal K_N^{(M)})
\right|^\eta
\le
2^{\eta/2}
\left[\prod_{m=1}^M a_{m,\eta}^{-1}\right]
\exp\left[
N^2\sum_{m=1}^M
\frac{\eta^2d_m}{m a_{m,\eta}}
\right].
\tag{17}
$$

The bound uses $|p_m(U)|\le N$. The product and sum on the right converge as $M\to\infty$, uniformly along the activity segment: $a_{m,\eta}=1+O(r^m)$ and $d_m=O(r^m)$. Thus (17) supplies uniform integrability for the mode truncation. Almost-sure convergence and uniform integrability prove (8) for the complete source. The same argument on a slightly smaller complex neighborhood proves holomorphic continuation there.

This continuation uses one fixed Gaussian parameterization and has a strictly positive quadratic margin throughout. No Gaussian contour boundary contribution or Stokes correction is needed along the stated activity path. This assertion concerns the complete determinant. Re-expanding that determinant into infinitely many minors before averaging requires its own summability theorem.

## Quantitative use and remaining estimate

Equation (8) can be approximated at a fixed rank by finitely many modes without changing the exact normalization. A coarse explicit truncation estimate follows directly from (2). Write

$$
A=\sum_{m\ge1}\frac{|f_m|}{m},\qquad
B=\sum_{m\ge1}|f_m|,
\qquad
A_{>M}=\sum_{m>M}\frac{|f_m|}{m},\quad
B_{>M}=\sum_{m>M}|f_m|.
$$

If $R_N^{(M)}$ denotes (8) with the modes above $M$ set to zero, then

$$
\boxed{
|R_N-R_N^{(M)}|
\le e^{B+N^2A}\bigl(B_{>M}+N^2A_{>M}\bigr).
}
\tag{18}
$$

Indeed, telescope the products $\prod(1-f_m)$ and use
$|e^v-e^w|\le |v-w|e^{\max(|v|,|w|)}$ for the Haar exponents. Geometric bounds from (1) make both tails explicit. For example, $|h_m|\le C_h a^m$ with $C_h=8/(1-Q)$, and for $M\ge2$,

$$
B_{>M}\le\frac1{1-r^3}
\left[\frac{r^{M+1}}{1-r}+C_h\frac{a^{M+1}}{1-a}\right],
\qquad
A_{>M}\le\frac{B_{>M}}{M+1}.
\tag{19}
$$

The moment bound (17) also controls truncation of a finite Gaussian integration domain by Hölder's inequality. If $E_L=\{\max_{m\le M}|\xi_m|>L\}$, its omitted contribution is at most the $L^\eta$ norm in (17) times $(M e^{-L^2})^{1-1/\eta}$. These estimates establish a resolvable fixed-rank representation; their rank dependence is too expensive for confinement.

There is an explicit reason that the immediate positive envelope does not close the large-rank estimate. At $\eta=1$, Gaussian absolute values lead to positive Haar coefficients

$$
\beta_m=\frac{|t_m|+\Re t_m}{2\Re[\kappa_m(1+\gamma_m)]}.
$$

For the first physical mode with (5), the certificate gives $2.9116<\beta_1<2.9117$. More generally, any paired rotation with $\Re\kappa>0$ and $\Re[\kappa(1+\gamma)]>0$ has $\beta>1$ if $\Re\gamma<-1$. To see this, write $\kappa=|\kappa|e^{i\varphi}$. Then

$$
\beta-1=
\frac{|\gamma|-\Re[e^{i\varphi}(\gamma+2)]}
{2\Re[e^{i\varphi}(1+\gamma)]}>0,
$$

because $|\gamma+2|^2-|\gamma|^2=4(1+\Re\gamma)<0$. Therefore contour rotation repairs absolute fixed-rank integrability but does not put this direct positive Haar comparison inside its rank-uniform convergence domain.

The remaining task is to estimate the signed expectation in (9), or prove enough summability of its fully contracted Fredholm minors to exchange their sum and the Gaussian integral. Sample trace class and (17) alone do not imply that exchange: $L^\eta$ control of the complete determinant permits cancellations among its minors. No determinant of an averaged two-point kernel is substituted for (8).

## Author certificate

Run [the interval calculation](one-nome-gaussian-contour-35.py) with

```sh
uv run --with mpmath python research/n4-sym-index-dressed-entropy/work/one-nome-gaussian-contour-35.py
```

It passes at 90 decimal interval precision. It certifies the two exceptional-mode inequalities, the all-mode geometric tail margin, the $L^{101/100}$ quadratic margin, an explicit annulus, and the first-mode positive-envelope obstruction. It does not rerun previous certificates or establish a large-rank defect estimate.
