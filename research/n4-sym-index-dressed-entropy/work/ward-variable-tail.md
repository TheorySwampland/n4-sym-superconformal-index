# Variable character tail

The representation-theoretic part of the variable-tail problem has uniform estimates. Stable character coefficients introduce no extra factorial beyond the $b!$ already present when the long first-row dimension is inverted. More precisely, the sharp oscillator weights turn their absolute coefficient sum into at most $4f^\tau d^{b/2}$, uniformly in the tail shape and size. Uniform additive moment errors have an even smaller coefficient sum, bounded by $f^\tau e^{2\sqrt b}$.

These estimates provide an interface for a quantitative version of [ward-fixed-multimode-degree.md](ward-fixed-multimode-degree.md). They do not assert a growth rate for its analytic-current constants. The exact scalar component already satisfies the desired dimension bound for every shape. The remaining issue is uniform control of the marked errors. All deductions here are new exploration and await review.

## Stable coefficient

Let $\tau\vdash b$ and $\mu=(d-b,\tau)$, with $d-b\ge\tau_1$. For a finite occupation vector $\gamma$, put

$$
r=\sum_m m\gamma_m,\qquad
k=\sum_m\gamma_m,\qquad
\gamma!=\prod_m\gamma_m!,\qquad
\sigma_\gamma=(1^{\gamma_1}2^{\gamma_2}\cdots).
$$

