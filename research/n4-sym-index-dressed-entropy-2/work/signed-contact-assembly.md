# Signed contact assembly with controlled endpoint mass

Date: 2026-10-28. Status: complete original-coefficient and Gaussian error bounds for a selected, fully assembled scalar-string sector. The entry and current report were reread in full. Two specialists developed the support and endpoint estimates; no independent review or numerical study was performed.

## Result and source

The exact scalar contour-crossing formula already exists in the pinned old unit. It retains all cut terms, center integrals, source interactions, signs, and the original SU factor. This note uses that identity, rather than claiming a new residue representation.

The new transfer controls a selected complete crossing sector after restoration to the **original scalar coefficient chamber**, including its negative Laurent support and complete four-charge Gaussian tail. Let \(\lambda\vdash N\) be a scalar-string partition and define its endpoint mass

\[
\mathfrak c(\lambda)
=\sum_{a,b}\min(\ell_a,\ell_b)
=\sum_{j\ge1}(\lambda'_j)^2,
\qquad \lambda=(\ell_1,\ldots,\ell_k).
\tag{1}
\]

For any selection of complete partitions with
\(\max\mathfrak c(\lambda)/N^2\le\delta+o(1)\), the restored array has original local upper rate

\[
s_+^{\rm sel}(\alpha)
\le\max\left\{0,
\inf_{0<t<1}\bigl[-d(\alpha)\log t+2\delta G(t)\bigr]
\right\},
\tag{2}
\]

where \(d(\alpha)=\alpha_2+\alpha_3+\alpha_4\) and

\[
G(t)=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2}.
\tag{3}
\]

The complete Gaussian upper pressure, at strength \(\kappa>0\), is at most

\[
\max\left\{0,
\inf_{0<t<1}\left[
-d(\alpha)\log t+\frac{3(\log t)^2}{4\kappa}
+2\delta G(t)\right]\right\}.
\tag{4}
\]

At \(\alpha_*=(5,3,3,0)\), every selection with \(\delta\le1/16\) therefore has

\[
s_+^{\rm sel}(\alpha_*)<\frac{451}{80},
\qquad
g_{\kappa}^{\rm sel,+}(\alpha_*)<\frac{1201}{200}
\quad(\kappa\ge1),
\tag{5}
\]

both below \(\pi\sqrt{15}/2\). This includes the complete family of partitions containing a string of length at least \(3N/4\), with all remaining spectator strings and their interactions retained. If \(\max\mathfrak c=o(N^2)\), both added-one upper pressures are zero.

The imported inputs are the [global scalar-string continuation](../../n4-sym-index-dressed-entropy/work/scalar-chain-continuation.md), the [marked determinant norm](../../n4-sym-index-dressed-entropy/work/scalar-crossing-current-coefficient-norm-52.md), and the endpoint identities and source majorant in [the complete few-center theorem](../../n4-sym-index-dressed-entropy/work/scalar-full-source-collective-closure-60.md), all at their recorded evidence status. The latter already proves sublinear-center closure for the scalar-normalized numerator. The new ingredients here are a sharp correlated lower Laurent-support bound, its full interior weighted-norm restoration, and the resulting explicit endpoint-mass and large-block bounds for original coefficients.

## Exact completed sector

Use the physical variables \((x,u,v,p)\), with \(q=xuv/p\), and write

\[
g=(1-x)h,
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]

The transverse grading is
\(D(x^a u^b v^c p^d)=b+c+d\). Every monomial of \(h\) has positive transverse degree and nonnegative scalar degree after imposing the physical relation.

For a string partition \(\lambda=(\ell_1,\ldots,\ell_k)\), let

\[
S_L(x)=1+x+\cdots+x^{L-1},
\quad P^+=\sum_a z_aS_{\ell_a}(x),
\quad P^-=\sum_a z_a^{-1}S_{\ell_a}(x^{-1}),
\]
\[
\mathcal A_\lambda
=\operatorname{PE}\left[h(1-x)(P^+P^--1)\right],
\qquad
K^\lambda_{ab}=\frac1{1-x^{\ell_a}z_a/z_b}.
\tag{6}
\]

