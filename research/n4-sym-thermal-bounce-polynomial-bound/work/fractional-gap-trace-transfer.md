# Fractional local-gap range and the powered trace

Two elementary reductions clarify the remaining local purity-gap problem. Constructive approximation inside the range of the local gap supplies a fractional range estimate. A positive-resolvent identity then separates the powered-covariance perturbation into a controlled linear term and a positive quadratic remainder. The latter still requires a comparative-resolvent estimate. No claim that raw fractional range alone proves the full Rényi trace bound is made here.

This bounded calculation uses the local reference purity gap. It does not replace it by global Dirichlet heat or by singular-value decay of the covariance correction. The new derivations remain subject to independent review.

The subsequent [fractional-purity theorem](fractional-purity-range.md) completes the profile approximation proposed below for the actual massive Dirichlet collar, including the full Matsubara trace budget and a fixed-order spectral margin. The [fractional-power trace theorem](fractional-power-trace.md) then controls the positive nonlinear remainder (17) at a sufficiently small fixed order. Together these close the full massive one-dimensional Gaussian collar criterion. The open-status statements below record the earlier intermediate stage; a separate comparative-resolvent hypothesis is no longer required once the raw fractional trace factorization is established.

## A constructive fractional-range lemma

Let $G$ be an injective positive contraction on a Hilbert space. Suppose a vector $h$ has approximants $h_N\in\operatorname{Ran}G^{1/2}$, $N\geq0$, with

\[
\|h-h_N\|\leq C_0e^{-aN},\qquad
\|G^{-1/2}h_N\|\leq C_1e^{bN},
\qquad a>0,\ b\geq0.
\tag{1}
\]

Then

\[
\boxed{
h\in\operatorname{Ran}G^{\theta/2}
\quad\text{for every}\quad
0<\theta<\frac{a}{a+b}.
}
\tag{2}
\]

The estimate is quantitative and remains uniform over a regulator family whenever the constants in (1) do. Indeed, put $v_N=h_{N+1}-h_N$. Spectral Hölder gives

\[
\|G^{-\theta/2}v_N\|
\leq\|v_N\|^{1-\theta}
\|G^{-1/2}v_N\|^\theta.
\tag{3}
\]

The two hypotheses imply

\[
\|G^{-\theta/2}v_N\|
\leq
\bigl[C_0(1+e^{-a})\bigr]^{1-\theta}
\bigl[C_1(1+e^b)\bigr]^\theta
e^{-[a(1-\theta)-b\theta]N}.
\tag{4}
\]

The series of these norms converges in the range (2). The telescoping sum $h=h_0+\sum_Nv_N$, together with closedness of $G^{-\theta/2}$, proves the statement. In particular,

\[
\|G^{-\theta/2}h\|
\leq\|G^{-\theta/2}h_0\|
+\frac{
[C_0(1+e^{-a})]^{1-\theta}
[C_1(1+e^b)]^\theta
}{1-e^{-a(1-\theta)+b\theta}}.
\tag{5}
\]

For the actual boundary profiles $\cosh(\kappa x)$ and $\sinh(\kappa x)$, a possible application would construct $h_N$ by local Cauchy-data continuation through the collar and prove both estimates in (1), with their dependence on $\kappa$ explicit. Merely approximating those profiles in the ordinary Hilbert norm is insufficient: the second estimate must involve the inverse of the **local** gap. This construction is not completed here.

For a rank-one covariance term $c|h\rangle\langle h|$, the weighted trace is exactly $|c|\|G^{-\theta/2}h\|^2$. Thus a summable bound of the form (5) for the actual Matsubara boundary profiles would directly produce a raw fractional-gap trace budget, without identifying unrelated singular vectors.

## Exact decomposition of the powered perturbation

Use the reference covariance coordinates of [signed-gaussian-renyi.md](signed-gaussian-renyi.md). Write

\[
B=I+R>0,\qquad B\pm d\geq0,\qquad
G=I-d^2,
\qquad q=1+\epsilon\in(1,2).
\tag{6}
\]

The normalized power functions and Petz margin are

\[
f_q(x)=x\coth(q\operatorname{artanh}x),
\quad
P_q(B,d)=B^{1/2}f_q(B^{-1/2}dB^{-1/2})B^{1/2},
\quad
m_q(d)=f_\epsilon(d)-f_q(d).
\tag{7}
\]

The positive integral derived in [signed-gaussian-source.md](signed-gaussian-source.md) is

\[
f_q(x)=\frac1q+
2x^2\int_1^\infty\frac{w_q(t)}{t^2-x^2}\,dt,
\]

\[
w_q(t)=
\frac{-\sin(\pi q)}{
\pi\left[\cosh\!\left(q\log\frac{t+1}{t-1}\right)-\cos(\pi q)\right]}>0.
\tag{8}
\]

For $s\in\{+1,-1\}$ set

\[
Q_s(t)=tI+s d,
\qquad Q_{s,B}(t)=tB+s d.
\tag{9}
\]

The perspective of (8) has the convenient form

