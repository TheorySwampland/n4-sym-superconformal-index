# Degree bound for every fixed character tail

Every fixed tail has a sharp character-trace asymptotic determined by its standard-tableau dimension. The stable character polynomial has one term of maximal occupation degree: the falling factorial of the first-mode occupation. The all-fixed multimode theorem therefore identifies both the leading constant and the suppression after division by the full representation dimension. These derivations await independent review.

## Statement

Fix a partition $\tau\vdash b$, and put $\mu_d=(d-b,\tau)$ whenever $d-b\geq\tau_1$. Let $f^\tau$ denote the dimension of the $S_b$ representation indexed by $\tau$, and set

$$
c=\frac{\sqrt6}{\pi},\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
$$

Use exactly the ordinary trace convention of [ward-physical-character.md](ward-physical-character.md), equation (6):

$$
X_{\mu_d}=\operatorname{Tr}_{\Lambda_d}(\mathsf K_{\mu_d}\mathsf R_\xi)
=\sum_{\nu\vdash d}\chi^{\mu_d}(\nu)[p_\nu]\mathsf R_\xi p_\nu.
$$

There is no factor $z_\nu^{-1}$ in this trace. For every fixed strict triple $\rho,Q,U<1$,

$$
\boxed{
\|X_{\mu_d}\|_{\rho,Q,U}\leq C_\tau d^{b/2}p(d),
\qquad
\frac{X_{\mu_d}}{d^{b/2}p(d)}\longrightarrow f^\tau c^bR_\infty.
}
\tag{1}
$$

Convergence is in the joint absolute coefficient norm. The constant may depend on $\tau$ and the strict radii, but not on $d$. The dimension-normalized form is

$$
\boxed{
d^{b/2}\frac{X_{\mu_d}}{f^{\mu_d}p(d)}
\longrightarrow b!c^bR_\infty.
}
\tag{2}
$$

The empty tail is included with $b=0$, $f^\varnothing=1$ and $0!=1$; it is the scalar trace theorem.

## Stable character expansion

For $0\leq j\leq b$, define the Schur-positive characteristic

$$
f_j=e_j^\perp s_\tau
=\sum_{\substack{\sigma\subseteq\tau\\\tau/\sigma\text{ vertical }j\text{-strip}}}s_\sigma,
\qquad \deg f_j=b-j.
$$

Zero characteristics may be omitted. Write $\chi_{f_j}$ for the corresponding sum of irreducible characters. Bernstein creation gives

$$
s_{(d-b,\tau)}=\sum_{j=0}^b(-1)^j h_{d-b+j}f_j.
\tag{3}
$$

For a cycle type $\nu=(1^{a_1}2^{a_2}\cdots)$, let $a_m(\nu)$ denote its multiplicities. Induction from $S_{d-r}\times S_r$ chooses an invariant subset of size $r$, hence a collection of whole cycles. Therefore the exact stable character polynomial is

$$
\boxed{
P_\tau(N_1,N_2,\ldots)
=\sum_{j=0}^b(-1)^j
\sum_{\nu\vdash b-j}\chi_{f_j}(\nu)
\prod_{m\geq1}\binom{N_m}{a_m(\nu)}.
}
\tag{4}
$$

It evaluates to $\chi^{(d-b,\tau)}$ on every permutation of degree $d$ for which $d-b\geq\tau_1$. Equivalently, the coefficient $\chi_{f_j}(\nu)$ in (4) is the explicit finite sum of $\chi^\sigma(\nu)$ over the vertical-strip removals in the definition of $f_j$.

Every summand has weighted occupation degree $b-j$ and ordinary occupation degree $\ell(\nu)$. The only summand of ordinary degree $b$ is $j=0$, $\nu=(1^b)$. Its character value is $f^\tau$. Thus

$$
P_\tau=f^\tau\binom{N_1}{b}
+\text{terms of ordinary occupation degree at most }b-1.
\tag{5}
$$

