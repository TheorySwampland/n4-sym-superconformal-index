# Cycle structure in the Macdonald comparison

This exploration follows the growing-strip estimate in [slab.md](slab.md). The final result is an all-mode finite-rank Macdonald multiplication bound and, consequently, zero absolute four-charge coefficient entropy in a shrinking relative window at every support facet. The proof uses the logarithmic derivative of the elementary Pieri generating operator and a convergent expansion in connected row interactions. This is a new derivation awaiting independent review. The earlier real-parameter comparison and two-mode calculation are retained because they explain the mechanism and distinguish the stronger final estimate from partially resummed observables.

The subsequent [corner estimate](corner-insertion.md) strengthens this result to a rank-independent full coefficient-norm convergence region and exponential convergence to the stable index. The [normalized edge estimate](normalized-pieri.md) sharpens the boundary modulus. The all-mode construction below remains the input to both improvements.

## Real-parameter comparison

Use the notation of [slab.md](slab.md), with \(t=x_1\), \(u=x_2\), \(z=x_3\), and \(v=y\). Fix \(0<T,V<1\), and evaluate \(t=T\), \(v=V\). For a partition \(\lambda=(1^{n_1}2^{n_2}\cdots)\), put

\[
z_\lambda=\prod_{m\geq1}m^{n_m}n_m!,
\qquad
\chi_m=\frac{1-V^m}{1-T^m}.
\]

The stable Macdonald scalar product is positive and diagonal in power sums:

\[
\langle p_\lambda,p_\mu\rangle_{V,T}
=\delta_{\lambda\mu}z_\lambda\prod_m\chi_m^{n_m}.
\]

At these real parameters, every coefficient of \(u\) in the inserted facet integral \(\mathcal L_{N,\lambda}(T,u,V)\) is nonnegative. Indeed, its exact expansion is

\[
\mathcal L_{N,\lambda}
=H_N\sum_{\ell(\nu)\leq N}u^{|\nu|}
\sum_{\ell(\kappa)\leq N}
(a_{\lambda,\nu}^{\kappa})^2
\frac{b_\nu}{b_\kappa}R_{N,\kappa},
\]

and \(H_N,b_\nu,R_{N,\kappa}>0\), while the multiplication coefficients \(a_{\lambda,\nu}^{\kappa}\) are real. The uniform product bounds on \(H_N\) and \(R_{N,\kappa}\) allow the rank cutoffs to be removed after taking this positive comparison.

The stable thermal trace can then be evaluated mode by mode. Multiplication by \(p_m\) has adjoint \(m\chi_m\partial/\partial p_m\), and the degree weight is \(U^{m r}\) on occupation number \(r\). Consequently

\[
\sum_\nu U^{|\nu|}
\sum_\kappa(a_{\lambda,\nu}^{\kappa})^2
\frac{b_\nu}{b_\kappa}
=Z(U)z_\lambda
\prod_{m\geq1}\left(\frac{\chi_m}{1-U^m}\right)^{n_m},
\qquad
Z(U)=\prod_{j\geq1}(1-U^j)^{-1}.
\]

Thus, for every \(0<U<1\), there is a finite rank-independent \(M(T,U,V)\) with

\[
\boxed{\quad
\mathcal L_{N,\lambda}(T,U,V)
\leq M(T,U,V)z_\lambda
\prod_{m\geq1}
\left[\frac{1-V^m}{(1-T^m)(1-U^m)}\right]^{n_m}.
\quad}
\]