\[
P_q(B,d)=\frac Bq+
\sum_{s=\pm1}\int_1^\infty
\frac{w_q(t)}t\,d Q_{s,B}(t)^{-1}d\,dt.
\tag{10}
\]

Apply the second resolvent identity twice, using $Q_{s,B}=Q_s+tR$. It gives the exact finite-mode decomposition

\[
\boxed{
P_q(B,d)-f_q(d)=\mathcal L_q(R)+\mathcal N_q(R),
}
\tag{11}
\]

where

\[
\mathcal L_q(R)=\frac Rq-
\sum_{s=\pm1}\int_1^\infty
w_q(t)\,dQ_s(t)^{-1}R Q_s(t)^{-1}d\,dt,
\tag{12}
\]

\[
\boxed{
\mathcal N_q(R)=
\sum_{s=\pm1}\int_1^\infty
t w_q(t)\,dQ_s(t)^{-1}R
Q_{s,B}(t)^{-1}R Q_s(t)^{-1}d\,dt
\geq0.
}
\tag{13}
\]

The positivity holds for signed self-adjoint $R$. It uses physicality of $B$: $Q_{s,B}(t)=(t-1)B+(B+s d)>0$ for $t>1$. Equation (13) is the positive second-order remainder responsible for the noncommutative difficulty; it cannot be discarded when bounding the positive trace of the powered perturbation.

## What raw fractional control does prove

Suppose

\[
R=G^{\alpha/2}S G^{\alpha/2},
\qquad S=S^*,\quad\|S\|_1<\infty,
\qquad\alpha\geq\epsilon>0.
\tag{14}
\]

Then the linear term has a dimension-independent weighted trace bound:

\[
\boxed{
\|m_q(d)^{-1/2}\mathcal L_q(R)m_q(d)^{-1/2}\|_1
\leq C_{q,\alpha}\|S\|_1,
}
\tag{15}
\]

where one explicit scalar constant is

\[
\begin{aligned}
C_{q,\alpha}={}&\frac1q
\sup_{|x|<1}\frac{(1-x^2)^\alpha}{m_q(x)}\\
&+\sum_{s=\pm1}\int_1^\infty w_q(t)
\sup_{|x|<1}
\frac{x^2(1-x^2)^\alpha}
{m_q(x)(t+s x)^2}\,dt<\infty.
\end{aligned}
\tag{16}
\]

To justify finiteness, $m_q(x)$ is comparable, with positive constants depending on $q$, to $(1-x^2)^\epsilon$ on $[-1,1]$. Near $t=1$, $w_q(t)=O((t-1)^q)$; the supremum in the second line of (16) is $O((t-1)^{\alpha-\epsilon-2})$ when $0\leq\alpha-\epsilon<2$. Their product is $O((t-1)^{\alpha-1})$, which is integrable. Larger $\alpha$ only improves the estimate. At infinity, $w_q$ is bounded and the supremum is $O(t^{-2})$. Factoring $S$ in (12) and using these scalar operator norms proves (15).

Thus fractional local-gap range genuinely supplies the **linear** part of the trace estimate, including the singular endpoint near pure modular modes. It is not merely a domain calculation.

## The remaining comparative-resolvent budget

The quadratic contribution has the exact positive trace

\[
\boxed{
\begin{aligned}
\operatorname{Tr}\bigl[m_q^{-1/2}\mathcal N_q(R)m_q^{-1/2}\bigr]
={}&\sum_{s=\pm1}\int_1^\infty t w_q(t)\\
&\times\|Q_{s,B}(t)^{-1/2}
R Q_s(t)^{-1}d m_q(d)^{-1/2}\|_{\mathrm{HS}}^2\,dt.
\end{aligned}
}
\tag{17}
\]

In a continuum application, this identity can first be used on actual finite symplectic restrictions. A uniform upper bound on (17), together with (15), would bound the positive trace of $T_q$ in [signed-gaussian-renyi.md](signed-gaussian-renyi.md). The spectral-domain margin must also be retained there.

The elementary physical lower bound

\[
Q_{s,B}(t)\geq b(t-1)I
\qquad(B\geq bI)
\tag{18}
\]

does not close the useful fractional range $0<\alpha<1$. Inserting it and (14) into (17) adds a factor $(t-1)^{-1}$ to the linear estimate. The resulting near-endpoint majorant is $O((t-1)^{\alpha-2})$, which would require $\alpha>1$. This is a loss in that crude estimate, not a proof that the actual integral diverges.

The required new information is how the actual signed boundary perturbation maps into the comparative resolvent $Q_{s,B}(t)^{-1/2}$ as $t\downarrow1$. A bound on the reference range of $R$ alone, or on its singular values alone, does not establish that mapping. Keeping the rank-one boundary-profile representation inside (17) is a concrete way to seek it; it would retain the alignment with both the reference and compared quantum covariance forms.

This batch therefore establishes the constructive range-interpolation lemma and the exact linear/remainder separation. It does not complete a fractional-range estimate for the Dirichlet profiles or a uniform bound on (17). Those are the explicit remaining inputs for the full fixed-region quantum collar comparison.
