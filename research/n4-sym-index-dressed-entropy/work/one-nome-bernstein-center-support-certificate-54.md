# A Bernstein certificate for the moving center support bound

Date: 2026-10-27. Batch 54. The exploration entry and both complete batch-53 fixed-height notes were reread. Clearing the denominator of the exact centering function turns the moving support inequality into a trigonometric polynomial that is quadratic in the real automorphism parameter. A finite collection of positive semidefinite Gram matrices can therefore certify an entire parameter interval, without angular sampling or a centering-tail approximation. Degree elevation makes this certificate complete whenever the chosen trial source and slope have a strict uniform margin.

The statement is a certificate interface for the actual positive pointwise bound. It preserves the complete physical source through a uniform value-tail enclosure, with no amplification by the positive reweighting normalization. No new negative physical interval is claimed without the required finite Gram data. No numerical computation, subprocess computation, or independent review was used. The derivation awaits separate review.

## Exact centering input and the physical rate

Use the [exact rational-center moment body](one-nome-rational-center-moment-body-54.md). For real $|a|<1$, put

$$
d_a(w)=|1-aw|^2=1+a^2-a(w+w^{-1}),\qquad |w|=1.
$$

A positive probability measure $\nu$ satisfying $\int M_{-a}(w)d\nu(w)=0$ has the exact reweighting

$$
d\nu=\eta_a d_a\,d\kappa,
\qquad \eta_a=\frac{1+a^2}{(1-a^2)^2},
\qquad \kappa_1=\frac{2a}{1+a^2}\in\mathbb R.
\tag{1}
$$

The cited theorem proves the bijection and its exact finite Toeplitz moment projection. Its moment body is exact among arbitrary positive probability measures. It contains every actual equal-weight transported shape; no equality with the finite-rank empirical set is asserted.

Let $F(w)$ be the complete real circle rate at a fixed physical reference height and a fixed auxiliary vertex, before subtracting the centering multiplier. In the notation of the [fixed-height transfer theorem](one-nome-fixed-height-positive-moment-transfer-53.md), it includes the scalar, the complete quadratic trial value, and the complete analytic residual. The desired support statement is

$$
F(w)-2\operatorname{Re}(\bar\gamma M_{-a}(w))\le T,
\qquad |w|=1,
\tag{2}
$$

for a chosen complex slope $\gamma$. It implies $\int F\,d\nu\le T$ for every admissible positive shape measure. The actual stable centered comparison then gives the corresponding fixed-auxiliary integral bound $C N^4e^{TN^2}$, uniformly on a compact parameter interval. This is the established pointwise step before the original coarea measure is integrated.

For direct use with equation (11) of the fixed-height transfer note, take $a=-b$ and

$$
F(w)=F_j(w)+2\operatorname{Re}(\bar\gamma_jw).
$$

Then (2) is precisely its moving rate $F_j(w)+2\operatorname{Re}\{\bar\gamma_j[w-M_b(w)]\}\le T$. The first harmonic must be restored as in that note; a normalized slope alone is not automatically the full physical multiplier.

## Clearing the denominator without enlarging the tail

Suppose $F_M$ is a real trigonometric polynomial of degree at most $M$ and the complete source has the uniform enclosure

$$
|F(w)-F_M(w)|\le\epsilon,\qquad |w|=1.
\tag{3}
$$

Every omitted physical factor or analytic output mode is included in $\epsilon$. For example, an analytic residual $h(w)=\sum_{k\ge0}h_kw^k$ bounded by $B$ on $|w|=R>1$ has real-part Fourier tail at most $2BR^{-(M+1)}/(1-R^{-1})$. Existing complete physical value-tail bounds can be added to that quantity; no omitted-mode derivative estimate is needed.

The exact identity

$$
d_a(w)M_{-a}(w)=w+a^2w^{-1}-2a
\tag{4}
$$

shows that a sufficient condition for (2) is

$$
\boxed{
P_a(w):=d_a(w)[T-F_M(w)-\epsilon]
+2\operatorname{Re}\{\bar\gamma(w+a^2w^{-1}-2a)\}
\ge0.
}
\tag{5}
$$

This is a real trigonometric polynomial of degree at most $M+1$, and is exactly quadratic in real $a$ when $\gamma$ is fixed. The passage back to the complete source is pointwise because $d_a>0$.

Equivalently, integrate (5) against the positive measure $\kappa$ in (1). The centering term integrates to zero and $\eta_a\int d_a\,d\kappa=1$. Hence

$$
\int F\,d\nu\le\int F_M\,d\nu+\epsilon\le T.
\tag{6}
$$

The complete tail therefore costs $\epsilon$, exactly as before reweighting. Replacing it by $\eta_a(1+|a|)^2\epsilon$ would introduce an unnecessary loss, especially at large $|a|$.

## Finite Gram condition on the circle

Set $L=M+1$ and $v_L(w)=(1,w,\ldots,w^L)^{\mathsf T}$. A real trigonometric polynomial