Every Adams substitution acts on the same original variables and centers. In particular, the full regular source and its single original SU subtraction are inside \(\mathcal A_\lambda\).

Put \(E_N=N(N-1)/2\), and let \(m_j(\lambda)\) be the multiplicity of the part \(j\). The exact normalized crossing term is

\[
\mathscr J_{N,\lambda}
=\frac{(-1)^{N-k}}{\prod_jm_j(\lambda)!}
(x;x)_Nx^{-E_N}
\operatorname{CT}^{\rm out}_z
\left[\det K^\lambda\,\mathcal A_\lambda\right].
\tag{7}
\]

The exterior constant term is the actual common-circle integral for \(|x|>1\), continued coefficientwise in the transverse grading. Each fixed transverse coefficient of (7) is a finite Laurent polynomial in \(x\). The imported global identity is

\[
\mathscr P_N:=D_N(x)\mathcal I_N
=\sum_{\lambda\vdash N}\mathscr J_{N,\lambda},
\qquad
D_N(x)=\prod_{j=2}^{N}(1-x^j).
\tag{8}
\]

It includes the all-singleton exterior term and every contracted open string. No maximal residue or selected center saddle replaces this assembly.

For a rank-dependent selection \(\mathcal S_N\) of complete partitions, define

\[
\mathscr P_{N,\mathcal S}
=\sum_{\lambda\in\mathcal S_N}\mathscr J_{N,\lambda},
\qquad
\mathcal C_{N,\mathcal S}
=D_N(x)^{-1}\mathscr P_{N,\mathcal S},
\tag{9}
\]

where \(D_N^{-1}\) is expanded at \(x=0\) in the original chamber. The support theorem below makes this product coefficientwise well defined. Selected terms can have negative scalar powers and are not separate physical gauge theories. Summing (9) over all partitions recovers the original physical coefficient array exactly.

## Endpoint source norm

Both orientations of a string interaction telescope:

\[
D_{A,B}(x):=(1-x)S_A(x)S_B(x^{-1}),
\qquad
\|D_{A,B}\|_1=2\min(A,B),
\tag{10}
\]

and its scalar support is contained in \([1-B,A]\). Thus the complete endpoint character, including the SU correction, has coefficient norm at most

\[
Q_\lambda=2\mathfrak c(\lambda)+2.
\tag{11}
\]

At scalar coefficient radius one, retain every original scalar, transverse, and center Fourier coefficient in the Wiener norm. The positive majorant

\[
\overline h(t)=\frac{4t+2t^2}{(1-t)^2}
=\sum_{j\ge1}(6j-2)t^j
\]

then gives the inherited full-source estimate

\[
\|\mathcal A_\lambda\|_{1,t}
\le\exp\bigl[Q_\lambda G(t)\bigr].
\tag{12}
\]

This estimate is applied to the complete source before the marked determinant operator. It does not invert the physical zero-mark projection.

The imported determinant norm says that each composition, after its complete center constant term and its \(1/k!\) weight, costs at most \(N!\) in this norm. There are \(2^{N-1}\) ordered compositions. Consequently, with

\[
C_N=\max_{\lambda\in\mathcal S_N}\mathfrak c(\lambda),
\qquad B_N=2^{N-1}N!,
\]

the actual selected signed numerator obeys

\[
\boxed{
\|\mathscr P_{N,\mathcal S}\|_{1,t}
\le B_N\exp\bigl[(2C_N+2)G(t)\bigr].}
\tag{13}
\]

An empty selection gives the zero array. Formula (13) also applies to any further subfamily with its actual signs and multiplicities. No comparison with a positive or independently projected spectator model is used.

## Sharp correlated scalar support

The separate bounds on source scalar degree and determinant transport can be combined more sharply by retaining their common endpoint marks. For every fixed transverse degree \(D\), every selected normalized term has

