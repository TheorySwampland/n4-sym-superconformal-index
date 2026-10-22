# Physical source class in a theta coefficient system

Date: 2026-10-22. The actual Bethe equations admit a coefficient-space presentation with a cubic target, a projective space of theta sections, and an auxiliary variable that enters linearly. An explicit third-torsion mark makes the auxiliary multiplication block injective over the entire projective base. Its natural compactification has no zero at auxiliary infinity. Thus the model does not require a claim that a soft map remains cubic after hard modes have been eliminated.

The physical source has an exact coefficient-space formula on the finite-target region. It contains the full off-shell target cofactor, not only its value at a Bethe point. The two evaluation Vandermonde factors cancel against the physical vector factor. A norm-cofactor formula makes the result symmetric in the roots. Regular-factor transport, finite canonical trace, and adapted period-overlap homotopies retain the full Koszul class on proper or relative support. A circulation estimate extends the holomorphic source coefficient and every lower Dolbeault component across mixed chiral contact and root collision on the finite-target resolution.

The global marked cubic zero set can contain nonphysical zeros. Its unweighted trace is not the physical trace. The transported class and its support data must be retained. No uniform norm bound for the complete growing-rank class or its proper soft group is proved here. In particular, the explicit proper model and its exponential geometric degree budget do not supply an isolating collar for the physical soft group. The deductions await independent review.

## Physical model and normalization

Initially take the full actual model with

$$
L=N,\qquad p=e^{-\beta-i\pi/5},\qquad
a=e^{-4\pi i/5-\delta_N/2},\qquad
\delta_N=\beta/N^2.
\tag{1}
$$

The multiplier is exactly

$$
R(x)=
\frac{\theta(a^2x;p)\theta(x/a;p)^2}
{\theta(x/a^2;p)\theta(ax;p)^2},\qquad
R(1)=-1.
\tag{2}
$$

Its physical symmetric pair source is the full elliptic-gamma kernel. Write

$$
\mathcal W(z)=\mathcal H_\chi(z)\,\mathcal V_\theta(z),
$$
$$
\mathcal V_\theta(z)=
\prod_{i<j}\theta(z_i/z_j;p)\theta(z_j/z_i;p),
$$
$$
\mathcal H_\chi(z)=\prod_{i<j}
\Gamma(a^2z_i/z_j)\Gamma(a^2z_j/z_i)
\Gamma((p/a)z_i/z_j)^2\Gamma((p/a)z_j/z_i)^2.
\tag{3}
$$

All gamma nomes in (3) are \(p\). The vector identity used here is exact:

$$
\frac1{\Gamma(x)\Gamma(x^{-1})}
=\theta(x;p)\theta(x^{-1};p).
\tag{4}
$$

Keep the independent targets \(f_i=1-A_i\), \(i<L\), with
\(A_i=\prod_{j\ne i}R(z_i/z_j)\). No change to logarithmic targets is hidden in the formulas below. The logarithms appear only in the physical descent cocycle of [source descent](finite-beta-koszul-source-descent.md).

Fix a determinant characteristic \(Z\) and use local determinant-one coordinates

$$
t_i=\log z_i,\qquad
t_L=\log Z-\sum_{i<L}t_i,\qquad d=L-1.
\tag{5}
$$

The raw local source in these coordinates is \(\mathcal W\,dt_1\cdots dt_d\). If it is obtained by pulling back the physical reference-particle form in \(v_i=t_i-t_L\), it has the additional factor

$$
J_{\rm center}=\det\frac{\partial v}{\partial t}=L.
\tag{6}
$$

This factor is separate from the Weyl factor. Globally, the complex determinant-fixed cover of the common-translation quotient has kernel \(E[L]\) and degree \(L^2\). A trace over all of these center lifts must therefore be divided by \(L^2\), using the pulled-back physical class. On the real determinant-one torus, the corresponding cover has degree \(L\). These are different comparisons. The period cocycle on the complex cover is the pulled-back cocycle; it must not be replaced by a new single-character convention.

The coefficient map from ordered determinant-fixed roots to their unordered divisor has degree \(L!\) away from collision. Its finite canonical trace cancels the inherited \(1/L!\) exactly. At collision this is the finite quotient trace, not a newly inserted stabilizer factorial. A local calculation on only one chosen center lift does not include either of the complete-center covering factors. The original conventions are recorded in [current closure](finite-beta-bethe-current-closure.md).

