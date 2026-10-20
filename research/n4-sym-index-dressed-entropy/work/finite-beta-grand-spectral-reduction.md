# Signed grand transition and macroscopic spectral reduction

Date: 2026-10-20. At the actual balanced regulator, the scalar grand determinant has a signed rank-one limit at its first exponential fugacity transition. This determines the complex phase and leading prefactor of its nearest zero, uniformly over the physical field interval. On every smaller exponential fugacity disk, the entire determinant also reduces exactly to a polynomial of degree $O(N)$ times a nonzero factor tending uniformly to one. The second statement extends to the complete physical source on bounded analytic field sets.

These statements concern the grand determinant. They do not give a lower bound for its rank-$N$ coefficient: the remaining polynomial has complex eigenvalues, and its elementary symmetric coefficients can cancel. In particular, the rank-one transition describes the first spectral level, while a canonical pressure requires control of a positive fraction of the $O(N)$ possible large levels.

The operator normalization is that of [finite-beta-grand-zero-scale.md](finite-beta-grand-zero-scale.md), and the exact boundary similarity is from [fermion-root.md](fermion-root.md). Standard trace-ideal facts used below are recorded in [Dyatlov–Zworski, Appendix B.5–B.6](https://math.mit.edu/~dyatlov/res/res_final.pdf): Weyl majorization, the trace-norm determinant estimate in Proposition B.29, and the eigenvalue product and zero multiplicity statements in Proposition B.30 and Lemma B.32. The estimates for the present operator are derived here. This note has not received an independent review.

## Scalar field

Let

$$
q_N=\zeta e^{-\beta/N^2},\qquad
\zeta=e^{2\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad r_N=|q_N|.
\tag{1}
$$

Fix a compact set $\mathcal C\subset\{\operatorname{Re}c>0\}$. On Hardy space, define

$$
A_{N,c}=D_{q_N}T(e^{Nc(z+z^{-1})}),\qquad
D_qe_j=q^je_j,
$$

$$
\Xi_N(s;c)=\det(1+sA_{N,c}),\qquad
B_N(s;c)=\frac{\Xi_N(s;c)}{(-s;q_N)_\infty},\qquad
M_{N,c}=e^{2N\operatorname{Re}c}.
\tag{2}
$$

The reference parameter $N$ fixes the field and regulator. The variable $s$ still generates every canonical rank. Uniformly for $c\in\mathcal C$,

$$
\|A_{N,c}\|\le M_{N,c},\qquad
s_j(A_{N,c})\le M_{N,c}r_N^j,\qquad j\ge0.
\tag{3}
$$

For the actual physical scalar field,

$$
c=c_N(y)=\sqrt{y\,g_1(\beta/N^2)},\qquad
0.6\le y\le6.6,
\tag{4}
$$

with the square root of positive real part and the exact source of [finite-beta-scalar-toda.md](finite-beta-scalar-toda.md), all these fields lie in one such $\mathcal C$ for sufficiently large $N$. No source freezing is needed in the following result.

## Signed first transition

Put

$$
\lambda_{0,N}(c)=\operatorname{Tr}A_{N,c}
=\frac{I_0(2Nc)}{1-q_N}.
\tag{5}
$$

This notation denotes the explicit trace, before an actual leading eigenvalue is selected. Uniformly for $c\in\mathcal C$,

$$
\lambda_{0,N}(c)
=\frac{e^{2Nc}}{(1-q_N)\sqrt{4\pi Nc}}
\left[1+O_{\mathcal C}(N^{-1})\right],
\qquad
|\lambda_{0,N}(c)|\asymp_{\mathcal C}\frac{M_{N,c}}{\sqrt N}.
\tag{6}
$$

The square root is the branch with positive real part. The trace asymptotic follows directly by the complex Gaussian saddle in the integral for $I_0$, as in the preceding zero-scale note.

For each fixed $T<\infty$, the signed grand asymptotic is

$$
\boxed{
\Xi_N\!\left(\frac{\tau}{\lambda_{0,N}(c)};c\right)
=1+\tau+O_{\mathcal C,T}(N^{-1/2}),
\qquad |\tau|\le T.
}
\tag{7}
$$

The same formula holds with $\Xi_N$ replaced by $B_N$. In particular, the error is an ordinary complex error, not an estimate of the absolute-value pressure alone.

### Trace-norm localization

Use normalized circle measure $d\theta/(2\pi)$ and set

$$
f_{N,c}(\theta)=e^{Nc\cos\theta}.
$$

Let $J:H^2\to L^2(\mathbb T)$ be the inclusion, and write $\widetilde D_q=JD_qJ^*$. The identity $\det(1+UV)=\det(1+VU)$ gives

$$
\Xi_N(s;c)=\det_{L^2(\mathbb T)}(1+sK_{N,c}),\qquad
K_{N,c}=M_f\widetilde D_{q_N}M_f.
\tag{8}
$$

Here $K_{N,c}$ has kernel

$$
K_{N,c}(\theta,\phi)
=\frac{f_{N,c}(\theta)f_{N,c}(\phi)}
{1-q_Ne^{i(\theta-\phi)}}.
\tag{9}
$$

Define the rank-one operator

$$
(R_{N,c}u)(\theta)
=\frac{f_{N,c}(\theta)}{1-q_N}
\int_{\mathbb T}f_{N,c}(\phi)u(\phi)\,\frac{d\phi}{2\pi}.
\tag{10}
$$

The kernel of $R_{N,c}$ is $f_{N,c}(\theta)f_{N,c}(\phi)/(1-q_N)$. Its sole nonzero eigenvalue is exactly $\lambda_{0,N}(c)$, and

$$
\|R_{N,c}\|_1
=\frac{\|f_{N,c}\|_2^2}{|1-q_N|}
\asymp_{\mathcal C}\frac{M_{N,c}}{\sqrt N}.
\tag{11}
$$

The uniform estimate behind (7) is

$$
\boxed{
\|K_{N,c}-R_{N,c}\|_1
\le C_{\mathcal C}\frac{M_{N,c}}{N}.
}
\tag{12}
$$

To prove it, choose constants $0<a<\rho/2$ so small that

$$
h_q(\theta,\phi)=\frac1{1-qe^{i(\theta-\phi)}}
$$

is uniformly holomorphic and bounded for $|\theta|,|\phi|<\rho$ and all $q=q_N$ with $N$ large. This is possible because $\zeta\ne1$. Its Taylor coefficients satisfy

$$
h_{q_N}(\theta,\phi)=\sum_{j,k\ge0}h_{jk}^{(N)}\theta^j\phi^k,
\qquad
|h_{jk}^{(N)}|\le C\rho^{-j-k},\qquad
h_{00}^{(N)}=(1-q_N)^{-1}.
\tag{13}
$$

Let $P$ multiply by the indicator of $|\theta|\le a$. Since $\|\widetilde D_{q_N}\|_1=(1-r_N)^{-1}=O(N^2)$ and $\operatorname{Re}c$ has a positive lower bound,

$$
\|K_{N,c}-PK_{N,c}P\|_1
\le C N^2 M_{N,c}e^{-\gamma N}
\tag{14}
$$

for a fixed $\gamma>0$. The corresponding rank-one tail obeys an exponential bound as well.

On the small arc, the Gaussian estimates are

$$
\|Pf\|_2\le C M_{N,c}^{1/2}N^{-1/4},\qquad
\|\theta Pf\|_2\le C M_{N,c}^{1/2}N^{-3/4}.
\tag{15}
$$

For $j\ge1$, one also has $\|\theta^jPf\|_2\le a^{j-1}\|\theta Pf\|_2$. Each term of (13), after multiplying by the two field factors, is rank one with trace norm

$$
|h_{jk}^{(N)}|
\|\theta^jPf\|_2\|\theta^kPf\|_2.
$$

Summing all terms with $j+k\ge1$ is legitimate in trace norm. Terms with exactly one positive index have total bound $CM_{N,c}/N$ by (15); terms with both indices positive have the smaller bound $CM_{N,c}/N^{3/2}$. Together with (14), this proves (12). The near-contact singularities of the Cauchy factor are outside the local arc. Their possible factor $O(N^2)$ is included in the exponentially small tail (14).

At $s=\tau/\lambda_{0,N}$, equations (6), (11), and (12) give

$$
\|s(K_{N,c}-R_{N,c})\|_1=O_{\mathcal C,T}(N^{-1/2}),
\qquad
\|sR_{N,c}\|_1=O_{\mathcal C,T}(1).
$$

The trace-norm determinant inequality

$$
|\det(1+U)-\det(1+V)|
\le\|U-V\|_1e^{1+\|U\|_1+\|V\|_1}
$$

therefore proves (7). On this scale the vacuum divisor satisfies

$$
\log(-s;q_N)_\infty
=O_{\mathcal C,T}(N^{5/2}e^{-2N\operatorname{Re}c}),
\tag{16}
$$

which proves the assertion for $B_N$.

### Eigenvalue and zero

Rouché's theorem applied to (7), or the resolvent of the rank-one operator in (10), gives exactly one eigenvalue at the leading scale. More precisely, there is a unique algebraically simple eigenvalue $\lambda_{*,N}(c)$ satisfying

$$
\boxed{
\lambda_{*,N}(c)
=\lambda_{0,N}(c)[1+O_{\mathcal C}(N^{-1/2})].
}
\tag{17}
$$

Every other eigenvalue obeys

$$
|\lambda_j(A_{N,c})|
\le C_{\mathcal C}\frac{M_{N,c}}N.
\tag{18}
$$

For the sharper separation (18), put $P_0=R_{N,c}/\lambda_{0,N}$. Equations (6) and (11) give $\|P_0\|=O_{\mathcal C}(1)$, and

$$
(z-R_{N,c})^{-1}
=z^{-1}(1-P_0)+(z-\lambda_{0,N})^{-1}P_0.
$$

The perturbation bound (12) confines the spectrum to disks of radius $CM_{N,c}/N$ around $0$ and $\lambda_{0,N}$. The second disk contains exactly one eigenvalue, counted with algebraic multiplicity, by the rank-one Riesz projection and a norm-continuous perturbation. The nonzero spectra in (8) agree with those of $A_{N,c}$.

Consequently the nearest grand zero is unique for large $N$, and has the signed asymptotic

$$
\boxed{
s_{*,N}(c)
=-(1-q_N)\sqrt{4\pi Nc}\,e^{-2Nc}
\left[1+O_{\mathcal C}(N^{-1/2})\right].
}
\tag{19}
$$

It is a zero of both $\Xi_N$ and $B_N$, since the vacuum divisor has no zero inside the unit disk. Formula (19) strengthens the previous exponential modulus estimate by determining its prefactor and complex phase. It holds uniformly for the actual source (4).

For each fixed grand rank $n\ge1$, the same local uniform convergence also gives the cumulant asymptotic

$$
\frac{[s^n]\log B_N(s;c)}{\lambda_{0,N}(c)^n}
\longrightarrow\frac{(-1)^{n+1}}n.
\tag{20}
$$

To obtain it, select the logarithm at zero and apply Cauchy extraction to (7) on any fixed $\tau$-circle of radius less than one. This does not assert uniformity when $n$ grows with $N$.

## Large spectral count

The signed first transition does not describe all eigenvalues of size $e^{\epsilon N}$. Their total number can nevertheless be bounded by $O(N)$, using the boundary similarity at the actual regulator.

Fix $R>1$, write $\kappa=\log R$, and set

$$
d=|1-\zeta|,\qquad
L_R(c)=|c|\left[R\left(1+\frac1d\right)+\frac3d\right].
\tag{21}
$$

The scalar case of the similarity in [fermion-root.md](fermion-root.md) gives

$$
C_{N,c}^{-1}A_{N,c}C_{N,c}=D_{q_N}+E_{N,c},
$$

$$
E_{N,c}
=X_+^{-1}D_{q_N}X_-^{-1}
[e^{NcS},X_-]X_+,
$$

$$
X_+=\exp\left[\frac{Nc\,q_N}{1-q_N}S\right],
\qquad
X_-=\exp\left[\frac{Nc}{q_N-1}S^*\right].
\tag{22}
$$

This is a bounded similarity; it uses no bounded inverse of $D_{q_N}$. The commutator is the product of the two Hankel operators associated with $e^{Ncz}$ and $\exp[Nc z^{-1}/(q_N-1)]$. Cauchy coefficient bounds on $|z|=R$, followed by the singular-value product inequality, give

$$
\boxed{
s_j(E_{N,c})\le C_{R,\mathcal C}
e^{N L_R(c)}R^{-j},\qquad j\ge0.
}
\tag{23}
$$

Indeed, before replacing $q_N$ by its limit in this bound, the exponent per $N$ is

$$
|c|\left[
R\left(1+\frac1{|1-q_N|}\right)
+\frac{2|q_N|+1}{|1-q_N|}
\right].
$$

Its difference from (21) is $O_{\mathcal C,R}(N^{-2})$, which is absorbed in the constant of (23). The field has not been frozen in any operator identity.

For $|s|<1$ the relative determinant is exactly

$$
B_N(s;c)
=\det\left(1+s(1+sD_{q_N})^{-1}E_{N,c}\right).
\tag{24}
$$

Thus for every fixed $u>0$, uniformly on $|s|=e^{-Nu}$,

$$
\log|B_N(s;c)|
\le\sum_{j\ge0}
\log\left(1+C_{R,\mathcal C}
e^{N(L_R(c)-u)}R^{-j}\right)
\le
\frac{N^2}{2\kappa}(L_R(c)-u)_+^2+O_{\mathcal C,R,u}(N).
\tag{25}
$$

The elementary estimate in the last step follows by splitting the sum at $j\kappa=N(L_R-u)+O(1)$.

Let $m_N(\epsilon;c)$ count eigenvalues of $A_{N,c}$ with $|\lambda|>e^{\epsilon N}$, with algebraic multiplicity. The corresponding zeros of $B_N$ lie in $|s|<e^{-\epsilon N}$. Jensen's formula, applied on the larger circle $|s|=e^{-uN}$ with $0<u<\epsilon$, gives

$$
\boxed{
m_N(\epsilon;c)
\le
N\frac{(L_R(c)-u)_+^2}{2\kappa(\epsilon-u)}
+O_{\mathcal C,R,u,\epsilon}(1).
}
\tag{26}
$$

For example, $u=\epsilon/2$ gives

$$
m_N(\epsilon;c)
\le
N\frac{(L_R(c)-\epsilon/2)_+^2}
{\epsilon\log R}
+O_{\mathcal C,R,\epsilon}(1).
\tag{27}
$$

This is a bound on actual eigenvalues at $q_N$, not a count of singular values of the original Toeplitz operator. The latter has a much longer radial tail because $(1-r_N)^{-1}\asymp N^2$.

## Exact polynomial reduction

Fix $0<\epsilon<\sigma_0$ and list the nonzero eigenvalues with algebraic multiplicity. Define the finite polynomial

$$
P_{N,\epsilon}(s;c)
=\prod_{|\lambda_j(A_{N,c})|>e^{\epsilon N}}(1+s\lambda_j(A_{N,c})).
\tag{28}
$$

Its degree is $O_{\mathcal C,\epsilon}(N)$ by (26). There is an exact factorization on $|s|<e^{-\epsilon N}$,

$$
\boxed{
B_N(s;c)=P_{N,\epsilon}(s;c)G_{N,\epsilon}(s;c),
}
\tag{29}
$$

where $G_{N,\epsilon}$ is analytic and nonzero, $G_{N,\epsilon}(0;c)=1$, and

$$
\boxed{
\sup_{|s|\le e^{-\sigma_0N}}
|\log G_{N,\epsilon}(s;c)|
\le C_{\mathcal C,\epsilon,\sigma_0}
N^3e^{-(\sigma_0-\epsilon)N}.
}
\tag{30}
$$

The logarithm is the branch vanishing at zero. Equation (29) is meaningful through zeros of the polynomial: the remaining factor is defined by the eigenvalue product, not by a pointwise division at a zero.

To prove (30), write the Fredholm product over the complementary eigenvalues and use Weyl majorization with the $N$-dependent exponent $p_N=1/N$. Equation (3) gives

$$
\sum_j|\lambda_j(A_{N,c})|^{1/N}
\le\frac{e^{2\operatorname{Re}c}}{1-r_N^{1/N}}
\le C_{\mathcal C}N^3.
\tag{31}
$$

Therefore

$$
\sum_{|\lambda_j|\le e^{\epsilon N}}|\lambda_j|
\le e^{\epsilon N(1-1/N)}
\sum_j|\lambda_j|^{1/N}
\le C_{\mathcal C,\epsilon}N^3e^{\epsilon N}.
\tag{32}
$$

On the disk in (30), every remaining product argument has modulus at most $e^{-(\sigma_0-\epsilon)N}$. The elementary bound $|\log(1+z)|\le2|z|$ proves (30) for the complementary eigenvalue product. Dividing by the vacuum factor only adds $O(N^2e^{-\sigma_0N})$ to its logarithm.

Thus the $O(N^2)$ radial population of Fourier levels leaves no independent grand contribution on such a disk. All zeros there, and all possible quadratic grand growth, are carried by the polynomial (28). This is a spectral conclusion; it is not a truncation of the Hardy space before taking a determinant.

There is also an exact angular-mean identity. Set $x_{j,N}=N^{-1}\log|\lambda_j(A_{N,c})|$. For every $\sigma>0$,

$$
\boxed{
\frac1{2\pi N^2}\int_{-\pi}^{\pi}
\log|B_N(e^{-N\sigma+i\theta};c)|\,d\theta
=\frac1N\sum_j(x_{j,N}-\sigma)_+.
}
\tag{33}
$$

The vacuum factor has zero mean logarithm on this circle, and each eigenvalue factor contributes its usual Jensen mean. In particular, for $\sigma>\epsilon$ only the $O(N)$ factors in (28) appear in (33). The mean is a convex, decreasing function of $\sigma$, bounded by (25). The edge theorem gives $x_{*,N}\to2\operatorname{Re}c$, but one eigenvalue contributes mass $1/N$ to (33). It does not prove a nonzero limiting spectral mass or a positive quadratic mean.

## Complete physical source

The polynomial reduction has a deterministic extension that retains every physical mode. Write

$$
V_N(z)=\sum_{m\ge1}(a_{m,N}z^m+b_{m,N}z^{-m})
$$

and suppose that, for some fixed $R>1$ and $L<\infty$,

$$
\sum_{m\ge1}R^m\left(
|a_{m,N}|+|b_{m,N}|
+\left|\frac{a_{m,N}}{q_N^{-m}-1}\right|
+\left|\frac{b_{m,N}}{q_N^m-1}\right|
\right)\le LN.
\tag{34}
$$

Then the same similarity and Hankel estimate give $s_j(E_N)\le C e^{C_LN}R^{-j}$, while $\|T(e^{V_N})\|\le e^{C_LN}$. Equations (26) and (29)–(32), with constants depending on this field bound, remain valid. The signed rank-one theorem additionally used the scalar potential's single common saddle, so it is not asserted under (34) alone.

Condition (34) includes the full balanced physical Gaussian source on bounded analytic profile sets. To see the potentially delicate part, put

$$
a_{m,N}=N\sqrt{\frac{g_m(\delta_N)}m}\,\eta_m,\qquad
b_{m,N}=N\sqrt{\frac{g_m(\delta_N)}m}\,\overline{\eta_m},
\qquad \delta_N=\frac{\beta}{N^2}.
\tag{35}
$$

On the physical path,

$$
p=e^{-\beta-i\pi/5},\qquad
v_\delta=p\zeta^2e^{\delta/2},\qquad
g_m(\delta)
=(1-\zeta^me^{-m\delta})
\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right].
\tag{36}
$$

For $5\mid m$, put $P=p^m$ and $x=e^{-m\delta}$. The exact removable quotient is

$$
\boxed{
\frac{g_m(\delta)}{(1-x)^2}
=\frac{\displaystyle
\frac{2P}{\sqrt x(1+\sqrt x)}-\frac{P^2}{x}}
{(1-P)^2}.
}
\tag{37}
$$

For nonresonant $m$, $|1-\zeta^me^{-m\delta}|$ is uniformly separated from zero. It follows from (36)–(37) that, for some $a>0$ and all sufficiently small $\delta\ge0$,

$$
\left|\sqrt{\frac{g_m(\delta)}m}\right|
+\frac{\left|\sqrt{g_m(\delta)/m}\right|}
{|1-\zeta^me^{-m\delta}|}
\le C\frac{e^{-am}}{\sqrt m},
\tag{38}
$$

where resonant ratios at $\delta=0$ mean their continuous limits in modulus. The extra numerator $q_N^m$ in the positive cohomology coefficient only improves this bound.

Choose $1<R<e^a$. Boundedness of

$$
\sum_{m\ge1}R^m e^{-am}\frac{|\eta_m|}{\sqrt m}
\tag{39}
$$

then implies (34), uniformly in $N$. This includes bounded $\ell^2$ profile sets by Cauchy–Schwarz. Thus all higher modes can be retained in the spectral polynomial reduction; no interchange of an infinite Gaussian expectation with a grand-rank sum has been used.

## Canonical limitation

Equations (7) and (19) provide an actual signed asymptotic, but only at the first grand transition. Equations (29)–(30) then reduce the wider exponential-fugacity problem to a polynomial with $O(N)$ complex spectral factors. They do not establish that this polynomial has $N$ large factors, nor that its rank-$N$ elementary symmetric coefficient avoids cancellation.

Even the uniform relative bound (30) does not by itself imply coefficientwise relative accuracy at rank $N$: extracting a coefficient on $|s|=e^{-N\sigma}$ multiplies an absolute contour error by $e^{N^2\sigma}$, and a small signed coefficient can be overwhelmed. A canonical pressure theorem still needs macroscopic spectral information and phase control of the resulting elementary symmetric sum, or an equivalent signed contour argument. The present reduction identifies those missing data while keeping the actual regulator and complete physical field.
