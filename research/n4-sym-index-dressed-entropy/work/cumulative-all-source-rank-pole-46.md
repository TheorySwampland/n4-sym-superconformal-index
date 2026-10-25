# All-source rank pole from a finite boundary trace

Date: 2026-10-25. Batch 46, baseline 91b79cd. The exploration entry was reread in full. This note proves an all-degree pole classification for every retained source multiindex. A Hall–Littlewood multiplicity representation makes each power-sum current local. A thermal Ward identity then replaces a finite word of global currents by a finite operator at the multiplicity boundary. Its exact geometric trace is rational in the rank variable.

For source weight \(L\), the only additional generic poles are simple poles at \(\zeta=t^{-a}u^{-b}\), with \(1\le a,b\le2L\). The same classification applies after the complete bulk normalization in the centered source coordinate. An explicit remaining-contour estimate gives a finite physical-window regrouping, but its loss is quadratic in \(L\) and also contains \(KL\). The resulting guaranteed cutoff is \(O(H)\), not the desired \(O(H/N)\). No improved entropy bound is asserted.

No numerical computation is used. The only external symmetric-function input is the classical vertical Hall–Littlewood Pieri rule, stated for example in [Konvalinka–Lauve, equation (3) and the definition of \(\mathrm{vs}\)](https://users.fmf.uni-lj.si/konvalinka/skewrules.pdf). The operator factorization and pole reduction below are derived explicitly.

## Source and trace

Use independent source parameters \(h_k\) initially:

$$
f_k=t^k+(1-t^k)g_k,
\qquad
g_k=u^k+(1-u^k)h_k.
\tag{1}
$$

Let \(\Psi_g p_k=g_kp_k\), let \(\mathsf D\) be homogeneous degree, and let \(\mathsf L\) be length in the Hall–Littlewood basis. Set

$$
\rho=u^{\mathsf D}\zeta^{\mathsf L},
\qquad
A_0(\zeta)=\operatorname{Tr}\rho
=\frac1{(\zeta u;u)_\infty},
\qquad
\Xi_0(\zeta)=\frac1{(\zeta;t)_\infty(\zeta u;u)_\infty}.
\tag{2}
$$

The complete rank-generating function is

$$
\Xi(\zeta;h)
=\frac1{(\zeta;t)_\infty}
\operatorname{Tr}(\Psi_g\zeta^{\mathsf L}).
\tag{3}
$$

For a finite multiindex \(\alpha=(\alpha_1,\alpha_2,\ldots)\), put

$$
L=\sum_{k\ge1}k\alpha_k,
\qquad
F_\alpha(\zeta;t,u)
=\Xi_0(\zeta)^{-1}[h^\alpha]\Xi(\zeta;h).
\tag{4}
$$

The finite insertion is exactly

$$
[h^\alpha]\Psi_g
=u^{\mathsf D}
\prod_k\frac{(1-u^k)^{\alpha_k}}{\alpha_k!\,u^{k\alpha_k}}
\left(\prod_k p_k^{\alpha_k}\right)
\left(\prod_k\partial_{p_k}^{\alpha_k}\right).
\tag{5}
$$

All traces and cyclic rearrangements below can be read degree by degree. Each coefficient of \(u\) then involves a finite-dimensional space, so no cyclic interchange of an uncontrolled analytic trace is required.

## Multiplicity operator

Work in the \(Q_\lambda=b_\lambda P_\lambda\) basis, with
\(b_\lambda=\prod_{j\ge1}(t;t)_{m_j(\lambda)}\). Identify a basis state with its multiplicities \(m_j\), \(j\ge1\). Introduce operators on site \(j\) by

$$
c_j|m_j\rangle=(1-t^{m_j})|m_j-1\rangle,
\qquad
c_j^\dagger|m_j\rangle=|m_j+1\rangle,
\tag{6}
$$

where \(c_j|0\rangle=0\). Operators at different sites commute, and

$$
c_jc_j^\dagger=t c_j^\dagger c_j+(1-t).
\tag{7}
$$

For the boundary convention put \(c_0=1\). Define

$$
V_j(z)
=\sum_{n\ge0}\frac{z^n(c_{j+1}^\dagger)^n c_j^n}{(t;t)_n},
\qquad j\ge0.
\tag{8}
$$

Multiplication by the elementary generating function has the exact ordered factorization

$$
\boxed{
E(z):=\sum_{r\ge0}e_rz^r
=V_0(z)V_1(z)V_2(z)\cdots.
}
\tag{9}
$$

Operators act from right to left. Thus particles at higher sites are moved before particles from lower sites arrive; a particle is moved at most once in a vertical strip.

Here is the coefficient check. Starting with multiplicities \(m_j\), choose \(k_j\le m_j\) particles to move from \(j\) to \(j+1\), and choose \(k_0\) new particles at site one. The resulting multiplicity is

$$
m'_j=m_j-k_j+k_{j-1}.
\tag{10}
$$

The product in (9) assigns coefficient

$$
\frac1{(t;t)_{k_0}}
\prod_{j\ge1}
\frac{(t;t)_{m_j}}{(t;t)_{m_j-k_j}(t;t)_{k_j}}.
\tag{11}
$$

The vertical Pieri coefficient in the \(P\) basis is
\(\prod_j {m'_j\brack k_{j-1}}_t\). Multiplication by the norm ratio \(b_\mu/b_\lambda\) to pass to the \(Q\) basis gives exactly (11). This proves (9). For any fixed basis vector and fixed coefficient of \(z\), only finitely many factors act nontrivially.

## Locality of every current

The identity

$$
\log E(z)
=\sum_{k\ge1}\frac{(-1)^{k-1}}k p_kz^k
\tag{12}
$$

turns (9) into a local representation of multiplication by \(p_k\).

To make the support statement precise, temporarily mark each nonidentity factor \(V_j-1\) by an independent commuting variable. A term in the logarithm supported on a disconnected set of bonds vanishes: after all other marked variables are set to zero, the product splits into commuting factors on the disjoint components, and its logarithm is the sum of their logarithms. Thus only connected bond sets occur. A coefficient of \(z^k\) uses at most \(k\) nonidentity bonds, because each such bond has positive \(z\)-degree.

Consequently \(p_k\) is a locally finite sum of densities supported on at most \(k\) consecutive bonds. Each density is a polynomial in the local \(c_j,c_j^\dagger\) of total operator length at most \(2k\), with coefficients in
\(\mathbb Q[t,(t;t)_k^{-1}]\). A density away from bond zero preserves particle number \(\mathsf L\). Hence

$$
\boxed{
\zeta^{\mathsf L}p_k\zeta^{-\mathsf L}-p_k
\text{ is supported on sites }1,\ldots,k.
}
\tag{13}
$$

Its scalar coefficients are sums of factors \(\zeta^q-1\), with \(1\le q\le k\).

The stable Hall–Littlewood adjoint satisfies

$$
p_k^\dagger=\frac{k}{1-t^k}\partial_{p_k}.
\tag{14}
$$

In the \(Q\) multiplicity basis the adjoint of \(c_j^\dagger\) is \(c_j\), because the norm of \(Q_\lambda\) is \(b_\lambda\). Thus \(\partial_{p_k}\) has the same locality and operator-length bounds. Its boundary commutator uses \(\zeta^{-q}-1\), \(1\le q\le k\).

## Finite thermal Ward reduction

For an operator \(A\) of nonzero homogeneous degree \(d\), put

$$
C_A=\zeta^{\mathsf L}A\zeta^{-\mathsf L}-A,
\qquad
\mathcal T(B)=A_0(\zeta)^{-1}\operatorname{Tr}(\rho B).
\tag{15}
$$

Since \(\rho A=u^d(A+C_A)\rho\), cyclicity gives the exact identity

$$
\boxed{
\mathcal T(AB)
=\frac{u^d}{1-u^d}
\left\{\mathcal T(BC_A)-\mathcal T([A,B])\right\}.
}
\tag{16}
$$

For \(A=p_k\), the scalar prefactor is \(u^k/(1-u^k)\). For \(A=\partial_{p_k}\), rewrite it as \(-1/(1-u^k)\).

Apply (16) to a word consisting of global power-sum currents followed by a local boundary operator. The term \(BC_A\) replaces the selected global current by a local operator. In the commutator, a commutation with another global current is a scalar Heisenberg contraction, while a commutation with the local operator is again local. If that operator is supported on sites through \(M\), locality above puts the new commutator on sites through \(M+k\).

Every term has strictly fewer global currents. Therefore this is a terminating finite algorithm, not a series of boundary returns. Starting with (5), it leaves only local operators supported on sites

$$
1\le b\le2L,
\tag{17}
$$

with total operator length at most \(4L\).

Eliminate all creation currents \(p_k\) before any remaining annihilation currents. Every original creation current then contributes its factor \(u^k\), including when it disappears in a Heisenberg contraction. Their product is \(u^L\), which cancels the apparent \(u^{-L}\) in (5). All other scalar factors have Taylor expansions in nonnegative powers of \(t,u\), with denominators generated by \((t;t)_L\) and \((u;u)_L\). Explicit powers of \(\zeta\) have exponents between \(-L\) and \(L\).

Normal-order the remaining finite-site operators using (7), which introduces no negative power of \(t\). A monomial with a nonzero net particle change at some site has zero diagonal trace. Each surviving monomial has the form

$$
\prod_{b=1}^{2L}(c_b^\dagger)^{r_b}c_b^{r_b},
\qquad
\sum_b r_b\le2L.
\tag{18}
$$

## Exact rational form and pole theorem

For a single geometric multiplicity with parameter \(a\), the exact normalized trace is

$$
\begin{aligned}
(1-a)\sum_{m\ge0}a^m
\langle m|(c^\dagger)^r c^r|m\rangle
&=(1-a)\sum_{m\ge r}a^m\frac{(t;t)_m}{(t;t)_{m-r}}\\
&=\frac{(t;t)_r a^r}{\prod_{j=1}^{r}(1-at^j)}.
\end{aligned}
\tag{19}
$$

The second equality is the finite-degree Gaussian-binomial generating identity. Setting \(a=\zeta u^b\) and using independence of the multiplicities evaluates every term in (18).

It follows that there is a finite, algorithmically specified expression

$$
\boxed{
F_\alpha(\zeta;t,u)
=\sum_{\nu}c_\nu(t,u)\zeta^{s_\nu}
\prod_{b=1}^{2L}
\frac{(t;t)_{r_{\nu,b}}(\zeta u^b)^{r_{\nu,b}}}
{\prod_{a=1}^{r_{\nu,b}}(1-\zeta t^a u^b)},
}
\tag{20}
$$

where

$$
|s_\nu|\le L,
\qquad
\sum_b r_{\nu,b}\le2L,
\qquad
c_\nu\in\mathbb Q[t,u,(t;t)_L^{-1},(u;u)_L^{-1}].
\tag{21}
$$

For \(L=0\), the expression is one. The coefficients in (20) retain signs; no absolute value has been used.

In particular, the only possible additional poles in \(\zeta\) are

$$
\boxed{
\zeta=t^{-a}u^{-b},
\qquad 1\le a,b\le2L.
}
\tag{22}
$$

Every such divisor is generically simple. A given factor occurs at most once in each term of (20), and taking a finite sum cannot increase its order. The full coefficient \([h^\alpha]\Xi=\Xi_0F_\alpha\) also has the two baseline families \(\zeta=t^{-j}\), \(j\ge0\), and \(\zeta=u^{-j}\), \(j\ge1\). At special fugacities several pole locations may coincide; their combined order is bounded by the number of listed factors at that location.

The apparent pole at \(\zeta=0\) in individual terms of (20) cancels in the complete sum, because the defining trace in (4) is a Taylor series in \(\zeta\). The finite grid is an upper bound; many candidate mixed poles can cancel.

## Bulk-normalized source

The result applies before taking a norm to the full centered source polynomial. Put

$$
z_k=\frac{h_k}{1-h_k},
\qquad
g_k=\frac{u^k+z_k}{1+z_k}.
\tag{23}
$$

For \(a=u^k\) and the power-sum occupation operator \(n_k=p_k\partial_{p_k}\), define

$$
M_j(n_k;a)
=\sum_{r=0}^{j}(-1)^{j-r}\binom jr
\left(\frac{1-a}{a}\right)^r
\frac{p_k^r\partial_{p_k}^r}{r!}.
\tag{24}
$$

This is the coefficient of \(z^j\) in
\((1+z/a)^{n_k}(1+z)^{-n_k-1}\). For a multiindex set \(M_\alpha=\prod_k M_{\alpha_k}\). Its normalized length trace

$$
\widehat F_\alpha(\zeta;t,u)
=A_0(\zeta)^{-1}\operatorname{Tr}(\rho M_\alpha)
\tag{25}
$$

has exactly the form (20)–(21): (24) is a finite combination of words of weighted degree at most \(L\), with the same cancellation of their negative powers of \(u\).

If \(S=(t;t)_\infty(u;u)_\infty\), the fully bulk-normalized rank series is

$$
\sum_{N\ge0}\frac{Z_N}{Z_\infty}\zeta^N
=S\Xi_0(\zeta)
\sum_\alpha z^\alpha\widehat F_\alpha(\zeta;t,u).
\tag{26}
$$

For every nonempty \(\alpha\), \(\widehat F_\alpha(1)=0\). This follows directly by taking the power-sum geometric trace of the generating function defining (24). Thus the baseline pole at \(\zeta=1\) cancels in each centered nonempty coefficient. The Ward reduction can be applied to the entire polynomial (24), retaining this cancellation.

The complete physical substitution is

$$
\boxed{
z_k=\frac{v^k-p^k-q^k+(pq)^k}{1-v^k},
\qquad pq=tuv.
}
\tag{27}
$$

It has one scalar denominator. Each \(z_k\) has physical height at least \(2k\), so a physical window of height \(H\) retains only multiindices with \(L\le H/2\). Equation (20) is an identity for every one of these retained coefficients, not a fixed-order approximation to the full source.

## Grouped shell and explicit coarse remainder

Set \(t=\rho T\), \(u=\rho U\). A mixed pole \(t^{-a}u^{-b}\) has radial level \(a+b\). At each level include both baseline nodes and every mixed node allowed by (22) at that level, omitting factors that cancel if desired. The complete same-level residue is a finite divided difference of the regular remaining factor, exactly as in the [one-insertion construction](cumulative-mixed-rank-pole-45.md). This prescription includes confluent poles and all their required derivatives.

An explicit bound on the remaining radial degree follows from each term of (20). Put \(R=\sum_b r_b\), \(J=\sum_b br_b\), and let \(\mathcal P=\{(a,b):1\le a\le r_b\}\) be its mixed-pole multiset. After all levels through \(K\) have been crossed, invert every mixed factor with \(a+b\le K\). Let \(M\) count those inverted factors and \(W\) be the sum of their levels. Together with the baseline outer product, the explicit prefactor then has

$$
\zeta\text{-power }s+R-(2K+1)-M,
\qquad
\rho\text{-degree }J-K(K+1)-W.
\tag{28}
$$

Low occupations have degree at least \(-K\); high occupations have degree at least \(K+1\). Extracting \(\zeta^N\) therefore gives degree at least

$$
(K+1)(N+K+1)
-(K+1)s
+\sum_{(a,b)\in\mathcal P,\ a+b>K}(b-K-1)
-\sum_{(a,b)\in\mathcal P,\ a+b\le K}a.
\tag{29}
$$

The last two sums are at least \(-\sum_b r_b(r_b+1)/2\). Since \(R\le2L\), this is at least \(-2L^2-L\). Coefficients \(c_\nu\) and \((t;t)_{r_b}\) have no negative radial degree. Thus, after multiplying by a source monomial of scalar degree at least \(L\), the complete remaining-contour term obeys

$$
\boxed{
\operatorname{ord}_\rho\mathrm{Rem}_{K,N,\alpha}
\ge(K+1)(N+K+1)-(K+1)L-2L^2.
}
\tag{30}
$$

The same estimate holds for the centered polynomial (24), whose constituent words have weight at most \(L\). It is deliberately a bound on the complete exact reduction, not an assertion of a linear source deficit.

For a finite physical window write \(D=H/2\), \(d=\lfloor D\rfloor\), and take \(K=2d\). All retained source weights satisfy \(L\le d\). The right side of (30) is then at least

$$
(2d+1)(N+d+1)-2d^2
=(2d+1)N+3d+1>D.
\tag{31}
$$

Consequently the complete physical-window coefficient is given by the finite sum of all retained source multiindices and all their complete rank-pole shells through \(K=2\lfloor H/2\rfloor\); the remaining contour has no coefficient in that window. Rational continuation is performed on each complete finite source coefficient, and all same-level poles are grouped before physical coefficient extraction. The balance relation in (27) preserves height and can be imposed on this finite expression.

## What remains for a sharper cutoff

The classification (20)–(22) is all-degree and finite. It identifies the exact additional collective poles and supplies a terminating construction of their coefficients. Equation (31) also gives a valid complete physical-window expression.

Its guaranteed shell range is still \(O(H)\). To obtain \(O(H/N)\) from this route, one must improve the coherent remainder estimate beyond (30). The two explicit losses are the powers \(\zeta^s\) created by the boundary Ward commutator and the quadratic factorial degree \(\sum_b r_b(r_b+1)/2\). They can cancel in the complete rational coefficient—the first insertion in batch 45 already does better—but the present proof does not give a uniform cancellation theorem for arbitrary retained source weight. A letterwise estimate of (27), or a norm of an individual normal-ordered term of (20), does not establish that missing improvement.
