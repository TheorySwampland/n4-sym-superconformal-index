# Full source operator and continuation obstruction

Date: 2026-10-27. Batch 56, from cedfce7. The full physical source has an exact diagonal occupation operator on every homogeneous symmetric-function space, including its complete normal dependence. Its coefficient norm admits an explicit entropy bound through the original source degree and \(O(N)\) normal jets. That bound has unavoidable quadratic pressure when the homogeneous degree and source degree are quadratic.

The second result concerns the actual completed row sector: its physical positive-nome coefficients are missed by every finite cutoff of input row size, even in the source-free leading row layer. A quadratic physical nome window therefore does not justify truncating the Schur-Q or symmetric-function degree before continuation. This obstruction identifies a required completion step rather than a physical entropy lower bound.

The companion [Schur-Q source analysis](macdonald-schur-q-source-operator-56.md) proves that the full wall source is not a neutral-fermion Gaussian operator and gives a first-source-degree Pfaffian witness. Together, the two notes give a concrete signed operator formulation and distinguish its finite-degree bound from the still-open continued trace.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. This is an analytic deduction, with no numerical scan, old rerun, or independent review.

## Exact full-source factor

Use \(\mathsf p_n\) for abstract power-sum generators and \(p\) for the physical nome. Keep the physical normal coordinate

\[
x=-s=-\sqrt{1-h},\qquad h=1-s^2.
\tag{1}
\]

After the legal finite fermion-numerator inversion, the full single-letter function is

\[
\widetilde f_n=x^n+(1-x^n)g_n,
\qquad
g_n=\frac{-p^{-n}+z^n+(pz)^n-(xz)^n}{1-(xz)^n}.
\tag{2}
\]

This is the retained full-source letter from the [complete row carrier](macdonald-complete-row-transition-block-54.md). Its source-free value is \(g_n^{(0)}=-p^{-n}\). The exact relative factor is

\[
\boxed{
g_n=-p^{-n}r_n,\qquad
r_n(x,p,z)
=1-\frac{(p^n-x^n)(1+p^n)z^n}{1-x^nz^n}.
}
\tag{3}
\]

In particular,

\[
r_n
=1-(1+p^n)\sum_{k\ge1}
\bigl(p^nx^{n(k-1)}-x^{nk}\bigr)z^{nk}.
\tag{4}
\]

Every coefficient of source degree \(d>0\) in a single factor has at most four signed monomials, nome degree between zero and \(2d\), and \(x\)-degree between zero and \(d\). These bounds remain true for the total degree after products are formed. The source degree remains the original \(z\)-degree.

On the symmetric-function ring
\(\Lambda=\mathbb C[\mathsf p_1,\mathsf p_2,\ldots]\), define

\[
E=\sum_{n\ge1}n\mathsf p_n\partial_{\mathsf p_n},
\qquad
N_n=\mathsf p_n\partial_{\mathsf p_n},
\qquad
\omega(\mathsf p_n)=(-1)^{n-1}\mathsf p_n.
\tag{5}
\]

Then the complete plethystic operator factors exactly as

\[
\boxed{
\Psi_g=(-p^{-1})^E\omega\,\mathcal R_{x,p,z},
\qquad
\mathcal R_{x,p,z}
=\exp\!\left(\sum_{n\ge1}\log r_n\,N_n\right).
}
\tag{6}
\]

All factors commute and preserve homogeneous degree. The logarithms are formal in \(z\), since \(r_n=1+O(z^n)\). At \(x=-1\), the odd-power-sum subalgebra is preserved and \(\omega\) is the identity there, giving the exact wall operator in the companion note. Formula (6) also retains all even modes and the full dependence on \(h\).

For a partition \(\rho\), write \(m_n=m_n(\rho)\) and \(|\rho|=\sum_nnm_n\). The eigenvalue of the relative source operator is

\[
\mathcal R_{x,p,z}\mathsf p_\rho
=R_\rho(x,p,z)\mathsf p_\rho,
\qquad
R_\rho=\prod_{n\ge1}r_n^{m_n}.
\tag{7}
\]

For every source coefficient \(z^d\), the polynomial \(R_\rho\) has nome degree at most \(2d\) and \(x\)-degree at most \(d\), regardless of \(|\rho|\).

## A homogeneous coefficient norm

Let \(\Lambda_K\) be the homogeneous component of degree \(K\), with the ordinary positive Hall inner product

\[
\langle\mathsf p_\rho,\mathsf p_\sigma\rangle
=\delta_{\rho\sigma}z_\rho.
\tag{8}
\]

Every coefficient operator of \(\mathcal R\) is diagonal in this orthogonal basis. The same argument works on the odd subspace \(\Gamma_K\) with its spin Hall normalization, since rescaling an orthogonal diagonal basis does not change the operator norm.

For \(K,D\ge1\) and \(J\ge0\), define

\[
\mathfrak W_{K,D,J}
=\sum_{d=0}^{D}\sum_{a=0}^{2d}\sum_{j=0}^{J}
\left\|
[p^az^dh^j]\mathcal R_{-\sqrt{1-h},p,z}
\big|_{\Lambda_K}
\right\|_{\rm op}.
\tag{9}
\]