This is the desired preservation of cycle multiplicities on the real slice. Its proof uses positivity, rather than bounds on individual Pieri paths. The Macdonald identities used here are those in [Hatsuda, arXiv:2503.03952v1](https://arxiv.org/html/2503.03952v1#S2.SS2), already used in the facet and strip records; the comparison and its consequences below are deductions made here.

## Partially resummed coefficient norm

Define

\[
d_N(b,k;T,V)
=[u^bz^k]\mathcal I_N(T,u,z,V)
=\sum_{a,d}c_N(a,b,k,d)T^aV^d.
\]

For fixed \(b,k\), the sum converges at \(0<T,V<1\). There are no powers \(v^d\) below \(d=-k\), and the remaining sums are controlled by the fixed-order strip theorem. The absolute value of \(d_N\) is taken after summing the first and fourth charge directions.

Put \(L=TU/V\). Then

\[
\boxed{\quad
\sup_{N\geq2}\sum_{b,k\geq0}|d_N(b,k;T,V)|U^bR^k<\infty
\quad\text{if}\quad
0<R<\frac{1-U}{1+U+2L}.
\quad}
\]

To prove this, use the exact transverse perturbation

\[
\delta f
=\frac{z(1-T)(1-u)(1-Tu/V)}{(1-V)(1-Tuz/V)}.
\]

At the \(m\)-th Adams operation, its absolute \((u,z)\)-coefficient norm is bounded by

\[
\eta_m=
\frac{R^m(1-T^m)(1+U^m)(1+L^m)}
{(1-V^m)(1-(LR)^m)}.
\]

The real-parameter insertion bound cancels the plethystic multiplicity factor \(z_\lambda^{-1}\) exactly. The remaining sum is bounded by

\[
M(T,U,V)\prod_{m\geq1}(1-a_m)^{-1},
\qquad
a_m=\frac{R^m(1+U^m)(1+L^m)}
{(1-U^m)(1-(LR)^m)}.
\]

The stated radius condition is precisely \(a_1<1\). It also implies \(R<1\), \(LR<1\), and \(a_m\leq a_1\) for every \(m\). Moreover \(a_m\) decays geometrically, since its numerator is \((1+U^m)(R^m+(LR)^m)\). Hence the product converges. This proves the bound for U(N). The inverse abelian factor has finite absolute \((u,z)\)-coefficient norm at these same radii, so multiplication transfers the bound to SU(N).

For each fixed \(T,V,L_0>0\), this yields a boundary continuity statement for the partially resummed observable:

\[
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\frac1{N^2}\log\left(1+
\sum_{\substack{0\leq b\leq L_0N^2\\0\leq k\leq\epsilon N^2}}
|d_N(b,k;T,V)|\right)=0.
\]

Indeed, the logarithmic rate is at most \(L_0\log U^{-1}+\epsilon\log R^{-1}\). Taking \(1-U\) proportional to \(\epsilon\) and an allowed \(R\) proportional to \(1-U\) gives \(O_{T,V,L_0}(\epsilon\log(1/\epsilon))\). The prefactor is independent of rank and therefore disappears before \(\epsilon\) is sent to zero.

This is not a bound on \(\sum_{a,b,k,d}|c_N(a,b,k,d)|T^aU^bR^kV^d\). Replacing the absolute value of the resummed coefficient by the sum of absolute values would reverse the available inequality.

## Complex-parameter obstruction

For complex \(t,v\), the exact Macdonald expansion remains valid but the terms \((a_{\lambda,\nu}^{\kappa})^2b_\nu/b_\kappa\) cease to be nonnegative. Removing rank cutoffs under an absolute value is therefore unjustified. The stable inner product is bilinear rather than Hermitian; bounded diagonal norm ratios do not supply a bound for a nonnormal change of basis.

This issue is present well inside the parameter disks. For example, at \(t=0.8+0.5i\), \(v=0.8-0.5i\), both moduli are less than one, but

\[
\operatorname{Re}\frac{1-t}{1-v}
=-\frac{21}{29}<0.
\]

The real part of the first Fourier-mode cost of the pure Macdonald measure is then negative. A positive Gaussian comparison of the original Haar integrand cannot be assumed uniformly on the fugacity torus.

The abstract distinction is already visible in two dimensions: the matrices

\[
S_s=\begin{pmatrix}\cosh s&i\sinh s\\-i\sinh s&\cosh s\end{pmatrix}
\]

satisfy \(S_s^{\mathsf T}S_s=1\), while their Hermitian condition numbers grow without bound. Consequently bounded diagonal entries in a complex-orthogonal basis do not bound the operator in a fixed Hermitian norm. This example identifies a missing argument; it does not prove that the required Macdonald estimate fails.

## Complex estimate for the first two modes

For modes one and two, the finite-rank power-sum operator does satisfy a bound proportional to \(N\), including absolute coefficient norms in both Macdonald parameters. This uses cancellation between different Pieri paths before taking norms.

Let \(A=A(T,V)\) and \(B=B(T,V)\) be the elementary Pieri and one-box hook-ratio constants defined in [slab.md](slab.md). For \(\ell(\nu),\ell(\kappa)\leq N\), set

\[
(\mathsf A_m)_{\kappa\nu}
=\big\|[P_\kappa](p_mP_\nu)\big\|_{T,V}.
\]

These are nonnegative matrices on the countable partition basis. Each row and column of \(\mathsf A_1\) has at most \(N\) nonzero entries, bounded by \(A\), so its row and column sums are at most \(AN\).

For \(m=2\), use \(p_2=e_1^2-2e_2\). Write the elementary Pieri pair factor as

\[
F(\delta,d)=
\frac{(1-v^\delta t^{d-1})(1-v^{\delta-1}t^{d+1})}
{(1-v^\delta t^d)(1-v^{\delta-1}t^d)}.
\]

For \(\delta\geq1\), direct subtraction gives

\[
F(\delta,d)-1
=-\frac{(v-t)(1-t)v^{\delta-1}t^{d-1}}
{(1-v^\delta t^d)(1-v^{\delta-1}t^d)}.
\]

Consequently

\[
\|F(\delta,d)-1\|_{T,V}
\leq D V^{\delta-1}T^{d-1},
\qquad
D=\frac{(V+T)(1+T)}{(1-VT)(1-T)}.
\]

Suppose \(\kappa/\nu\) adds one box in each of rows \(i<j\), with \(\delta=\nu_i-\nu_j\geq1\), \(d=j-i\). Let \(E_{ij}\) be the coefficient of this vertical two-strip in \(e_2P_\nu\). Both orders of the one-box additions are allowed. Their factors involving unchanged rows agree with \(E_{ij}\); their only additional mutual factors are \(F(\delta+1,d)\) and \(F(\delta,d)\). Therefore

\[
[P_\kappa](p_2P_\nu)
=E_{ij}\big(F(\delta+1,d)+F(\delta,d)-2\big),
\]

and

\[
\big\|[P_\kappa](p_2P_\nu)\big\|_{T,V}
\leq A^2D(1+V)T^{d-1}.
\]

If \(\delta=0\), validity forces \(j=i+1\), and only the upper-row-first path is allowed. The coefficient is then \(E_{ij}(F(1,1)-2)\), with norm at most \(A^2(D+1)\). Targets adding two boxes to one row have just one \(e_1^2\) path, whose norm is at most \(A^2\).

For a fixed source or a fixed target there are at most \(N\) same-row choices, at most \(N\) adjacent equal-length choices, and

\[
\sum_{i<j}T^{j-i-1}\leq\frac{N}{1-T}
\]

for the remaining choices. Hence every row and column sum of \(\mathsf A_2\) is at most \(C_2N\), where

\[
C_2=A^2\left[2+D+\frac{D(1+V)}{1-T}\right].
\]

The Schur test gives the operator bounds

\[
\boxed{\quad
\|\mathsf A_1\|_{\ell^2\to\ell^2}\leq AN,
\qquad
\|\mathsf A_2\|_{\ell^2\to\ell^2}\leq C_2N.
\quad}
\]

Taking products of these coefficient-majorant matrices, using the hook-ratio bound, and summing the thermal background yields the mixed-insertion estimate

\[
\boxed{\quad
\|\mathcal L_{N,(1^r2^s)}\|_{T,U,V}
\leq HRZ(U)\,
B^{r+2s}(AN)^{2r}(C_2N)^{2s}.
\quad}
\]

In particular, arbitrarily many mode-two insertions are now controlled without a \((2s)!\) loss. This statement concerns the exact facet measure at every Fourier mode; only the inserted partition is restricted to parts one and two.

As a consequence, retain the full facet action but truncate the transverse perturbation in its Adams index to \(m=1,2\). For this explicitly truncated model, the complete four-fugacity absolute coefficient norm is bounded by

\[
M'\exp\!\left[N^2\left(BA^2\widetilde\eta_1
+\frac{B^2C_2^2}{2}\widetilde\eta_2\right)\right],
\]

