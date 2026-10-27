# Chemical maximum and its physical chiral poles

Date: 2026-10-27. Batch 58, baseline 4d1f018. The scale-one gravitational comparison now has a specific chemical representative, with all four physical phase directions retained. An outward contraction certificate locates a positive regular-core stationary point of the full cubic action and proves that its phase Hessian is negative definite. The [canonical-branch theorem](gravitational-canonical-chiral-wall-58.md) identifies this positive critical core with the global gravitational maximum.

At these same physical fugacities, the exact elliptic pair kernel has eight uncancelled triple chiral poles inside the difference parallelogram spanned by the two angular periods. This is a concrete obstacle to using the basic pole-free areal saddle at the gravitational maximum. It neither rules out a completed saddle with the relevant residues nor supplies an index pressure. The original coefficient assertion remains open. The entry was read in full; the calculations below are new and await separate review.

## Chemical representative on the original sheet

Write \(s=\sqrt{A(b)}>0\), \(H=q_1+q_2+q_3+1/2\), and use the conjugate of the convention in [the plateau potential](plateau-potential.md):

\[
\Lambda=is,\qquad
T=\frac{-2\pi i}
{\sum_i(q_i-is)^{-1}+\sum_a(j_a+is)^{-1}},
\qquad
\mu_i=\frac{T}{q_i-is},\qquad
\omega_a=-\frac{T}{j_a+is}.
\tag{1}
\]

Thus

\[
\sum_i\mu_i-\sum_a\omega_a=-2\pi i,\qquad
\Phi=\frac{\mu_1\mu_2\mu_3}{2\omega_1\omega_2}=-T,
\qquad
\Phi+\sum_i\mu_iq_i+\sum_a\omega_aj_a=2\pi s.
\tag{2}
\]

The original sheet identity \(\prod_i(q_i-\Lambda)+\frac12\prod_a(j_a+\Lambda)=(H-\Lambda)(A+\Lambda^2)\) proves these formulas. In particular the denominator of \(T\) is nonzero: up to the nonzero factor \(-\prod_i(q_i-is)\), it is the derivative of the left polynomial at \(\Lambda=is\), which is \(2is(H-is)\).

The entropy differential along the real regular sheet is

\[
d(2\pi s)=\operatorname{Re}
\left(\sum_i\mu_i\,dq_i+\sum_a\omega_a\,dj_a\right).
\tag{3}
\]

One can obtain (3) directly by differentiating the stationary entropy function; all chemical-potential variations cancel by its stationary equations and the fixed constraint in (2).

For completeness, this representative has exactly the desired real chemical weights at every interior canonical maximum. Set \(F=P-HA\) and let \(t=(1,1,1,-1,-1)/2\) be the original index-line direction. Direct differentiation gives

\[
d_t A=H,\qquad d_tP=A/2,\qquad d_tH=3/2,
\qquad d_tF=-(A+H^2)<0.
\tag{4}
\]

At a maximum of \(2\pi s-B\cdot b\) on the sheet, (3) implies \(\operatorname{Re}(\mu,\omega)-B=\lambda\nabla F\). Both vectors on the left annihilate \(t\): the first by (2), and the second because \(B\) comes from the four index charges. Taking the scalar product with \(t\) in (4) forces \(\lambda=0\). For the present canonical family,

\[
\boxed{
\operatorname{Re}\mu_i=c,\qquad
\operatorname{Re}\omega_1=c/17,\qquad
\operatorname{Re}\omega_2=50c/17.
}
\tag{5}
\]

This deduction keeps the original sheet, rather than solving an enlarged homogeneous charge constraint.

## Certified phase maximum at scale one

Set \(c=1\). In the equal-electric phase slice use the two independent real phases \(\theta,\alpha\):

\[
\mu=1-i\theta,\qquad
\omega_1=\frac1{17}-i\alpha,\qquad
\omega_2=3\mu-\omega_1+2\pi i,\qquad
\Phi(\theta,\alpha)=\frac{\mu^3}{2\omega_1\omega_2}.
\tag{6}
\]

These define actual physical fugacities \(x_i=e^{-\mu}\), \(p=e^{-\omega_1}\), \(q=e^{-\omega_2}\), with \(pq=x_1x_2x_3\) exactly. The certified box has center

\[
(\theta_0,\alpha_0)=
\left(
\frac{16732632256093569}{10^{16}},
-\frac{3209109977740863}{10^{16}}
\right),
\qquad
|\theta-\theta_0|,\ |\alpha-\alpha_0|\le10^{-12}.
\tag{7}
\]

