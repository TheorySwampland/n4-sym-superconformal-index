# Fractional power control of the Gaussian trace remainder

A positive fractional local-gap trace bound does control the nonlinear powered-covariance remainder at a sufficiently small fixed Rényi order. The missing step in [fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md) is closed by integrating the compared-state resolvent before estimating its endpoint, then applying a Schatten Hölder estimate on dyadic reference-gap shells. The resulting constants are independent of the number of modes.

This theorem is conditional only on the raw fractional trace factorization stated below. The companion [fractional purity-range construction](fractional-purity-range.md) supplies that estimate and a small-order spectral-domain margin for the actual massive Dirichlet collar. The new derivation remains subject to independent mathematical review.

## The trace theorem

Let $d=d^*$ be a contraction, put $G=I-d^2$, and suppose $G$ is injective. Let

\[
B=I+R\geq bI>0,\qquad B\pm d\geq0,
\qquad R=G^{\theta/2}S G^{\theta/2},
\quad S=S^*\in\mathfrak S_1,
\quad 0<\theta\leq1.
\tag{1}
\]

For $q=1+\epsilon\in(1,2)$ define

\[
f_q(x)=x\coth(q\operatorname{artanh}x),\qquad
m_q(x)=f_\epsilon(x)-f_q(x),
\]

\[
P_q(B,d)=B^{1/2}f_q(B^{-1/2}dB^{-1/2})B^{1/2},
\qquad
T_q=m_q(d)^{-1/2}[P_q(B,d)-f_q(d)]m_q(d)^{-1/2}.
\tag{2}
\]

If

\[
\boxed{\epsilon<\frac{\theta}{2-\theta},}
\tag{3}
\]

then the positive trace of $T_q$ is finite, with the dimension-independent bound

\[
\boxed{
\operatorname{Tr}(T_q)_+
\leq C_{q,\theta}\|S\|_1
+\frac{2^{\epsilon+1}K_{q,b}H_q^2}{\underline m_q\,[1-2^{-(\theta q/2-\epsilon)}]}
\|S\|_q^q.
}
\tag{4}
\]

Here $C_{q,\theta}$ is the explicit linear-term constant in equation (16) of [fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md), and

\[
\underline m_q=\inf_{|x|<1}\frac{m_q(x)}{(1-x^2)^\epsilon}>0.
\tag{5}
\]

The remaining constants $K_{q,b}$ and $H_q$ are specified below. In particular, no inverse power of the compared state's purity gap appears in (4). The theorem proves the trace condition; the independent condition $\lambda_{\max}(T_q)<1$ must still be supplied for the Gaussian Petz determinant.

The power condition (3) also implies $\epsilon<\theta$ for $0<\theta\leq1$, so the existing linear trace estimate applies. The conclusion holds first in finite dimension. The same estimates on finite spectral cutoffs define the weighted trace forms in the infinite-dimensional case.

## An integrated resolvent estimate

Retain the exact positive remainder from [fractional-gap-trace-transfer.md](fractional-gap-trace-transfer.md):

\[
\mathcal N_q(R)=\sum_{s=\pm1}\int_1^\infty
 t w_q(t)\,d(tI+sd)^{-1}R(tB+sd)^{-1}R(tI+sd)^{-1}d\,dt,
\tag{6}
\]

where

\[
w_q(t)=\frac{-\sin(\pi q)}{
\pi\left[\cosh\!\left(q\log\frac{t+1}{t-1}\right)-\cos(\pi q)\right]}>0.
\tag{7}
\]

Put $r=q/2\in(1/2,1)$ and define positive operators

\[
C_s=I+sd,\qquad A_s=B+sd=C_s+R.
\tag{8}
\]

The useful estimate is

\[
\boxed{
\operatorname{Tr}[m_q(d)^{-1/2}\mathcal N_q(R)m_q(d)^{-1/2}]
\leq K_{q,b}\sum_{s=\pm1}
\|(A_s^r-C_s^r)d\,m_q(d)^{-1/2}\|_2^2.
}
\tag{9}
\]

Thus the singular inverse compared covariance is replaced by a positive fractional power difference. Both $A_s$ and $C_s$ may have zero spectral endpoints in this estimate. No inverse of either is assumed to exist.

