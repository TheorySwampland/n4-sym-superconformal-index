# Two-nome functional equation for the singlet sector

Date: 2026-10-28. Twelfth analytic batch, after commit `0d46575`. Status: an exact finite-rank mixed difference with a completed exponentially small remainder, a finite balanced determinant kernel, and compatible transport of the original positive-sector current. The signed determinant current has no evaluated target rate here. The full entry, eleventh continuation, and sector carrier were read. No numerical scan, independent review, new source cutoff, shared-report edit, or commit was performed.

## Result

The ordinary-degree marker has a useful physical-dependent shift relation. Put

\[
A=p+q-pq,\qquad
L=(1-p)(1-q)f,
\qquad f=Af+L.
\tag{1}
\]

The second source is the finite alphabet

\[
\boxed{
L=x+u+v-xu-xv-uv-p-q+2pq,
\qquad pq=xuv.}
\tag{2}
\]

Let \(\mathcal B_N(z)\) be the complete rank-\(N\) gauge integral with source \(zAf\) and the original unmarked SU factor. Its original coefficient support satisfies the literal halfspace

\[
\boxed{a_1-2(a_2+a_3+a_4)\le1.}
\tag{3}
\]

Hence its entire target-window array is exactly zero for all sufficiently large ranks. Its full original four-charge Gaussian norm has the stronger evaluated bound

\[
\boxed{
\limsup_N\frac1{N^2}\log
\sup_{|z|\le2}\|\mathcal B_N(z)\|_{\kappa,\alpha_\star}
<-35,
\qquad\kappa\ge4096,}
\tag{4}
\]

where \(\alpha_\star=(1,544/3375,544/3375,0)\). All charge tails and all source modes are included. This is an ordinary logarithmic norm bound, not an added-one negative rate.

The exact remaining current is

\[
\boxed{
\mathcal D_N(z)
=E\int_{U(N)}
\operatorname{PE}[zAf\,U\otimes U^{-1}]
\bigl(\mathcal R_N(z;U,X)-1\bigr)dU,
\qquad
\mathcal I_N(z)=\mathcal B_N(z)+\mathcal D_N(z),}
\tag{5}
\]

with a finite \(N^2\)-dimensional determinant ratio \(\mathcal R_N\), given in (17). The derivative towers remain in the completed background; both derivative denominators have been removed from the defect kernel.

There is also a genuine mixed marker difference:

\[
\boxed{
\mathcal I_N(z)-\mathcal I_N(pz)-\mathcal I_N(qz)
+\mathcal I_N(pqz)
=\mathcal D_N(z)+\mathcal C_N(z).}
\tag{6}
\]

The explicit complete return \(\mathcal C_N\) in (15) has the same support (3) and Gaussian bound (4). This is a functional identity of the actual finite-rank integrals, with every term completed before physical coefficients and the Gaussian norm are taken.

After the already justified physical prefix, the old three-edge singlet current equals the negative three-edge current of \(\mathcal D_N\), up to the same complete subgravity error as before. The compatible transport is stated in (27)–(29). The finite determinant current itself remains signed and unestimated at gravity.

## Complete source and grading

Use the original variables and source

\[
q=xuv/p,\qquad
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)}=x^m+g_m,
\]
\[
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
E=\operatorname{PE}[-f]=(1-x)e^{-\sum_m g_m/m}.
\tag{7}
\]

For a virtual alphabet \(V\), notation \(\operatorname{PE}[zV\,U\otimes U^{-1}]\) means

\[
\exp\left[\sum_{m\ge1}\frac{z^mV(X^m)}m
|\operatorname{Tr}U^m|^2\right].
\]

Thus the marker is Adams-substituted, exactly as in the original ordinary-degree family. The SU factor \(E\) stays unmarked.

For an original charge \(a\), define

\[
H(a)=a_2+a_3+a_4,\qquad
w(a)=a_1-2H(a),\qquad
j(a)=2(a_1+a_2+a_3)+3a_4.
\tag{8}
\]