The [new script](gravitational-chemical-pole-certificate-58.py) uses 192-bit outward arithmetic. For the gradient of \(\operatorname{Re}\Phi\), the rational preconditioner saved in [the certificate](gravitational-chemical-pole-certificate-58.json) gives

\[
\|I-C\,D^2\operatorname{Re}\Phi\|_\infty<10^{-3},
\qquad
|(C\nabla\operatorname{Re}\Phi)(\theta_0,\alpha_0)|_\infty
<2\cdot10^{-17}.
\tag{8}
\]

The actual interval row bounds are below \(7\cdot10^{-11}\). The resulting map \(z\mapsto z-C\nabla\operatorname{Re}\Phi(z)\) takes the whole box strictly into itself and is a contraction. Thus it has one critical point in (7). This is an existence and uniqueness argument on a fixed exact box, not an inference from a numerical solver status.

All four phase directions are included in the Hessian test. In independent chemical coordinates \(z=(\mu_1,\mu_2,\mu_3,\omega_1)\), put \(\omega_2=\sum_i\mu_i-\omega_1+2\pi i\) and

\[
\ell_i=\mu_i^{-1}-\omega_2^{-1}\quad(i\le3),
\qquad
\ell_4=-\omega_1^{-1}+\omega_2^{-1}.
\tag{9}
\]

The phase Hessian is

\[
\mathcal H_{ij}
=-\operatorname{Re}\{\Phi(\ell_i\ell_j+\partial_j\ell_i)\}.
\tag{10}
\]

Here \(\partial_j\ell_i=-\delta_{ij}/\mu_i^2+1/\omega_2^2\) for \(i,j\le3\), the mixed entries are \(-1/\omega_2^2\), and \(\partial_4\ell_4=1/\omega_1^2+1/\omega_2^2\). The four leading principal minors are enclosed near

\[
-1.2263062374,\qquad
1.3887987663,\qquad
-1.498998446,\qquad
18.43422927,
\tag{11}
\]

with strict alternating signs throughout the equal-phase box. At its critical point, permutation symmetry and the two gradient equations make every independent phase derivative vanish. Sylvester's criterion therefore proves a strict local maximum in the full four-phase torus.

The resulting chemical point and its formal action are

\[
\begin{aligned}
\theta_*&=1.673263225609356916\ldots,\\
\alpha_*&=-0.320910997774086296\ldots,\\
\arg q&=-0.942484632577429432\ldots,\\
\Phi_*&=0.30682646625253978\ldots
  +3.66257601227616808\ldots\,i.
\end{aligned}
\tag{12}
\]

These decimal displays locate the certified box; the exact box, rather than the displayed digits, defines the enclosure.

To reconstruct the core without assuming it in advance, at the critical point set

\[
q_i=-\operatorname{Re}(\Phi/\mu_i),\qquad
j_a=\operatorname{Re}(\Phi/\omega_a),\qquad
s=\operatorname{Im}(\Phi/\mu_i).
\tag{13}
\]

The phase equations say that every imaginary part in (13), including those of \(\Phi/\omega_a\), has the same value \(s\). The certificate proves \(q_i,j_a,s>0\). The identity \(\prod_i(q_i-is)+\frac12\prod_a(j_a+is)=0\) then gives \(A=s^2\) and \(P=HA\) by its imaginary and real parts. The core is therefore on the unchanged regular sheet:

\[
b_*=
(1.53208385643715\ldots,\,
1.53208385643715\ldots,\,
1.53208385643715\ldots,\,
11.2116106584432\ldots,\,
0.456488664509939\ldots).
\tag{14}
\]

Euler's identity in (2) gives \(\operatorname{Re}\Phi_*=2\pi s-\beta(1)\cdot\pi(b_*)\). Its strict certified interval is the gravitational interval from batch 57. The global positive-critical-branch result in [the chiral-wall note](gravitational-canonical-chiral-wall-58.md) identifies this core with that global maximum.

This selection materially changes the actual bath from the earlier large pure-first-mode diagnostic. For example the full physical coefficients at (12) are

\[
f_1=3.87376239826402\ldots+3.26950791191559\ldots i,
\qquad
f_2=-0.287632263276814\ldots+2.02597606679492\ldots i.
\tag{15}
\]

No mode has been omitted in defining this point or the kernel below.

## Complete divisor inside the difference parallelogram

Use additive fugacities \(\delta=i\mu/(2\pi)\), \(\sigma=i\omega_1/(2\pi)\), and \(\tau=i\omega_2/(2\pi)\). They satisfy \(3\delta-\sigma-\tau=1\) and \(\operatorname{Im}(\sigma/\tau)>0\). Write

