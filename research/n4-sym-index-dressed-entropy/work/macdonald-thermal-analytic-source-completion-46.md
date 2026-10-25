# Thermal analytic completion of the mixed source contact

Date: 2026-10-25. Batch 46, starting from \(\texttt{91b79cd}\). At fixed rank, the complete two-scalar Macdonald current is holomorphic in its thermal scalar throughout the open unit disk, for generic first-scalar parameter, and is continuous on analytic gauge insertions on a sufficiently wide annulus. This gives a normally convergent deformation by the full physical second nome near zero.

As a consequence, the mixed divisor
\[
1-p\,t^{\ell+1}z=0
\]
is removable in the complete physical current. The proof applies to the signed, fully continued period and includes shared-vertex unions and confluent residue derivatives. This resolves the possible extra polar divisor in the [long-cycle block formula](macdonald-long-source-rank-reduction-45.md), but not the separate issue of finite contact terms surviving a canceled spectator pinch. No rank-uniform norm is claimed for the analytic-continuation constants.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact [Macdonald occupation trace](macdonald-ward.md), finite-variable Pieri multiplication and Laurent compression used in [the marked recursion](macdonald-marked-residue-recursion-40.md), and the physical meromorphic continuation used in [the joint-germ theorem](double-scalar-joint-germ-pole-clearing-34.md). The argument below supplies the larger thermal domain and its normally convergent source deformation; it does not assume that formal coefficients alone determine a convergent physical germ.

## Two-scalar current

Keep \(0<|p|<1\) and initially work in the original domain for the first scalar \(t\) and thermal scalar \(v\). The Macdonald face has single-letter function

\[
f_{\mathrm M}(t,v;p)
=1-\frac{(1-t)(1-v)}{1-p}.
\tag{1}
\]

Let \(\mathcal M_N^U[F](t,v;p)\) denote its complete continued current with a symmetric common-rotation-invariant finite Laurent insertion \(F\).

In the finite Macdonald basis \(P_\lambda(Z;p,t)\), \(\ell(\lambda)\le N\), put

\[
R_{N,\lambda}(p,t)
=
\prod_{i=1}^{N}
\frac{(t^{N-i+1};p)_{\lambda_i}}
{(pt^{N-i};p)_{\lambda_i}},
\tag{2}
\]

and let \(H_N(p,t)\) be the usual uninserted axis normalization. Expanding the thermal Cauchy kernel and using the finite Macdonald pairing gives the exact trace identity

\[
\boxed{
\mathcal M_N^U[F](t,v;p)
=H_N(p,t)
\sum_{\ell(\lambda)\le N}
v^{|\lambda|}R_{N,\lambda}(p,t)
(\mathsf T_F)_{\lambda\lambda}.
}
\tag{3}
\]

Here \(\mathsf T_F\) is multiplication by \(F\) followed by the algebraic projection from the Laurent Macdonald space to the polynomial sector. For a finite Laurent insertion only finitely many matrix entries occur in each column. The diagonal in (3) is equivalently the finite-pairing expectation of \(F\) in \(P_\lambda\), divided by the norm of \(P_\lambda\).

Formula (3) first holds in the original chamber. It is the finite-variable form of the occupation trace, with the finite norm ratio retained. It does not replace \(R_{N,\lambda}\) by one or discard the bottom-row boundary.

Choose generic \(t\), avoiding the pole and zero lattices of the finite Macdonald pairing, its Pieri coefficients, and \(H_N\). All statements below are locally uniform in \((p,t)\) on compact subsets of this generic domain. Only fixed rank is considered here.

## Uniform finite Pieri bound

Let \(\mathsf M_k\) be multiplication by the elementary symmetric polynomial \(e_k\), \(1\le k\le N\), in the finite Macdonald basis. Its vertical-strip Pieri coefficient is a finite product of rational factors of the form

