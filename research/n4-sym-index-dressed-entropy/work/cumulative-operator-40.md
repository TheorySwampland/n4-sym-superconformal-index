# Cumulative cone operator

Date: 2026-10-25. Batch 40. The equal-charge cumulative absolute coefficient entropy is exactly the exponential scale of the largest singular value of a finite unipotent operator. The operator is obtained by evaluating the original SU($N$) matrix integral on commuting truncated cone shifts. Its dimension is polynomial in $N$, and no infinite source or coefficient tail remains. A nonnegative cone Fejér kernel gives a second exact representation, with every retained squared coefficient carrying a weight bounded below by the inverse polynomial dimension. These statements provide a finite signed target, not its large-rank asymptotic.

The [entry](../ENTRY.md), [specified question](../input/81-n4-sym-index-dressed-entropy.md), and [cumulative normalization theorem](cumulative-coefficient-normalization-39.md) were read in full. The existing [replica formula](replica-source-coupling-30.md) concerns Gaussian localization; the construction here uses an exact finite cone cutoff. Both original gauge projections remain independent in the two-copy formula.

## Cone cutoff

Let

$$
C=\{a:a_i\ge0,\ a_i+a_4\ge0\ (i=1,2,3)\},
\qquad h(a)=2\sum_i a_i+3a_4,
$$

and write $a\preceq b$ when $b-a\in C$. For an integer $A\ge0$, put

$$
\lambda_A=(A,A,A,0),\qquad
D_A=\{a\in C\cap\mathbb Z^4:a\preceq\lambda_A\},
\qquad M_A=|D_A|.
\tag{1}
$$

The exact size is

$$
\boxed{M_A=(A+1)^3+2\sum_{j=1}^{A}j^3
=\frac{(A+1)^2(A^2+2A+2)}2.}
\tag{2}
$$

Indeed, at $a_4=k\ge0$, the electric coordinates independently range from $0$ to $A-k$. At $a_4=-k<0$, they independently range from $k$ to $A$. In particular, $M_A=O(N^8)$ when $A=O(N^2)$.

Define

$$
Q_{N,A}=\sum_{a\in D_A}c_N(a)^2,
\qquad B_{N,A}=1+\sum_{a\in D_A}|c_N(a)|.
\tag{3}
$$

The vacuum gives $Q_{N,A}\ge1$. Cauchy–Schwarz gives

$$
\sqrt{Q_{N,A}}\le B_{N,A}\le2\sqrt{M_AQ_{N,A}}.
\tag{4}
$$

Thus squared mass and absolute mass have exactly the same entropy after taking one half of the logarithm of the former, with an explicit $O(\log N)$ error.

## Finite multiplicative representation

On $\mathcal H_A=\ell^2(D_A)$, define, for every $b\in C\cap\mathbb Z^4$,

$$
S_b e_a=
\begin{cases}
e_{a+b},&a+b\in D_A,\\
0,&a+b\notin D_A.
\end{cases}
\tag{5}
$$

These contractions obey

$$
S_bS_c=S_{b+c},\qquad S_0=I.
\tag{6}
$$

For if $a+b+c\in D_A$, the intermediate point $a+c$ also belongs to $D_A$; otherwise a product cannot return from outside a downset. Every nonzero $b$ has positive grading, so $S_b$ is nilpotent. In a basis ordered by grading, all nonconstant shifts are strictly triangular.

For any series $F(z)=\sum_{b\in C\cap\mathbb Z^4}f(b)z^b$, set

$$
T_A(F)=\sum_{b\in D_A}f(b)S_b.
\tag{7}
$$

Only finitely many coefficients enter, and (6) proves that $T_A$ is a unital algebra homomorphism. In particular,

$$
T_A(FG)=T_A(F)T_A(G).
\tag{8}
$$

Apply this to the original index and write $T_{N,A}=T_A(\mathcal I_N)$. Its column at the vacuum is precisely the signed cumulative coefficient vector. Moreover, if

$$
m_A(b)=|\{a\in D_A:a+b\in D_A\}|,
$$

then disjoint matrix diagonals give

$$
\|T_{N,A}\|_{\rm HS}^2
=\sum_{b\in D_A}m_A(b)c_N(b)^2.
\tag{9}
$$

For $b\in D_A$, one has $1\le m_A(b)\le M_A$; the lower bound uses $a=0$. Consequently,

$$
\boxed{
\sqrt{Q_{N,A}}
\le\|T_{N,A}\|_{\rm op}
\le\|T_{N,A}\|_{\rm HS}
\le\sqrt{M_AQ_{N,A}}.
}
\tag{10}
$$

