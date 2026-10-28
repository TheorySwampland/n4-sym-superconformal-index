# Normal reduction of the fifth-root Bethe current

Date: 2026-10-28. Status: analytic derivation for the fifth batch, awaiting independent review. The root guide and exploration entry were read in full. No original coefficient-window bound is established.

The exact normal Hessian of each regular fifth-root component has determinant proportional to the inverse cube of its quotient-curve resultant. Combining it with the complete physical gamma numerator and the holonomy-to-section coordinate Jacobian gives the intrinsic reduced residue density

\[
\boxed{\rho_0=C_N\,\frac{\Omega_{\mathcal C}^{\otimes2}}{\operatorname{Res}(A,B)^2},\qquad C_N\ne0.}
\tag{1}
\]

Thus the normal density extends across the ordinary Weyl discriminant when the two component sections have no common zero. The fusion resultant remains, with order two. The tensor in (1) is a square of a canonical density, not by itself a tangent differential form or an assigned index contribution.

A second result gives an exact local reduction at a positive physical regulator and generic auxiliary twists: all normal roots are solved analytically, and the complete local residue group is expressed through the remaining tangent Bethe equations and an explicitly defined full-source density. This reduction retains the twist and its contour; it does not assign the original global incidence or justify a twist-removal limit on a continuous locus. The rank dependence of the nonzero physical constant in (1) is not bounded by divisor arguments.

## Convention

Use the physical parameter and component of [bethe-spectrum.md](../work/bethe-spectrum.md). Put

\[
N=5K,\quad n=N-1,\quad r=3K,\quad d=2K-1,
\]
\[
E=\mathbb C/(\mathbb Z+\tau\mathbb Z),\quad a=1/5,
\quad Q=A+B,\quad A\in V_{r_0},\quad B\in V_{s_0}.
\]

Here $r_0,s_0$ label distinct fifth-translation characters and are unrelated to the normal dimension $r$. Set

\[
\delta_0=s_0-r_0\pmod5,\qquad z=\zeta^{\delta_0},\qquad
\zeta=e^{2\pi i/5},
\]
\[
D_z=(1-z^4)(1-z^3)^2,
\]
\[
c_2=c_4=5(z^2+z^3-2),\qquad
c_3=-5(z^2+z^3+3).
\tag{2}
\]

Let $\mathcal A_i$ be the full reduced physical Bethe multiplier and choose local branches of $\log\mathcal A_i$ that vanish on the component. The complete multiplier satisfies $R(u)R(-u)=1$, so $(\log R)'$ is even. Therefore the one-form

\[
\alpha_u=\sum_i\log\mathcal A_i\,du_i
\tag{3}
\]

is closed on a fixed-Abel chart. Its local primitive is denoted $\Phi_u$.

For an infinitesimal section $E_j\in V_{r_0+j\delta_0}$, the parent normal-form calculation gives, at a zero $u_i$ of $Q$,