## Theta equation and explicit mark

Let \(M\) be the degree-\(L\) theta line with characteristic \(Z\), and put

$$
V_r=H^0(E,M^r),\qquad \dim V_r=rL.
$$

For

$$
Q(x)=\prod_{i=1}^L\theta(x/z_i;p),
$$

define cubic sections of \(M^3\):

$$
B_Q(x)=Q(x/a^2)Q(ax)^2,\qquad
C_Q(x)=Q(a^2x)Q(x/a)^2,
$$
$$
F_Q=B_Q+C_Q.
\tag{7}
$$

At a simple root \(z_i\), the exact target identity is

$$
F_Q(z_i)=B_Q(z_i)(1-A_i),\qquad
C_Q(z_i)=-A_iB_Q(z_i).
\tag{8}
$$

Thus the regular Bethe equations are equivalent to

$$
F_Q=QT,\qquad T\in V_2.
\tag{9}
$$

The scalar equivalence is \((Q,T)\sim(cQ,c^2T)\). The complete equation (9) has one redundant target after the determinant and projective scale are fixed. The following mark removes one coefficient while keeping a genuine cubic system.

Choose a nontrivial third root of unity \(\zeta_3\), a lift \(b\) with

$$
b^L=\zeta_3 Z,
$$

and set

$$
\boxed{e_*(x)=\theta(x/b;p)^{3L}\in V_3.}
\tag{10}
$$

No nonzero \(Q\in V_1\) divides \(e_*\). Such a division would force
\((Q)=L[b]\), whereas its characteristic would then be \(b^L=\zeta_3Z\), not \(Z\). This is an explicit divisor obstruction, not a genericity assumption about a leading coefficient.

In a projective chart \(q=Q/s\), \(\ell(q)=1\), use the corresponding normalized \(T\). The marked equations are

$$
\boxed{
G(q,T)=\operatorname{pr}_{V_3/\mathbb Ce_*}(F_q-qT)=0.
}
\tag{11}
$$

There are \(3L-1\) equations and \((L-1)+2L=3L-1\) variables. Each equation is cubic in the coefficients of \(q\), plus a term bilinear in \(q,T\).

The projection can be given by actual jets. In the local coordinate \(x=be^u\), the following maps are isomorphisms:

$$
V_1\longrightarrow J_b^{L-1}(M),\qquad
V_2\longrightarrow J_b^{2L-1}(M^2),
$$
$$
\boxed{
V_3/\mathbb Ce_*\longrightarrow J_b^{3L-2}(M^3).
}
\tag{12}
$$

For the first two maps, the possible kernel would be a section of the nontrivial degree-zero line \(M^r(-rL[b])\), \(r=1,2\). For the last, the kernel in \(V_3\) is the one-dimensional space \(H^0(M^3(-(3L-1)[b]))\), already containing \(e_*\). Thus it is exactly \(\mathbb Ce_*\).

These frames can also be written explicitly. Put \(y=x/b\), \(\kappa=\partial_u\theta(e^u;p)|_{u=0}\), and

$$
K_\rho(u)=
\frac{\kappa\theta(\rho e^u;p)}{\theta(\rho;p)\theta(e^u;p)}
=\frac1u+O(1).
$$

For \(r=1,2\), the sections

$$
\theta(y;p)^{rL}
\frac{(-1)^j}{j!}\partial_u^jK_{\zeta_3^r}(u),
\qquad 0\le j<rL,
\tag{13}
$$

form a basis of \(V_r\). Their jet matrix is triangular after ordering by vanishing order, with nonzero diagonal. For \(V_3\), use \(e_*\) together with \(\theta(y;p)^{3L}\) times the normalized derivatives of
\(-\partial_u^2\log\theta(e^u;p)\), whose principal parts are \(u^{-j}\), \(2\le j\le3L\). This supplies the jet quotient in (12) without an unspecified monic theta polynomial.

## Proper auxiliary model

On \(\mathbb P(V_1)\), the normalized auxiliary section is a coordinate in

$$
\mathcal E_T=V_2\otimes\mathcal O(2).
$$