where \(\widetilde\eta_m\) is the absolute coefficient norm of the \(m\)-th transverse perturbation, now in all fugacities. At fixed tangential radii, \(\widetilde\eta_m=O(R^m)\) as the transverse radius \(R\downarrow0\). The abelian factor only changes the rank-independent prefactor. Thus this truncated model has zero absolute coefficient entropy in the boundary-window limit, by first choosing \(R\) proportional to \(\epsilon\) and then sending the three tangential costs to zero. At this two-mode stage, the omitted Adams modes starting at transverse order three remain uncontrolled. The subsequent all-mode theorem resolves that gap and proves the exact-index statement.

## All-mode operator theorem

For every fixed \(0<T,V<1\), there is a finite \(C=C(T,V)\), independent of rank and partition degree, such that

\[
\boxed{\qquad
\max\left\{
\sup_\nu\sum_\kappa\big\|[P_\kappa](p_mP_\nu)\big\|_{T,V},
\sup_\kappa\sum_\nu\big\|[P_\kappa](p_mP_\nu)\big\|_{T,V}
\right\}\leq NC^m
\qquad(m\geq1).
\qquad}
\]

The sums run over partitions with at most \(N\) rows. This is stronger than an ordinary complex-parameter operator estimate: every matrix entry is bounded in the absolute power-series coefficient norm. The proof below generalizes the separated-row cancellation seen explicitly at \(m=2\).

