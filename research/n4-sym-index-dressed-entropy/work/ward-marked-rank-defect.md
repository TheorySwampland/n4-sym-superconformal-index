# Exact support of the marked finite-rank defect

The finite-rank Haar source agrees with its complete Gaussian limit through a precise tangential-charge range, even after retaining every thermal power. For source bidegree $(b,b)$, its rank-$N$ defect has no monomial $q^a u^c$ with $a+c+b<N$. The proof combines the Haar measure with the entire thermal activity before expanding the remaining letters. The resulting reference pairing is the ordinary finite $q$-Whittaker pairing with parameters $(h,0)$, whose first rank defect is an explicit one-dimensional column contribution. No absolute-value estimate of a complex gauge integrand is used. This new derivation awaits independent review.

## Kernel and stable part

Let $Z=z_1+\cdots+z_N$, with $Z^{-1}=z_1^{-1}+\cdots+z_N^{-1}$, and use plethystic notation throughout. Put

$$
v=\frac{q+u-qu-h}{1-h},
\qquad
p_m[v]=\frac{q^m+u^m-q^mu^m-h^m}{1-h^m},
\qquad
M(h)=(h;h)_\infty.
\tag{1}
$$

For homogeneous symmetric functions $F,G$ of the same degree $b$, define

$$
\mathcal H_N(F,G)
=\mathbb E_{U(N)}\Omega[vZZ^{-1}]F(Z)G(Z^{-1}).
\tag{2}
$$

Coefficients of $F,G$ may be formal series in $h$. The initial statement takes them independent of $q,u$. More generally, a coherent source is

$$
\mathcal H_N(C,D)
=\mathbb E_{U(N)}
\Omega[vZZ^{-1}+CZ+DZ^{-1}].
\tag{3}
$$

Its source bidegree-$(b,b)$ component is (2) with $F(Z)=h_b[CZ]$, $G(Z^{-1})=h_b[DZ^{-1}]$. Unequal source degrees vanish by the central $U(1)$ action.

The complete stable Gaussian kernel is

$$
\boxed{
\mathcal H_\infty(C,D)
=
I_\infty(q,u;h)\,
\Omega\!\left[\frac{CD}{1-v}\right],
\qquad
I_\infty
=\frac{(h;h)_\infty}{(q;q)_\infty(u;u)_\infty}.
}
\tag{4}
$$

Here $(1-v)^{-1}$ is modewise: its $m$th power sum is
$(1-h^m)/((1-q^m)(1-u^m))$.

To obtain (4) directly, stable Haar moments are
$\langle p_\nu,p_\rho\rangle=\delta_{\nu\rho}z_\nu$.
In each mode, summing the balanced Gaussian activity gives
$(1-v_m)^{-1}\exp(C_mD_m/(m(1-v_m)))$.
Multiplication over modes gives (4). This is a formal identity; it does not require a positive Gaussian measure at the chosen parameter phases. The scalar product in (4) is the same stable rank limit established analytically in [macdonald-rank-limit.md](macdonald-rank-limit.md).

For the paired Ward source, take

$$
C=\frac{\epsilon A}{1-h},
\qquad
D=-\frac{\epsilon(1-q)(1-u)B}{1-h},
\qquad p_m[\epsilon]=(-1)^{m-1}.
\tag{5}
$$

Then the exact stable part simplifies before any bound:

$$
\boxed{
\mathcal H_\infty^{\mathrm{Ward}}(A,B)
=I_\infty(q,u;h)\,
\Omega\!\left[-\frac{AB}{1-h}\right].
}
\tag{6}
$$

Removing $\epsilon$ from both sources leaves (6) unchanged. It only transposes the row and column source shapes in the boundary formulas below.

## The reference pairing

Split the activity exactly as

$$
v=-\frac h{1-h}+w,
\qquad
w=\frac{q+u-qu}{1-h}.
\tag{7}
$$

Combining the first term with the Haar factor gives

$$
(1-z)\Omega\!\left[-\frac{hz}{1-h}\right]=(z;h)_\infty.
$$

Consequently, for $N\geq1$, the reference measure is the ordinary finite Macdonald measure with parameters $(h,0)$:

$$
\mathbb E_{U(N)}
\Omega\!\left[-\frac h{1-h}ZZ^{-1}\right]F(Z)G(Z^{-1})
=M(h)\,\langle F,G\rangle_{N;h,0}.
\tag{8}
$$

The scalar mass $M(h)$ follows by setting $u=0$ in the finite constant-term product (5) of [ward-hall-thermal-source.md](ward-hall-thermal-source.md). The normalized pairing on the right has vacuum norm one. At $N=0$ the original scalar mass is one, so that rank is kept separate.

Write $P_\lambda=P_\lambda(\,\cdot\,;h,0)$ and let

$$
n_\lambda
=\langle P_\lambda,P_\lambda\rangle_{h,0}
=\prod_{i\geq1}(h;h)_{\lambda_i-\lambda_{i+1}}.
\tag{9}
$$