The target bundle is

$$
\mathcal E_G=(V_3/\mathbb Ce_*)\otimes\mathcal O(3).
$$

Multiplication by \(q\), followed by the projection in (11), is an injective bundle map

$$
0\longrightarrow\mathcal E_T
\xrightarrow{\ m_q\ }\mathcal E_G
\longrightarrow\mathcal C_*\longrightarrow0,
\qquad \operatorname{rank}\mathcal C_*=L-1.
\tag{14}
$$

Injectivity follows from (10). In the jet frame it also follows from
\(\operatorname{ord}_b q\le L-1\) and
\(\operatorname{ord}_b T\le2L-1\): a nonzero product cannot vanish through jet order \(3L-2\).

The zero scheme of (11) is the graph of the unique \(T\) over the zero scheme of

$$
\sigma_*=[F_q]\in H^0(\mathbb P(V_1),\mathcal C_*).
\tag{15}
$$

In particular, it is proper. Equivalently, compactify the auxiliary bundle by \(\mathbb P(\mathcal O\oplus\mathcal E_T)\). At its infinity divisor the equations would require \(qT\in\mathbb Ce_*\), impossible for nonzero \(q,T\). No assertion that this proper zero scheme is zero-dimensional is made.

The auxiliary elimination is globally regular as a bundle operation. It is not elimination of the physical hard Fourier modes, and does not introduce a degree bound for their nonlinear implicit graph. Keeping (11), or keeping the quotient bundle (14), avoids that degree issue.

The bundle has the explicit Chern class

$$
\boxed{
c(\mathcal C_*)=
\frac{(1+3H)^{3L-1}}{(1+2H)^{2L}},
\qquad H=c_1(\mathcal O(1)).
}
\tag{16}
$$

Its top intersection number is
\(D_L=[H^{L-1}]c(\mathcal C_*)\). A coarse coefficient estimate gives
\(0\le D_L\le86^L\). This bounds the geometric intersection budget of a transverse global deformation. It is not a bound on the norm of the physical trace or a prescription for replacing its higher Koszul terms by an unweighted point sum.

## Exact root and target Jacobian

In a projective chart, write \(q=Q/s\), \(\ell(q)=1\), and let \(e_\alpha\), \(1\le\alpha\le d\), be the coefficient tangent frame in \(\ker\ell\). Put

$$
\kappa_i=(x\partial_xq)(z_i)
=\frac\kappa s\prod_{j\ne i}\theta(z_i/z_j;p),
\qquad E_{i\alpha}=e_\alpha(z_i),\quad i<L.
$$

Differentiating \(q(z_i)=0\) gives the exact coordinate Jacobian

$$
\boxed{
J_{\rm root}=\det\frac{\partial c}{\partial t}
=(-1)^d\frac{\prod_{i<L}\kappa_i}{\det E},
\qquad
\prod_{i=1}^L\kappa_i
=\left(\frac\kappa s\right)^L\mathcal V_\theta.
}
\tag{17}
$$

Let

$$
\mathcal R_q=V_3/(qV_2).
$$

Because \(e_*\notin qV_2\), choose a local full quotient frame
\((r_1,\ldots,r_d,e_*)\) of \(\mathcal R_q\). Let \(H_*\) be its \(L\)-by-\(L\) evaluation matrix at all roots. On a chart with \(e_L=e_*(z_L)\ne0\), evaluation modulo the mark is

$$
(T_*)_{i\alpha}=r_\alpha(z_i)-\frac{e_i}{e_L}r_\alpha(z_L),
\qquad e_i=e_*(z_i),
$$
$$
\boxed{\det T_* =\frac{\det H_*}{e_L}.}
\tag{18}
$$

To retain the off-shell target change, write \(B_i=B_q(z_i)\). The identity \(\prod_iA_i=1\) gives

$$
f_L=\sum_{j<L}h_j f_j,\qquad
h_j=-\prod_{r\le j}A_r^{-1}.
\tag{19}
$$

Consequently the marked root values are related to the independent physical targets by the actual holomorphic matrix

$$
g_i=B_i f_i-\frac{e_i}{e_L}B_L f_L,
$$
$$
(A_*)_{ij}=B_i\delta_{ij}-\frac{e_i}{e_L}B_L h_j.
\tag{20}
$$