This degree statement is stronger than the weighted-degree restriction alone and determines the leading trace constant.

## Exact marked trace

For a finite multi-index $\gamma$, put

$$
\gamma!=\prod_m\gamma_m!,\qquad
M_{d,\gamma}=\operatorname{Tr}_{\Lambda_d}
\left(\prod_m p_m^{\gamma_m}\partial_{p_m}^{\gamma_m}\mathsf R_\xi\right).
$$

The falling-factorial operator identity gives

$$
\prod_m\binom{N_m}{\gamma_m}
=\frac1{\gamma!}\prod_m p_m^{\gamma_m}\partial_{p_m}^{\gamma_m}.
$$

Consequently (4) implies the exact finite expansion

$$
\boxed{
X_{\mu_d}
=\sum_{j=0}^b(-1)^j
\sum_{\nu\vdash b-j}
\frac{\chi_{f_j}(\nu)}{\prod_m a_m(\nu)!}
M_{d,a(\nu)}.
}
\tag{6}
$$

In particular, the leading term is $(f^\tau/b!)M_{d,b\mathbf e_1}$. There is neither an additional $b!$ nor a cycle-length factor in its coefficient.

For completeness, define a rational scalar function

$$
Q_\tau(h)=\sum_{j=0}^b(-1)^j
\sum_{\nu\vdash b-j}\chi_{f_j}(\nu)
\prod_m\left(\frac{h^m}{1-h^m}\right)^{a_m(\nu)}.
\tag{7}
$$

The scalar oscillator factorial cancels the denominator in (6). The all-fixed multimode theorem gives the stronger coefficient comparison

$$
\boxed{
X_{\mu_d}=R_\infty[h^d]\bigl(\mathcal Z(h)Q_\tau(h)\bigr)+o(p(d))
}
\tag{8}
$$

in the same norm. At $\xi=0$, this is an exact identity without the error term. Formula (7) is an ordinary sum over cycle types; it is not the Frobenius specialization with a $z_\nu^{-1}$ weight.

## Leading constant

By [ward-fixed-multimode-degree.md](ward-fixed-multimode-degree.md), for fixed $\gamma$ with $k=\sum_m\gamma_m$,

$$
\|M_{d,\gamma}\|\leq C_\gamma d^{k/2}p(d),\qquad
\frac{M_{d,\gamma}}{d^{k/2}p(d)}
\longrightarrow\gamma!c^k\prod_m m^{-\gamma_m}R_\infty.
\tag{9}
$$

Equation (6) is a finite sum. Its unique $k=b$ term has limit

$$
\frac{f^\tau}{b!}\,b!c^bR_\infty=f^\tau c^bR_\infty.
$$

Every other term is $O_\tau(d^{(b-1)/2}p(d))$. This proves (1), including its norm bound after absorbing the finitely many smallest admissible degrees. Applying the scalar comparison in the same multimode theorem to each term of (6) proves (8).

The dimension follows from the same stable polynomial evaluated at the identity permutation, where $N_1=d$ and $N_m=0$ for $m>1$:

$$
f^{(d-b,\tau)}
=\sum_{j=0}^b(-1)^j\dim(f_j)\binom d{b-j}
=\frac{f^\tau}{b!}d^b\left(1+O_\tau(d^{-1})\right).
\tag{10}
$$

Combining (10) with (1) proves (2). For a fixed nonempty tail, the normalized trace therefore decays as $d^{-b/2}$, with the explicit limit in (2).

## Scope

For each fixed tail, (1) implies the proposed dimension-normalized character bound with $B=1$ and a prefactor depending on that tail. Any prescribed finite collection of tails can share one such prefactor. The sufficient physical hypothesis in [ward-physical-character.md](ward-physical-character.md), equation (17), instead requires one prefactor for all tails simultaneously. The present theorem does not provide that uniformity or a growing-tail range. Its exact expansion separates that quantitative question from the fixed-tail asymptotic established here.
