# Uniform-height bound for the complete pure reverse sum

Date: 2026-10-25. Batch 42. The exploration entry was reread in full. This note combines the finite-variable Cauchy-kernel compression with positive Hall–Littlewood multiplication. It proves an \(\exp(CN^2)\) bound, uniform in the sector size \(m\), for the pure-reference projected norm after summing every reverse degree. In particular, the complete projected reverse sum has zero area pressure when \(N=o(m)\). The physical self multiplier is not included.

## Result

Put

$$
p=\frac9{10}-\frac i4,\qquad
s=|p|=\frac{\sqrt{349}}{20},\qquad
\phi_m(q)=(q;q)_m,\qquad
\phi_\infty(q)=(q;q)_\infty.
\tag{1}
$$

For \(R=(N^m)\), \(d=mN\), and \(j\ge0\), retain the exact matrix from [batch 40](global-fredholm-degree-projection-40.md):

$$
C_j(p)_{\lambda\mu}
=\sum_{\substack{\tau\vdash j\\\ell(\tau)\le m}}
\frac{K_{\lambda,\tau+R}(p)K_{\mu\tau}(p)}
{b_{\tau+R}(p)}.
\tag{2}
$$

The row and column labels have degrees \(d+j\) and \(j\), respectively, and have length at most \(m\). Define

$$
\mathscr S_N(z;p)
=\sum_{j\ge0}z^j\|C_j(p)\|_{\mathrm{HS}}^2.
\tag{3}
$$

For \(0<w<1-s\), set

$$
\begin{aligned}
a_k(w)&=\frac{w^k}{1-s^k},\\
D_s(w)&=\prod_{k\ge1}(1-a_k(w))^{-1},\\
E_s(w)&=
\sum_{k\ge1}\frac1k
\left[
\frac{1}{(1-s^k)^2(1-a_k(w))}-1
\right].
\end{aligned}
\tag{4}
$$

Every factor is positive. Both scalar expressions are finite because \(a_k(w)<1\) and all deviations from one decay geometrically.

For all positive integers \(m,N\), all \(0<u,v<1-s\), and all \(0\le z\le uv\),

$$
\boxed{
\mathscr S_N(z;p)
\le
\phi_\infty(s)^{-2}D_s(u)D_s(v)
\exp\!\left[E_s(u)N^2\right].
}
\tag{5}
$$

Thus every fixed \(0\le z<(1-s)^2\) admits a bound of this form that is uniform in \(m\). For \(z>0\), one may take \(u=v=\sqrt z\).

The actual auxiliary reverse weight from batch 39 is covered by the entirely rational choice

$$
z_0=\frac4{1125}<\frac1{256},
\qquad
u=v=\frac1{16}<1-s.
\tag{6}
$$

Indeed, \(1024<1125\), and \(s<15/16\) follows from
\((15/16)^2-s^2=41/6400>0\). Consequently

$$
\boxed{
\mathscr S_N(z_0;p)
\le
\phi_\infty(s)^{-2}D_s(1/16)^2
\exp\!\left[E_s(1/16)N^2\right].
}
\tag{7}
$$

The constants in (7) are large. This is a uniform-height theorem, not a useful numerical replacement for the smaller-aspect physical-sector estimate.

## Positive multiplication and exact cancellation