This matrix need not be invertible. Its determinant, including the missing evaluation row, is

$$
\boxed{
U_*=e_L\det A_*
=e_L\prod_{i<L}B_i
-B_L\sum_{j<L}e_jh_j
\prod_{\substack{i<L\\i\ne j}}B_i.
}
\tag{21}
$$

Every \(h_j\) is a unit on the finite nonzero Bethe target. Formula (21) is an off-shell formula; replacing \(h_j\) by \(-1\) would lose part of the source class.

Combining (17)–(21) gives

$$
\boxed{
\mathcal V_\theta
\frac{\det(T_*^{-1}A_*)}{J_{\rm root}}
=(-1)^d\left(\frac s\kappa\right)^L
\Gamma_* U_* ,
\qquad
\Gamma_* =\frac{\kappa_L\det E}{\det H_*}.
}
\tag{22}
$$

Thus the physical scalar coefficient in this target frame is the right side of (22) times the full \(\mathcal H_\chi\), with the center factor from (6) when that convention is used. No determinant has been replaced by its modulus.

## Intrinsic collision cancellation

The ratio \(\Gamma_*\) in (22) has a nonzero holomorphic extension through root collision in these genuine local frames. Let \(D=(q)\), including its multiplicity. The residue sequence is

$$
0\longrightarrow V_1/\mathbb Cq
\longrightarrow H^0(M|_D)
\xrightarrow{\ \rho_q\ }\mathbb C\longrightarrow0,
$$
$$
\rho_q(v)=\sum_D\operatorname{Res}\left(\frac vq\frac{dx}x\right).
\tag{23}
$$

Choose \(n\) with \(\rho_q(n)=1\). The nonzero evaluation wedge
\(\operatorname{ev}e_1\wedge\cdots\wedge\operatorname{ev}e_d\wedge n\)
has value \(\kappa_L\det E\) in the separated-root frame. The full quotient evaluation wedge has value \(\det H_*\). In the local algebra of a repeated divisor, use Hermite evaluation frames instead. Both wedges stay nonzero and acquire the same confluent evaluation Vandermonde. Their ratio therefore extends.

This is a local section of

$$
\det H^0(M|_D)\otimes\det H^0(M^3|_D)^{-1},
\tag{24}
$$

with its stated frames. It is not a global scalar trivialization. The two Vandermonde factors have been canceled by (22), rather than omitted from the measure.

## Symmetric norm cofactor

The reference-particle expression (21) can be averaged exactly over the finite root quotient. Let \(\mathcal A_D=H^0(\mathcal O_D)\), and interpret the norm of a section restricted to \(D\) as its determinant in the corresponding norm line. The elementary reciprocity identity gives, for every regular root configuration,

$$
\boxed{\operatorname{Nm}_D(B_q-F_q)=\operatorname{Nm}_D(B_q).}
\tag{25}
$$

Indeed, \(B_q-F_q=-C_q\), and the product of all self-including pair multipliers is \((-1)^L\). Equation (25) extends as an identity of theta sections.

The Weyl average of (21) is

$$
\boxed{
\overline U_*=
\int_0^1 d\operatorname{Nm}_D(B_q-tF_q)[e_*],dt.
}
\tag{26}
$$

Here \(d\operatorname{Nm}[e_*]\) is the directional derivative of the determinant. It is polynomial in the entries of its argument; (26) has no division by \(B_q\). To verify the average at distinct roots, note that
\(-h_i=\prod_{j>i}A_j\). For a fixed omitted root, averaging over the order of all other roots gives

$$
\frac1L\sum_{r=0}^{L-1}
\frac{e_r(A_{j\ne i})}{\binom{L-1}{r}}
=\int_0^1\prod_{j\ne i}[t+(1-t)A_j],dt.
$$

Multiplying by the remaining \(B_j\)'s gives (26). This also proves that the averaging retains the off-shell information.

On a flattened physical period chart, after the inherited Weyl normalization, the coefficient source is therefore

$$
\boxed{
\Omega_{\rm coeff}
=J_{\rm center}(-1)^d
\left(\frac s\kappa\right)^L
\mathcal H_\chi\,\Gamma_*\,\overline U_*
\,dc_1\wedge\cdots\wedge dc_d.
}
\tag{27}
$$

