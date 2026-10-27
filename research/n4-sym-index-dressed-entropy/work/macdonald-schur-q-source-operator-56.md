# Schur-Q source operator and its Gaussian obstruction

Date: 2026-10-27. Batch 56, from commit cedfce7. The complete physical wall source preserves the algebra of odd power sums, but its modewise scaling is not a neutral-fermion Gaussian operator. A concrete Pfaffian coefficient identity fails already at first source degree. The source nevertheless has an exact commuting occupation-operator expansion, with its original source cutoff and nome bandwidth retained.

The normal Hall–Littlewood deformation also has an explicit vertex expansion around the Schur-Q point. Its first derivative already involves even power sums, so the odd algebra alone is insufficient for higher normal jets. These results identify a precise limit of a naive Pfaffian closure; they do not bound the complete continued physical current.

The [entry](../ENTRY.md) was reread in full, and the style-markdown skill is used. The physical letter is the one retained in the [complete row carrier](macdonald-complete-row-transition-block-54.md). There is no numerical calculation, scan, old rerun, or independent review.

## Full wall operator

Use \(\mathsf p_n\) for the abstract power-sum generators, reserving \(p\) for the physical nome. The physical relative Hall–Littlewood letter is
\[
g_n(x,p,z)
=\frac{-p^{-n}+z^n+(pz)^n-(xz)^n}{1-(xz)^n}.
\tag{1}
\]
At \(x=-1\), the factor \(1-x^n\) in the relative kernel removes every even mode. On
\[
\Gamma=\mathbb C[\mathsf p_1,\mathsf p_3,\mathsf p_5,\ldots],
\]
the remaining exact endomorphism is
\[
\boxed{
\Psi_g(\mathsf p_n)=g_n\mathsf p_n,\qquad
g_n=\frac{-p^{-n}+(2+p^n)z^n}{1+z^n},
\quad n\ \text{odd}.
}
\tag{2}
\]
The source is formal in \(z\), and each \(g_n\) is invertible over \(\mathbb C(p)[[z]]\). This retains all source orders. Preservation of \(\Gamma\) does not imply preservation of the neutral-fermion Gaussian group.

Define the degree and occupation operators
\[
E=\sum_{n\ \mathrm{odd}}nN_n,\qquad
N_n=\mathsf p_n\frac{\partial}{\partial\mathsf p_n},
\qquad c=-p^{-1}.
\tag{3}
\]
For odd \(n\), \(c^n=-p^{-n}\), and
\[
\frac{g_n}{c^n}
=\frac{1-(2p^n+p^{2n})z^n}{1+z^n}.
\]
Consequently
\[
\boxed{
\Psi_g
=c^E\exp\left(\sum_{n\ \mathrm{odd}}L_n(z,p)N_n\right),
\qquad
L_n
=\sum_{r\ge1}
\frac{(-1)^r-(2p^n+p^{2n})^r}{r}\,z^{nr}.
}
\tag{4}
\]
All occupation operators commute. This is an exact operator identity on every finite homogeneous component of \(\Gamma\).

Let
\[
\ell_{n,r}(p)=\frac{(-1)^r-(2p^n+p^{2n})^r}{r}.
\]
The coefficient through the original source degree \(D\) is explicitly
\[
\boxed{
[z^d]\Psi_g
=c^E
\sum_{\substack{k_{n,r}\ge0\\
\sum_{n\ {\rm odd},r\ge1}nr\,k_{n,r}=d}}
\prod_{n,r}
\frac{\ell_{n,r}(p)^{k_{n,r}}}{k_{n,r}!}\,
N_n^{\,\sum_r k_{n,r}},
\qquad 0\le d\le D.
}
\tag{5}
\]
Only \(nr\le D\) occurs. After separating the geometric factor \(c^E\), the nome-polynomial degree in each summand is at most \(2d\). No replacement of \(D\) by a rank-dependent cutoff is involved.

In particular,
\[
\boxed{
\Psi_g
=c^E\left[1-(1+p)^2zN_1+O(z^2)\right].
}
\tag{6}
\]
A neutral Heisenberg current is quadratic in neutral fermions, while \(N_n\) is a product of a creation and an annihilation current, up to normalization. Thus (4) retains products of currents rather than replacing them by a single quadratic fermion exponent. The explicit obstruction below shows that this distinction cannot be removed for the physical \(g_n\).

## Gaussian scaling criterion