### Extension of the Pieri operator

Let \(\mathcal W_{T,V}\) be the Banach algebra of power series with norm \(\|\cdot\|_{T,V}\). For matrices indexed by \(\mathbb Z^N\), use the submultiplicative norm

\[
\|M\|_{\mathcal B}
=\max\left\{
\sup_\nu\sum_\kappa\|M_{\kappa\nu}\|_{T,V},
\sup_\kappa\sum_\nu\|M_{\kappa\nu}\|_{T,V}
\right\}.
\]

Extend the pair factor to every integer row gap by

\[
F_*(\delta,d)=
\begin{cases}
F(\delta,d),&\delta\geq1,\\
0,&\delta\leq0,\ d=1,\\
1,&\delta\leq0,\ d>1.
\end{cases}
\]

With \(J=\max(1,D)\), the previous subtraction identity gives

\[
g_*=F_*-1,
\qquad \|g_*(\delta,d)\|_{T,V}\leq b_d:=JT^{d-1}
\quad(\delta\in\mathbb Z,\ d\geq1).
\]

Define a polynomial of bounded operators on the full lattice by

\[
E_*(w)e_\nu
=\sum_{S\subset\{1,\ldots,N\}}w^{|S|}
\left[\prod_{\substack{i<j\\i\notin S,\ j\in S}}
F_*(\nu_i-\nu_j,j-i)\right]e_{\nu+\mathbf1_S}.
\]

The partition chamber \(\nu_1\geq\cdots\geq\nu_N\geq0\) is invariant. An illegal addition has adjacent rows with \(\nu_i=\nu_{i+1}\), \(i\notin S\), \(i+1\in S\); its coefficient is killed by \(F_*(0,1)=0\). For a legal addition, every pair in the product has positive gap, so the coefficient is exactly the elementary Macdonald Pieri coefficient. The restriction of \(E_*(w)\) is therefore multiplication by \(\sum_{r=0}^N e_rw^r\). The full-lattice extension need not have commuting coefficients; commutativity is used only after restriction to the invariant partition chamber.