This is the ordinary stable norm, obtained directly from the Macdonald cell product at second parameter zero. The finite norm formula (8) of the linked Hall-source note specializes to

$$
\langle P_\lambda,P_\mu\rangle_{N;h,0}
=
\begin{cases}
\delta_{\lambda\mu}n_\lambda,
&\ell(\lambda)<N,\\[2pt]
\displaystyle
\delta_{\lambda\mu}\frac{n_\lambda}{(h;h)_{\lambda_N}},
&\ell(\lambda)=N,
\end{cases}
\tag{10}
$$

while a polynomial with $\ell(\lambda)>N$ vanishes under the finite-variable specialization. Thus the exact diagonal difference between the finite and stable pairings is

$$
\boxed{
\delta_{N,\lambda}
=
\begin{cases}
0,&\ell(\lambda)<N,\\[2pt]
\displaystyle
\prod_{i=1}^{N-1}(h;h)_{\lambda_i-\lambda_{i+1}}
\bigl(1-(h;h)_{\lambda_N}\bigr),
&\ell(\lambda)=N,\\[2pt]
-n_\lambda,&\ell(\lambda)>N.
\end{cases}
}
\tag{11}
$$

This is an exact reference-pairing defect, with no estimate of separate Ward spectral projectors.

In particular, the finite and stable reference pairings agree in every homogeneous degree $m<N$. In degree $m=N$, the only exceptional partition is $(1^N)$, and

$$
\boxed{
\langle F,G\rangle_{N;h,0}
-\langle F,G\rangle_{h,0}
=h\,[P_{(1^N)}]F\,[P_{(1^N)}]G.
}
\tag{12}
$$

Indeed, its stable norm is $1-h$, while its finite norm is one.

## Charge support

At total $q,u$ degree $k$, the coefficient of $\Omega[wXY]$ is a polynomial in $X,Y$, homogeneous of the same degree in both alphabets, with that degree at most $k$. To see this, a positive $q^m$ or $u^m$ letter in mode $m$ has tangential charge $m$ and contributes degree $m$ to each alphabet. A negative $q^mu^m$ letter has charge $2m$ but contributes only degree $m$. The factors $(1-h^m)^{-1}$ add no $q,u$ charge and no alphabet degree.

Multiplication by source functions of bidegree $(b,b)$ therefore gives alphabet degrees at most $b+k$. Equation (10) implies exact equality of the two pairings whenever $b+k<N$. It follows that

$$
\boxed{
[q^a u^c]\bigl(\mathcal H_N(F,G)-\mathcal H_\infty(F,G)\bigr)=0
\qquad\text{if }a+c+b<N,
}
\tag{13}
$$

or, equivalently,

$$
\boxed{
\operatorname{ord}_{q,u}
\bigl(\mathcal H_{N;(b,b)}-\mathcal H_{\infty;(b,b)}\bigr)
\geq \max(0,N-b),
\qquad N\geq1.
}
\tag{14}
$$

Here $\operatorname{ord}_{q,u}$ is total tangential degree, with coefficients formal in $h$ and in the source alphabets.

The argument also applies when the source coefficients depend on $q,u$ through series with nonnegative tangential degrees, while their alphabet degrees remain at most $b$. Every extra source charge only reduces the amount of charge available to the activity. In particular, it applies to the complete Ward substitution (5), including the factors $1-q$ and $1-u$.

The stable side in (13) is exactly the full Gaussian expression (4), rather than its value at $q=u=0$. Both the remaining activity and all its Gaussian contributions have been retained in deriving the equality.

## Sharp first layer

Let $N\geq1$ and $k=N-b\geq0$. In the total tangential degree-$k$ part of the defect, only alphabet degree $N$ can survive. Hence every activity letter must have charge equal to its alphabet degree: the negative $qu$ letters are excluded. If the source depends on $q,u$, only its charge-zero component can contribute to this first layer.

Set

$$
E=\epsilon(1-h).
$$

For any homogeneous degree-$N$ function $F$,

$$
\boxed{
[P_{(1^N)}]F=\frac{F[E]}{1-h}.
}
\tag{15}
$$

Indeed, $P_{(1^N)}=e_N$ has stable norm $1-h$; its power-sum coefficients and the stable metric show that
$\langle F,e_N\rangle_{h,0}=F[E]$.

Combining (12) and (15), and evaluating both alphabets of the residual activity at $E$, gives

$$
\boxed{
\bigl(\mathcal H_N(F,G)-\mathcal H_\infty(F,G)\bigr)_{[k]}
=
\frac{M(h)h}{(1-h)^2}\,
F[E]G[E]\,
h_k[(q+u)(1-h)].
}
\tag{16}
$$

The subscript $[k]$ means the homogeneous total $q,u$ degree-$k$ part. Equivalently, if $a+c=k$,

$$
[q^a u^c](\mathcal H_N-\mathcal H_\infty)
=
\frac{M(h)h}{(1-h)^2}F[E]G[E]\,c_a(h)c_c(h),
\tag{17}
$$