Combining (4) and (10), for $A_N=\lfloor aN^2\rfloor$ with fixed $a>0$,

$$
\boxed{
N^{-2}\log B_{N,A_N}
=N^{-2}\log\|T_{N,A_N}\|_{\rm op}
+O_a\!\left(\frac{\log(N+1)}{N^2}\right).
}
\tag{11}
$$

This holds without assuming existence of either rank limit. Every eigenvalue of $T_{N,A}$ is exactly one, since the vacuum coefficient is one and all other shifts are strictly triangular. Its determinant is therefore one and its trace is $M_A$. The missing exponential information is in singular values; neither eigenvalues nor the ordinary determinant can detect it.

## Original gauge integral on nilpotent shifts

Let

$$
v_i=e_i\ (i=1,2,3,4),\qquad v_5=(1,1,1,-1).
$$

The balancing relation is built into the shifts:
$S_{v_1}S_{v_2}S_{v_3}=S_{v_4}S_{v_5}$. Define

$$
\boxed{
\mathsf f_m
=I-(I-S_{mv_1})(I-S_{mv_2})(I-S_{mv_3})
(I-S_{mv_4})^{-1}(I-S_{mv_5})^{-1}.
}
\tag{12}
$$

The inverse factors are finite geometric sums because their shifts are nilpotent. The operator $\mathsf f_m$ has no constant part, and its minimum possible grading is $2m$. Every point of $D_A$ has grading at most $h(\lambda_A)=6A$, so $\mathsf f_m=0$ for $m>3A$. Applying the homomorphism (7) to the original signed index gives the exact expression

$$
\boxed{
T_{N,A}
=\int_{SU(N)}dU\,
\exp\!\left[
\sum_{m=1}^{3A}\frac{\mathsf f_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)
\right].
}
\tag{13}
$$

The exponential is also finite: if its exponent is $X(U)$, then $X(U)^{3A+1}=0$, so $\exp X=\sum_{k=0}^{3A}X^k/k!$. The gauge integral can be taken entrywise. Formula (13) is a finite algebraic identity, with the original SU($N$) projection and the subtraction of one retained. It does not depend on analytic continuation or a large-rank exchange of limits. For $A=0$, the sums are empty and $T_{N,0}=I$.

The operator is generally nonnormal. Replacing its largest singular value by its spectral radius would lose all the coefficient growth: the spectral radius is identically one. Applying a norm inside the gauge integral gives an upper bound but erases the signed cancellations that the desired entropy depends on.

## Positive cone kernel with the exact cutoff

Let $d\theta$ denote normalized Haar measure on $\mathbb T^4$, and define

$$
K_A(\theta)
=\frac1{M_A}\left|\sum_{a\in D_A}e^{ia\cdot\theta}\right|^2.
\tag{14}
$$

This is nonnegative and has integral one. Its Fourier coefficient at $b\in C\cap\mathbb Z^4$ is

$$
\widehat K_A(b)
=\begin{cases}
m_A(b)/M_A,&b\in D_A,\\
0,&b\notin D_A.
\end{cases}
\tag{15}
$$

Indeed, the coefficient counts pairs of points of $D_A$ separated by $b$. If such a pair exists and $b\in C$, then $b\preceq\lambda_A$ by the downset property. Conversely, every $b\in D_A$ is the difference of $b$ and zero. Thus every requested coefficient has weight at least $M_A^{-1}$, including coefficients at the boundary; no inner cutoff is needed.

For $\tau>0$, use the strictly interior radius

$$
r_\tau=(e^{-2\tau},e^{-2\tau},e^{-2\tau},e^{-3\tau}),
\qquad r_\tau^b=e^{-\tau h(b)}.
$$

Orthogonality gives

$$
\begin{aligned}
E_{N,A}(\tau)
&=\int_{\mathbb T^4}\!d\theta\int_{\mathbb T^4}\!d\phi\,
\mathcal I_N(r_\tau e^{i\theta})
\overline{\mathcal I_N(r_\tau e^{i\phi})}
K_A(\theta-\phi)\\
&=\sum_{b\in D_A}\frac{m_A(b)}{M_A}
c_N(b)^2e^{-2\tau h(b)}.
\end{aligned}
\tag{16}
$$

The original index converges absolutely at this radius, since the associated $p$ and $q$ both have modulus $e^{-3\tau}<1$. Equation (16) consequently uses ordinary integrals at each finite rank. Since $0\le h(b)\le6A$,

$$
\boxed{
\frac{e^{-12\tau A}}{M_A}\,Q_{N,A}
\le E_{N,A}(\tau)\le Q_{N,A}.
}
\tag{17}
$$