Here is a proof with an explicit scalar constant. Set $u=t-1$ and $b_0=\min\{b,1\}$. Since

\[
tB+sd=uB+A_s\geq buI+A_s,
\tag{10}
\]

inverse monotonicity bounds the corresponding quadratic form in (6) by the inverse of $buI+A_s$. Diagonalize $C_s$, with $C_se_i=c_ie_i$. Let $\mu_i$ be the spectral measure of $A_s$ in $e_i$. Because $R e_i=(A_s-c_i)e_i$,

\[
\langle e_i,R(buI+A_s)^{-1}R e_i\rangle
=\int_{[0,\infty)}\frac{(a-c_i)^2}{bu+a}\,d\mu_i(a).
\tag{11}
\]

The other operators in the diagonal trace, namely $d$, $m_q(d)$, and $(uI+C_s)^{-1}$, commute with $C_s$. This step retains the full spectral overlap of the two positive forms; it does not estimate their inverses separately.

Define

\[
W_q=\sup_{u>0}\frac{(1+u)w_q(1+u)}{u^q}<\infty.
\tag{12}
\]

Finiteness follows from $w_q(1+u)=O(u^q)$ at zero and boundedness of $w_q(t)$ as $t\to\infty$. For $a,c\geq0$, put $M=\max\{a,c\}$. The scalar integral satisfies

\[
\int_0^\infty\frac{u^q\,du}{(bu+a)(u+c)^2}
\leq\frac{M^{q-2}}{b_0}
\max\left\{\frac{\pi}{\sin[\pi(q-1)]},\,\Gamma(q)\Gamma(2-q)\right\}.
\tag{13}
\]

When $a\geq c$, replace $(u+c)^2$ by $u^2$ and $bu+a$ by $b_0(u+a)$; the resulting beta integral is the first constant. When $c\geq a$, use $bu+a\geq b_0u$ and the second beta integral. The case $a=c=0$ contributes zero to the numerator in (11) and is defined by continuity after multiplication by $(a-c)^2$.

Concavity of $x^r$ gives

\[
|a^r-c^r|\geq r M^{r-1}|a-c|.
\tag{14}
\]

Combining (12)–(14), one may take

\[
\boxed{
K_{q,b}=\frac{W_q}{b_0r^2}
\max\left\{\frac{\pi}{\sin[\pi(q-1)]},\,\Gamma(q)\Gamma(2-q)\right\}.
}
\tag{15}
\]

Substituting into (11), then summing the diagonal spectral measures, proves (9). Positive integrands justify the spectral integrations and limiting passage. The endpoint $a=0<c$ is harmless because the small-$u$ integrand behaves as $u^{q-1}$; the endpoint $c=0<a$ behaves as $u^{q-2}$ and requires precisely $q>1$. The global bound at infinity uses $q<2$.

## A Schatten estimate on the reference shell

