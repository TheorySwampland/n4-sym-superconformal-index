# Ordered fermionic curvature contact and its positive particle block

The exact AdS$_5\times S^5$ light-cone superparticle supplies a concrete ordered fermionic curvature operator. On the sphere-orbital singlet its eigenvalues are

\[
A=(N_\eta-2)^2-\frac14,
\qquad N_\eta=0,1,2,3,4,
\qquad -\frac14\leq A\leq\frac{15}{4}.
\tag{1}
\]

The full orbital block can also be diagonalized, and the completed radial operator has a positive resolvent with norm $1/s$ for $s>0$. These are exact particle-sector statements, including its fermionic ordering terms. They are not a calculation of the first-massive string's mixed-flux coefficient or of its proposed $20/L^2$ curvature mass correction.

## Classical string contact and quantum particle ordering

In the radius-one conventions of [Metsaev–Thorn–Tseytlin, equation (5.41)](https://arxiv.org/html/hep-th/0009171#S5), the full classical light-cone GS Hamiltonian contains

\[
H_{\eta,l}=\frac{e^{2\phi}}{2p^+}
\left[l^i{}_j l^j{}_i+(p^+)^2(\eta^2)^2
+4p^+\eta_i l^i{}_j\eta^j\right],
\qquad \eta^2=\eta^i\eta_i.
\tag{2}
\]

There are also fermion/spatial-derivative couplings. In the same conventions their contribution is

\[
-\left[e^{2\phi}\eta^i y_{ij}
\left(\partial_\sigma\theta^j
-i\sqrt2 e^\phi\eta^j\partial_\sigma x\right)
+\text{Hermitian conjugate}\right].
\tag{3}
\]

Thus the quartic term $(\eta^2)^2$ is an actual GS interaction in the full non-null background, rather than an inferred source coefficient. It is not the whole quantum answer.

The correctly ordered **superparticle** Hamiltonian is given separately in the source's equations (4.1)–(4.2):

\[
H=\frac1{2p^+}\left[
\mathcal P_\perp^2+e^\phi\Pi e^\phi\Pi+e^{2\phi}A
\right],
\]

\[
\boxed{
A=l^i{}_j l^j{}_i+(p^+\eta^2-2)^2
+4p^+\eta_i l^i{}_j\eta^j-\frac14.}
\tag{4}
\]

The linear and constant terms in $(p^+\eta^2-2)^2$ are fixed by the quantum superalgebra. Source footnote 11 explicitly distinguishes them from the classical string's particle limit. They cannot be recovered by retaining only the visibly quartic monomial in (2).

## Orbital block spectrum

Normalize the four complex fermions by $\chi^i=\sqrt{p^+}\eta^i$, $\chi_i=(\chi^i)^\dagger$, with

\[
\{\chi_i,\chi^j\}=\delta_i{}^j,
\qquad N=\chi^i\chi_i.
\]

Take $\chi^i$ to be creation operators. Define the fermion $SU(4)$ generator and its Casimir by

\[
F^i{}_j=\chi^i\chi_j-\frac N4\delta^i{}_j,
\qquad C_F=F^i{}_jF^j{}_i=\frac54N(4-N).
\tag{5}
\]

The last identity follows directly from the CAR. The trace of $l$ is zero, so

\[
\chi_i l^i{}_j\chi^j=-l^i{}_jF^j{}_i.
\]

Writing $J=l+F$, $C_l=l^i{}_jl^j{}_i$, and $C_J=J^i{}_jJ^j{}_i$, equation (4) becomes

\[
\boxed{X:=A+\frac14=3C_l+2C_F-2C_J+(N-2)^2.}
\tag{6}
\]

For the scalar sphere harmonic of degree $L\geq0$, the orbital representation is $[0,L,0]$ and $C_l=L(L+4)$. In this normalization a general $SU(4)$ representation has

\[
C[a,b,c]=\frac14\left(
3a^2+4b^2+3c^2+4ab+2ac+4bc+12a+16b+12c
\right).
\tag{7}
\]

The fermions at occupation $N$ transform in $\Lambda^N\mathbf4$. Substituting the tensor-product Casimirs in (6) gives $X=\kappa^2$ as follows. Rows with a negative Dynkin label are absent.

| $N$ | Orbital–fermion representation | $\kappa$ |
| --- | --- | --- |
| $0,4$ | $[0,L,0]$ | $L+2$ |
| $1$ | $[1,L,0]$ | $L+1$ |
| $1$ | $[0,L-1,1]$ | $L+3$ |
| $3$ | $[0,L,1]$ | $L+1$ |
| $3$ | $[1,L-1,0]$ | $L+3$ |
| $2$ | $[0,L+1,0]$ | $L$ |
| $2$ | $[1,L-1,1]$ | $L+2$ |
| $2$ | $[0,L-1,0]$ | $L+4$ |

For example, the two $N=1$ Casimirs are $L^2+5L+15/4$ and $L^2+3L-1/4$, which yield $(L+1)^2$ and $(L+3)^2$ in (6). At $L=0$ only $\kappa=2,1,0,1,2$ remain for the five occupations, proving (1).

The sharp orbital-block bounds are therefore

\[
\boxed{
L^2-\frac14\leq A_L\leq
\begin{cases}
15/4,&L=0,\\
(L+4)^2-1/4,&L\geq1.
\end{cases}}
\tag{8}
\]

Both endpoints occur. The other four complex particle fermions, $\theta$, are spectators in $A$ and only multiply these degeneracies. In particular, the whole particle internal operator obeys $A\geq-1/4$; positivity is a statement about the completed operator (4), not about an individual ordering term.

## Positive completed radial resolvent

After the usual radial coordinate and wave-function change, each $\kappa$ sector is the inverse-square operator on $L^2(\mathbb R_+,dz)$,

\[
H_\kappa=-\partial_z^2+\frac{\kappa^2-1/4}{z^2}.
\tag{9}
\]

Take its Friedrichs extension. Hardy's inequality gives, initially for $u\in C_c^\infty(0,\infty)$,

\[
\int_0^\infty|u'|^2dz
\geq\frac14\int_0^\infty\frac{|u|^2}{z^2}dz,
\]

and hence $H_\kappa\geq0$ for every $\kappa\geq0$. At the critical value $\kappa=0$, the Friedrichs condition excludes the $\sqrt z\log z$ boundary component. No strictly positive mass gap is asserted.

For $s>0$ the resolvent kernel is

\[
\boxed{
R_\kappa(s;z,z')
=\sqrt{zz'}\,I_\kappa(\sqrt s\,z_<)K_\kappa(\sqrt s\,z_>)
=\sqrt{zz'}\int_0^\infty
\frac{kJ_\kappa(kz)J_\kappa(kz')}{k^2+s}\,dk.}
\tag{10}
\]

The first form follows by solving the homogeneous equation with the Friedrichs solution at zero and the decaying solution at infinity; their Wronskian supplies the unit jump in the first derivative. The second follows from the unitary Hankel transform. It is a positive operator spectral representation: each kernel $J_\kappa(kz)J_\kappa(kz')$ is an outer product, even though individual Bessel functions change sign.

Thus

\[
\boxed{0\leq(H_\kappa+s)^{-1}\leq s^{-1}\mathbf1,
\qquad\|(H_\kappa+s)^{-1}\|=s^{-1}.}
\tag{11}
\]

The equality uses the continuous spectral threshold at zero. Taking the orthogonal sum over the table gives the same bound for the entire ordered orbital–fermion block, uniformly in $L$. It retains the Hardy-critical channel rather than excluding it. A transverse momentum simply shifts $s$ in this representation.

## Why this does not fix the massive string coefficient

The particle limit omits the nonzero-mode terms (3), their reduced-resolvent effects, and string normal ordering. Adding a flat first-massive mass to (4) does not derive their contribution. The exact particle positivity therefore cannot be promoted to positivity or a norm bound for the completed first-massive mixed $F^{(+)}F^{(-)}$ block without calculating those terms.

The often-cited direct pure-spinor calculation does not remove this qualification. [Vallilo–Mazzucato, equations (13)–(15)](https://arxiv.org/html/1102.1219v2#S4) retained a quartic contribution $-2/\sqrt\lambda$ and obtained the expected Konishi descendant dimension. [Heinze's subsequent analysis, chapter 4](https://arxiv.org/abs/1507.03005) identifies omitted zero-mode quartics and second-order terms contributing at the same order, as well as the distinction between the classical background energy and the full Noether energy. The latest source version should be used: an earlier quadratic-Hamiltonian objection is removed there, while the zero-mode and higher-order objections remain.

The later [Ramírez–Vallilo dilatation-operator construction](https://arxiv.org/html/1509.00769v3#S3.SS3) provides fermionic and ghost pairing rules but leaves the physical massive-vertex application unfinished. Consequently these sources do not provide the requested complete first-level contact matrix or a controlled independent derivation of its scalar $20/L^2$ term.

The result here is the explicit ordered contact (4), its full orbital Casimir spectrum (8), and the positive completed **particle** resolvent (10)–(11). It supplies a concrete benchmark for the missing string completion, with its ordering and boundary condition fixed.