Every monomial of \(h\) has the form
\(u^av^bp^iq^j\), with \(a,b\in\{0,1\}\), \(i,j\ge0\), and \(a+b+i+j\ge1\), after the vacuum cancellation. Its transverse grade is positive and

\[
w=-2(a+b+i)-j\le-1.
\]

Multiplication by \(1-x\) therefore gives \(w\le0\) for every monomial of \(g=f-x\). Consequently

\[
f=x+f_{w\le0},\qquad
E=(1-x)E_{w\le0},
\tag{9}
\]

where the second factor has only nonpositive \(w\). This is sharper for the present purpose than the earlier square-root excess estimate.

The physical monomials satisfy

\[
w(p)=-2,\qquad w(q)=-1,\qquad w(pq)=-3.
\]

Since every \(f\)-letter has \(w\le1\), the complete sources

\[
Af,\quad pf,\quad qf,\quad pqf
\]

have only nonpositive \(w\). Plethystic completion and gauge integration preserve that support, including all signs. Equation (9) then proves (3) for \(\mathcal B_N(z)\) and for each of the shifted complete indices \(\mathcal I_N(pz)\), \(\mathcal I_N(qz)\), and \(\mathcal I_N(pqz)\), for every marker \(z\).

At the target,

\[
w(\alpha_\star)=1-\frac{2176}{3375}
=\frac{1199}{3375}>0.
\tag{10}
\]

Every sufficiently small fixed original window around \(N^2\alpha_\star\) is therefore disjoint from (3), through all sufficiently large integer ranks. This gives exact window vanishing, rather than only a small exponential rate.

## Complete Gaussian remainder

The support estimate also controls every charge outside the target window. Use the strict physical grading norm with \(\beta=1\). Its radii are

\[
|x|=|u|=|v|=e^{-2},\qquad |p|=|q|=e^{-3}.
\]

The full absolute letter norm is bounded by

\[
F_m(1)
\le\frac{3e^{-2m}+3e^{-4m}+2e^{-3m}+2e^{-6m}}
{(1-e^{-3m})^2}.
\]

Using \(e>2\), and retaining every mode, gives

\[
\begin{aligned}
C_B
&:=\sum_{m\ge1}\frac{2^m(2e^{-3m}+e^{-6m})F_m(1)}m\\
&\le\frac{136}{49}
\left(\frac3{15}+\frac3{63}+\frac2{31}+\frac2{255}\right)
<\frac{66232}{73500}<1.
\end{aligned}
\tag{11}
\]

For the last inequality, the bracket is less than
\(1/5+1/20+1/15+1/125=487/1500\). The same majorant covers each shifted source \(pf,qf,pqf\).

Since \(|\operatorname{Tr}U^m|^2\le N^2\), the entire marked background satisfies

\[
\sup_{|z|\le2}\|\mathcal B_N(z)\|_{\beta=1}
\le\|E\|_{\beta=1}e^{N^2C_B}.
\]

In particular, its coefficients obey
\(|b_N(z;a)|\le C_Ee^{N^2C_B+j(a)}\), uniformly on the whole disk. Here \(C_E\) is independent of rank.

Put \(n=N^2\), \(\mathbf j=(2,2,2,3)\), and \(\mathbf w=(1,-2,-2,-2)\). Completing the four-charge Gaussian square shifts its center to

\[
\alpha_\star+\frac{\mathbf j}{2\kappa},
\qquad
\mathbf w\cdot\mathbf j=-12,\qquad |\mathbf w|^2=13.
\]

An exponential tilt of the resulting lattice Gaussian, using the exact support \(\mathbf w\cdot a\le1\), proves

\[
\boxed{
\limsup_N\frac1n\log
\sup_{|z|\le2}\|\mathcal B_N(z)\|_{\kappa,\alpha_\star}
\le C_B+j(\alpha_\star)+\frac{21}{4\kappa}
-\frac\kappa{13}
\left(\frac{1199}{3375}-\frac6\kappa\right)_+^2.}
\tag{12}
\]