The external input is [Aleksandrov and Peller, *Functions of operators under perturbations of class $\mathfrak S_p$*, arXiv:0908.3623v1, Theorem 11.7](https://arxiv.org/pdf/0908.3623v1). It applies to bounded self-adjoint operators $A,C$, a bounded operator $J$, $0<r<1$, $1<p<\infty$, and $f\in\Lambda_r(\mathbb R)$, and gives

\[
\|f(A)J-Jf(C)\|_{p/r}
\leq H_{r,p}\|f\|_{\Lambda_r}\|J\|^{1-r}
\|AJ-JC\|_p^r.
\tag{16}
\]

The hypotheses do not require $A$ and $C$ to commute. Apply (16) to $f(x)=\min\{x_+,M\}^r$, where $M\geq\max\{2,\|B\|+1\}$. This bounded function has Hölder seminorm one and agrees with $x^r$ on both positive spectra. Take $p=q=2r$ and write $H_q=H_{q/2,q}$. The output ideal is exactly Hilbert–Schmidt, since $p/r=2$.

Let

\[
E_j=\mathbf1_{(2^{-j-1},2^{-j}]}(G),\qquad j=0,1,\ldots.
\tag{17}
\]

These mutually orthogonal projections cover the reference space because $G$ is an injective positive contraction. They commute with each $C_s$. Therefore

\[
A_sE_j-E_jC_s=R E_j,
\qquad
(A_s^r-C_s^r)E_j=A_s^rE_j-E_jC_s^r.
\tag{18}
\]

The raw factorization (1) implies

\[
\|R E_j\|_q
\leq2^{-j\theta/2}\|G^{\theta/2}S\|_q
\leq2^{-j\theta/2}\|S\|_q.
\tag{19}
\]

Equations (16)–(19) then give

\[
\boxed{
\|(A_s^r-C_s^r)E_j\|_2^2
\leq H_q^2\,2^{-j\theta q/2}\|S\|_q^q.
}
\tag{20}
\]

This is the step unavailable to a separate operator-norm estimate of the compared resolvent. It uses a localized quasicommutator rather than estimating the entire fractional power difference first.

On the same shell, (5) gives

\[
\|d\,m_q(d)^{-1/2}E_j\|^2
\leq\underline m_q^{-1}2^{(j+1)\epsilon}.
\tag{21}
\]

The Hilbert–Schmidt norm squares add over the mutually orthogonal input shells. Consequently,

\[
\begin{aligned}
\|(A_s^r-C_s^r)d\,m_q(d)^{-1/2}\|_2^2
&\leq\frac{2^\epsilon H_q^2}{\underline m_q}\|S\|_q^q
\sum_{j\geq0}2^{-j(\theta q/2-\epsilon)}\\
&=\frac{2^\epsilon H_q^2}{\underline m_q[1-2^{-(\theta q/2-\epsilon)}]}
\|S\|_q^q.
\end{aligned}
\tag{22}
\]

The series converges exactly under condition (3). Combining (9), (22), and the prior linear estimate proves (4). In particular, the crude requirement $\theta>1$ was a loss from estimating the endpoint inverse before integration; it is not a necessary fractional-range condition.

## Restriction and species

The estimate applies uniformly to actual finite symplectic restrictions. In reference covariance coordinates let $P$ be the orthogonal projection defining such a restriction. Then

\[
d_P=PdP,\quad R_P=PRP,\quad G_P=I_P-d_P^2\geq PGP.
\tag{23}
\]

For $0<\theta\leq1$, the Loewner–Heinz inequality followed by operator concavity of $x^\theta$ gives

\[
G_P^\theta\geq(PGP)^\theta\geq PG^\theta P.
\tag{24}
\]

Thus $U_P=G_P^{-\theta/2}PG^{\theta/2}$ is a contraction, and

\[
R_P=G_P^{\theta/2}S_PG_P^{\theta/2},\qquad
S_P=U_PS U_P^*,\qquad
\|S_P\|_1\leq\|S\|_1.
\tag{25}
\]

Physicality and $B_P\geq bI_P$ also survive compression. This proves the required uniformity without assuming that a nonlinear matrix power commutes with restriction.

For independent identical species, use the one-species bound and add the resulting trace budgets. The covariance operators and power maps are direct sums, so the trace in (4) is exactly additive. Replacing $\|S_m\|_q^q$ by $\|S_m\|_1^q$ would introduce an unnecessary superlinear species estimate. Keeping $\|S_m\|_q^q=m\|S_1\|_q^q$ or summing the one-species result preserves the extensive scaling.

## Consequence

A raw fractional local-gap trace estimate with any strictly positive exponent now supplies the entire powered positive-trace condition at some sufficiently small fixed order. Together with a uniform spectral-domain margin and the already controlled Gaussian normalization, it yields the finite-order local Rényi criterion in [signed-gaussian-renyi.md](signed-gaussian-renyi.md). This supersedes the earlier statement that an additional comparative-resolvent hypothesis was independently required once the raw fractional estimate was known.

The [companion construction](fractional-purity-range.md) provides the raw factorization for the actual massive one-dimensional pair and chooses a small $\epsilon$ satisfying its domain margin. Reducing that fixed order further to satisfy (3), then using actual CCR restrictions, completes this Gaussian collar step. The theorem itself supplies no massless three-dimensional transfer, interacting SYM energy bound, or interacting thermal comparison without their separate inputs.