### Connected row interaction

Expand every factor \(F_*=1+g_*\). A chosen graph has active vertices \(S\), and every edge goes from an inactive upper row \(i\notin S\) to an active lower row \(j\in S\). Each connected component is called a polymer \(\gamma\). Its support is \(V_\gamma\), its nonempty active subset is \(A_\gamma\), and its degree is \(r_\gamma=|A_\gamma|\). A singleton active row is allowed; isolated inactive rows are omitted.

The operator associated with a polymer is

\[
W_\gamma e_\nu
=\left[\prod_{(i,j)\in E_\gamma}
g_*(\nu_i-\nu_j,j-i)\right]e_{\nu+\mathbf1_{A_\gamma}}.
\]

The shift is bijective on \(\mathbb Z^N\), so both its row and column norms are bounded by

\[
\|W_\gamma\|_{\mathcal B}
\leq w_\gamma:=\prod_{(i,j)\in E_\gamma}b_{j-i}.
\]

Operators with disjoint supports commute, because their coefficients and shifts use disjoint coordinates. The graph expansion is consequently the exact identity

\[
E_*(w)=\sum_{\text{pairwise disjoint families }\mathcal C}
\prod_{\gamma\in\mathcal C}w^{r_\gamma}W_\gamma.
\]

For fixed \(N\), the polymer alphabet is finite. Distinct polymers, including different graphs on the same support, are incompatible precisely when their supports intersect; every polymer is incompatible with itself.

### Uniform activity bound

Put

\[
K=\frac{2J}{1-T},\qquad
\delta_0=\frac1{4e(K+1)},\qquad
z_0=\delta_0e^{-1-4K}.
\]

The two-sided sum of edge weights incident to a row is at most \(K\). For each prescribed active set \(A\), the sum of all possible edge weights is at most \(K|A|\). Any connected graph contains a spanning tree; summing its remaining edges with \(1+b\leq e^b\) therefore bounds the connected-graph sum by

\[
e^{K|A|}\sum_{\text{spanning trees }\tau}\prod_{e\in\tau}b_e.
\]

After multiplying by \(z^{|A|}e^{|V|}\), active vertices have weight \(ze^{1+K}\) and inactive vertices weight \(e\). Rooting a tree at a fixed row and dropping the restrictions on row order and repeated labels gives the standard exponential enumeration of unordered children. Thus the active-root and inactive-root tree sums are bounded by the least nonnegative formal solutions

\[
U=ze^{1+K}\exp(KV),\qquad
V=e\exp(KU).
\]

Here the factorial in the exponential accounts for permutations of a vertex's children; relaxing injective row labels can only increase the sum. At \(z=z_0\), the bounds

\[
U\leq\delta_0,
\qquad V\leq e\exp(K\delta_0)<3
\]

are preserved by the rooted-tree recursion, since \(z_0e^{1+K}e^{3K}=\delta_0\). An inactive root must have at least one incident edge, so its singleton contribution \(e\) is subtracted. Consequently, at every site \(i\),

\[
\boxed{\quad
\sum_{\gamma:\ i\in V_\gamma}
z_0^{r_\gamma}w_\gamma e^{|V_\gamma|}
\leq U+V-e
\leq\delta_0+e\big(e^{K\delta_0}-1\big)
<\frac12.
\quad}
\]

For example, \(K\delta_0<1/(4e)\) and \(e^x-1\leq xe^x\) reduce the final inequality to
\((1/e+Ke^{1/(4e)})/[4(K+1)]<1/2\). No rank appears in this estimate.

### Heap cancellation

A heap is an ordered word in polymer labels, modulo exchanges of adjacent labels with disjoint supports. Equivalently, it is the finite partially ordered set generated by the relative order of incompatible pieces. Its minimal pieces form a compatible family. For formal noncommuting letters \(x_\gamma\) with the specified disjoint-support commutations, define the signed clique polynomial

\[
C(x)=\sum_{\mathcal C\text{ compatible}}(-1)^{|\mathcal C|}x_{\mathcal C}.
\]