The optional complete-center covering normalization discussed after (6) remains separate. At an ordinary Bethe point,
\(\overline U_*=(\prod_iB_i)\sum_i e_i/B_i\), but (27) uses the entire expression (26).

## Canonical class transport

Formula (27) is the holomorphic core of the transported class, not a replacement for its period gluing. The transport is performed in the following order.

1. Pull back the actual physical finite-target cocycle, with its chosen center convention. If a local period gauge is flattened, retain the compactly supported homotopy of [full class transport](finite-beta-packet-full-class-transport.md), equation (22).
2. Add the \(2L\) auxiliary variables and their regular Koszul factors. This is a regular-factor trace equivalence, with the auxiliary period coordinates set to zero.
3. Transport the actual target, including (19), by complementary Koszul maps. For \(g=A f\), the degree-\(-j\) map is \(\det(A)\bigwedge^jA^{-T}\), interpreted as complementary minors. No inverse of \(\det A\) is required.
4. Use (22)–(24) for the root quotient and take the finite canonical trace of every Dolbeault component and every overlap homotopy. Averaging the complete class gives (26) in its holomorphic core.
5. Use the regular auxiliary equivalence (14) to pass between the cubic model and the quotient-bundle model. The full class, rather than only (27), is the object being passed through this equivalence.

On the chiral-regular region these are exact maps of the physical Dolbeault–Koszul complexes. They apply to a positive-dimensional fiber and to a proper or compatible relative group. The intrinsic collision cancellation supplies their holomorphic inner representative at a repeated root. The adapted extension below supplies smooth representatives and coherent overlap homotopies on the resolved finite-target contact locus as well.

For an explicit auxiliary source factor, choose local lifts of a frame of \(\mathcal C_*\), and let \(S_*\) be the frame matrix whose columns are first \(m_q\) applied to the \(2L\) auxiliary basis vectors and then these quotient lifts. In the fixed target frame (12), the lifted source is

$$
\boxed{
\Omega_G=\det S_*\,\Omega_{\rm coeff}
\wedge dT_1\wedge\cdots\wedge dT_{2L}.
}
\tag{28}
$$

The auxiliary derivative is \(-m_q\). Since \(2L\) is even, its regular residue removes exactly the factor in (28), with the displayed source/target order. On overlaps, the determinant-line identity

$$
K_{\operatorname{Tot}(\mathcal E_T)}\otimes\det\mathcal E_G
\simeq
\pi^*(K_{\mathbb P(V_1)}\otimes\det\mathcal C_*)
\tag{29}
$$

is the coordinate-free version of this calculation. The source line on the right is \(\mathcal O(4L-3)\); this identifies its homogeneous degree, but does not say that the complete physical period class is represented by one global scalar polynomial.

The marked system can have zeros with \(F_q-qT=c e_*\), \(c\ne0\). Even at a physical zero, the scalar
\(\sum_i e_i/B_i\) can vanish. Neither event invalidates the complementary source map. Away from the physical zero set, the original Koszul complex is contractible, so its transported class is zero there. Locally this is also visible from the adjugate identity: when one original equation is a unit, the transported determinant source lies in the marked equation ideal. Thus a complete marked group carries the physical class with zero class on its extraneous part. Discarding that class and tracing all marked zeros with an arbitrary scalar numerator would be a different calculation.

## Finite-target contact estimate

There is a useful extension statement for the holomorphic coefficient (27). Consider a divisorial valuation over the finite nonzero Bethe target for the actual family (1). Unwrap every contact component into levels \(k_i\), as in [finite-target regularity](finite-beta-finite-target-regularity.md). This is possible because the actual flavor has order \(20N^2\), larger than the range of the contact graph.

Write \(r_{ij}\) for the contact order, and let \(S_1\) and \(S_2\) be the sums of \(r_{ij}\) over unordered adjacent-level and two-level contacts, respectively. Let
\(b_i=\nu(B_i)\), \(c_i=\nu(C_i)\). Finite-target units give \(b_i=c_i\).