The complete source operator satisfies

\[
\boxed{
\begin{aligned}
\log\mathfrak W_{K,D,J}
\le{}&
K\log\!\left(1+\frac DK\right)
+D\log\!\left(1+\frac{4K}{D}\right)\\
&+J\log(1+D+J)
+\log\bigl((2D+1)(J+1)\bigr).
\end{aligned}
}
\tag{10}
\]

If \(K=0\) or \(D=0\), the norm is one. Restricting (9) to \(\Gamma_K\) preserves the bound.

To prove (10), sum the absolute nome and \(x\) coefficients in (4). The scalar coefficient majorant is

\[
B(z^n)=1+\frac{4z^n}{1-z^n},
\qquad
B(z)=\frac{1+3z}{1-z}.
\tag{11}
\]

Coefficientwise, \(B(z^n)\preceq B(z)\), and \(\sum_nm_n\le K\). Hence every eigenvalue \(R_\rho\), after summing absolute nome and \(x\) coefficients, is majorized by \(B(z)^K\). Taking the largest diagonal coefficient separately at each nome degree loses at most the factor \(2D+1\).

A monomial \(x^b=(-1)^b(1-h)^{b/2}\) occurring at source degree at most \(D\) has \(0\le b\le D\). Thus

\[
\left|[h^j]x^b\right|
=\left|\binom{b/2}{j}\right|
\le(1+D+j)^j.
\tag{12}
\]

Summing \(j\le J\) costs at most
\((J+1)(1+D+J)^J\). Finally, for \(0<r<1\),

\[
\sum_{d=0}^{D}[z^d]B(z)^K
\le r^{-D}B(r)^K.
\tag{13}
\]

Choose \(r=D/(4K+D)\). Then \(B(r)=1+D/K\), which gives (10).

For \(K,D\le LN^2\) and \(J\le LN\), the right side is \(O_L(N^2+N\log N)\). More precisely, the source contribution has entropy form

\[
O\!\left(
K\log(1+D/K)+D\log(1+K/D)
\right).
\tag{14}
\]

It is \(o(N^2)\) when \(K=o(N^2)\) and \(D=O(N^2)\). This is a statement about the homogeneous source operator, before the rank restriction and physical continuation.

## Sharp quadratic pressure before the trace

The quadratic scale in (10) cannot in general be replaced by \(O(N\log N)\). At the wall,

\[
r_1(-1,p,z)
=\frac{1-2pz-p^2z}{1+z}.
\tag{15}
\]

On the actual vector \(\mathsf p_1^K\in\Gamma_K\), the relative source eigenvalue is \(r_1^K\). For \(0\le D\le K\), its extreme nome coefficient is exactly

\[
\boxed{
[p^{2D}z^D]\,r_1(-1,p,z)^K
=(-1)^D\binom KD.
}
\tag{16}
\]

Indeed, nome degree \(2D\) at source degree \(D\) requires choosing the term \(-p^2z\) exactly \(D\) times in the numerator of (15); the denominator must contribute its constant term. Therefore

\[
\mathfrak W_{K,D,0}\ge\binom KD.
\tag{17}
\]

For example, \(K=2D\) with \(D\asymp N^2\) gives logarithmic growth \(K\log2+O(\log K)\). After the geometric factor \((-p^{-1})^E\) in (6), this coefficient has nome degree \(2D-K=0\); multiplying the physical prefactor moves it only by the physical quadratic shift. It lies within quadratic source and nome scales.

This is a lower bound for the abstract source operator on an allowed symmetric-function state. It is not a lower bound for the signed finite-rank trace or for any physical index coefficient. The rank restriction and the sum over all degrees can cancel such growth.

## Exact trace with the original filter

The finite-rank Hall–Littlewood Cauchy identity gives a convenient interface for (6). Define a degree-preserving operator by

\[
\mathcal D_{N,x}P_\lambda(\,\cdot\,;x)
=
\begin{cases}
(x;x)_{N-\ell(\lambda)}^{-1}P_\lambda(\,\cdot\,;x),
&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N.
\end{cases}
\tag{18}
\]

Then the entire unitary carrier, after the finite numerator inversion and before its physical monomial, is the completed trace

\[
\boxed{
\mathfrak T_N(x;g)
=\sum_{K\ge0}
\operatorname{Tr}_{\Lambda_K}
\bigl(\mathcal D_{N,x}\Psi_g\bigr).
}
\tag{19}
\]

Initially (19) is interpreted in the defining expansion chamber, or with an auxiliary degree variable. Its continuation is the prescribed continuation of the complete carrier. It is not defined by truncating \(K\) in a positive-nome window.