Its inverse is the sum of all heaps. Indeed, the coefficient of a nonempty heap in the product of the clique polynomial with the heap sum is
\(\sum_{S\subset\min H}(-1)^{|S|}=0\). This proves the inverse identity directly.

Set \(x_\gamma=-w^{r_\gamma}W_\gamma\), so \(C(x)=E_*(w)\). In \(wE_*'(w)E_*(w)^{-1}\), the coefficient multiplying the product of a given heap is

\[
\sum_{\varnothing\ne S\subset\min H}
(-1)^{|S|}\sum_{\gamma\in S}r_\gamma.
\]

It vanishes unless the heap has a unique minimal piece \(\gamma_0\), in which case it is \(-r_{\gamma_0}\). Such heaps are called pyramids. This weighted inclusion-exclusion identity is valid in the noncommutative algebra; it does not apply a scalar logarithm formula to noncommuting operators.

Let \(u_\gamma=z_0^{r_\gamma}w_\gamma\), \(s_\gamma=|V_\gamma|\), and \(p_\gamma=u_\gamma e^{s_\gamma}\). The preceding site bound gives

\[
\sum_{\gamma'\text{ incompatible with }\gamma}p_{\gamma'}
\leq\frac{s_\gamma}{2}.
\]

The following elementary ratio argument controls the pyramid sum. For a subset \(S\) of the finite polymer alphabet, write

\[
Z_S(\zeta)
=\sum_{\mathcal C\subset S\text{ compatible}}
(-1)^{|\mathcal C|}\prod_{\gamma\in\mathcal C}\zeta_\gamma.
\]

If \(|\zeta_\gamma|\leq u_\gamma\), induction on \(|S|\) proves nonvanishing and
\(|Z_{S\setminus\{\gamma\}}/Z_S|\leq e^{p_\gamma}\). To see this, use

\[
Z_S=Z_{S\setminus\{\gamma\}}-
\zeta_\gamma Z_{S\setminus\Gamma(\gamma)},
\]

where \(\Gamma(\gamma)\) is the closed incompatibility neighborhood. Removing its other members one at a time gives

\[
\left|\frac{\zeta_\gamma Z_{S\setminus\Gamma(\gamma)}}
{Z_{S\setminus\{\gamma\}}}\right|
\leq u_\gamma\exp\!\left(\sum_{\gamma'\in\Gamma(\gamma)\setminus\{\gamma\}}p_{\gamma'}\right)
\leq p_\gamma e^{-p_\gamma}
\leq1-e^{-p_\gamma}<1.
\]

The last inequality follows from \(1+p\leq e^p\). It proves the induction step. The same argument with \(2u\) works because the activity criterion has a factor-two margin; hence the relevant scalar series converge absolutely at \(u\).

Applying the heap cancellation identity with a derivative in one scalar activity shows that the total positive weight of pyramids whose unique minimum is \(\gamma\) equals

\[
u_\gamma\frac{\partial}{\partial u_\gamma}[-\log Z(u)]
=u_\gamma\frac{Z_{\mathrm{compatible}(\gamma)}(u)}{Z(u)}
\leq u_\gamma e^{s_\gamma}.
\]

The ratio bound follows by removing all members of \(\Gamma(\gamma)\) and using the same induction. Summing with the root degree therefore yields

\[
\sum_{\text{pyramids }H}r_{\min H}\prod_{\gamma\in H}u_\gamma
\leq\sum_\gamma r_\gamma u_\gamma e^{s_\gamma}
\leq\sum_{i=1}^N\sum_{\gamma:\ i\in V_\gamma}u_\gamma e^{s_\gamma}
\leq\frac N2.
\]

Taking the Banach matrix norm in the operator heap identity is justified by this absolute convergence. On the invariant partition chamber, the elementary generating operators commute and Newton's identity gives

\[
wE_*'(w)E_*(w)^{-1}
\big|_{\mathrm{partition}}
=\sum_{m\geq1}(-1)^{m-1}w^m M_{p_m}.
\]

Restriction can only reduce row and column sums. Consequently

\[
\boxed{\quad
\sum_{m\geq1}z_0^m\|M_{p_m}\|_{\mathcal B}\leq\frac N2,
\qquad
\|M_{p_m}\|_{\mathcal B}\leq NC^m,
\quad C=z_0^{-1}.
\quad}
\]

This completes the all-mode theorem. The heap inverse and polymer ratio method have standard precedents in [Krattenthaler's exposition, Theorem 4.1](https://www.mat.univie.ac.at/~kratt/artikel/heaps.pdf) and [Fernández–Procacci, arXiv:math-ph/0605041](https://arxiv.org/abs/math-ph/0605041); the argument here supplies the identities and estimates used, including the noncommutative weighted derivative. The application to the extended Macdonald Pieri matrix and the explicit constants are deductions made in this exploration.

## Exact four-charge boundary window

For \(\lambda=(1^{n_1}2^{n_2}\cdots)\), put \(h=|\lambda|\) and \(\ell=\ell(\lambda)\). Multiplication of the coefficient-majorant matrices and the Schur test give

\[
\sum_\kappa\|a_{\lambda,\nu}^{\kappa}\|_{T,V}^2
\leq N^{2\ell}C^{2h}.
\]

Using the exact insertion formula, the hook-ratio bound \(\|b_\nu/b_\kappa\|\leq B^h\), and \(\sum_\nu U^{|\nu|}\leq Z(U)\), we obtain

\[
\boxed{\quad
\|\mathcal L_{N,\lambda}\|_{T,U,V}
\leq H R Z(U)\,(BC^2)^hN^{2\ell}.
\quad}
\]

Set \(L=TU/V\) and \(Q=BC^2\). The full four-variable Laurent coefficient norm of the \(m\)-th Adams operation of the transverse perturbation is at most

\[
\widetilde\eta_m(R)
=\frac{R^m(1+T^m)(1+U^m)(1+L^m)}
{(1-V^m)(1-(LR)^m)}.
\]

Expanding the transverse plethystic exponential and retaining its multiplicity denominators gives the exact-index bound

\[
\boxed{\quad
\sum_{k\geq0}R^k\|[z^k]\mathcal I_N^{SU}\|_{T,U,V}
\leq M(T,U,V,R)\exp\!\big[N^2\Phi_{T,U,V}(R)\big],
\quad
\Phi_{T,U,V}(R)=\sum_{m\geq1}\frac{Q^m\widetilde\eta_m(R)}m.
\quad}
\]

Here \(M\) is independent of rank. The factor \(\operatorname{PE}[-f]\) converting U(N) to SU(N) has finite coefficient norm for sufficiently small \(R\) and is absorbed into \(M\). The series for \(\Phi\) converges whenever \(Q\max(R,LR)<1\), and satisfies \(\Phi(R)=O_{T,U,V}(R)\) as \(R\downarrow0\). No positivity in complex Macdonald parameters and no cancellation between distinct four-charge sectors is assumed.

For each fixed \(L_0<\infty\), it follows that

\[
\boxed{\quad
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}\frac1{N^2}
\log\!\left(1+
\sum_{\substack{0\leq a_3\leq\epsilon N^2\\
0\leq a_1,a_2\leq L_0N^2\\
-\epsilon N^2\leq a_4\leq L_0N^2}}
|c_N(a)|\right)=0.
\quad}
\]

Indeed, take \(T=U=V=\rho<1\) and \(0<R<1\). The upper rate is at most

\[
3L_0\log\rho^{-1}
+\epsilon\log R^{-1}+\Phi_{\rho,\rho,\rho}(R).
\]

For fixed \(\rho\), choose \(R\) proportional to \(\epsilon\), sufficiently small to meet the convergence condition. The last two terms tend to zero as \(O_\rho(\epsilon\log(1/\epsilon))\). Then send \(\rho\uparrow1\). Nonnegativity of the logarithm proves equality to zero. The support cone supplies the lower bound \(a_4\geq-a_3\), so the displayed window covers every bounded charge box near this facet. The exact coefficient symmetries transfer the conclusion to all six facets and their intersections.

The explicit constants also give a quantitative, nonoptimal modulus. Set \(\rho=e^{-\beta}\), \(0<\beta\leq1\). Then \(D=O(\beta^{-2})\), \(K=O(\beta^{-3})\), and \(\log C=O(\beta^{-3})\). The hook estimate in [slab.md](slab.md) gives \(\log B=O(\beta^{-1})\), hence \(\log Q=O(\beta^{-3})\). For \(QR\leq1/2\), the displayed Adams bound gives \(\Phi(R)=O(\beta^{-1}QR)\). Choosing \(R=\epsilon\beta/(2Q)\) yields an upper rate

\[
O_{L_0}\!\left(\beta+\epsilon\beta^{-3}
+\epsilon\log\frac1{\epsilon\beta}\right).
\]

Taking \(\beta=\epsilon^{1/4}\) proves that the limsup in rank of the displayed window's logarithmic rate is \(O_{L_0}(\epsilon^{1/4})\) as \(\epsilon\downarrow0\). The rank-independent prefactor is removed before this optimization; no uniform estimate on it as \(\epsilon\downarrow0\) is required.

## Alternative route and obstruction

The general Macdonald Murnaghan–Nakayama identity in [Jing–Liu, arXiv:2310.15730, Corollary 3.4 and equation (3.12)](https://arxiv.org/html/2310.15730v1) expresses the power-sum multiplication coefficient as a derivative of \(Q_{\kappa/\nu}[a-1]\). Its displayed expansion still has cancellations between intermediate strips. Taking absolute values in that expansion does not produce the rank-linear estimate above; the row-interaction proof resolves those cancellations by a different organization.

The quantum Lax representation in [Nazarov–Sklyanin, arXiv:1703.02794, sections 2.4–2.6](https://arxiv.org/html/1703.02794v1) also gives an exact useful identity. In that source's convention, write

\[
R(u)=\frac{D_N(ut)}{D_N(u)}
=1+uU(1+uZ)^{-1}E,
\qquad W=Z+EU.
\]

Woodbury inversion and differentiation give

\[
R(u)^{-1}=1-uU(1+uW)^{-1}E,
\qquad
R'(u)R(u)^{-1}
=U(1+uZ)^{-1}(1+uW)^{-1}E.
\]

Thus, on symmetric polynomials, its spectral power sums satisfy

\[
(t^m-1)p_m(C_1,\ldots,C_N)
=\sum_{a+b=m-1}UZ^aW^bE.
\]

This is an exact connected expression with only \(m\) summands, but a direct absolute-path bound fails. Individual Lax shifts leave the partition lattice; already a two-step path at \(N=2\) acquires a coefficient proportional to \(t(1-t)/(t-q)\), although the complete symmetric operator is regular. Ordinary \(\operatorname{Tr}Z^2\) also differs from the spectral second power sum. The separate decay gauges for \(Z\) and \(W\) cannot be combined into a uniform common norm: for widely separated partition rows, a normalized limit has

\[
Z_0=I-aU_{\rm strict},\qquad
W_0=t^{-1}I+aL_{\rm strict},\qquad a=(1-t)/t,
\]

where the strict triangular matrices have entries one. Then

\[
\operatorname{Tr}(Z_0W_0)
=N/t-a^2N(N-1)/2,
\]

forcing the spectral radius of their product to grow with rank. The Pieri extension used in the successful proof avoids these nonpartition poles and groups the required cancellations before taking norms.

## Status

The all-mode coefficient-majorant theorem removes the factorial obstruction in the earlier growing-strip result. It proves zero absolute coefficient entropy in the prescribed order of shrinking four-dimensional windows at every finite point of the support boundary. The argument is newly derived and awaits independent review. The proposition posed in the input concerns an open interior domain; its equality with the gravitational envelope remains unresolved by this boundary theorem.