Write \(Q'_\nu(X;s)\) for the transformed Hall–Littlewood function and use the ordinary Hall inner product, in which the Schur functions are orthonormal. Its Schur coefficients \(K_{\lambda\nu}(s)\) are nonnegative for \(0<s<1\).

The Hall–Littlewood structure constants are also nonnegative at every real parameter in \((0,1)\). One primary justification is [Schwer, Theorem 4.10 and Definition 4.2](https://arxiv.org/pdf/math/0506287): after setting its parameter \(q=s^{-1}>1\), the gallery formula consists of positive powers, factors \(q-1\), and positive Weyl-group sums. The formula's scalar normalization is positive. Plethystic substitution and multiplication by the positive \(b_\nu(s)\) preserve this positivity for the \(Q'\) basis.

For \(\ell(\tau)\le m\), the coefficient of \(P_{R+\tau}\) in \(P_RP_\tau\) is one. This also follows by restricting to \(m\) variables, where \(P_R=\det^N\) and \(P_{R+\tau}=\det^NP_\tau\). If \(r=\ell(\tau)\), then

$$
b_R(s)=\phi_m(s),\qquad
b_{R+\tau}(s)=\phi_{m-r}(s)b_\tau(s).
\tag{8}
$$

Hence, with coefficientwise comparison in the Schur basis,

$$
Q'_{R+\tau}(s)
\le_{\mathrm{Schur}}
\frac{\phi_{m-r}(s)}{\phi_m(s)}
Q'_R(s)Q'_\tau(s).
\tag{9}
$$

The positivity of the Kostka–Foulkes coefficients and
\(|1-p^k|\ge1-s^k\) first give

$$
|C_j(p)_{\lambda\mu}|
\le C_j(s)_{\lambda\mu}.
\tag{10}
$$

Now substitute (9) into (2). The factor \(\phi_{m-r}(s)\) cancels against the same factor in (8). If \(f=Q'_R(s)\), the resulting coefficient matrix is bounded entrywise by

$$
\frac1{\phi_m(s)}
\sum_{\substack{\tau\vdash j\\\ell(\tau)\le m}}
\frac{[fQ'_\tau(s)]\otimes[Q'_\tau(s)]}{b_\tau(s)}.
\tag{11}
$$

Brackets denote Schur coefficient vectors. Extend the sum to all partitions of \(j\), and extend both coefficient vectors to the stable Hall space. These operations can only increase the nonnegative upper bound.

Define

$$
\begin{aligned}
A_j&=\sum_{\tau\vdash j}
\frac{\|fQ'_\tau(s)\|_0^2}{b_\tau(s)},\\
B_j&=\sum_{\tau\vdash j}
\frac{\|Q'_\tau(s)\|_0^2}{b_\tau(s)}.
\end{aligned}
\tag{12}
$$

The Hilbert–Schmidt triangle inequality and Cauchy–Schwarz over \(\tau\) yield

$$
\boxed{
\|C_j(p)\|_{\mathrm{HS}}^2
\le\phi_m(s)^{-2}A_jB_j.
}
\tag{13}
$$

No partition-count or degree-dependent lower bound on \(b_{\tau+R}\) is needed.

## Weighted Hall multiplication

For an arbitrary homogeneous symmetric function \(f\), the modified Hall–Littlewood Cauchy identity gives the exact multiplication formula

$$
\boxed{
\sum_{\tau}
\frac{w^{|\tau|}}{b_\tau(s)}
\|fQ'_\tau(s)\|_0^2
=
D_s(w)\,
\langle f,\Psi_{r(w)}f\rangle_0,
\qquad
r_k(w)=\frac1{1-a_k(w)}.
}
\tag{14}
$$

Here \(\Psi_r(p_k)=r_kp_k\). The inner product is Hermitian and \(r_k>0\).

To verify (14), expand

$$
\sum_\tau
\frac{w^{|\tau|}}{b_\tau(s)}
Q'_\tau(X;s)Q'_\tau(Y;s)
=
\exp\sum_{k\ge1}\frac{a_k(w)}k p_k(X)p_k(Y).
\tag{15}
$$

For the normalized power-sum oscillator in mode \(k\), multiplication by \(p_k\) is \(\sqrt{k}\,\mathfrak a_k^\dagger\). Its contribution to the sum of squared multiplication norms is

$$
\sum_{n\ge0}\frac{a_k(w)^n}{n!}
\mathfrak a_k^n(\mathfrak a_k^\dagger)^n
=(1-a_k(w))^{-\widehat n_k-1}.
\tag{16}
$$

In (16), \(\widehat n_k\) is the occupation number. The identity follows on an occupation-\(h\) vector from
\(\sum_{n\ge0}{h+n\choose n}a_k(w)^n=(1-a_k(w))^{-h-1}\).
Multiplying over modes proves (14). For polynomial \(f\), only finitely many occupations are nonzero, while the remaining scalar product is \(D_s(w)<\infty\). This also justifies convergence.

It follows that

$$
\sum_{j\ge0}u^jA_j
=D_s(u)\langle f,\Psi_{r(u)}f\rangle_0,
\qquad
\sum_{j\ge0}v^jB_j=D_s(v).
\tag{17}
$$

Since all coefficients are nonnegative, \(z\le uv\) implies

$$
\sum_{j\ge0}z^jA_jB_j
\le
\left(\sum_{j\ge0}u^jA_j\right)
\left(\sum_{j\ge0}v^jB_j\right).
\tag{18}
$$

The remaining issue is the weighted norm in (17). Estimating it by a scalar operator norm would introduce an unnecessary factor exponential in \(mN\). The finite-\(N\) representation removes that loss.

## Weighted rectangle compression

Ordinary involution gives
\(\omega Q'_{(N^m)}(s)=P_{(m^N)}(\,\cdot\,;s,0)\).
It is unitary for the Hall norm and commutes with \(\Psi_r\).

On \(U(N)\), let

$$
T_s(U)=
\prod_{\substack{1\le i,j\le N\\i\ne j}}
\prod_{\ell\ge1}(1-s^\ell u_i/u_j).
\tag{19}
$$

This is positive. The normalized finite \(q\)-Whittaker functional is
\(\phi_\infty(s)^{N-1}\int T_s(U)(\,\cdot\,)\,dU\).
Its rectangle has norm one and finite polynomial \(P_{(m^N)}(U)=\det(U)^m\).
The stable Cauchy extraction therefore reads

$$
P_{(m^N)}(X;s,0)
=
\phi_m(s)\phi_\infty(s)^{N-1}
A_sP_+\!\left[T_s(U)\det(U)^m\right],
\tag{20}
$$

where \(P_+\) is projection onto polynomial Schur characters in \(N\) variables and

$$
A_s:s_\lambda\longmapsto
\Psi_{(1-s^k)^{-1}}s_\lambda
\tag{21}
$$

maps that finite-variable Hardy space to the stable Hall space. The finite normalization is the \(q\)-Whittaker specialization recorded in [the native Gram note](ward-native-gram-compression.md).

The weighted Gram operator of \(A_s\) is the finite Schur compression of \(\Psi_c\), with

$$
c_k=\frac1{(1-s^k)^2(1-a_k(u))}=1+e_k,
\qquad e_k\ge0.
\tag{22}
$$

The Cauchy kernel factorization gives the degreewise operator identity

$$
\Pi_N\Psi_c\Pi_N
=
\sum_\nu\frac{e_\nu}{z_\nu}
M_{p_\nu}M_{p_\nu}^*.
\tag{23}
$$

Here \(M_{p_k}\) is multiplication by \(p_k\) on the polynomial Hardy space. Since \(|p_k(U)|\le N\),
\(\|M_{p_k}\|\le N\). The operator series in (23) therefore converges absolutely in norm and satisfies

$$
\|\Pi_N\Psi_c\Pi_N\|
\le
\exp\left[N^2\sum_{k\ge1}\frac{e_k}k\right]
=e^{E_s(u)N^2}.
\tag{24}
$$

The identity is first formal on each finite homogeneous degree, where only finitely many terms occur. The summable norm bound then extends it to the Hilbert-space completion.

Finally,

$$
\begin{aligned}
\log T_s(U)
&=-\sum_{k\ge1}
\frac{s^k}{k(1-s^k)}
\left(|\operatorname{Tr}U^k|^2-N\right)\\
&\le -N\log\phi_\infty(s).
\end{aligned}
\tag{25}
$$

Thus \(\|T_s\|_\infty\le\phi_\infty(s)^{-N}\). Combining (20), (24), and (25) gives the weighted rectangle estimate

$$
\boxed{
\langle Q'_R(s),\Psi_{r(u)}Q'_R(s)\rangle_0
\le
\phi_m(s)^2\phi_\infty(s)^{-2}
e^{E_s(u)N^2}.
}
\tag{26}
$$

Insert (26) into (17), then use (13) and (18). The remaining \(\phi_m(s)^2\) cancels exactly. This proves (5).

## Complete joint-rank consequence

For fixed \(z<(1-s)^2\), the vacuum entry from [batch 41](global-fredholm-joint-charge-projection-41.md) gives
\(\mathscr S_N(z;p)\ge|\phi_m(p)|^{-2}\).
The nonzero sequence \(\phi_m(p)\) converges, so this lower bound has zero area rate. Equation (5) consequently proves

$$
\boxed{
\frac1{m^2}\log\mathscr S_N(z;p)\longrightarrow0
\quad\text{whenever }m\to\infty,\ N=o(m).
}
\tag{27}
$$

This statement includes every reverse degree. It is stronger than a statement about a growing finite band \(j\le J\).

For \(z_0=4/1125\), let

$$
\mathscr B_m(z_0)
=\int_{U(m)}|W_{m,p}(U)|^2W_{m,z_0}(U)\,dU.
\tag{28}
$$

The complete Cauchy sum \(W_{m,z_0}\) is at least one. The finite Jensen lower bound in batch 41 therefore gives

$$
\liminf_{m\to\infty}
\frac1{m^2}\log\mathscr B_m(z_0)\ge\frac15.
\tag{29}
$$

Combining (27) and (29),

$$
\boxed{
\limsup_{\substack{m\to\infty\\N=o(m)}}
\frac1{m^2}
\log\frac{\mathscr S_N(z_0;p)}{\mathscr B_m(z_0)}
\le-\frac15.
}
\tag{30}
$$

This improves the complete-reverse relative rate \(-1/15\) from batch 41 to \(-1/5\). It also establishes the absolute zero area rate that the earlier entropy bound did not provide for the complete sum.

## General partition bound

The same finite-variable argument also supplies a uniform-height estimate for every shape. Set

$$
L_+=\sum_{k\ge1}\log(1+s^k),\qquad
L_-=-\log\phi_\infty(s),\qquad
E_p=\sum_{k\ge1}\frac{\bigl||1-p^k|^{-2}-1\bigr|}{k}.
\tag{31}
$$

For every nonempty partition \(\nu\), with \(L=\nu_1\),

$$
\boxed{
\|Q'_\nu(p)\|_0^2
\le
\exp\!\left[L^2(E_p+2L_+)+(L^2-1)L_-\right].
}
\tag{32}
$$

To prove this, transpose to \(P_\lambda(\,\cdot\,;p,0)\), where
\(\lambda=\nu'\) has length at most \(L\). Its normalized finite \(q\)-Whittaker norm is
\(n_\lambda(p)=\prod_{i<L}\phi_{\lambda_i-\lambda_{i+1}}(p)\), and
\(b_\lambda(p)n_\lambda(p)=\phi_{\lambda_L}(p)^{-1}\).
Thus the general Cauchy extraction replaces \(\det^m\) in (20) by the finite polynomial \(P_\lambda(U;p,0)\) and \(\phi_m(p)\) by \(\phi_{\lambda_L}(p)\).

Kostka positivity implies
\(\|P_\lambda(\,\cdot\,;p,0)\|_{L^2(U(L))}^2
\le\|P_\lambda(\,\cdot\,;s,0)\|_{L^2(U(L))}^2\).
The normalized real-\(s\) finite density is bounded below by
\(\phi_\infty(s)^{L^2-1}\), while \(n_\lambda(s)\le1\).
The finite Haar norm is therefore at most
\(\phi_\infty(s)^{-(L^2-1)}\).
Finally, the product bound on \(T_p\) and the two prefactors costs at most
\(e^{2L^2L_+}\), and the compressed Cauchy Gram costs \(e^{E_pL^2}\).
These three bounds prove (32).

For \(\nu=R+\tau\), this bound depends on \(N+\tau_1\), so direct summation of (32) over reverse degree would be inadequate. The positive multiplication and weighted rectangle calculation above are the steps that eliminate that dependence and prove (5).

## Full-self heat interface

There is an exact interface to the full self multiplier, although the transfer condition below excludes the physical point. Form the stable external kernel

$$
\mathcal C_N(X,Y;F)
=\int_{U(m)}
\det(U)^N F(U)
\exp\sum_{k\ge1}\frac{
p_k(X)p_{-k}(U)+p_k(Y)p_k(U)}k\,dU.
\tag{33}
$$

Its Schur coefficients are the matrices \(C_{d+j,j}(F)\). For
\(M_\delta(U)=\exp[-\sum_k\delta_kp_k(U)p_{-k}(U)/k]\),

$$
\boxed{
\mathcal C_N(X,Y;W_{m,p}M_\delta)
=
\exp\left[
-\sum_{k\ge1}k\delta_k
\partial_{p_k(X)}\partial_{p_k(Y)}
\right]\mathcal C_N(X,Y;W_{m,p}).
}
\tag{34}
$$

This follows by differentiating the external Cauchy factors in (33). For the physical formal series \(\delta_k(x)=O(x^k)\), each coefficient of \(x\) and each external bidegree involves only finitely many derivatives, so (34) is an exact formal identity.

A sufficient analytic transfer condition is also explicit. Choose \(0<q<Q\), write
\(r_k=(q/Q)^k\), \(\eta_k=|\delta_k|/Q^k\), and assume

$$
|\delta_k|+q^k<Q^k\quad(k\ge1),
\qquad
\sum_{k\ge1}\eta_k^2<\infty.
\tag{35}
$$

Then

$$
\mathcal K_\delta(q,Q)
=\prod_{k\ge1}\left[(1-r_k)^2-\eta_k^2\right]^{-1}
<\infty,
\tag{36}
$$

and, with \(d=mN\),

$$
\boxed{
\mathscr S_N(q^2;W_{m,p}M_\delta)
\le
\mathcal K_\delta(q,Q)(Q/q)^d
\mathscr S_N(Q^2;p).
}
\tag{37}
$$

Here the left side uses the full-self coefficient matrix. To prove (37), let
\(D_q=q^{(L_X+L_Y)/2}\), where the Hall degree operator counts mode \(k\) with weight \(k\). In normalized Hall oscillators, the conjugated operator in (34) factors into

$$
e^{-(\delta_k/q^k)\mathfrak a_k\mathfrak b_k}
r_k^{(\widehat n_k+\widehat m_k)/2}.
\tag{38}
$$

Its two-mode Bargmann kernel is
\(\exp[\sqrt{r_k}(z\bar\xi+w\bar\eta)
-(\delta_k/Q^k)\bar\xi\bar\eta]\).
The Gaussian integral for its squared Hilbert–Schmidt norm is exactly
\([(1-r_k)^2-\eta_k^2]^{-1}\). Condition (35) makes every factor finite; its square-summability clause and \(\sum r_k<\infty\) make their product finite. This constructs a bounded operator on the completed two-copy Hall space. The kernel has degree difference \(d\), so
\(\|D_Q\mathcal C_N\|^2=Q^d\mathscr S_N(Q^2)\); applying the operator bound proves (37). The same Gaussian convergence justifies the analytic realization of (34) under (35).

Combining (37) with the theorem above requires \(Q<1-s\). It would then give

$$
\mathscr S_N(q^2;W_{m,p}M_\delta)
\le
\mathcal K_\delta(q,Q)(Q/q)^{mN}
\phi_\infty(s)^{-2}D_s(Q)^2e^{E_s(Q)N^2}.
\tag{39}
$$

The mode-one condition is already too restrictive at
\(x_*=99i/350\). In fact, writing \(r=99/350\),

$$
\delta_1(x_*)=
\frac{(1-p)x_*}{(1-x_*)^3}
\left[3-3x_*+x_*^2(1-p^{-1})\right],
\qquad
\Re\left[3-3x_*+x_*^2(1-p^{-1})\right]
=3+\frac{11r^2}{349}>3.
\tag{40}
$$

Since \(|1-p|>1/4\), \(r>7/25\), and
\(|1-x_*|^3<6/5\), this gives
\(|\delta_1(x_*)|>7/40>1/10>1-s\).
No \(0<q<Q<1-s\) can satisfy (35) there. Thus (39) is an interface theorem for sufficiently small self perturbations, not a bound at the physical point or on its complete \(24N^2\) jet.

## Exact charge-width constraint

For \(m\ge2\), write the physical self multiplier as
\(M(x)=\sum_{\ell\ge0}x^\ell M_\ell\).
Every character in \(M_\ell\) has highest weight dominated by
\(\kappa_\ell=(\ell,0,\ldots,0,-\ell)\), and the coefficient of this extreme character is

$$
[z^\ell]\left(\frac{1-z}{1-pz}\right)^3
=
\frac{(p-1)p^{\ell-3}}2
\left[
\ell^2(p-1)^2+3\ell(p^2-1)+2(p^2+p+1)
\right],
\qquad \ell\ge1.
\tag{41}
$$

Indeed, reaching the extreme weight uses only the leading physical term
\(\delta_k(x)=3(1-p^k)x^k+O(x^{2k})\), with every transfer in the same root direction. At the stated \(p\), the bracket in (41) has imaginary part
\((\ell-28)(\ell+1)/20\); at the only positive integer exception \(\ell=28\), its real part is \(-2283/40\). Thus the coefficient never vanishes.

Multiplication of any irreducible character of highest weight \(\mu\) by \(M_\ell\) consequently has a nonzero Cartan component \(\mu+\kappa_\ell\). The possible downward drift of the last charge is exactly \(\ell\). An exact operator estimate through physical surplus \(J\) therefore requires a charge corridor widened by \(J\); a corridor of width \(O(N)\) does not contain the complete surplus range \(J=24N^2-mN\) when \(m/N\) tends to a fixed number in \((0,24)\). This is a constraint on exact charge-support reduction. It does not exclude a weighted approximation, cancellation for a particular input, or another representation.

## Scope

The comparison (10) replaces \(p\) by \(|p|\) only after the exact Kostka matrix has been formed. It preserves the determinant-charge projection and all reverse degrees, but it does not preserve the useful complex phase in the rectangle constant. The resulting \(E_s(u)\) can be much larger than the complex rectangle constant.

For the physical self weight
\(F_x=W_{m,p}\exp[-\sum_k\delta_k(x)|\operatorname{Tr}U^k|^2/k]\),
the pure Kostka factorization (2) is replaced by a new signed coefficient matrix. No domination by the matrix in (2), uniform-height full-self version of (5), or estimate at the physical point is proved here. The small-perturbation interface (39) has an additional \(mN\) cost and fails its mode-one condition at that point. The theorem therefore does not remove additional complete physical sectors from the \(24N^2\) reconstruction and does not establish the original entropy proposition.

This derivation is analytical. No numerical experiment, extra certificate, or repeated independent review is used.