For completeness, the Cauchy kernel is
\(\sum_\lambda P_\lambda(U;x)\Psi_gQ_\lambda(U^{-1};x)\).
Finite-rank orthogonality contributes
\([b_\lambda(x)(x;x)_{N-\ell(\lambda)}]^{-1}\).
The factor \(b_\lambda(x)\) in \(Q_\lambda=b_\lambda P_\lambda\) cancels, leaving the diagonal matrix entry of \(\Psi_g\) times the weight in (18). This proves (19).

The original polynomial filter is retained exactly by one auxiliary variable \(u\):

\[
g_n^{(u)}=g_n+\frac{u}{1-x}\,\mathbf1_{n=1}.
\tag{20}
\]

The corresponding Cauchy kernel is multiplied by \(e^{uX_N}\). Thus, for the original polynomial \(f\), the physical currents are

\[
\boxed{
\begin{aligned}
\mathcal I_N^U[f]
&=(-p)^{N^2}
\left.f(\partial_u)\mathfrak T_N(x;g^{(u)})\right|_{u=0},\\
\mathcal I_N^{SU}[f]
&=(-p)^{N^2-1}a_{\rm phys}^{-1}
\exp\!\left(-\sum_{n\ge1}\frac{\delta_n}{n}\right)
\left.f(\partial_u)\mathfrak T_N(x;g^{(u)})\right|_{u=0},
\end{aligned}
}
\tag{21}
\]

where

\[
a_{\rm phys}^{-1}=\frac{(1+s)(p+s)}{p-1},
\qquad
\delta_n
=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}
{1-(xz)^n}.
\tag{22}
\]

The scalar source exponential in (21) implements \(\chi_n^{SU}=\chi_n^U-1\). The full physical scalar is divided out once, and \(x\) remains the physical function (1) of the actual normal coordinate, with all rank dependence retained in (21). No first-mode mark or filter degree has been removed.

All physical scalar-residue weights
\(w_j(q_N)=(q_N/2+1)_{j-1}/(j-1)!\), together with their common nome monomial, act after the normal coefficients in (21) are extracted. Formula (10) does not estimate \(\mathcal D_{N,x}\), the filtered trace, or its continued sum over \(K\). These operations remain in (21).

## A finite degree cutoff misses the actual row coefficient

The need to complete (19) is visible within a sector already evaluated exactly. Let \(N=2m\), and let \(\mathcal Q_N\) be the complete one-row input sector from [batch 54](macdonald-complete-row-transition-block-54.md). At fixed independent \(y\), its first term is

\[
\frac{(1-\theta)y}
{(1-x)(1-y)(x;x)_{N-1}}.
\tag{23}
\]

At \(\theta=x^{-1}\), the terms of output length \(\ell\ge2\) have normal valuation \(\ell-m\). They do not contribute to \(h^{-(m-1)}\). Since

\[
(x;x)_{2m-1}
=2^m(m-1)!\,h^{m-1}(1+O(h)),
\tag{24}
\]

the entire leading row layer is

\[
\boxed{
\lim_{h\to0}h^{m-1}\mathcal Q_{2m}(x,y;x^{-1})
=C_m\frac{y}{1-y},
\qquad
C_m=\frac1{2^m(m-1)!}.
}
\tag{25}
\]

Every fixed row size \(r\ge1\) has the same leading coefficient \(C_m\). The physical substitution \(y=x/p\) gives, after completion,

\[
\boxed{
[h^{-(m-1)}]\mathcal Q_{2m}^{\rm phys}
=-\frac{C_m}{1+p}
=-C_m\sum_{q\ge0}(-1)^q p^q.
}
\tag{26}
\]

In contrast, every finite cutoff of input size gives

\[
C_m\sum_{r=1}^{K}(-1)^r p^{-r},
\tag{27}
\]

whose coefficient of \(p^q\) is zero for every \(q\ge0\). In particular, after multiplying the physical unitary prefactor \((-p)^{N^2}\), the coefficient at nome degree \(N^2\) is nonzero in (26) and zero for every cutoff (27). For \(m\ge2\), this is an actual polar coefficient. It occurs with source degree zero and the identity filter, so no source approximation is responsible for the failure.

This proves that no finite cutoff \(K=K(N,P,D)\), however large, reproduces the indicated coefficient by first taking the finite row sum and then extracting the physical positive-nome series. The infinite input completion and physical coefficient extraction do not commute.

The input-length filtration from [batch 55](macdonald-input-length-polar-filtration-55.md) restricts length, not total size. A surviving short input can have arbitrarily large size, and (25)–(27) show that this distinction is essential to the continued current.

## Remaining assembly

The exact source factor (6), its finite-degree entropy bound (10), and the full trace/filter/scalar interface (21) retain the entire original source and normal variables. The companion Pfaffian obstruction rules out replacing that source factor by one neutral-fermion Gaussian, while (25)–(27) rule out replacing the completed degree trace by a finite degree cutoff inferred from the physical nome window.

A useful next completion must therefore keep the signed infinite input-size sum together with the source occupation operators, or provide a justified resummed trace or sum of Pfaffian contributions. Neither the homogeneous norm nor its quadratic lower bound settles that signed completion. The full short-input mixed-source polar norm and the original entropy assertion remain unresolved.