where $c_0(h)=1$ and $c_j(h)=1-h$ for $j\geq1$. This follows from

$$
\sum_{k\geq0}h_k[(q+u)(1-h)]z^k
=\frac{(1-hqz)(1-huz)}{(1-qz)(1-uz)}.
$$

For the source orientation (5), evaluating the charge-zero sources in (15) yields the particularly simple boundary kernel

$$
\boxed{
\bigl(\mathcal H_N^{\mathrm{Ward}}
-\mathcal H_\infty^{\mathrm{Ward}}\bigr)_{(b,b);[N-b]}
=
(-1)^b\frac{M(h)h}{(1-h)^2}
h_b[A]e_b[B]\,
h_{N-b}[(q+u)(1-h)].
}
\tag{18}
$$

Without $\epsilon$ in the two source alphabets, replace $h_b[A]e_b[B]$ by $e_b[A]h_b[B]$. For $b=0$, the coefficient of $q^N$ in (18) is $M(h)h/(1-h)$, which is nonzero. Thus the threshold $N-b$ cannot in general be improved at nonzero thermal parameter.

## The zero-thermal specialization

At $h=0$, the reference pairing is the ordinary Hall pairing and the boundary term (12) vanishes. Finite Haar moments agree with stable Hall moments through degree $N$. Therefore

$$
\boxed{
\operatorname{ord}_{q,u}
\bigl(\mathcal H_{N;(b,b)}-\mathcal H_{\infty;(b,b)}\bigr)
\geq \max(0,N+1-b)
\qquad(h=0).
}
\tag{19}
$$

This also holds at $N=0$. At the first possible layer $k=N+1-b\geq0$, the sole omitted Schur shape is $(1^{N+1})$, so for $q,u$-independent degree-$b$ insertions,

$$
\boxed{
(\mathcal H_N(F,G)-\mathcal H_\infty(F,G))_{[k]}
=-F[\epsilon]G[\epsilon]\,h_k[q+u].
}
\tag{20}
$$

In particular, the Ward source (5) gives
$(-1)^{b+1}h_b[A]e_b[B]h_k[q+u]$.
The next threshold is also sharp. For example, at $b=0$ the scalar coefficient of $q^{N+1}$ is $-1$.

## Complete grand-rank prefactor

Keep the full prefactor

$$
R_\infty(\xi;q,u)
=(\xi;q)_\infty(\xi u;u)_\infty
=(1-\xi)(\xi q;q)_\infty(\xi u;u)_\infty,
$$

and define the complete paired grand-rank kernel

$$
\mathfrak H(\xi;A,B)
=R_\infty(\xi;q,u)
\sum_{N\geq0}\xi^N\mathcal H_N^{\mathrm{Ward}}(A,B).
\tag{21}
$$

Any source-independent thermal scalar multiplying this expression does not change the following support. Separate its stable part exactly:

$$
\mathfrak H
=\frac{R_\infty}{1-\xi}\mathcal H_\infty^{\mathrm{Ward}}
+
R_\infty\sum_{N\geq0}\xi^N
\bigl(\mathcal H_N^{\mathrm{Ward}}
-\mathcal H_\infty^{\mathrm{Ward}}\bigr).
\tag{22}
$$

For fixed total tangential charge $k$ and source bidegree $(b,b)$, equation (13) says that the series in the second term is a polynomial in $\xi$ of degree at most $k+b$. Rank zero is included directly and does not violate that bound.

Every positive-charge factor in $R_\infty$ carries at least one unit of $q,u$ charge for each selected $\xi$. Only the factor $1-\xi$ has zero tangential charge. Hence a charge-$j$ coefficient of $R_\infty$ has $\xi$-degree at most $j+1$, while that of $R_\infty/(1-\xi)$ has degree at most $j$. Applying these two facts to (22) proves

$$
\boxed{
\deg_\xi [q^a u^c]\,
\mathfrak H_{(b,b)}
\leq a+c+b+1.
}
\tag{23}
$$

At $h=0$, (19) similarly improves the right side to $a+c+b$. This statement keeps the complete Gaussian term and the complete grand-rank prefactor; no individual spectral projector is isolated.

## Analytic limitation

Equations (13)–(23) are exact support identities. They give no estimate of the coefficients on or above the first allowed layer and no uniform sum over unbounded source degree. In particular, support in total charge at least $N-b$ alone does not supply exponential rank convergence in the joint absolute coefficient norm at arbitrary closing radii.

A quantitative continuation needs a separate bound for the marked defect at suitable larger tangential radii, or a direct norm estimate for its remaining high-degree reference-pairing contribution. The scalar norm theorem in [macdonald-rank-limit.md](macdonald-rank-limit.md) does not automatically supply this marked estimate. The reference-pairing argument nevertheless identifies the exact rank-defect location and its first nonzero term while preserving all stable Gaussian cancellation.