For completeness, the tilt bounds the restricted lattice sum by a translated full lattice Gaussian times

\[
\exp\left[-\frac{2\kappa n}{13}
\left(\frac{1199}{3375}-\frac6\kappa-\frac1n\right)_+^2\right].
\]

The translated Gaussian has polynomial size, uniformly in its center. Thus (12) controls the entire norm, including arbitrarily distant physical charges.

For \(\kappa\ge4096\),

\[
\frac{1199}{3375}>\frac{71}{200},\qquad
\frac6\kappa<\frac3{2000},\qquad
\frac{4096}{13}\left(\frac{707}{2000}\right)^2>39.
\]

Meanwhile \(C_B<1\), \(j(\alpha_\star)<8/3\), and \(21/(4\kappa)<1/3\). This proves the strict cap \(-35\) in (4). The same proof applies to the three shifted indices. Finite sums of these complete arrays have the same cap. No auxiliary Gaussian field norm or diagonal gauge replica is substituted for the original norm.

## Exact mixed marker relation

For one fixed gauge matrix, write

\[
\mathscr K_N(z;U,X)
=\operatorname{PE}[zf\,U\otimes U^{-1}],
\qquad
\mathscr H_N(z;U,X)
=\operatorname{PE}[zAf\,U\otimes U^{-1}].
\]

The multiplicative source identity (1) gives the exact finite-rank cocycle

\[
\boxed{
\mathscr K_N(z)\mathscr K_N(pqz)
=\mathscr K_N(pz)\mathscr K_N(qz)\mathcal R_N(z),
\qquad
\mathscr H_N(z)
=\frac{\mathscr K_N(pz)\mathscr K_N(qz)}
{\mathscr K_N(pqz)}.}
\tag{13}
\]

All factors use the same gauge matrix. The gauge integral of a product is not replaced by a product of gauge integrals.

Define the actual mixed difference

\[
\Delta_{p,q}\mathcal I_N(z)
=\mathcal I_N(z)-\mathcal I_N(pz)-\mathcal I_N(qz)
+\mathcal I_N(pqz).
\tag{14}
\]

Expanding the product in the following complete return gives (6):

\[
\boxed{
\begin{aligned}
\mathcal C_N(z)
=E\int_{U(N)}&\mathscr K_N(pqz)\\
&\times\left(\operatorname{PE}[zp(1-q)f\,U\otimes U^{-1}]-1\right)\\
&\times\left(\operatorname{PE}[zq(1-p)f\,U\otimes U^{-1}]-1\right)dU.
\end{aligned}}
\tag{15}
\]

Equivalently,
\(\mathcal C_N=\mathcal B_N-\mathcal I_N(pz)-\mathcal I_N(qz)+\mathcal I_N(pqz)\).
Thus this is an evaluated complete return: it has support (3) and full Gaussian cap below \(-35\), uniformly for \(|z|\le2\). The kernel identity (15) also makes its one-nome source factors explicit:

\[
p(1-q)f=\frac{pL}{1-p},\qquad
q(1-p)f=\frac{qL}{1-q}.
\tag{16}
\]

At the original target, all three shifted endpoint arrays and \(\mathcal C_N\) vanish coefficientwise on sufficiently small windows. Consequently (6) reduces there to equality of the original coefficient and the determinant-defect coefficient in (5). This uses the physical shifts before extraction; it is not a free change of the original charge labels.

## Finite balanced determinant

Let \(W=U\otimes U^{-1}\), of dimension \(n=N^2\). The finite source (2) gives

\[
\boxed{
\mathcal R_N(z;U,X)
=\frac{
\det(1-zxuW)\det(1-zxvW)\det(1-zuvW)
\det(1-zpW)\det(1-zqW)}
{\det(1-zxW)\det(1-zuW)\det(1-zvW)
\det(1-zpqW)^2}.}
\tag{17}
\]

This is an identity of the complete plethystic source. The finite determinant is not an omitted-mode approximation: all derivative modes are still in \(\mathscr H_N\), and every Adams mode of the finite alphabet is summed by (17).