\[
\delta\log\mathcal A_i
=-\frac{c_j}{D_z}\frac{E_j(u_i)}{A(u_i)},
\qquad
\delta u_i=-\frac{E_j(u_i)}{Q'(u_i)},
\qquad j=2,3,4.
\tag{4}
\]

The component is regular: $Q$ has simple roots and $A,B$ have no common zero. A repeated zero of $A$ alone is allowed in the residue formula below.

## Normal block

For section variations $E_j,E_\ell$ in missing character spaces, the Hessian of (3) is exactly

\[
\mathcal H^u(E_j,E_\ell)
=\frac{c_j}{D_z}
\sum_{Q(u_i)=0}
\frac{E_j(u_i)E_\ell(u_i)}{Q'(u_i)A(u_i)}.
\tag{5}
\]

The differential

\[
\frac{E_jE_\ell}{QA}\,du
\]

is elliptic. Its residue theorem moves the sum in (5) from the divisor of $Q$ to the divisor of $A$, where $Q=B$. Now use the degree-five quotient

\[
\pi:E\longrightarrow E'=E/\langle a\rangle.
\]

Choose the differential on $E'$ whose pullback is $du$. The integrand $E_jE_\ell/(AB)$ has translation character $\zeta^{(j+\ell-1)\delta_0}$. Summing the residues over each complete five-orbit consequently gives zero unless

\[
j+\ell\equiv1\pmod5.
\tag{6}
\]

Among the missing characters $2,3,4$, the only nonzero blocks are $(2,4)$, $(4,2)$, and $(3,3)$. For these blocks one gets

\[
\boxed{\mathcal H^u(E_j,E_\ell)
=-\frac{5c_j}{D_z}
\sum_{v\in\operatorname{div}_{E'} A}
\operatorname{Res}_{v}\frac{E_jE_\ell}{AB}\,du.}
\tag{7}
\]

This includes all roots and all physical multiplier factors. The pairing is symmetric because $c_2=c_4$.

Let $L_j$ be the degree-$K$ quotient line bundle whose section space is $V_{r_0+j\delta_0}$. Then

\[
L_2L_4\cong L_0L_1,
\qquad L_3^2\cong L_0L_1.
\tag{8}
\]

Put $D=\operatorname{div}_{E'}A$. Each restriction map

\[
H^0(E',L_j)\longrightarrow H^0(D,L_j|_D),
\qquad j=2,3,4,
\tag{9}
\]

is an isomorphism. Its kernel and cokernel are the cohomology groups of the nontrivial degree-zero bundle $L_jL_0^{-1}$, and both vanish on the elliptic curve. The ordinary residue pairing on the finite divisor $D$ is perfect, including multiple zeros: locally it is a nonzero unit multiple of

\[
(f,g)\longmapsto [u^{m-1}]f(u)g(u)
\quad\text{on }\mathbb C[u]/(u^m).
\]

The factor $B$ is a unit along $D$. Equations (8)–(9) therefore make all three indicated normal pairings perfect.

Choose bases and write $P_{24},P_{33}$ for the $K\times K$ residue-pairing matrices without the constants in (7). With the ordered normal space $V_2\oplus V_3\oplus V_4$,

\[
\mathcal H^u=
\begin{pmatrix}
0&0&h_2P_{24}\\
0&h_3P_{33}&0\\
h_2P_{24}^{\mathsf T}&0&0
\end{pmatrix},
\qquad h_j=-\frac{5c_j}{D_z}.
\tag{10}
\]

Thus

\[
\det\mathcal H^u
=(-1)^K h_2^{2K}h_3^K
(\det P_{24})^2\det P_{33}.
\tag{11}
\]

The sign and constants in (11) are retained; a convention using logarithmic multiplicative holonomies multiplies this determinant by $(2\pi i)^r$.

## Exact resultant factor

Let $\mathscr R=\operatorname{Res}_{E'}(A,B)$, normalized once after choosing the two theta bases and a trivialization of its resultant line. It has bidegree $(K,K)$ and vanishes precisely at a common zero.

Each matrix determinant in (11) obeys

\[
\det P_{24}=\frac{C_{24}}{\mathscr R},\qquad
\det P_{33}=\frac{C_{33}}{\mathscr R},
\qquad C_{24}C_{33}\ne0.
\tag{12}
\]

Here is a direct argument. For simple zeros $v_1,\ldots,v_K$ of $A$, write $\mathcal E_j$ for the evaluation matrix of the chosen basis of $V_j$ at these zeros. Then

\[
\det P_{24}=
\frac{\det\mathcal E_2\,\det\mathcal E_4}
{\prod_{h=1}^K A'(v_h)B(v_h)},
\qquad
\det P_{33}=
\frac{(\det\mathcal E_3)^2}
{\prod_{h=1}^K A'(v_h)B(v_h)}.
\tag{13}
\]

The evaluations are invertible by (9). The contour version (7) extends through multiple zeros of $A$ if $A,B$ remain disjoint. At a generic common zero, exactly one residue summand has a pole, of rank one, so either determinant has a simple pole. There are no other polar divisors. Finally each determinant scales by $a^{-K}b^{-K}$ under $(A,B)\mapsto(aA,bB)$. Multiplying by the resultant gives a holomorphic degree-zero function on $\mathbb P(V_{r_0})\times\mathbb P(V_{s_0})$, hence a constant. Perfectness makes it nonzero. For $K=1$ the projective product is a point and the same conclusion follows directly from (13).

It follows that

\[
\boxed{\det\mathcal H^u
=\frac{C_H}{\mathscr R^3},\qquad
C_H=(-1)^K h_2^{2K}h_3^K C_{24}^2C_{33}\ne0.}
\tag{14}
\]

This determinant is a meromorphic section of $(\det N_{\mathcal C})^{-2}$, where $N_{\mathcal C}\cong\mathbb C^{3K}\otimes\mathcal O(1)$. Its degree is $-6K$, agreeing with the degree of $\mathscr R^{-3}$. No conditioning estimate follows merely from nonvanishing of the constant.

## Full numerator and coordinate density

Let $\mathcal Z(Q)$ denote the complete unordered elliptic-gamma pair product at the physical torsion parameters. The complete Cartan factor $\mathcal I_1^{N-1}/N!$ is independent of $Q$ and will be restored below.

On the regular component every root period shift multiplies the pair product by $\mathcal A_i=1$. Permutation symmetry then makes $\mathcal Z$ a well-defined meromorphic function on the compact projective component. The following divisor calculation is the full-numerator argument communicated by the parent route.

* At a generic double root of $Q$, the vector pair factor has a quadratic zero in the root separation, hence a simple zero on the discriminant in coefficient coordinates.
* A generic common zero of $A,B$ creates a complete five-orbit of roots. Choosing horizontal representatives, its five adjacent pairs supply five simple scalar poles. The doubled-flavor arguments at the other contacts equal $p$ and are regular and nonzero. Therefore the numerator has a fifth-order pole on the common-zero resultant.
* On this component every possible chiral-pair collision forces a complete five-orbit, and there are no additional polar divisors.

Write $\mathscr D(Q)$ for the fixed-Abel elliptic discriminant. It has degree $2N=10K$, whereas $\mathscr R^5$ has degree $10K$. The quotient of the two meromorphic functions with matching divisors is constant on the compact projective space. Hence

\[
\boxed{\mathcal Z(Q)=C_Z\frac{\mathscr D(Q)}{\mathscr R(A,B)^5},\qquad C_Z\ne0.}
\tag{15}
\]

The normalization is fixed by evaluating the displayed ratio at any regular reference pair. No overall gamma constant is set to one.

There is a matching exact coordinate identity. Let $X$ be the ordered fixed-Abel root space and $\nu_u$ its nonzero holomorphic volume form. Under a permutation of the roots it acquires the permutation sign, so $\nu_u^{\otimes2}$ descends to the unordered coefficient space $\mathbb P(V_N)$. Near a generic collision the quotient coordinate is $s=(u_i-u_j)^2$; consequently the descended square volume has a simple pole on $s=0$. It has no other divisorial pole. Since the discriminant is a section of $\mathcal O(2N)=K_{\mathbb P(V_N)}^{-2}$,

\[
\boxed{\nu_u^{\otimes2}=C_{\rm vol}\,
\frac{\Omega_{\mathbb P(V_N)}^{\otimes2}}{\mathscr D(Q)},\qquad C_{\rm vol}\ne0.}
\tag{16}
\]

The local symbol $\Omega$ denotes the canonical coordinate frame, with the usual changes between projective charts. Equation (16) also follows by multiplying the local square Jacobian by the discriminant and using compactness; higher collision strata have codimension at least two and introduce no new divisor.

Combining (14)–(16) proves (1), with the full Cartan prefactor and the chosen logarithmic-coordinate factors included in $C_N$. In particular the normal residue density extends across $\mathscr D(Q)=0$ whenever $\mathscr R\ne0$. This is an algebraic cancellation in the reduced density; it does not remove a collision tube from the original contour without its accompanying transport.

An entirely explicit normalization of (1) is available. Choose an affine section coordinate chart $q=(v,t)$, where $v\in\mathbb C^r$ is normal and $t\in\mathbb C^d$ tangent. Let $w_i=\log(z_i/z_N)$ be the quotient logarithmic holonomies and set

\[
J_w=\det\frac{\partial(w_1,\ldots,w_n)}{\partial(q_1,\ldots,q_n)}.
\]

Use the potential $\Phi_w=2\pi i\Phi_u$, whose gradient in $w$ is $(\log\mathcal A_i)_{i=1}^n$. At a regular reference pair $(A_*,B_*)$ one has

\[
\boxed{C_N=
(-1)^n\frac{\mathcal I_1^{n}}{N!}
\frac{\mathcal Z(Q_*)J_w(Q_*)^2}
{\det\partial_v^2\Phi_w(Q_*)}
\,\mathscr R(A_*,B_*)^2.}
\tag{17}
\]

The coordinate frame for the normal and tangent variables, and the resultant normalization, are held fixed in this expression. The sign converts $1-\mathcal A_i$ to $\log\mathcal A_i$. The factor $J_w$ includes every $2\pi i$ and quotient-to-determinant-one normalization; none is omitted from (17).

## Amplitude-ratio coordinate

On a chart choose normalized nonzero sections $\widehat A,\widehat B$ and write

\[
Q=\widehat A+c\widehat B,\qquad c\ne0.
\]

Let $a_1,\ldots,a_{K-1}$ and $b_1,\ldots,b_{K-1}$ be their projective coefficient coordinates. The coefficient change from $(a,b,c)$ to the affine coordinates of $Q$ has Jacobian $c^{K-1}$, while

\[
\mathscr R(\widehat A,c\widehat B)=c^K\mathscr R(\widehat A,\widehat B).
\]

Therefore (1) is exactly

\[
\boxed{\rho_0=C_N
\frac{\bigl(\Omega_a\wedge\Omega_b\wedge dc/c\bigr)^{\otimes2}}
{\operatorname{Res}(\widehat A,\widehat B)^2}.}
\tag{18}
\]

In particular, at $K=1$ the reduced density is a nonzero constant times $(dc/c)^2$. A physical tangent residue still needs the remaining Bethe equation or an excess-current prescription; $(dc/c)^2$ has no integral over a one-cycle by itself.

## Exact local physical-regulator reduction

Now let the scalar regulator be positive, with

\[
b=\frac25-\frac{i\delta}{4\pi},\qquad
\delta_N=\frac{\beta}{N^2},
\]

and retain the complete physical gamma numerator $\mathcal Z_\delta$. Introduce the actual auxiliary Bethe twists through $\kappa_i=e^{-\eta_i}$, so the twisted equations are $\log\mathcal A_i=\eta_i$. In the section chart the corresponding potential is

\[
\Phi_{\delta,\eta}(v,t)
=\Phi_{w,\delta}(v,t)-\sum_{i=1}^n\eta_i w_i(v,t).
\tag{19}
\]

The normal Hessian at $(\delta,\eta)=(0,0)$ is invertible by (14). The holomorphic implicit-function theorem consequently gives a unique local analytic normal solution

\[
\partial_v\Phi_{\delta,\eta}=0,
\qquad v=\nu(t,\delta,\eta).
\tag{20}
\]

Define the complete reduced potential and gradient

\[
\psi_{\delta,\eta}(t)
=\Phi_{\delta,\eta}(\nu(t,\delta,\eta),t),
\qquad G_{\delta,\eta}=\partial_t\psi_{\delta,\eta}.
\tag{21}
\]

Every full twisted solution in this neighborhood is equivalent to a zero of $G_{\delta,\eta}$. No normal equation is omitted. The exact normal density is

\[
\boxed{\rho_{\delta,\eta}(t)=
(-1)^n\frac{\mathcal I_1(\delta)^n}{N!}
\left.
\frac{\mathcal Z_\delta(v,t)J_w(v,t)^2}
{\det\partial_v^2\Phi_{\delta,\eta}(v,t)}
\right|_{v=\nu(t,\delta,\eta)}.}
\tag{22}
\]

It is a local analytic deformation of (1). All gamma factors and source modes remain in (22).

For a generic twist making a complete local zero group isolated, the group's physical residue is exactly the Grothendieck residue of

\[
\boxed{\rho_{\delta,\eta}(t)
\frac{dt_1\wedge\cdots\wedge dt_d}
{(2\pi i)^d\,G_{\delta,\eta,1}(t)\cdots G_{\delta,\eta,d}(t)}.}
\tag{23}
\]

The equality concerns the complete local group enclosed by its assigned boundary. It is not an assignment of unit weight to each zero. It remains a tangent contour integral when that contour is retained without converting it to a sum of isolated tangent residues.

The two Jacobian factors in (22) are forced by the exact residue transformation. First the volume change from $w$ to $q$ contributes $J_w$. Then the gradient transforms as

\[
\partial_q\Phi_{\delta,\eta}
=\left(\frac{\partial w}{\partial q}\right)^{\mathsf T}
(\log\mathcal A-\eta),
\]

so the denominator transformation contributes another $J_w$. Finally the $r$ normal residues give the reciprocal normal Hessian in (22). At an ordinary zero, replacing $1-e^{\log\mathcal A_i-\eta_i}$ by $-(\log\mathcal A_i-\eta_i)$ changes the numerator by a unit equal to one modulo the full ideal. The complete-intersection residue therefore retains only the displayed sign. Equality at degenerate isolated groups follows by a common generic perturbation and contour continuity.

This derivation does not apply the isolated-root formula to a continuous component. If $G_{\delta,0}$ has a positive-dimensional zero set, (23) must keep its genuine tangent current or a common twist continuation with all boundary terms. Setting $\eta=0$ in a denominator that vanishes identically does not define an index contribution.

The first physical regulator derivative of the full Bethe equations vanishes on the boundary component. Consequently $\nu(t,\delta,0)=O(\delta^2)$ and $G_{\delta,0}$ begins at order $\delta^2$ on a fixed regular patch. These local statements have rank-dependent radii and constants. They are not uniform estimates at $\delta_N$. In particular the second-order tangent potential is independent of the relative amplitude coordinate, as the complementary tangent-regulator calculation shows; it cannot supply $d$ independent order-$\delta^2$ denominator bounds.

## Remaining physical issue

Equation (22) reduces the actual regulated local residue problem to a concrete tangent system. Equation (1) evaluates its boundary density exactly and removes the discriminant from that density. Neither statement identifies the tangent cycle induced by the original gauge torus. The exact period-current completion retains all proper-face terms before twist removal, as in the pinned [physical current closure](../../n4-sym-index-dressed-entropy/work/finite-beta-bethe-current-closure.md).

Three quantitative inputs remain for a contribution bound: a rank-uniform neighborhood for (20), a bound for the complete tangent current in (23), and the physical normalization constant (17), including its large-rank scale. A number of roots or the divisor order of the density cannot substitute for these inputs. The original problem also retains the fourth charge absent from the specialization $p=q$.

The normal determinant and reduced density above are exact new calculations; they do not establish a completed original-cycle component amplitude or an entropy lower bound. The residue-pairing method extends the pinned three-torsion normal calculation in [one-nome-regular-family-normal-form-36.md](../../n4-sym-index-dressed-entropy/work/one-nome-regular-family-normal-form-36.md), with the three fifth-torsion blocks and their actual constants derived here.