The Bernstein formula in [ward-physical-character.md](ward-physical-character.md#finite-marked-target) gives the exact character polynomial

$$
\chi^\mu
=\sum_\gamma c_{\tau,\gamma}
\prod_m(X_m)_{\gamma_m},
$$

$$
\boxed{
c_{\tau,\gamma}
=
\frac{(-1)^{b-r}}{\gamma!}
\chi^{\,\tau/(1^{b-r})}(\sigma_\gamma),
\qquad r\le b.
}
\tag{1}
$$

The coefficient is zero if the indicated first-column strip is not contained in $\tau$. In particular,

$$
c_{\tau,b\mathbf e_1}=\frac{f^\tau}{b!}.
\tag{2}
$$

Here $\chi^{\tau/(1^j)}$ is a genuine skew character: $e_j^\perp s_\tau=s_{\tau/(1^j)}$. Its dimension is

$$
D_j=f^{\tau/(1^j)}.
$$

For $0\le j\le\ell(\tau)$,

$$
D_j\le f^\tau,\qquad D_0=D_1=f^\tau\quad(b\ge1).
\tag{3}
$$

To see the first inequality, fill the removed first-column cells with $1,\ldots,j$ and increase every label of a skew standard tableau by $j$. This injects the skew tableaux into standard tableaux of shape $\tau$. Equivalently, $D_j/f^\tau$ is the probability that the first $j$ labels of a uniform standard tableau occupy its first column.

## Oscillator coefficient norm

For $y>1$, define

$$
W_\tau(y)
=\sum_\gamma |c_{\tau,\gamma}|\gamma!\,
y^k\prod_m m^{-\gamma_m},
$$

$$
Y_\tau(y)=\sum_{j=0}^{\ell(\tau)}D_jy^{b-j},
\qquad
P(y)=\prod_{m\ge2}
\left(1-\frac1{m y^{m-1}}\right)^{-1}.
$$

Then

$$
\boxed{
Y_\tau(y)\le W_\tau(y)\le P(y)Y_\tau(y)
\le f^\tau y^b\frac{P(y)}{1-y^{-1}}.
}
\tag{4}
$$

For a proof, let

$$
V_r(y)=\sum_{\sigma\vdash r}
\frac{y^{\ell(\sigma)}}{\prod_m m^{a_m(\sigma)}}.
$$

Once the occupancies $a_m$, $m\ge2$, are fixed, $a_1$ is determined. Therefore

$$
y^r\le V_r(y)
\le y^r
\prod_{m\ge2}\left(1-\frac1{m y^{m-1}}\right)^{-1}.
$$

The skew character is bounded in absolute value by its dimension $D_j$, giving the upper bound in (4). Its identity conjugacy class supplies the lower bound.

Uniformly in $b,\tau$,

$$
\frac{P(y)}{1-y^{-1}}
=1+\frac{3}{2y}+O(y^{-2})
\quad(y\longrightarrow\infty),
$$

and a convenient explicit version is

$$
\boxed{W_\tau(y)<4f^\tau y^b\qquad(y\ge2).}
\tag{5}
$$

For example, $\sum_{m\ge2}(m2^{m-1})^{-1}=2\log2-1<0.4$, so $P(2)<1/(1-0.4)$ and the last geometric factor is two.

The universal product factor is sharp. For the column tail $\tau=(1^b)$, every relevant skew character has absolute value one, and

$$
W_{(1^b)}(y)=\sum_{r=0}^bV_r(y),
\qquad
\lim_{b\to\infty}\frac{W_{(1^b)}(y)}{y^b}
=\frac{P(y)}{1-y^{-1}}.
$$

The factorial in the oscillator moment is essential to this accounting. The coefficient $f^\tau/b!$ in (2) is multiplied by the moment factor $b!$, leaving $f^\tau y^b$. Applying a raw moment bound and then separately overestimating the character coefficients would lose this cancellation.

## Uniform additive error

A different norm is appropriate when all marked errors obey the same additive bound, without oscillator weights. Equation (1) gives

$$
\sum_\gamma |c_{\tau,\gamma}|
\le f^\tau
\sum_{r=0}^b
\sum_{\sum m\gamma_m=r}\frac1{\gamma!}.
$$

The generating series of the last expression is

$$
\frac1{1-z}\exp\left(\frac z{1-z}\right).
$$

Its degree-$b$ coefficient is the Laguerre polynomial at $-1$,

$$
L_b(-1)=\sum_{j=0}^b\binom bj\frac1{j!}.
$$

Consequently,

$$
\boxed{
\sum_\gamma |c_{\tau,\gamma}|
\le f^\tau L_b(-1)
\le f^\tau e^{2\sqrt b}.
}
\tag{6}
$$

The last inequality follows from $\binom bj\le b^j/j!$ and $\sum_j b^j/(j!)^2\le e^{2\sqrt b}$. The first inequality is an equality for column tails.

Suppose that for every $\gamma$ of weighted degree at most $b$ one has

$$
\|\mathcal E_{\gamma,d}\|\le E_b(d)\,p(d).
$$

Then the induced character error satisfies

$$
\boxed{
\left\|\sum_\gamma c_{\tau,\gamma}
\mathcal E_{\gamma,d}\right\|
\le f^\tau e^{2\sqrt b}E_b(d)\,p(d).
}
\tag{7}
$$

Thus stable-character assembly adds only $2\sqrt b$ to the logarithm of a uniform additive error bound. It does not require an additional $b\log d$ reserve in a Durfee cutoff.

## Dimension

Set $m=d-b$. The hook formula separates the tail hooks from the first row:

$$
\boxed{
f^{(m,\tau)}
=\binom db f^\tau R_m(\tau),
\qquad
R_m(\tau)
=\prod_{j\le\tau_1}
\frac{m-j+1}{m-j+1+\tau'_j}.
}
\tag{8}
$$

For $d\ge2b$, the sharp uniform comparison is

$$
\boxed{
\frac{d-2b+1}{d-b+1}
\le R_m(\tau)\le\frac{d-b}{d}.
}
\tag{9}
$$

The lower extreme is attained by $\tau=(b)$ and the upper by $\tau=(1^b)$.

Here is a direct proof. Put $h_j=\tau'_j$ and $s_j=h_1+\cdots+h_j$, with $s_0=0$. Every integer $r$ in the $j$th block $s_{j-1}<r\le s_j$ satisfies $r\ge j$. Hence

$$
\prod_{r=s_{j-1}+1}^{s_j}
\left(1+\frac1{m-r+1}\right)
\ge
\left(1+\frac1{m-j+1}\right)^{h_j}
\ge
1+\frac{h_j}{m-j+1}.
$$

Multiply over $j$ and telescope the product from $r=1$ to $b$:

$$
R_m(\tau)^{-1}\le\frac{m+1}{m-b+1}.
$$

Conversely,

$$
R_m(\tau)^{-1}
\ge1+\sum_j\frac{h_j}{m-j+1}
\ge1+\frac bm.
$$

This proves (9).

The exact product (8) only requires $m\ge\tau_1$. Outside the uniform range $d\ge2b$, it still gives

$$
R_m(\tau)
\ge\exp\left[-\frac b{m-\tau_1+1}\right].
\tag{10}
$$

The first-row correction is much smaller than a generic $e^{-O(b^2/d)}$ loss: for $b=o(d)$,

$$
\log R_m(\tau)
=-\frac bd+O\left(\frac{b^2}{d^2}\right)
$$

uniformly in $\tau$. The larger $b^2/d$ correction comes from the binomial coefficient itself.

## Dimension absorption

Define a normalized analytic envelope $M_b$ by requiring

$$
\|F_{d,\gamma}\|
\le M_b\,\gamma!\,d^{k/2}
\prod_m m^{-\gamma_m}\,p(d)
\quad
\left(\sum_m m\gamma_m\le b\right),
\tag{11}
$$

where $F_{d,\gamma}=\operatorname{Tr}_{\Lambda_d}
(p^\gamma\partial^\gamma\mathsf R_\xi)$. At fixed strict parameter radii, [ward-fixed-multimode-degree.md](ward-fixed-multimode-degree.md) implies that a finite $M_b$ exists for every fixed $b$. Take the envelope nondecreasing.

Equations (5), (8), and (9) give, for $d\ge\max(4,2b)$,

$$
\boxed{
\frac{\|X_{(d-b,\tau)}\|}
{p(d)f^{(d-b,\tau)}}
\le
4M_b\,b!\,d^{-b/2}\,\mathfrak E(d,b),
}
\tag{12}
$$

where

$$
\mathfrak E(d,b)
=
\frac{d-b+1}{d-2b+1}
\prod_{j=0}^{b-1}\left(1-\frac jd\right)^{-1},
$$

$$
\log\mathfrak E(d,b)
\le
\frac{b(b-1)}{2(d-b+1)}
+\log\frac{d-b+1}{d-2b+1}.
\tag{13}
$$

Thus $\mathfrak E=1+o(1)$ uniformly for $b=o(\sqrt d)$, and it tends to $e^{\kappa^2/2}$ for $b\sim\kappa\sqrt d$.

The tail dimension $f^\tau$ cancels exactly between the coefficient estimate and the representation dimension. Uniformly over tail shapes, no further benefit can be taken from it: row and column tails both have $f^\tau=1$. The useful gain is the long first-row factor $\binom db$.

In logarithmic terms, the dimension absorbs $M_b$ whenever

$$
\log M_b+\log b!-\frac b2\log d
+\log\mathfrak E(d,b)
$$

has the required sign. Some conditional growth ranges are:

| Analytic envelope | A sufficient range giving decay in (12) |
|---|---|
| $M_b\le A^b$ | $b=o(\sqrt d)$ |
| $M_b\le A^b(b!)^s$ | $b=o(d^{1/(2(s+1))})$ |
| $M_b\le e^{Cb^2}$ | $b=o(\log d)$ |
| $M_b\le e^{Cb^2\log(b+1)}$ | $b=o(\log d/\log\log d)$ |
| $M_b\le e^{Cb^a(\log(b+1))^c}$, $a>1$ | $b=o((\log d/(\log\log d)^c)^{1/(a-1)})$ |

At the critical scales, sufficiently small constant multiples also work. In the first row, Stirling sharpens the threshold: for $b\sim\kappa\sqrt d$, the bound decays when $A\kappa<e$.

If one instead starts directly from a character estimate $\|X_\mu\|\le C_b d^{b/2}p(d)$ without an $f^\tau$ factor, division by (8) gives the same expression with $M_b$ replaced by $C_b/f^\tau$, up to the displayed numerical constant. The worst uniform tail remains one with $f^\tau=1$.

Finiteness of every $M_b$ already gives a non-effective growing window. For example, define

$$
B(d)=\max\left\{
B\le d^{1/8}:M_B\le d^{1/8}
\right\},
$$

with value zero if the set is empty. Then $B(d)\to\infty$. For $1\le b\le B(d)$, equation (12), $b!\le b^b$, and (13) give

$$
\sup_{\substack{1\le b\le B(d)\\\tau\vdash b}}
\frac{\|X_{(d-b,\tau)}\|}
{p(d)f^{(d-b,\tau)}}
=O(d^{-1/4}).
\tag{14}
$$

This supplies an unconditional slowly growing tail window at fixed radii. It gives no explicit power of $d$ without quantitative analytic information.

## Scalar character identity

The scalar term should be recombined before applying a growing-mark bound. Put

$$
B_\gamma(h)
=\gamma!\prod_m
\left(\frac{h^m}{1-h^m}\right)^{\gamma_m}.
$$

The oscillator trace identity says

$$
[h^d]B_\gamma(h)\mathcal Z(h)
=\operatorname{Tr}_{\Lambda_d}
(p^\gamma\partial^\gamma).
$$

Therefore the stable character expansion gives exactly

$$
\boxed{
[h^d]\mathcal Z(h)
\sum_\gamma c_{\tau,\gamma}B_\gamma(h)
=\operatorname{Tr}_{\Lambda_d}\mathsf K_{(d-b,\tau)}.
}
\tag{15}
$$

Since an irreducible character has absolute value at most its dimension,

$$
\left|\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu\right|
=\left|\sum_{\nu\vdash d}\chi^\mu(\nu)\right|
\le p(d)f^\mu.
$$

Consequently, with the scalar spectral limit $R_\infty$ from the fixed-moment theorem,

$$
\boxed{
\left\|R_\infty
\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu\right\|
\le \|R_\infty\|\,p(d)f^\mu
}
\tag{16}
$$

for every partition $\mu$, with no tail restriction. This is the $B=1$ form of the character estimate for the scalar component. Large analytic-current constants need only be paid for the non-scalar error.

## Uniform scalar replacement

The scalar trace estimate has the form

$$
\|T_n-R_\infty p(n)\|
\le C p(n)e^{-c n^{1/4}},
\qquad T_n=[h^n]\mathcal T(h).
\tag{17}
$$

There are universal positive constants $C_0,c_0$ with

$$
\frac{p(d-s)}{p(d)}
\le C_0e^{-c_0s/\sqrt d},
\qquad 0\le s\le d.
\tag{18}
$$

The global bound follows, for example, from the Hardy–Ramanujan bounds: split at $d-s=d/2$, and absorb the polynomial prefactors into the spare exponential gap on the lower interval.

List the occupied modes, with repetitions, as $m_1,\ldots,m_k$. The coefficient of $B_\gamma(\mathcal T-R_\infty\mathcal Z)$ is a sum over positive integers $n_1,\ldots,n_k$, with residual degree $n=d-\sum_i m_i n_i$. On $n\ge d/2$, use the factor $e^{-c(d/2)^{1/4}}$ from (17). On $n<d/2$, reserve half the exponential in (18), extracting $e^{-c_0\sqrt d/4}$. Summing the remaining geometric series gives, uniformly in $\gamma$,

$$
\boxed{
\left\|[h^d]B_\gamma
(\mathcal T-R_\infty\mathcal Z)\right\|
\le
C\gamma!(C_1\sqrt d)^k
\prod_m m^{-\gamma_m}\,
p(d)e^{-c_1d^{1/4}}.
}
\tag{19}
$$

The constants do not grow with the mode or the occupation count. Indeed,

$$
\sum_{n_i\ge1}
e^{-c_0\sum_i m_i n_i/(2\sqrt d)}
=
\prod_i\frac1{e^{c_0m_i/(2\sqrt d)}-1}
\le
\left(\frac{2\sqrt d}{c_0}\right)^k\prod_i m_i^{-1}.
$$

Applying (5) to (19) proves the uniform character replacement estimate

$$
\boxed{
\left\|
[h^d](\mathcal T-R_\infty\mathcal Z)
\sum_\gamma c_{\tau,\gamma}B_\gamma
\right\|
\le
C f^\tau(C_1\sqrt d)^b
p(d)e^{-c_1d^{1/4}}.
}
\tag{20}
$$

After division by $p(d)f^\mu$, its right side is at most

$$
C\,b!\left(\frac{C_1}{\sqrt d}\right)^b
\mathfrak E(d,b)e^{-c_1d^{1/4}}.
\tag{21}
$$

Thus scalar replacement is uniformly negligible throughout any fixed power window $b\le d^\delta$ with $\delta<1/2$. It does not constrain the smaller windows presently supplied by the finite-current analysis.

## Interface for a growing window

Suppose a quantitative current argument proves, simultaneously for all $\gamma$ of weighted degree at most $b$,

$$
\left\|F_{d,\gamma}
-[h^d]B_\gamma\mathcal T\right\|
\le E_b(d)\,p(d).
\tag{22}
$$

Combining (7), (9), and (20),

$$
\boxed{
\begin{aligned}
\frac{
\|X_\mu-R_\infty\operatorname{Tr}\mathsf K_\mu\|
}{
p(d)f^\mu
}
\le{}&
\frac{d-b+1}{(d-2b+1)\binom db}
e^{2\sqrt b}E_b(d)\\
&+
C\,b!\left(\frac{C_1}{\sqrt d}\right)^b
\mathfrak E(d,b)e^{-c_1d^{1/4}}.
\end{aligned}
}
\tag{23}
$$

This is the representation-theoretic estimate needed for the current team's growing-tail result. If $b\le d^\delta$ with $\delta<1/2$ and the first term tends uniformly to zero, then the scalar bound (16) transfers uniformly to that window.

In particular, it is unnecessary to demand that $E_b(d)$ itself tend to zero. Dimension already absorbs additive errors whose logarithm is below

$$
\log\binom db-2\sqrt b
=
b\log(d/b)+O(b)-2\sqrt b
$$

in a range $b=o(d)$. A proof giving the stronger uniform $o(p(d))$ marked error has ample room for stable-character assembly.

## Mixed-word cutoff interface

The low-Durfee estimate used by the quantitative current argument can also be stated with explicit dependence on the box weight. Fix the larger Diophantine parameter torus. Consider a closed mixed word in primitive letters $p_m,\partial_{p_m}$ and analytic one-cell letters. Suppose its total positive box weight is at most $b\ge1$. Let all scalar decorations together have absolute majorant $\mathcal A$, evaluated on the contents occurring in the word.

For a primitive edge of weight $m$, the normalized modified Macdonald coefficients satisfy

$$
|(p_m)_{\lambda\mu}^{\rm norm}|
=U_1^{m/2}|1-q^m|
\sqrt{|a_P^{(m)}a_Q^{(m)}|},
$$

$$
|(\partial_{p_m})_{\mu\lambda}^{\rm norm}|
=
\frac{U_1^{m/2}}{m|1-u^m|}
\sqrt{|a_P^{(m)}a_Q^{(m)}|}.
\tag{24}
$$

The dual raw coefficients are those of [ward-mark-cost.md](ward-mark-cost.md#legal-strip). Since $1-U_1^m\ge1-U_1$, the scalar multipliers in (24) are bounded uniformly in $m$. The legal-prefix Pieri bound and the Newton norm $2^m-1$ give, for diagrams of size at most $n+b$ and Durfee side at most $D$,

$$
|(p_m)^{\rm norm}|,\ |(\partial_{p_m})^{\rm norm}|
\le
[C_*(2D+1)]^m
[C_*(n+b+1)]^{(4D+3)m}.
\tag{25}
$$

A one-cell letter has the same bound with $m=1$, times its scalar decoration.

Starting from Durfee side at most $L$, every diagram in the word has Durfee side at most $L+\sqrt b$, hence at most $L+b$. A primitive edge of weight $m$ has at most $(2D+1)^m$ possible endpoints, since any allowed skew shape can be reached by a chain of $m$ corner additions or removals. The word has total absolute box weight at most $2b$. Multiplying (25), summing these endpoint choices, and telescoping the basis norm factors around the closed path gives

$$
\boxed{
\sum_{\text{closed paths}}
|\text{decorated weight}|
\le
\mathcal A\,
\exp\!\bigl[C_*b\log(b+L+2)\bigr]\,
[C_*(n+b+1)]^{C_*b(L+b+1)}.
}
\tag{26}
$$

The constant $C_*$ is independent of $b,L,n$; it depends only on the fixed larger parameter torus. Cutoff indicators and their commutator differences have magnitude at most one and do not change this bound. The statement is an absolute finite-word bound, not an all-mark convergence assertion.

For $0<\varepsilon\le1$, thermal summation over starting partitions of Durfee side at most $L$ gives

$$
\boxed{
\sum_{\operatorname{Dur}(\lambda)\le L}
e^{-\varepsilon|\lambda|}|R_\lambda|
\sum_{\text{closed paths at }\lambda}
|\text{decorated weight}|
\le
C_*\mathcal A\,
\exp\!\left[
C_*b(L+b+1)
\log\frac{(b+1)(L+b+2)}{\varepsilon}
\right].
}
\tag{27}
$$

To verify the dependence, put $a=C_*b(L+b+1)$. The degree factor is absorbed by half of the thermal weight at cost $[C_*(a+b+1)/\varepsilon]^a$. The remaining restricted partition sum is at most $(L+1)(4/\varepsilon)^{2L}$. Since $b\ge1$, both costs fit (27). The scalar eigenvalue bound for $R_\lambda$ is absorbed in $C_*$. The case $b=0$ is the separate scalar partition count.

This estimate is pointwise on the selected larger torus. As in [ward-fixed-mark.md](ward-fixed-mark.md#decorated-finite-word), parameter Cauchy extraction is justified only after the cutoff terms have been recombined into a resonance-regular trace.


## Cycle support and source cost

There is a sharper shape restriction on the primitive modes that can occur in (1). Let $r_0=\operatorname{Dur}(\tau)$ and let

$$
h_i(\tau)=\tau_i+\tau'_i-2i+1,
\qquad 1\le i\le r_0,
$$

be the principal diagonal hook lengths, in decreasing order. If

$$
\chi^{\tau/(1^j)}(\nu)\ne0,
$$

then the cycle-length partition $\nu$ is weakly majorized by $h(\tau)$:

$$
\boxed{
\sum_{a=1}^k\nu_a^\downarrow
\le\sum_{i=1}^k h_i(\tau)
\quad\text{for every }k.
}
\tag{28}
$$

A short proof uses contents. A border strip contains at most one cell of each content. A nonzero Murnaghan–Nakayama term decomposes $\tau/(1^j)$ into border strips of lengths $\nu_a$. Any $k$ of these strips therefore contain at most

$$
\sum_c\min(k,n_c(\tau))
=\sum_{i=1}^kh_i(\tau)
$$

cells, where $n_c(\tau)$ is the number of cells of content $c$. The last equality follows because the principal hooks have nested content intervals. Taking the $k$ largest strips proves (28).

Convexity gives the quadratic support bound

$$
\boxed{
\sum_a\nu_a^2\le
\mathcal H_2(\tau):=\sum_i h_i(\tau)^2.
}
\tag{29}
$$

For straight shapes this bound is sharp:

$$
\chi^\tau(h_1,h_2,\ldots)
=(-1)^{\sum_i(\tau'_i-i)}\ne0.
\tag{30}
$$

Indeed, a ribbon removal of maximal length $h_1$ is unique. For any ribbon $\tau/\eta$, one has $\eta_i\ge\max(\tau_{i+1}-1,0)$; otherwise a $2\times2$ block remains in the ribbon. The lower-bound partition has exactly $|\tau|-h_1$ cells, so equality forces this unique inner shape. Repeat for its successive diagonal hooks.

Thus a source prefactor $\exp(C\sum_m m^2\gamma_m)$ can be charged to $\exp(C\mathcal H_2(\tau))$ whenever its stable-character coefficient is nonzero. This uses the source-once accounting of the quantitative current argument; (29) itself does not justify multiplying that prefactor only once.

The transverse valuation has the exact principal-hook expression

$$
\boxed{\kappa_*(\tau)=\sum_i i\,h_i(\tau).}
\tag{31}
$$

A universal estimate $\mathcal H_2\le C\kappa_*+
C(\tau_1^2+\ell(\tau)^2)$ is false. For a rectangle $\tau=(W^{r_0})$, $W\ge r_0$,

$$
\mathcal H_2
=r_0W^2+\frac{r_0(r_0^2-1)}3,
$$

$$
\kappa_*
=\frac{Wr_0(r_0+1)}2
-\frac{r_0(r_0^2-1)}6.
$$

Taking $W=r_0^3$ makes $\mathcal H_2$ of order $r_0^7$, while $\kappa_*+\tau_1^2+\ell(\tau)^2$ is of order $r_0^6$. Equation (30) makes this a counterexample at an actually supported cycle type.

The correct elementary correction counts every long arm. Define

$$
\mathcal A_2(\tau)
=\sum_{i=1}^{r_0}
\left[(\tau_i-r_0)^2+(\tau'_i-r_0)^2\right].
$$

Then

$$
\boxed{
\mathcal H_2(\tau)
\le8\kappa_*(\tau)+4\mathcal A_2(\tau).
}
\tag{32}
$$

To prove this, write $h_i=u_i+x_i+y_i$ with

$$
u_i=2(r_0-i)+1,\qquad
x_i=\tau_i-r_0,\qquad y_i=\tau'_i-r_0.
$$

Use $(u_i+x_i+y_i)^2\le2u_i^2+4x_i^2+4y_i^2$ and

$$
\sum_i u_i^2
\le4\kappa_*(r_0\times r_0)
\le4\kappa_*(\tau).
$$

Consequently, on any shape class with $\mathcal A_2(\tau)\le K\kappa_*(\tau)$, a quadratic source factor $\exp(25\sum_m m^2\gamma_m)$ is bounded by

$$
\exp[(200+100K)\kappa_*(\tau)].
\tag{33}
$$

For example, if $\tau_1,\ell(\tau)\le A r_0$ with fixed $A\ge1$, then $\mathcal A_2\le6(A-1)^2\kappa_*$, and (33) has a fixed exponential base in the transverse valuation. This controls that source factor on a thick shape class. Other current costs and the remaining thin shapes still require their own estimates.


## Scope

The coefficient and dimension bounds above are uniform algebraic statements. The rate of the growing tail still comes from the analytic-current estimate (22), not from the fixed-mark theorem alone. A bound on a source-lift constant is not automatically a bound on the full moment envelope: contour reserves, repeated contractions, and any parameter-dependent validity threshold must also be tracked.

At fixed strict radii, (14) gives a slowly growing window without additional input. An effective power window requires the new quantitative current estimate. Neither statement covers all tails, nor proves the global character hypothesis (17) of [ward-physical-character.md](ward-physical-character.md).