Orient a two-level contact upward with flow \(r_{ij}\), and an adjacent-level contact downward with flow \(2r_{ij}\). Incoming and outgoing flow at vertex \(i\) are \(b_i\) and \(c_i\). This is a nonnegative circulation. Weighted conservation of the levels gives

$$
S_2=S_1,\qquad \sum_i b_i=S_2+2S_1=3S_2.
$$

Every simple directed cycle contains an upward two-level edge. Decomposing the circulation into simple cycles therefore gives

$$
\boxed{\max_i b_i\le S_2.}
\tag{30}
$$

The chiral density in (3) has valuation \(-S_2\); the equal-level vector zeros have already been removed. Every term in (21) contains all but one of the \(B_j\)'s, with the same valuation if a \(B_j\) is replaced by \(-C_j\). Therefore

$$
\boxed{
\nu(U_*)\ge2S_2,\qquad
\nu(\mathcal H_\chi U_*)\ge S_2\ge0.
}
\tag{31}
$$

The same holds for (26). The local determinant-line section \(\Gamma_*\) is a unit, and a valid projective chart has \(s\ne0\). Hence (27) extends holomorphically on the finite-target resolution, including mixed chiral contact and root collision. This argument uses neither a remaining vector zero nor a discrepancy gain from the canonical differential. Period changes of the unwrapped representative multiply the valuation calculation by units.

## Complete contact descent

The coefficient estimate (31) alone would not prove extension of the lower Dolbeault components. They can be controlled using a specific adapted period cover.

Choose a chart centered at a finite-target contact configuration and shrink it so that a contact divisor absent at its center does not enter the chart. Its contact components have unwrapped lifts
\(z_i=b_Ca^{k_i}e^{\xi_i}\). Before coefficient transport, change the physical period gauge so that every particle in a component has one common period coordinate \(\rho_C\). This is an allowed change of the original physical class by the period-gauge homotopy. It is performed on the original resolved space; regularity of its later coefficient transport is not assumed.

One can choose \(\rho_C\) smoothly in the coefficient coordinates. Use a local logarithm of the cluster norm \(\prod_{i\in C}z_i\), divide by \(|C|\), subtract the constant average level times \(\log a\), and take the usual imaginary-part period coordinate. The cluster norm and its local algebra idempotent are holomorphic through within-cluster collisions. With a reference-particle gauge, subtract the anchor-cluster center and omit that cluster. This avoids differentiating antiholomorphic individual roots through an inverse root Jacobian.

At any valuation center in an overlap, its actual contact component is contained in each chart's chosen component, by the no-new-contact condition. Two genuinely unwrapped lifts differ by a common original period on that connected component. Therefore both adapted gauges and their difference are constant within it. Their exterior descent has the form

$$
\Theta=\sum_C(\bar\partial\rho_C)V_C,
\qquad
V_C=-\sum_{i\in C}g_i e_i,
\qquad g_i=\frac{\log A_i}{1-A_i},
\tag{32}
$$

with the reference convention understood. The \(g_i\)'s are holomorphic units near the untwisted target. Since \(V_C\wedge V_C=0\), every exterior term selects at most one original equation index in each contact component.

There is an exact exterior version of (22). Write \(C_*=T_*^{-1}A_*\). Then

$$
\boxed{
\frac{\mathcal V_\theta}{J_{\rm root}}
\det C_*\,\bigwedge^q C_*^{-T}
=(-1)^d\left(\frac s\kappa\right)^L
\Gamma_*e_L
\bigwedge^q T_*^T
\left[\det A_*\,\bigwedge^q A_*^{-T}\right].
}
\tag{33}
$$

The bracket is interpreted by complementary minors, so it is valid even when \(\det A_*=0\). Only forward evaluation occurs in \(T_*^T\). More precisely, each entry of their combined exterior product is a generalized Cramer determinant: replace the selected columns of \(A_*\) by selected columns of \(T_*\). The entire horizontal matrix \([A_*,T_*]\) is one rank-one update of \([\operatorname{diag}(B_i),E_{m eval}]\), with common column \(e/e_L\). Each mixed determinant is therefore affine in \(e_L^{-1}\), and the displayed \(e_L\) clears the combined expression in every degree. Clearing the two factors separately would not prove this. The only root/evaluation discriminant ratio is the already extended \(\Gamma_*\).