The products of the numerator and denominator weight multisets are equal:

\[
(xu)(xv)(uv)pq=xuv(pq)^2=(pq)^3.
\]

Since \(\det W=1\) and the spectrum of \(W\) is reciprocal, this proves

\[
\boxed{
\mathcal R_N(z)=1+O(z^{-1})\quad(z\to\infty),
\qquad
\mathcal R_N(z;U,X)
=\mathcal R_N(z^{-1};U,X^{-1}).}
\tag{18}
\]

The second equality is rational inversion, not a permission to invert the original physical coefficient chamber.

At a fixed strict physical tuple, the complete finite-pole relation is

\[
\boxed{
\mathcal R_N(1)-1
=-\sum_{\zeta\in\operatorname{Pole}(\mathcal R_N)}
\operatorname{Res}_{z=\zeta}
\frac{\mathcal R_N(z)}{z-1}.}
\tag{19}
\]

Every scalar, transverse, and double-\(pq\) determinant pole is included with its actual multiplicity. Formula (18) fixes the infinity contribution. Multiplying (19) by the background frozen at its endpoint gives an exact finite pole representation of \(\mathcal D_N(1)\). It does not replace the variable background on a marker contour by that frozen background.

Individual residue families can have collision poles in physical parameters. Already for \(N=1\), the residue at \(z=u^{-1}\) contains a factor \((1-x/u)^{-1}\), generically uncancelled until the colliding scalar residue is included. No independent original-germ coefficient array is assigned to such an individual term here. A genuinely specified convergent mixed chamber can separate complete families, but the rational inversion alone does not do so.

## Confluent divided-difference completion

There is a single finite contour that avoids any separate collision prescription. List the \(M=5n\) denominator nodes and numerator nodes, with multiplicity, as

\[
\mathscr A=(xW,uW,vW,pqW,pqW),
\qquad
\mathscr B=(xuW,xvW,uvW,pW,qW).
\]

Here a matrix in a list means its complete eigenvalue multiset. Set

\[
P_{z\mathscr A}(t)=\prod_{a\in\mathscr A}(t-za),
\qquad
P_{z\mathscr B}(t)=\prod_{b\in\mathscr B}(t-zb).
\]

The exact Hermite divided difference is

\[
\boxed{
\mathcal R_N(z)-1
=[z\mathscr A]\frac{P_{z\mathscr B}(t)}{1-t}
=\frac1{2\pi i}\oint_{\mathcal C}
\frac{P_{z\mathscr B}(t)}{(1-t)P_{z\mathscr A}(t)}\,dt.}
\tag{20}
\]

The contour encloses all denominator nodes and excludes one. Repeated nodes are retained as confluent poles. To prove (20), the residue at \(t=1\) is \(-\mathcal R_N(z)\), while the residue at infinity is one; summing all residues gives the displayed value. Thus the finite pole packet is completed before taking its physical coefficient or gauge integral.

On the strict grade-one torus used in (11), for every \(|z|\le2\), all nodes have modulus below \(1/2\). The single circle

\[
\mathcal C:\quad |t|=3/4
\tag{21}
\]

is therefore legal for every gauge matrix and every rank. The original physical contours can be shrunk to their coefficient germ without crossing this auxiliary contour. Both the full background and (20) converge normally there.

Consequently the actual defect has the complete finite-rank functional form

\[
\boxed{
\mathcal D_N(z)
=\frac{E}{2\pi i}\int_{U(N)}\mathscr H_N(z;U,X)
\oint_{|t|=3/4}
\frac{P_{z\mathscr B}(t)}{(1-t)P_{z\mathscr A}(t)}\,dt\,dU.}
\tag{22}
\]

This formula is compatible with original coefficient extraction on the common strict torus. It does not require moving a selected physical pole past that extraction. The norm in (7) is taken only after the complete coefficient of (22).

## Compatible positive-sector current

Retain the rectangle and its orientation from [singlet-marker-sector.md](singlet-marker-sector.md):