\[
\delta=a\sigma+b\tau,\qquad
1=h\sigma+k_0\tau,\qquad
h=3a-1,\quad k_0=3b-1.
\tag{16}
\]

The certificate proves the convenient strict rational bounds

\[
-6.601<a<-6.599,\qquad
0.4719<b<0.4721.
\tag{17}
\]

Numerically \(a=-6.600342271172\ldots\), \(b=0.4720068454234\ldots\). In particular \(h<0<k_0\). The proposed basic holonomy parallelogram has points \(u=x\sigma+y\tau\) with \(|x|,|y|<1/2\). Its open difference domain is

\[
\mathcal P-\mathcal P
=\{u=X\sigma+Y\tau:\ |X|,|Y|<1\}.
\tag{18}
\]

The exact full pair kernel, apart from factors independent of this gauge difference, is

\[
\mathcal W(u)=
\frac{\Gamma_e(\delta+u;\sigma,\tau)^3
      \Gamma_e(\delta-u;\sigma,\tau)^3}
     {\Gamma_e(u;\sigma,\tau)\Gamma_e(-u;\sigma,\tau)}.
\tag{19}
\]

The poles of the first chiral factor occur at

\[
u=-\delta-n\sigma-m\tau+k,\qquad n,m\ge0,\quad k\in\mathbb Z,
\]
\[
(X,Y)=(-a-n+kh,\,-b-m+kk_0).
\tag{20}
\]

Equation (17) gives a complete finite exclusion, not a truncated divisor search. If \(k\ge1\), then \(X<-1\); if \(k\le-2\), then \(Y<-1\). For \(k=0,-1\), every \(m\ge1\) also has \(Y<-1\). The only remaining possibilities are

\[
\boxed{
(n,m,k)=(6,0,0),\ (7,0,0),\
(27,0,-1),\ (28,0,-1).
}
\tag{21}
\]

Their coordinates, respectively, are near \((0.600342,-0.472007)\), \((-0.399658,-0.472007)\), \((0.401369,-0.888027)\), and \((-0.598631,-0.888027)\). All are strictly inside (18). The second chiral factor supplies their four distinct opposites.

There is no cancellation. Chiral zeros have

\[
u=(n+1)\sigma+(m+1)\tau-\delta+k.
\tag{22}
\]

The same inequalities exclude \(k\le0\), \(k\ge2\), and \(m\ge1\). For \(k=1,m=0\), only \(n=13,14\) remain, with coordinates \((n+2a,2b)\), and the opposite factor gives their negatives. Their \(Y\)-coordinates have modulus between \(0.94\) and \(0.95\); every pole in (21) has \(|Y|<0.90\).

The complete vector pair is a product of theta functions and has zeros only on the two families \(u=l\sigma+k\) and \(u=l\tau+k\), \(l,k\in\mathbb Z\). At each pole coordinate in (21), the certificate puts both \(Y/k_0\) and \(X/h\) strictly between consecutive integers. Neither vector family contains it. Thus (19) has exactly eight distinct poles inside (18), each of order three.

For any such difference \(u\), the two gauge points \(u/2,-u/2\) lie in the interior of the original parallelogram and preserve the trace constraint. At higher rank the other points can be chosen generically to avoid additional divisor intersections. The obstruction is therefore present in the actual gauge configuration space, not only in an enlarged difference variable.

## Consequence for the signed integral

The pole-free hypotheses for the basic areal construction in [Choi–Jeong–Kim–Lee, section 2, especially equation (2.45)](https://arxiv.org/html/2111.10720v2#S2) do not hold at this chemical maximum. The enumeration above identifies the actual missing divisors, with their original nome labels and multiplicities. It strengthens a failed chamber inequality into an explicit physical-kernel obstruction.

A useful next construction must retain these contacts in its continuation, or use a different contributing contour. The small pole-free joint deformation in [the signed-cycle note](one-nome-adaptive-signed-cycle-58.md) and the [full-source one-cut equation](full-physical-one-cut-equation-58.md) have different scopes and are not invalidated by this particular parallelogram obstruction.

The chemical action and its strict phase maximum do not determine the original-cycle incidence, the combined residue contribution, or the complementary signed period. In particular, the value in (12) is not an evaluated full-index rate. The [fixed-modulus canonical consequence](strict-modulus-canonical-equivalence-57.md) still makes a proved full-index pressure mismatch decisive, but that mismatch is not established here.