The matrix \(A_*\) is a diagonal matrix in the \(B_i\)'s plus a rank-one matrix. Each complementary minor consequently uses at most one rank-one correction. If \(I\) is the set of selected original equation indices, its valuation is bounded below by

$$
\sum_i b_i-\sum_{i\in I}b_i-\max_j b_j.
\tag{34}
$$

The adapted exterior product has at most one index of \(I\) in each contact component. Applying (30) componentwise gives
\(\sum_{i\in I}b_i\le\sum_C S_{2,C}=S_2\). Combining (34) with
\(\sum b_i=3S_2\), \(\max b_i\le S_2\), and
\(\nu(\mathcal H_\chi)=-S_2\) proves a nonnegative order for every transported coefficient, in every exterior degree.

The same argument controls the transition homotopy: its factor
\(\Psi=-\sum_C\sigma_CV_C\) uses exactly the same \(V_C\)'s as (32), so it cannot introduce a second selected index in that component. For multiple overlaps, use simplex interpolation among the adapted gauges. All differences remain component-constant at the valuation center, and the same exterior argument controls every higher transition homotopy.

Thus the entire descended Dolbeault representative and its coherent overlap data extend smoothly on the resolved finite-target space, with no polar holomorphic coefficient. Positive Dolbeault-degree forms are not being called holomorphic. Finite canonical trace and the holomorphic determinant-line comparison then carry this complete class to the coefficient resolution. This supplies the contact extension needed for proper groups containing positive-dimensional or mixed-contact pieces; it is stronger than extension of (27) alone.

The resulting class can be written intrinsically as

$$
\boxed{
[\beta_*]\in
\mathbb H^0_{\rm phys}
\left(\mathbb P(V_1),
K_{\mathbb P(V_1)}\otimes\det\mathcal C_*
\otimes K(\sigma_*)\right),
}
\tag{35}
$$

where the subscript records the transported proper or relative physical support and its overlap data. A common resolution can be used in (35). Its proper trace is the physical trace with the explicitly stated Weyl and center conventions. The corresponding class in the cubic model is obtained by (28)–(29). Changing the mark or the coefficient frame changes its presentation through the same complete class transport; it does not authorize changing the support or replacing the class by an arbitrary numerator on the marked zero scheme.

## Growing-rank consequence and remaining bound

The full actual model can be kept in dimension \(3N-1\) with degree-three coefficient equations, explicit jet frames, and no auxiliary zero at infinity. This is an alternative to eliminating the hard Fourier variables and then assuming that their soft map has bounded degree. The dimension grows with \(N\); none of the constructions above treats it as fixed.

On the fixed original torus, the normalized Kronecker-derivative bases (13) and their finite jet inverses have explicit analytic estimates from a fixed punctured disk. Structure coefficients and their required finite jets can therefore be estimated with growing-order Cauchy bounds. This controls the construction of the cubic model. It does not automatically control a determinant of a growing matrix, the physical gamma density on a complete marked group, or a projection of its period class to a small soft group.

The geometric budget (16) has logarithm \(O(N)\), and the natural source-line degree in (29) is linear in \(N\). A quantitative use still requires a bounded representative of the actual class in that line and a controlled proper support. The [actual hard partial-source tube](finite-beta-cyclic-hard-partial-source.md) supplies a separate analytic source and growing-jet budget while retaining all selected soft blocks. Combining that tube with this coefficient presentation still requires bounds for the actual frame comparison and the proper support. The absence of auxiliary infinity does not supply the missing physical collar: the marked compact zero scheme can contain other physical and nonphysical components far from the packet neighborhood.

For an \(H'\)-fixed model with \(L< N\), the theta equation remains exact with the inherited original flavor. However, its scalar packet source restriction is not the full lower-dimensional physical class. Formula (27) can be applied to such a model only after its actual complementary source and target class have been supplied. Keeping the full \(L=N\) model avoids this hidden elimination.

The new interface is thus concrete: actual fixed-degree equations, a globally regular auxiliary block, an exact off-shell quotient source, and complete canonical class transport on the resolved finite-target region. The unresolved estimate is the complete class and support norm for the growing soft group; it is not an unspecified degree increase in the auxiliary theta formulation.