$$
Q(w)=\sum_{k=-L}^{L}q_kw^k,\qquad q_{-k}=\overline{q_k},
$$

is nonnegative on the whole circle if and only if it has a finite Gram representation

$$
Q(w)=v_L(w)^*Gv_L(w),\qquad G\succeq0.
\tag{7}
$$

The forward direction is the scalar Fejér--Riesz factorization; the reverse implication is immediate. The exact coefficient equations for a proposed Hermitian matrix $G$ are

$$
q_k=\sum_{j=0}^{L-k}G_{j,j+k},\qquad 0\le k\le L.
\tag{8}
$$

Thus a certificate consists of finite coefficient equalities and one positive semidefinite matrix. It certifies every circle point, including points between any proposed sample angles. The polynomial in (5), rather than its original rational quotient, is the object whose coefficients must satisfy (8).

## A whole interval in the real parameter

Fix $[a_-,a_+]\Subset(-1,1)$, put $h=a_+-a_-$, and write $a=a_-+ht$ with $0\le t\le1$. Let

$$
C(w)=T-F_M(w)-\epsilon.
$$

The three exact power coefficients of (5) are

$$
\begin{aligned}
P_0(w)&=C(w)+2\operatorname{Re}(\bar\gamma w),\\
P_1(w)&=-(w+w^{-1})C(w)-4\operatorname{Re}\gamma,\\
P_2(w)&=C(w)+2\operatorname{Re}(\bar\gamma w^{-1}),
\end{aligned}
\tag{9}
$$

so $P_a=P_0+aP_1+a^2P_2$. For every integer $n\ge2$, its degree-$n$ Bernstein representation is exact:

$$
P_{a_-+ht}(w)=\sum_{j=0}^{n}\binom njt^j(1-t)^{n-j}B_j^{(n)}(w),
\tag{10}
$$
$$
\boxed{
B_j^{(n)}(w)=
P_{a_-+hj/n}(w)
-\frac{h^2j(n-j)}{n^2(n-1)}P_2(w).
}
\tag{11}
$$

In particular, at degree two the three coefficient polynomials are $P_{a_-}$, $P_{a_-}+(h/2)\partial_aP_{a_-}$, and $P_{a_+}$. The middle polynomial is not merely the value at the interval midpoint.

If each $B_j^{(n)}$ has a Gram matrix satisfying (7)--(8), then every summand in (10) is nonnegative. Equations (5)--(6) therefore hold for every $a$ in the entire interval, with the same target $T$. This requires finitely many circle Gram certificates and no sampling of the parameter interval.

## Strict-margin completeness

Suppose the denominator-cleared polynomial already has a strict uniform margin

$$
P_a(w)\ge\delta>0,
\qquad a\in[a_-,a_+],\quad |w|=1.
\tag{12}
$$

Equation (11) gives

$$
B_j^{(n)}(w)\ge
\delta-\frac{h^2\|P_2\|_\infty}{4(n-1)}.
\tag{13}
$$

Consequently any integer

$$
\boxed{
n>1+\frac{h^2\|P_2\|_\infty}{2\delta}
}
\tag{14}
$$

makes every Bernstein coefficient at least $\delta/2$. Each then has a Gram certificate with a positive matrix margin as well: factor $B_j^{(n)}-\delta/4$ by Fejér--Riesz and add $\delta I/[4(L+1)]$ to its Gram matrix. Thus the finite matrices can be chosen to satisfy

$$
G_j\succeq\frac{\delta}{4(L+1)}I.
\tag{15}
$$

This avoids reliance on a singular Gram factor when implementing outward arithmetic. A direct coefficient bound, such as the sum of coefficient moduli of $P_2$, can replace $\|P_2\|_\infty$ in (14).

For a strictly feasible complete-source inequality (2), denominator clearing gives a positive margin on every compact $a$ interval. A sufficiently accurate uniform Fourier approximation preserves that margin in (5): the loss relative to the exact cleared polynomial is at most $2\epsilon(1+\max|a|)^2$. Equations (14)--(15) then supply a finite certificate. Completeness here is for a chosen trial source and a fixed slope on the interval; it does not assert that such a slope has the required physical negative rate.

## Interface with the actual joining problem

For a fixed reference height, all source-dependent parts of $F$ are fixed and the parameter dependence in (9)--(11) is exact. The new interface can therefore replace a whole-arc enclosure of the rational moving constraint by finite polynomial Gram data. A varying-height join requires a separate uniform enclosure of the varying complete physical rate before applying (3); this construction does not silently freeze that rate.

A valid negative target $T$, followed by the existing finite auxiliary-cell comparison, gives the same actual positive bound with the original trace constraint and coarea measure. Every empirical shape is retained because (5) holds pointwise on the full circle before integration. The criterion supplies no new physical interval until its coefficient equations and matrix inequalities are established for the selected trial data. In particular, the unresolved inner and joining gaps are not declared closed by this note.
