# Finite wheel source intertwiner

Date: 2026-10-25. Batch 44, starting from `3ee47cb`. At a terminating native parameter, the full finite creation and annihilation operators have an invariant staircase sector that is exactly isomorphic to a finite Macdonald space with both parameters strictly inside the unit circle. This intertwines every complete normal-ordered first-mode source and every commutator on that sector. It does not yet identify the normal principal part of the nearby physical packet with a quotient by this sector.

The [entry](../ENTRY.md) was reread in full. The proof below is algebraic and uses no endpoint scan or numerical computation. The finite paired Pieri formula is the prior input from [the exact paired-transfer calculation](ward-native-critical-paired-transfer-43.md#exact-finite-entry). The wheel-ideal interpretation agrees with Feigin--Jimbo--Miwa--Mukhin, [Theorem 2.4 and equations (2.9)--(2.12)](https://arxiv.org/pdf/math/0209042), including their primitive-root convention when the two resonance integers are not coprime. All identities used here are proved directly.

## Parameter and polynomial

Fix an integer \(a\ge1\), \(0<|p|<1\), and rank \(N\ge1\). Put

\[
t_0=-p^{-a},\qquad R=2a+1,\qquad
t_1=-p^{a+1}=p^Rt_0=p/t_0,
\qquad \delta=(N-1,N-2,\ldots,0).
\tag{1}
\]

Here \((p,t)\) denotes the two native Macdonald parameters, not the thermal fugacity and not the normal variable. The resonance is \(p^{2a}t_0^2=1\), with \(p^at_0=-1\).

Define the monic symmetric polynomial

\[
E_{a,N}(Z)=
\prod_{1\le i<j\le N}\prod_{\ell=-a}^{a}
(Z_i+p^\ell Z_j),
\qquad d_0=\deg E_{a,N}=R\binom N2.
\tag{2}
\]

Each pair factor is symmetric: replacing its variables by their reverse replaces \(\ell\) by \(-\ell\), while \(\prod_{\ell=-a}^ap^\ell=1\). Its dominant monomial is \(Z_i^R\). Thus the dominant partition of (2) is \(R\delta\), with coefficient one.

Over \(\mathbb C(p)\), the ideal of symmetric polynomials vanishing on every shifted pair diagonal

\[
Z_j=-p^\ell Z_i,\qquad -a\le\ell\le a,
\tag{3}
\]

is exactly \(E_{a,N}\Lambda_N\). Indeed each distinct linear factor in (2) divides any such polynomial; their product divides it, and the quotient remains symmetric. These are precisely the length-two wheel conditions at the parameters (1).

## Complete finite difference operator

Use the finite Macdonald operators

\[
\mathscr D_{N,k}(p,t)
=t^{\binom k2}
\sum_{|I|=k}
\prod_{\substack{i\in I\\j\notin I}}
\frac{tZ_i-Z_j}{Z_i-Z_j}\,T_{p,I},
\quad 0\le k\le N,
\tag{4}
\]

where \(T_{p,I}\) multiplies all \(Z_i\), \(i\in I\), by \(p\). Multiplication by \(E=E_{a,N}\) obeys the exact operator identity

\[
\boxed{\mathscr D_{N,k}(p,t_0)E
=E\mathscr D_{N,k}(p,t_1).}
\tag{5}
\]

To check it, let \(\phi(x,y)=\prod_{\ell=-a}^a(x+p^\ell y)\). Telescoping gives

\[
\frac{\phi(px,y)}{\phi(x,y)}
=p^R\frac{x+p^{-a-1}y}{x+p^ay},
\qquad \phi(px,py)=p^R\phi(x,y).
\tag{6}
\]

For every cross pair in (4), multiplication of the first ratio in (6) by \((t_0x-y)/(x-y)\) gives exactly \((t_1x-y)/(x-y)\). Pairs lying wholly in \(I\) contribute \(p^{R\binom k2}\), converting the prefactor \(t_0^{\binom k2}\) into \(t_1^{\binom k2}\). This proves (5) before summing or taking absolute values.

Consequently the monic Macdonald polynomial factorization is

\[
\boxed{
P_{\mu+R\delta}(Z;p,t_0)
=E_{a,N}(Z)P_\mu(Z;p,t_1)
\quad(\ell(\mu)\le N).
}
\tag{7}
\]

There is no singular choice of the polynomial on the left. To see the relevant spectral simplicity directly, put \(\lambda=\mu+R\delta\) and \(e_i=\lambda_i-a(N-i)\). Then \(e_i-e_{i+1}\ge a+1\). Equality of the full joint spectrum with that of another partition \(\nu\) would give a permutation \(\sigma\) with \(\nu_i=e_{\sigma(i)}+a(N-i)\), and with the required signs \((-1)^{N-i}\). Any adjacent descent of \(\sigma\) would force \(\nu_i-\nu_{i+1}\le-1\). Hence \(\sigma\) is the identity and \(\nu=\lambda\). On each finite degree block an ordinary simple spectral projector is therefore regular near \(t_0\). Its monic eigenvector is regular, and (5), triangularity, and normalization prove (7).

## Complete first-mode source

Let \(M_t=M_{p_1}\) and let \(A_t\) denote its finite Macdonald bilinear adjoint. The exact finite one-box kernel is

\[
F_{p,t}(x,d)=
\frac{(1-p^xt^{d-1})(1-p^{x-1}t^{d+1})}
{(1-p^xt^d)(1-p^{x-1}t^d)}.
\tag{8}
\]

For a legal addition \(\lambda=\nu+\mathbf1_i\), the complete matrix coefficients are

\[
(M_t)_{\lambda\nu}=\prod_{j<i}F_{p,t}(\nu_j-\nu_i,i-j),
\qquad
(A_t)_{\nu\lambda}=\prod_{j>i}F_{p,t}(\nu_i-\nu_j+1,j-i).
\tag{9}
\]

The finite norm correction is already included in the second formula. The elementary identity that controls the entire sector is

\[
\boxed{
F_{p,t_0}(x+Rd,d)=F_{p,t_1}(x,d).
}
\tag{10}
\]

The denominators in (8) coincide after \(t_1=p^Rt_0\). Its two numerator factors are exchanged by \(t_1=p/t_0\). Thus (10) is a rational identity, not an estimate for a selected large edge.

The staircase sector consists of \(\lambda=\mu+R\delta\), or equivalently \(\lambda_i-\lambda_{i+1}\ge R\). Any source transition that would leave it has an adjacent factor

\[
F_{p,t_0}(R,1)=0,
\tag{11}
\]

because \(1-p^{R-1}t_0^2=0\). All the denominators on such one-box edges are nonzero: their powers of \(p\), after substituting \(t_0\), have exponent at least \(a\). For creation this is a lower row whose gap to its predecessor would drop below \(R\); for annihilation it is an upper row whose gap to its successor would drop below \(R\). The bottom-row polynomial boundary is unchanged because \((R\delta)_N=0\).

Equations (9)--(11) therefore define an invariant finite special-fiber block, and multiplication \(U:f\mapsto Ef\) satisfies

\[
\boxed{M_{t_0}U=UM_{t_1},\qquad A_{t_0}U=UA_{t_1}.}
\tag{12}
\]

In (12), the operators at \(t_0\) mean the regular specialized coefficients on this invariant block. In particular,

\[
\boxed{
A_{t_0}^{r}M_{t_0}^{r}U
=UA_{t_1}^{r}M_{t_1}^{r},\qquad
[A_{t_0}^{r},M_{t_0}^{r}]U
=U[A_{t_1}^{r},M_{t_1}^{r}]
\quad(r\ge0).
}
\tag{13}
\]

The same conclusion holds for any finite mixed word in \(A\) and \(M\), or coefficientwise for their coherent generating functions. It retains the full rank \(N\) polynomial boundary. No separate creation/reversal norm is introduced.

If \(\mathsf D\) is polynomial degree and \(v\) is an independent formal thermal fugacity, then

\[
v^{\mathsf D}U=v^{d_0}Uv^{\mathsf D}.
\tag{14}
\]

Hence a formal graded trace of any degree-preserving word on this invariant block is \(v^{d_0}\) times the corresponding full rank-\(N\) trace at \((p,t_1)\). This assertion concerns that special-fiber block and does not replace the actual density weight of the physical packet.

## Weight identity and actual density

Let

\[
\Delta_N(Z;p,t)=\prod_{i\ne j}
\frac{(Z_i/Z_j;p)_\infty}{(tZ_i/Z_j;p)_\infty}.
\]

The complete raw weight has the exact pointwise identity

\[
\boxed{E(Z)E(Z^{-1})\Delta_N(Z;p,t_0)
=\Delta_N(Z;p,t_1).}
\tag{15}
\]

Indeed \(t_1=p^Rt_0\) gives \(\Delta(t_1)=\Delta(t_0)\prod_{i\ne j}(t_0Z_i/Z_j;p)_R\), and this finite product is exactly \(E(Z)E(Z^{-1})\). A multiplication bath and an arbitrary finite source can be retained on both sides of this algebraic integrand identity.

The actual finite density is not silently changed to the density at \(t_1\). For its prior normalization

\[
B_{N,\lambda}(p,t)=W_N(p,t)
\prod_{i=1}^N\frac{(t^{N-i+1};p)_{\lambda_i}}
{(pt^{N-i};p)_{\lambda_i}},
\qquad
W_N(p,t)=\frac1{(t;t)_N(t^Np;p)_\infty},
\tag{16}
\]

splitting each finite Pochhammer at \(R(N-i)\) yields the exact wall expression

\[
\boxed{
B_{N,\mu+R\delta}(p,t_0)
=b_{a,N}(p)
\prod_{i=1}^N
\frac{(t_0t_1^{N-i};p)_{\mu_i}}
{(pt_1^{N-i};p)_{\mu_i}},
\qquad
b_{a,N}(p)=\lim_{t\to t_0}B_{N,R\delta}(p,t).
}
\tag{17}
\]

This limit is finite and nonzero. For \(k=N-i\), the numerator of the staircase factor has a simple zero precisely when \(k\) is odd; its denominator has a simple zero precisely when \(k\ge2\) is even. Their net order is one for even \(N\) and zero for odd \(N\). The only zero in the denominator of \(W_N\) occurs for even \(N\), and is simple. These cancel. All the remaining factors in (17) are nonzero: \(t_0t_1^k\) has either negative sign or a strictly positive power of \(p\), and \(pt_1^k\) always has strictly positive modulus exponent. In particular every individual density eigenvalue on this sector is holomorphic at the wall.

Equation (17) retains a diagonal multiplier different from the ordinary density at \(t_1\). It is therefore insufficient to identify the full physical weighted trace with an unweighted thermal trace at the interior parameter.

## Uniform density bound

The prefactor in (17) has a closed form with no unresolved limit:

\[
\boxed{
b_{a,N}(p)
=\frac{(pt_1^{N-1};p)_\infty}
{(p;p)_\infty(t_0;p)_\infty}
=\frac{p^{a(a+1)/2}(pt_1^{N-1};p)_\infty}
{2(-p;p)_a(p^2;p^2)_\infty}.
}
\tag{18}
\]

For the first equality, write every finite Pochhammer in \(B_{N,R\delta}\) as a ratio of infinite products. The factors involving \(t^k\), together with the full \(W_N\), telescope to \(1/(p;p)_\infty\). At the wall the remaining product is
\(\prod_{k=0}^{N-1}(pt_1^k;p)_\infty/(t_0t_1^k;p)_\infty\), which telescopes because \(t_0=p/t_1\). For the second equality, split the finitely many negative exponents in \((-p^{-a};p)_\infty\), and use \((p;p)_\infty(-p;p)_\infty=(p^2;p^2)_\infty\).

Let \(\|\,\cdot\,\|_P\) be the one-variable Laurent Wiener norm after the exact slice substitution (1), with \(0<P<1\). Write \(C_\mu\) for the product in (17) without \(b_{a,N}\), and put \(m_k=\mu_{N-k}\), so \(m_0\le\cdots\le m_{N-1}\). Cancellation along the partition boundary gives

\[
C_\mu
=\frac{(t_0;p)_{m_0}}
{(pt_1^{N-1};p)_{m_{N-1}}}
\prod_{k=0}^{N-2}
(p^{m_k+1}t_1^k;p)_{m_{k+1}-m_k}.
\tag{19}
\]

The positive exponents in the numerator of (19) are all distinct. Those from its \(k\)-th product range over \(j+(a+1)k\), \(m_k<j\le m_{k+1}\), and increase strictly between ranges. The positive exponents from its bottom factor end below the first such range. The only nonpositive exponents are a subset of \(-a,-a+1,\ldots,0\). Consequently

\[
\|C_\mu\|_P
\le
\left(\prod_{j=-a}^{0}(1+P^j)\right)
\frac{(-P;P)_\infty}{(P;P)_\infty}.
\tag{20}
\]

Combining (18) and (20), including the complete density normalization, gives the rank- and endpoint-independent estimate

\[
\boxed{
\sup_{N\ge1,\ \ell(\mu)\le N}
\|B_{N,\mu+R\delta}(p,t_0)\|_P
\le
\mathcal J_a(P):=
\frac{(-P;P)_a}{(P;P)_a}
\frac{(-P;P)_\infty}{(P;P)_\infty^2}.
}
\tag{21}
\]

The powers \(P^{a(a+1)/2}\), and the factor two, cancel exactly between the two estimates. For fixed \(a\) and \(P=e^{-\beta}\),

\[
\log\mathcal J_a(e^{-\beta})
=\frac{5\pi^2}{12\beta}
+O_a(\log\beta^{-1}).
\tag{22}
\]

This uses the elementary product asymptotics
\(\log(P;P)_\infty=-\pi^2/(6\beta)+O(\log\beta^{-1})\) and
\(\log(-P;P)_\infty=\pi^2/(12\beta)+O(\log\beta^{-1})\).
The estimate is for the actual density on this sector, not merely a density ratio. It is a one-variable bound on the terminating slice; it is not the original independent-parameter coefficient norm.

## Special-fiber source bound

Put \(b=a+1\), and define

\[
\mathcal K_a(P)=
\frac{(-P;P^b)_\infty(-P^{2b};P^b)_\infty}
{(P^{b+1};P^b)_\infty(P^b;P^b)_\infty}.
\tag{23}
\]

At \(t_1=-p^b\), every legal factor in (9) has \(x\ge1\). Taking its coefficient norm in (8) gives

\[
\|F_{p,-p^b}(x,d)\|_P
\le
\frac{(1+P^{1+b(d-1)})(1+P^{b(d+1)})}
{(1-P^{1+bd})(1-P^{bd})}.
\tag{24}
\]

The finite products in either direction of (9) contain each distance \(d\) once. Multiplying (24), and extending to all \(d\ge1\), bounds every complete one-box coefficient by \(\mathcal K_a(P)\). There are at most \(N\) possible branches at each step. Thus the full matrix word, with all histories included, satisfies

\[
\|A_{t_1}^rM_{t_1}^r\|_{\ell^1,P}
\le(N\mathcal K_a(P))^{2r}.
\tag{25}
\]

This elementary bound is applied only after the exact whole-word intertwiner (13). It is not an estimate for the critical native edges of the original physical corner.

Define the actual density-weighted block trace at the special fiber by

\[
\mathcal S^{\rm wheel}_{N,r}(v,p)
=\sum_{\ell(\mu)\le N}
v^{|\mu|+d_0}
B_{N,\mu+R\delta}(p,t_0)
(A_{t_1}^rM_{t_1}^r)_{\mu\mu}.
\tag{26}
\]

For \(0<V<1\), the complete trace obeys

\[
\boxed{
\|\mathcal S^{\rm wheel}_{N,r}\|_{V,P}
\le
\mathcal J_a(P)\,
\frac{V^{d_0}}{(V;V)_N}\,
(N\mathcal K_a(P))^{2r}.
}
\tag{27}
\]

All ranks and source orders are allowed, including \(r\) proportional to \(N^2\). The density is paid once. The leading parameter cost in the source factor is

\[
\log\mathcal K_a(e^{-\beta})^2
=\frac{\pi^2}{(a+1)\beta}
+O_a(\log\beta^{-1})
\le\frac{\pi^2}{2\beta}
+O_a(\log\beta^{-1}).
\tag{28}
\]

The factor \(N^{2r}\) in (27) remains explicit. Therefore (27) is not the rank-uniform source estimate needed for the original pressure argument, even within this sector. It also bounds only the operator special fiber; it is not a claim about specializing the full nearby meromorphic trace term by term.

## Explicit quotient source map

The algebraic quotient has a concrete injection into shifted-pair restrictions. For \(0\le\ell\le a\), set

\[
\mathcal R_\ell f
=f(y,-p^\ell y,Z_3,\ldots,Z_N).
\tag{29}
\]

Symmetry identifies the condition at \(-\ell\) with the one at \(\ell\), after changing the pair coordinate. The divisibility argument following (3) therefore proves

\[
\boxed{
\Lambda_N/(E\Lambda_N)
\lhook\joinrel\longrightarrow
\bigoplus_{\ell=0}^{a}
\mathbb C(p)[y,Z_3,\ldots,Z_N]^{S_{N-2}},
\qquad [f]\longmapsto(\mathcal R_\ell f)_\ell.
}
\tag{30}
\]

The analogous statement holds after localizing the product of the coordinates. In this presentation, multiplication by the complete first source mode is exactly

\[
\mathcal R_\ell(p_1f)
=\bigl(p_1[Z_3,\ldots,Z_N]+(1-p^\ell)y\bigr)
\mathcal R_\ell f,
\tag{31}
\]

and multiplication by the inverse mode has factor
\(p_{-1}[Z_3,\ldots,Z_N]+(1-p^{-\ell})y^{-1}\).
Thus every finite polynomial source, and every coherent source coefficient, can be restricted before expansion. The antipodal component \(\ell=0\) loses both pair contributions exactly and retains a rank-\(N-2\) source alphabet. The other components retain the displayed pair terms.

Equation (30) is an injection with compatibility conditions on its image, not a direct-sum decomposition of the quotient. No norm of its inverse is supplied. Nor is the finite annihilation operator on the quotient identified with the ordinary finite adjoint on the \(N-2\) remaining coordinates. The factor \(1-p^\ell\) in (31) can be small at positive real \(p\), but its coefficient norm is \(1+P^\ell\); pointwise smallness is not a coefficient-norm gain.

## Normal continuation limitation

The special-fiber identities (12)--(13) are stronger than a separate edge estimate, but they do not establish a bound for the required nearby normal jets. At \(t=-p^{-a}s\), \(s\ne1\), the ideal \(E\Lambda_N\) need not be invariant. A transition vanishing at \(s=1\) can combine with singular coefficients elsewhere before a complete source word is specialized. Specializing each step in advance would discard that possibility.

Likewise (15) is not a proof that the defining-chamber meromorphic constant term annihilates \(E\Lambda_N\) in every polar coefficient. The [full current proof](macdonald-terminating-highest-current-42.md) explicitly retains continuation and connected contacts; an equality of limiting integrands cannot replace that argument.

One exact connection follows from the prior highest-current theorem. For \(N\ge2\), \(m=\lfloor N/2\rfloor\), and any finite Laurent insertion \(F\), it gives

\[
\boxed{
[h^{-m}]\,\mathcal I_{N,a}[E_{a,N}F]=0,
\qquad
\operatorname{ord}_{h=0}^{\rm pole}
\mathcal I_{N,a}[E_{a,N}F]\le m-1.
}
\tag{32}
\]

Here \(h=1-s^2\) and \(\mathcal I_{N,a}\) is the complete defining-chamber current in that theorem. Indeed its paired alphabet contains at least one antipodal pair, on which the \(\ell=0\) factor in (2) vanishes. The theorem already includes continuation and connected contacts, so this deduction does not exchange a singular limit with a constant term. It is coefficientwise valid for formal sources with finite Laurent coefficients. For \(N=2,3\), the pole is at most simple, so (32) proves full holomorphy of these ideal insertions. For \(N\ge4\), it proves one order of reduction, not full holomorphy.

The direction of a possible stronger annihilation theorem matters. Equation (32) makes the highest polar functional descend to the **quotient** by the wheel ideal; at ranks two and three this is the entire polar functional. The controlled module in (12)--(28) is the **ideal** \(E\Lambda_N\) itself (or its Laurent localization for the insertion convention in (32)). A bound on this ideal would not bound the polar quotient. Its principal part could be entirely concentrated in the quotient. Establishing a regular extension that separates these two parts would be useful, but the quotient would still need its own source bound.

Thus this note gives a finite signed source intertwiner, a uniform complete density estimate, and an explicit source bound on the wheel ideal at the operator special fiber. It proves neither the required whole-current coefficient norm below \(\pi^2\) nor the entropy assertion. The terminating specialization also does not control independent coefficients away from that slice.