\[
\frac{1-p^{g+\alpha}t^d}
{1-p^{g+\beta}t^{d'}},
\qquad g\ge0,
\tag{4}
\]

with bounded integer shifts and bounded powers of \(t\); for fixed \(N\), the number of factors and the shifts are bounded independently of the partition. Structural factors canceled in the Pieri formula are canceled before using (4).

For generic fixed \(p,t\), every denominator in the finitely many factor types is uniformly separated from zero as \(g\) varies. Indeed the tail tends uniformly to one as \(g\to\infty\); only finitely many small gaps remain, and their denominators are nonzero by the genericity assumption. The numerators are uniformly bounded for the same reason.

There are at most \(\binom Nk\) legal vertical strips of size \(k\). Thus, in the column-sum norm on this basis, there is a finite constant \(B_N(p,t)\) with

\[
\boxed{
\max_{1\le k\le N}\|\mathsf M_k\|_{\ell^1\to\ell^1}
\le B_N(p,t).
}
\tag{5}
\]

The same argument gives a locally uniform bound on compact parameter sets. No positivity of the finite pairing is needed.

Multiplication by \(e_N=\det Z\) shifts every row by one with coefficient one. The finite pairing is invariant under simultaneous determinant translation. Consequently multiplication by \((\det Z)^{-b}\), followed by polynomial projection, is the inverse shift with norm at most one: it deletes any basis vector whose bottom row would become negative. This includes the exact polynomial-sector boundary.

## Exponential character bound

For a dominant integral weight \(\eta=(\eta_1,\ldots,\eta_N)\) of total weight zero, choose \(b=-\eta_N\ge0\) and \(\mu=\eta+b(1,\ldots,1)\). Its Laurent character is

\[
\chi_\eta(Z)=(\det Z)^{-b}s_\mu(Z),
\qquad |\mu|=Nb.
\tag{6}
\]

Use the ordinary Jacobi–Trudi formula of size \(N\):

\[
s_\mu=\det(h_{\mu_i-i+k})_{1\le i,k\le N}.
\tag{7}
\]

The complete symmetric polynomials obey
\[
h_d=\sum_{k=1}^{\min(d,N)}(-1)^{k-1}e_kh_{d-k},
\qquad h_0=1.
\]
Together with (5), this recurrence bounds the multiplication operator of \(h_d\) by \(C^d\), for some fixed \(C=C_N(p,t)\ge1\). Every nonzero determinant term in (7) has total homogeneous degree \(|\mu|\), and there are only \(N!\) such terms. Hence

\[
\|\mathsf T_{\chi_\eta}\|
\le N!C^{|\mu|}.
\tag{8}
\]

For the height \(H(\eta)=\sum_i|\eta_i|\), one has \(b\le H(\eta)\), so (8) is bounded by \(C_0^{H(\eta)}\) after enlarging a fixed-rank constant. The use of a determinant of size \(N\), rather than one of size \(\mu_1\), is important for this exponential-height estimate.

The finite Pochhammer ratios in (2) are also uniformly bounded in \(\lambda\). Each numerator sequence converges as its truncation grows, and each denominator sequence converges to a nonzero infinite product at the generic parameters. This is again locally uniform on compact parameter sets. Thus

\[
\sup_\lambda |R_{N,\lambda}(p,t)|<\infty.
\tag{9}
\]

Since
\[
\sum_{\ell(\lambda)\le N}|v|^{|\lambda|}
=\prod_{k=1}^{N}(1-|v|^k)^{-1},
\]
equations (3), (8), and (9) prove

\[
\boxed{
|\mathcal M_N^U[\chi_\eta](t,v;p)|
\le C_1 C_0^{H(\eta)}
\qquad (|v|\le v_0<1),
}
\tag{10}
\]

locally uniformly in generic \((p,t)\). For every finite insertion the trace converges normally throughout \(|v|<1\) and is holomorphic there. This is a statement about the continued finite-pairing trace, including its signs and finite-rank boundary.

## Analytic insertion theorem on the thermal disk

Let \(A(Z)\) be symmetric and common-rotation-invariant, and holomorphic on a sufficiently wide gauge polyannulus

\[
\mathscr A_R=\{R^{-1}<|Z_i|<R,\ 1\le i\le N\}.
\]

Its Laurent character expansion is
\[
A(Z)=\sum_{\eta:\,\sum_i\eta_i=0}a_\eta\chi_\eta(Z).
\]

Multiplying by the finite Weyl denominator reduces the coefficient estimate to the ordinary Laurent Cauchy estimate. On any smaller closed annulus inside \(\mathscr A_R\), it gives
\[
|a_\eta|\le C_A R_0^{-H(\eta)}
\]
for a suitable \(1<R_0<R\), with a fixed finite shift absorbed in \(C_A\). The number of dominant weights of a given height is polynomial in that height at fixed \(N\).

Choose \(R_0>C_0\) in (10). Then

\[
\boxed{
\mathcal M_N^U[A](t,v;p)
:=\sum_\eta a_\eta
\mathcal M_N^U[\chi_\eta](t,v;p)
}
\tag{11}
\]

converges normally, locally uniformly in generic \((p,t)\), \(|v|<1\), and in any holomorphic parameters of \(A\). It is a continuous functional on analytic insertions on the chosen annulus.

In the original inside chamber, (11) agrees with the physical Haar integral by the same normally convergent character expansion. Its continuation is therefore the defining-chamber physical current. Crossed contours and captured residues are included through that identity; (11) does not select a fixed post-crossing torus.

The annulus and constants may depend arbitrarily on \(N,p,t,v\). No large-rank estimate follows from this qualitative theorem.

## Normally convergent full second-nome deformation

Now use \(z\) for the thermal scalar and impose the original balance by

\[
u=\frac{pq}{tz}.
\tag{12}
\]

Take \(t,z\ne0\), \(0<|z|<1\). The difference between the full physical single-letter function and (1) is exactly

\[
\boxed{
\delta f(t,z,q;p)
=
\frac{(1-t)(1-z)}{1-p}\,
\frac{q\bigl(p/(tz)-1\bigr)}{1-q}.
}
\tag{13}
\]

All Adams operations act on all four fugacities. The complete gauge insertion is

\[
A_q(Z)
=
F_N(Z)\exp\!\left[
\sum_{n\ge1}
\frac{\delta f(t^n,z^n,q^n;p^n)}n
\,p_n(Z)p_{-n}(Z)
\right].
\tag{14}
\]

Fix a compact neighborhood of generic \((p,t,z)\), with \(t,z\) nonzero and \(|z|<1\), and first choose a gauge annulus allowed by (11). On that annulus, \(|p_n(Z)p_{-n}(Z)|\le N^2R^{2n}\). Formula (13) is bounded by a fixed constant times \((B|q|)^n\), with finite \(B\) depending on the compact parameter set. Choosing \(|q|BR^2<1/2\) makes the logarithm in (14) normally convergent.

Thus (14) is jointly holomorphic in \(q,p,t,z,Z\) on the required annulus for a nonzero \(q\)-disk. Applying (11) proves

\[
\boxed{
\mathcal I_N^U[F_N]\!
\left(t,\frac{pq}{tz},z;p,q\right)
=\mathcal M_N^U[A_q](t,z;p)
\quad\text{is jointly holomorphic near }q=0
}
\tag{15}
\]

for every generic \((p,t)\) and every \(0<|z|<1\).

The equality first holds with all scalars inside their defining chamber and \(q\) sufficiently small. A path to any generic target \(t\) can avoid the discrete Macdonald exceptional set; a finite cover of that path supplies a common smaller \(q\)-disk. The identity theorem then identifies (15) with the complete physical meromorphic continuation at the target. This supplies actual normal convergence of the whole deformation, not merely holomorphy of each finite \(q\)-coefficient.

The original filter is an arbitrary fixed finite Laurent polynomial in this argument. Its degree can be \(O(N^2)\), or any other finite rank-dependent value. No change to its threshold, normalization, or algebraic form is made.

## Removal of the mixed contact

Consider the irreducible divisor

\[
\mathcal C_\ell:\quad 1-p\,t^{\ell+1}z=0,
\qquad \ell\ge1.
\tag{16}
\]

Choose generic \(p,t\) with \(|t|\) sufficiently large. Then
\[
z=p^{-1}t^{-(\ell+1)}
\]
lies strictly inside the thermal unit disk and is nonzero. The first-scalar parameter can be chosen away from every exceptional value in the preceding theorem. Equation (15) proves that the complete current is holomorphic on a neighborhood of this point of \(\mathcal C_\ell\), for all sufficiently small nonzero \(q\).

Consequently the physical meromorphic period has no polar divisor along a nonempty open subset of \(\mathcal C_\ell\). Every negative Laurent coefficient normal to that irreducible divisor is therefore zero on that open subset and remains zero by meromorphic continuation. Hence

\[
\boxed{
\mathcal C_\ell
\text{ is removable in the complete auxiliary current for every fixed rank.}
}
\tag{17}
\]

This is a whole-period statement. Shared-vertex unions, multiple critical flags, numerator derivatives, and contour incidence cannot provide an extra residue on \(\mathcal C_\ell\), because such a residue would contradict (15) on the open set just constructed.

The same conclusion holds for the complete special-unitary current. Start from the full physical quotient
\[
\mathcal I_N^{SU}[F_N]=
\mathcal I_N^U[F_N]/\mathcal I_1^U.
\]
At the chosen large-\(|t|\) point of (16), the \(q=0\) abelian factor is proportional to
\[
\frac{(tz;p)_\infty}
{(t;p)_\infty(z;p)_\infty}.
\]
It is finite and nonzero: \(t\) is generic, while both \(z\) and \(tz=p^{-1}t^{-\ell}\) can be chosen sufficiently small. The full abelian factor is therefore a holomorphic unit for small \(q\). The special-unitary period is holomorphic on the same open subset, and meromorphic continuation proves removability of the same divisor. Its complete source and normal dependence are retained; no exterior abelian value substitutes for the quotient.

## Consequence and quantitative boundary

For the long source family \(qt^\ell=1\), \(\ell>N/2\), the terminating specialization \(u=p^2\) has only the additional generic candidate (16), as classified in the preceding work. Its absence as a complete polar divisor does not by itself identify a continued spectator period with the period of its canceled limiting kernel. The [rank-reduction status](macdonald-completed-long-source-reduction-46.md) and [finite-contact limitation](macdonald-completed-leading-family-bound-46.md) record this additional requirement.

This closes the divisorial part of that merger. It does not prove absence of finite limiting contact terms, remove all intermediate mixed-nome families, or estimate the lower normal spectator current. The constants in (10)–(15), including the annulus width and \(q\)-radius, are fixed-rank constants. They do not by themselves promote the candidate norm to an actual-current bound.