Taking $\tau_N=N^{-2}$ and $A_N=\lfloor aN^2\rfloor$, equations (4) and (17) prove

$$
\boxed{
N^{-2}\log B_{N,A_N}
=\frac1{2N^2}\log E_{N,A_N}(N^{-2})
+O_a\!\left(\frac{\log(N+1)}{N^2}\right).
}
\tag{18}
$$

This positive convolution kernel is compatible with the exact cumulative cutoff because its weights need only be bounded below by an inverse polynomial. It is not the indicator Fourier multiplier of a local coefficient window. In particular, the vacuum is retained. There is therefore no conflict with the obstruction to an exact nonnegative projector onto a window excluding zero.

Inserting the original index into the first line of (16) produces two independent SU($N$) integrals. Positivity of $K_A$ does not make the joint gauge integrand nonnegative. Locking the gauge matrices would change the observable, as the strict gap example in [the source-coupling analysis](replica-source-coupling-30.md) demonstrates. Formula (18) supplies an exact same-cutoff target for a replica analysis but not a positive gauge ensemble or a lower bound on its pressure.

## Constant-term representation

For $z=(x_1,x_2,x_3,p)$ and $q=x_1x_2x_3/p$, the cone semigroup series is

$$
H_C(z)=\sum_{a\in C\cap\mathbb Z^4}z^a
=\frac{1-x_1x_2x_3}
{(1-x_1)(1-x_2)(1-x_3)(1-p)(1-q)}.
\tag{19}
$$

To verify it, split into $a_4\ge0$ and $a_4=-k<0$. The first part is $\prod_i(1-x_i)^{-1}(1-p)^{-1}$, and the second is $\prod_i(1-x_i)^{-1}q/(1-q)$. Their sum gives (19), using $pq=x_1x_2x_3$.

If $\odot$ denotes coefficientwise multiplication, the cumulative squared mass is also

$$
\boxed{
Q_{N,A}
=[z^{\lambda_A}]\,H_C(z)
\bigl(\mathcal I_N\odot\mathcal I_N\bigr)(z),
\qquad
\bigl(\mathcal I_N\odot\mathcal I_N\bigr)(z)
=\operatorname{CT}_w\,
\mathcal I_N(w)\mathcal I_N(z/w).
}
\tag{20}
$$

The constant term is interpreted coefficientwise in the positive cone grading. Each coefficient in (20) is finite, and the convolution with $H_C$ enforces exactly $b\preceq\lambda_A$. The signs are removed only after each original gauge-projected coefficient has been computed.

## Conditioning under normalization

The homomorphism (8) transfers the previous cumulative normalization bounds directly to these operators. Let

$$
D_N(x)=\prod_{i=1}^3\prod_{d=2}^N(1-x_i^d),
\qquad P_N=D_N\mathcal I_N^{SU}.
$$

Since all shifts are contractions,

$$
\|T_A(D_N)\|_{\rm op}\le2^{3(N-1)},
\qquad
\|T_A(D_N^{-1})\|_{\rm op}\le e^{\pi\sqrt{6A}}.
\tag{21}
$$

The inverse estimate follows by summing the three-colored scalar partition series through physical grading $6A$, exactly as in [the normalization proof](cumulative-coefficient-normalization-39.md#exact-scalar-comparison). Thus

$$
e^{-3(N-1)\log2}\|T_A(P_N)\|_{\rm op}
\le\|T_{N,A}\|_{\rm op}
\le e^{\pi\sqrt{6A}}\|T_A(P_N)\|_{\rm op}.
\tag{22}
$$

Similarly, for $Z_1=\operatorname{PE}[f]$ one has

$$
\|T_A(Z_1^{\pm1})\|_{\rm op}
\le\exp\{O((A+1)^{2/3})\}.
\tag{23}
$$

At $A=O(N^2)$, scalar normalization changes the logarithmic operator norm by at most $O(N)$, and the U($1$) factor by at most $O(N^{4/3})$. Both disappear after division by $N^2$. These are bounds on the conditioning of exact finite invertible multipliers; they do not assert equality of individual local coefficients.

## Remaining estimate

Equations (11), (13), and (18) remove infinite coefficient tails and isolate finite signed observables whose exponential rates are exactly the requested equal-charge cumulative rate. They do not estimate that rate. In particular, triangularity supplies no useful lower bound beyond the vacuum, and a nonnegative Fourier kernel supplies no positive gauge measure. A new argument must control the largest singular value of (13), or equivalently the two-copy quantity (16), on the $N^2$ scale while retaining the independent gauge projections. The finite cone construction is an exact reduction, not a new interior equality or counterexample to the specified question.