\[
\boxed{
\operatorname{val}_x[\mathscr J_{N,\lambda}]_D
\ge-E_N-(N-1)D.}
\tag{14}
\]

Here \([\cdot]_D\) retains the whole original transverse homogeneous component. The statement holds before summing partitions; cancellations can only improve the lower support.

To prove it, expand the exact source into monomial products before grouping. An endpoint factor with center mark \((z_a/z_b)^m\) has scalar exponent at least \(m(1-\ell_b)\), by (10), and transverse degree at least \(m\). Let \(p_a,q_a\) be the total outgoing and incoming mark masses. Then

\[
M=\sum_a p_a=\sum_a q_a\le D,
\qquad \nu_a=p_a-q_a,
\qquad
s\ge M-\sum_a\ell_aq_a,
\tag{15}
\]

where \(s\) is the scalar exponent of the source monomial. The physical letter \(h\) has no negative scalar powers. The no-mark SU correction \(-(1-x)\) also has nonnegative scalar degree, so it does not weaken (15).

For a compatible determinant permutation \(\pi\), its exact marked formula is

\[
x^s z^\nu\longmapsto
x^{s-E_N-H_{\lambda,\pi}(\nu)}Q_\mu(x),
\quad
H_{\lambda,\pi}=\sum_a\ell_a\eta_a,
\tag{16}
\]

where \(\eta_a-\eta_{\pi^{-1}(a)}=\nu_a\), the minimum height on each cycle is zero, and \(Q_\mu\) is a polynomial supported on \([0,E_N]\). Incompatible cycle charges give zero.

For a cycle \(c\), put \(D_c=\sum_{a\in c}\nu_a^-\). Its normalized heights satisfy \(0\le\eta_a\le D_c\), and \(\eta_a\le D_c-\nu_a^-\) whenever \(\nu_a<0\). Hence, writing \(D_\nu=\sum_a\nu_a^-\),

\[
H_{\lambda,\pi}
\le ND_\nu-\sum_a\ell_a\nu_a^-.
\]

Since \(q_a-\nu_a^-=\min(p_a,q_a)\) and
\(\sum_a\min(p_a,q_a)=M-D_\nu\),

\[
H_{\lambda,\pi}+\sum_a\ell_aq_a\le NM.
\]

Combining with (15) gives
\(s-H_{\lambda,\pi}\ge-(N-1)M\ge-(N-1)D\), which proves (14) through (16).

The endpoint is attained. On the original two-scalar coefficient face, \(h=u\). For one length-\(N\) string, the endpoint character \(D_{N,N}-(1-x)\) has the unique lowest monomial \(x^{1-N}\), with coefficient one. Its plethystic exponential at \(u^D\) therefore has unique lowest scalar power \(x^{-(N-1)D}\). The normalized one-center determinant is \(x^{-E_N}Q_{(N)}(x)\), with \(Q_{(N)}=(x;x)_{N-1}\) and constant term one. Including the continuation sign gives coefficient \((-1)^{N-1}\) at
\(x^{-E_N-(N-1)D}u^D\).

## Complete restoration to the interior norm

For a Laurent coefficient array, write

\[
\|F\|_{r,t}
=\sum_{a\in\mathbb Z^4}|[X^a]F|\,
r^{a_1}t^{a_2+a_3+a_4}.
\tag{17}
\]

Fix \(\tau>0\), \(0<t<1\), and put

\[
r_N=e^{-\tau/N^2},
\qquad t_N'=t\,r_N^{-(N-1)}.
\tag{18}
\]