Here “Gaussian” means an invertible Clifford-group operator whose conjugation sends each neutral fermion to a linear combination of neutral fermions. The quadratic-exponential realization and neutral current convention are described in Harnad and Orlov, [*Bilinear expansions of lattices of KP tau-functions in BKP tau-functions*, §2.2](https://arxiv.org/pdf/2010.05055).

Suppose a degree-preserving Gaussian \(T\) induces
\[
T\mathsf p_nT^{-1}=g_n\mathsf p_n
\quad(n\ \text{odd}).
\tag{7}
\]
Since the plethystic scaling commutes with \(E\), its lift commutes with the energy operator. The linear neutral-fermion energy space of degree \(i\) is one-dimensional. Hence
\[
T\phi_iT^{-1}=r_i\phi_i.
\tag{8}
\]
For the creation current \(J_{-n}\), the commutator
\([J_{-n},\phi_i]\) is a fixed nonzero multiple of \(\phi_{i+n}\), and multiplication by \(\mathsf p_n\) is a fixed multiple of \(J_{-n}\). Conjugating this commutator gives
\[
r_{i+n}=g_nr_i.
\tag{9}
\]
Taking \(n=1\) yields \(r_i=r_0g_1^i\), so
\[
\boxed{
g_n=g_1^n\qquad(n\ \text{odd})
}
\tag{10}
\]
is necessary. It is sufficient as well: geometric scaling is implemented by \(g_1^E\), which scales \(\phi_i\) by \(g_1^i\).

For the physical source,
\[
g_1=-p^{-1}+(p^{-1}+2+p)z+O(z^2),
\qquad
g_3=-p^{-3}+O(z^3).
\]
Thus
\[
\boxed{
g_3-g_1^3
=-3p^{-2}(p^{-1}+2+p)z+O(z^2)\ne0.
}
\tag{11}
\]
At \(z=0\), the scaling is geometric on all odd modes. The first actual source coefficient breaks (10).

This excludes a Gaussian realization of this modewise scaling operator. It does not exclude Pfaffian formulas for specially chosen vectors or a representation as a sum of Gaussian contributions.

## Explicit Pfaffian coefficient failure

A direct coefficient witness avoids relying only on the operator criterion. In the usual vacuum-normalized BKP expansion, the coefficients in the Schur-Q basis satisfy
\[
\xi_{(4,3,1)}
=\xi_{(4,3)}\xi_{(1)}
-\xi_{(4,1)}\xi_{(3)}
+\xi_{(4)}\xi_{(3,1)}.
\tag{12}
\]
This is the four-index Pfaffian relation with a zero index appended. The normalization and its equivalence with the BKP condition are stated in Shigyo, [*On the Expansion Coefficients of Tau-function of the BKP Hierarchy*, equations (3)–(4)](https://arxiv.org/pdf/1601.02083).

To compute the required transformation, use the Schur-Q convention
\[
\sum_{r\ge0}q_ru^r
=\exp\left(2\sum_{n\ \mathrm{odd}}\frac{\mathsf p_nu^n}{n}\right).
\]
Then
\[
Q_{(4)}=\frac23\mathsf p_1^4+\frac43\mathsf p_1\mathsf p_3,
\qquad
Q_{(3,1)}=\frac43(\mathsf p_1^4-\mathsf p_1\mathsf p_3).
\tag{13}
\]
Direct substitution gives
\[
\boxed{
\Psi_gQ_{(3,1)}
=AQ_{(4)}+BQ_{(3,1)},
\quad
A=\frac23g_1(g_1^3-g_3),
\quad
B=\frac13g_1(2g_1^3+g_3).
}
\tag{14}
\]
The same coefficients \(A,B\) hold in the \(Q_\lambda(\mathbf t/2)\) basis used in (12), since its fixed diagonal change of power-sum coordinates commutes with \(\Psi_g\).

Let \(t\) be an independent bookkeeping parameter, and start with
\[
\tau_0=1+tQ_{(3,1)}
\tag{15}
\]
in that BKP coefficient normalization. This is a Gaussian/BKP state: its only nonzero non-vacuum skew coordinate is the pair \((3,1)\). Its image has coefficients
\[
\xi_\varnothing=1,\qquad
\xi_{(4)}=tA,\qquad
\xi_{(3,1)}=tB,
\]
and every other non-vacuum coefficient is zero. In particular its left side in (12) is zero, whereas the right side is \(t^2AB\).

For the physical source, set \(S=p^{-1}+2+p\). Equations (11) and (14) give
\[
A=-2p^{-3}S\,z+O(z^2),
\qquad
B=p^{-4}+O(z),
\]
and hence
\[
\boxed{
t^2AB=-2t^2p^{-7}S\,z+O(z^2)\ne0.
}
\tag{16}
\]
The Pfaffian identity fails at original source degree one. The witness uses only degrees four and eight in the Schur-Q coordinates; it does not require a large-rank or large-degree approximation.

This is a failure of a universal BKP-preserving source operator. It does not assert that the physical current itself equals the test state (15), or that no more elaborate signed Pfaffian assembly exists.

## Normal deformation around the Q point

The Hall–Littlewood row generator is
\[
q_\theta(u)
=\exp\left(\sum_{n\ge1}
\frac{1-\theta^n}{n}\mathsf p_nu^n\right).
\tag{17}
\]
For the exact physical normal parameter, put
\[
\eta=-\frac12\log(1-h),\qquad
\theta=-e^\eta=-s^{-1}.
\]
Then
\[
\boxed{
q_\theta(u)
=q_{-1}(u)
\exp\left[
-\sum_{k\ge1}\frac{\eta^k}{k!}
\sum_{n\ge1}(-1)^n n^{k-1}\mathsf p_nu^n
\right].
}
\tag{18}
\]
This identity retains every normal order, coefficientwise in the homogeneous degree.

The corresponding Hall–Littlewood vertex operator can be written
\[
\mathbb H_\theta(u)
=\exp\left(\sum_{n\ge1}
\frac{1-\theta^n}{n}\mathsf p_nu^n\right)
\exp\left(-\sum_{n\ge1}
u^{-n}\frac{\partial}{\partial\mathsf p_n}\right).
\tag{19}
\]
Normal ordering gives the exact contraction
\[
\mathbb H_\theta(u)\mathbb H_\theta(v)
=\frac{1-v/u}{1-\theta v/u}
:\mathbb H_\theta(u)\mathbb H_\theta(v):.
\tag{20}
\]
Its coefficients are the usual Hall–Littlewood raising-operator construction. At \(\theta=-1\), restriction to \(\Gamma\) gives the neutral-fermion vertex. For general normal parameter, (18) and (20) provide the retained deformation, including its even modes. The standard Hall–Littlewood construction is given in Macdonald, [*Symmetric Functions and Hall Polynomials*, Chapter III](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf); the displayed contraction also follows immediately from the two exponential operators in (19).

Already
\[
\left.\partial_h q_\theta(u)\right|_{h=0}
=-\frac12q_{-1}(u)
\sum_{n\ge1}(-1)^n\mathsf p_nu^n.
\tag{21}
\]
For example,
\[
\boxed{
[h]\,q_2(U;-s^{-1})
=\mathsf p_1^2-\frac12\mathsf p_2.
}
\tag{22}
\]
The even generator \(\mathsf p_2\) is outside \(\Gamma\). Thus replacing every normal derivative by an odd Schur-Q specialization loses an actual first-normal term. Subsequent vertices can also annihilate the even modes created by earlier derivatives, as the second exponential in (19) shows.

At the strict-partition wall, the Schur-Q Pfaffian identities remain valid for each ordinary Q-specialization. The two new facts here concern different operations: the physical source scaling does not preserve general Gaussian/BKP states, and the physical normal deformation leaves the odd algebra. Both must be retained in a completed carrier.

## Physical interface and scope

Equations (4)–(5) keep the complete original source variable. They do not introduce a cutoff on total input or Fock degree. Such a cutoff is not justified merely by a finite physical nome window, because the latter is extracted after the prescribed rational continuation.

The original polynomial \(f(X_N)\) must remain as its multiplication operator. Scalar normalization for \(SU(N)\), the physical monomial, and the scalar-residue weights do not change the Gaussian obstruction: they are scalar factors and cannot restore the missing Pfaffian coefficient relation. They remain part of the physical assembly, rather than inputs to a new contour prescription.

No subquadratic norm for the entire mixed-source normal carrier is proved here. The exact replacement for a single Gaussian source operator is the commuting occupation expansion (4), together with the normal Hall–Littlewood vertex deformation (18)–(20) and the original multiplication carrier. A signed bound or further completion of these operators is still required for the full physical polar current.