\[
a=51/80,\qquad \varepsilon_\star=467/122880,
\qquad \eta=\varepsilon_\star/3,
\qquad h=(a/4)\sinh\eta,
\]
\[
\Gamma=\partial\bigl([a/2,9/8]+i[-h,h]\bigr),
\]

with controlled left edge \(\Gamma_L\). In particular, \(|z|<2\) on the entire rectangle. Let \(\Pi_J\) be the previously justified physical prefix \(j\le J=3n\), and for a coefficient-valued polynomial define

\[
\mathscr C_3[V]
=\frac1{2\pi i}\int_{\Gamma\setminus\Gamma_L}
\frac{V(z)}{z-1}\,dz.
\tag{23}
\]

The new finite determinant current is

\[
\mathcal R_N^{\rm det}
=\mathscr C_3[\Pi_J\mathcal D_N].
\tag{24}
\]

Equations (20)–(22) give a common two-contour expression for it on the strict grade-one physical torus. The physical prefix and complete coefficient extraction precede the original Gaussian norm. In particular, the right edge is not inserted into an uncontinued scalar-boundary gauge series.

The complete background sector obeys

\[
\limsup_N\frac1n\log
\|\mathscr C_3[\Pi_J\mathcal B_N]\|_{\kappa,\alpha_\star}<-35.
\tag{25}
\]

It also vanishes exactly on sufficiently small original target windows, because contour integration preserves (3).

To relate (24) to the old finite carrier, write its exact prefix error as

\[
e_N^J(z)=\Pi_Jc_N(z)+F_N(z).
\tag{26}
\]

At the endpoint this has cap \(7/15\). On the controlled left edge it has cap \(S_\star-\varepsilon_\star/2\): both \(F_N\) and \(\Pi_Jc_N\) have the saved initial interval bound, and the same degree-\(3n/2\) Chebyshev extension applies to each completed vector. Cauchy's formula consequently bounds the complete three-edge error by the same left-edge cap, without a separate estimate of its three integrand norms:

\[
\mathscr C_3[e_N^J]
=e_N^J(1)-\frac1{2\pi i}\int_{\Gamma_L}
\frac{e_N^J(z)}{z-1}\,dz.
\]

Combining (5), (23), and (26) proves the exact compatible relation

\[
\boxed{
\mathcal R_N^{\rm sec}+\mathcal R_N^{\rm det}
=\mathscr C_3[e_N^J]
-\mathscr C_3[\Pi_J\mathcal B_N].}
\tag{27}
\]

Here \(\mathcal R_N^{\rm sec}=\mathscr C_3[F_N]\) is the already defined signed three-edge carrier. The right side is a completed error with upper Gaussian rate at most

\[
\boxed{S_\star-\frac{467}{245760},\qquad\kappa\ge4096.}
\tag{28}
\]

The previous exact original coefficient transfer therefore becomes

\[
\boxed{c_N=e_N^{\rm det}+\mathcal R_N^{\rm det},}
\tag{29}
\]

with the same complete error cap (28), including the original local-window consequence. The old carrier has not been intersected with an independent gauge or field mask. Equation (27) is the exact common interface.

## Remaining signed determinant

The physical-dependent shifts have supplied a new evaluated endpoint and a full Gaussian remainder, rather than merely a marker zero. Their mixed difference leads to one finite balanced determinant defect, with all omitted-looking derivative terms retained in the completed background. The confluent formula (22) completes every finite kernel pole on a common contour and keeps the actual gauge rank.

No positive estimate of its numerator factors, denominator factors, individual residue families, or separate divided-difference terms is used to infer a small signed rate. Such estimates would have to preserve the cancellations in the full gauge and physical coefficient assembly. The uniform negative background bound does not estimate the product in (22) after the defect is inserted.

Thus the original target and its three-edge carrier have the exact replacement (24), (27)–(29), while the signed rate of that current remains unknown. The complete endpoint ceiling below \(81/100\) is unchanged. No entropy equality, new-density lower bound, or counterexample is established here.