For all sufficiently large ranks, \(t_N'<1\). The support theorem gives, degree by degree,

\[
\|[\mathscr P_{N,\mathcal S}]_D\|_{r_N}
\le r_N^{-E_N-(N-1)D}
\|[\mathscr P_{N,\mathcal S}]_D\|_1.
\]

Sum over every \(D\ge0\) and apply (13) at \(t_N'\). The positive scalar series \(D_N^{-1}\) has coefficient norm exactly \(D_N(r_N)^{-1}\), so

\[
\boxed{
\|\mathcal C_{N,\mathcal S}\|_{r_N,t}
\le
\frac{r_N^{-E_N}B_N}{D_N(r_N)}
\exp\bigl[(2C_N+2)G(t_N')\bigr].}
\tag{19}
\]

This is a norm of the **entire restored coefficient array**. Neither its negative scalar tail nor its positive scalar tail has been truncated. It proves normal convergence on this interior torus and justifies the coefficientwise product in (9).

The prefactor has logarithm \(O_\tau(N\log(N+1))\). For example,

\[
1-e^{-\tau j/N^2}\ge\frac{\tau j}{N^2+\tau j},
\qquad 2\le j\le N,
\]

gives that estimate for \(D_N(r_N)^{-1}\). Also \(t_N'\to t\), and \(G\) is continuous at every strict \(t\). Thus if \(C_N/N^2\le\delta+o(1)\),

\[
\limsup_N N^{-2}
\log\|\mathcal C_{N,\mathcal S}\|_{r_N,t}
\le2\delta G(t).
\tag{20}
\]

All limits here use the full integer rank sequence. This restoration uses the signed, already center-projected numerator. It does not move an inverse endpoint factor through a zero-mark projection.

## Original window and complete Gaussian norm

Each coefficient obeys

\[
|[X^a]\mathcal C_{N,\mathcal S}|
\le\|\mathcal C_{N,\mathcal S}\|_{r_N,t}
\exp\left[\frac\tau{N^2}a_1+\ell(a_2+a_3+a_4)\right],
\qquad \ell=-\log t.
\tag{21}
\]

A fixed original window has only polynomially many lattice points. Applying (20)–(21) before the rank and shrinking-window limits proves (2), including the add-one convention.

For the complete localized norm

\[
\mathfrak N_{N,\kappa,\alpha}(c)
=\left(\sum_{a\in\mathbb Z^4}|c(a)|^2
e^{-2\kappa|a-N^2\alpha|_2^2/N^2}\right)^{1/2},
\]

complete the square using
\(\lambda_N=(\tau/N^2,\ell,\ell,\ell)\). Equation (21) gives

\[
\mathfrak N_{N,\kappa,\alpha}(c)
\le\|\mathcal C_{N,\mathcal S}\|_{r_N,t}
\exp\left[N^2\lambda_N\cdot\alpha
+\frac{N^2|\lambda_N|_2^2}{4\kappa}\right]
\left(1+\sqrt{\frac{\pi N^2}{2\kappa}}\right)^2.
\tag{22}
\]

The sum has been enlarged to the full lattice. Thus (22) controls every charge, including the nonphysical negative scalar powers in a selected term, and proves (4). No support-cone assumption on the selected array is needed.

For bounded \(d(\alpha)\), these bounds tend to zero with \(\delta\downarrow0\). Indeed,

\[
G(e^{-\eta})\le\frac{6\zeta(3)}{\eta^2},
\]

so the local cap is \(O_\alpha(\delta^{1/3})\), and the Gaussian cap at fixed positive \(\kappa\) has the same limit. In particular, endpoint mass \(o(N^2)\) has zero added-one upper pressure.

## Explicit macroscopic block

At \(t=1/2\), the first two terms of (3) are exactly \(10\) and \(1\). For \(m\ge3\),

\[
\frac{4s+2s^2}{(1-s)^2}
\le\frac{272}{49}s\quad(0\le s\le1/8),
\qquad
\sum_{m\ge3}\frac{2^{-m}}m\le\frac1{12}.
\]

Therefore

\[
G(1/2)\le11+\frac{68}{147}<\frac{23}{2}.
\tag{23}
\]

For \(\delta=1/16\), (2) and (4) give

\[
s_+^{\rm sel}(\alpha_*)
\le6\log2+\frac18G(1/2)
<6\log2+\frac{23}{16}<\frac{451}{80},
\tag{24}
\]
\[
g_\kappa^{\rm sel,+}(\alpha_*)
<6\log2+\frac{23}{16}
+\frac{3(\log2)^2}{4\kappa}
<\frac{1201}{200}\quad(\kappa\ge1).
\tag{25}
\]

The rational bounds use \(\log2<7/10\). The gravitational value exceeds
\(\tfrac12(157/50)(387/100)=60759/10000>1201/200\), so both gaps are strict without a numerical optimization.

If one string has length \(N-R\), with \(R\le N/2\), then all its spectator interactions remain in the exact estimate

\[
\mathfrak c(\lambda)
\le(N-R)+2R+R^2
=N+R+R^2.
\tag{26}
\]

The spectator endpoint mass is at most \(R^2\); equality is attained when the spectators are all singletons. Thus every composition containing a string of length at least \(3N/4\) has

\[
\mathfrak c(\lambda)\le\frac{N^2}{16}+\frac{5N}{4},
\]

and its complete signed family satisfies (24)–(25). One may, for example, take the larger selection
\(\mathcal S_N=\{\lambda:\mathfrak c(\lambda)\le N^2/16+2N\}\). It includes the whole large-block family, rather than one isolated residue or a product of independent block and spectator estimates.

More generally, a block leaving \(R/N\to\gamma\) spectators has an upper rate \(O_\alpha(\gamma^{2/3})\) as \(\gamma\downarrow0\), by (26) and the optimized version of (2). The remaining source can have extensive insertion order; no source-order truncation is used.

## Decision equivalence and scope

Define the exact complementary array

\[
\mathcal R_{N,\mathcal S}
=\mathcal I_N-\mathcal C_{N,\mathcal S}.
\]

For the selection just described, the two triangle inequalities give the clipped original-rate identities

\[
\max\{451/80,s_\pm(\alpha_*)\}
=\max\{451/80,s_\pm^{\mathcal R}(\alpha_*)\}.
\tag{27}
\]

The analogous Gaussian comparison holds above the error ceiling \(1201/200\) for \(\kappa\ge1\). Therefore the benchmark entropy assertion is equivalent to the corresponding assertion for this complementary complete crossing array. This is an actual error-controlled deletion from the original coefficient problem.

The unresolved family has extensive endpoint mass. A single long string accompanied by sufficiently many short strings can remain there. Also, the number of centers in the completed exterior current is not the number of components in a chosen microscopic contact graph. No identification of the orbit-cluster boxes from [contact-action.md](contact-action.md) with the removable sector has been proved. Their signed cancellation is consequently still an open part of the problem.

This is an independent exact array reduction. The stronger entire Wiener norm in (19) also bounds arbitrary four-phase restrictions on its same physical torus: absolute convergence bounds the selected function pointwise before the phase restriction. It does not transport a hard mask on the original gauge variables through the crossing identity.

The imported identity admits every symmetric Laurent polynomial insertion and is coefficientwise in independent source markers. Thus the bounded Bernstein gauge filter and the source-order/pair-degree selections in [the common assembly](phase-shape-assembly.md) are compatible. Direct exponential majorization in the joint marker norm retains the endpoint allowance \(2\mathfrak c(\lambda)+2\), including the separately marked SU factor. A filter of degree \(M=O(N^2)\) has the stated subquadratic Wiener cost, and the support argument extends to \(-E_N-(N-1)(D+M)\); its extra interior restoration cost is \(\exp[O(N)]\). The common assembly gives the full overlap construction. No original hard gauge cut is inferred from this compatibility.

The complete open-string identity and the older few-center numerator bound are imported inputs. The new result controls the original coefficient and Gaussian array after its exact scalar restoration, with a sharp support theorem and a fixed macroscopic block fraction. It supplies no lower bound for the complementary signed assembly and does not prove or refute the universal entropy equality.
