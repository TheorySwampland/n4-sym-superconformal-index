# Two determinant conditions for a soft gap

The necessary [soft-gap Fuchsian connection](complex-gap-soft-fuchsian.md) admits a concrete global matching test. Two canonical analytic-solution determinants determine whether its four-cusp monodromy is the required modular tuple. This replaces a matrix continuation problem by two holomorphic scalar equations, while retaining the contour marking. The subsequent [central-circle coercivity proof](complex-gap-central-coercivity.md) shows that these equations have no simultaneous solution anywhere in the marked first-strip domain.

The matching is sufficient for the specified rank-two monodromy conjugacy class. It is not sufficient for reconstructing the mass-normalized inverse Cauchy transform or a contributing contour of the original index. The derivation concerns the regular first-strip continuation; it does not identify different values of \(a\) merely because their exponential endpoints agree.

## Marked domain and connection

Write

$$
q=e^{-\pi a},\qquad h=g^2=\frac{M^2}{\pi^2\mathcal C}.
$$

Initially take \(0<q<1\), and order the four poles as

$$
(-1,-q,q,1).
$$

Continue this marking to

$$
\mathcal Q=\{q:0<|q|<1,\ -\pi<\arg q<\pi\}.
$$

This domain corresponds to \(\operatorname{Re}a>0\), \(|\operatorname{Im}a|<1\), with the principal logarithm. A constant diagonal gauge converts the connection to

$$
\frac{d\phi}{du}
=
\begin{pmatrix}
0&F_1(u)\\
hF_2(u)&0
\end{pmatrix}\phi,
$$

$$
F_1(u)=\frac{1+q}{(u-1)(u+q)},
\qquad
F_2(u)=\frac{1+q}{(u-q)(u+1)}.
\tag{1}
$$

The residues, in the marked order, are

$$
-hE_{21},\qquad -E_{12},\qquad hE_{21},\qquad E_{12}.
\tag{2}
$$

For \(h\ne0\), all local monodromies are nonidentity unipotents. Using \(h\) makes the formulas single-valued without choosing a sign of \(g\).

Let \(f_j\) be the unique horizontal vector analytic at the pole \(j\), with normalization

$$
f_{-1}(-1)=f_q(q)=e_2,
\qquad
f_{-q}(-q)=f_1(1)=e_1.
\tag{3}
$$

Existence and uniqueness follow directly from a local series. If the residue is \(R_j\), write \(f=\sum_{n\ge0}f_n(u-j)^n\); then \(R_jf_0=0\), and each subsequent coefficient is determined by \(nI-R_j\), which is invertible for \(n\ge1\).

## Canonical determinant

Define

$$
D_{\rm r}(q,h)
=\det\!\left[
f_q\!\left(\frac{1+q}{2}\right),
f_1\!\left(\frac{1+q}{2}\right)
\right],
\tag{4}
$$

where both vectors are continued along the segment joining \(q\) and \(1\). Define also

$$
D_{\rm c}(q,h)=\det[f_{-q}(0),f_q(0)],
\tag{5}
$$

using the radial segments from \(-q\) and \(q\) to zero. These paths meet no other pole for \(q\in\mathcal Q\). Since the connection is traceless, the determinant of any two horizontal vectors is constant wherever their continuation branches are fixed.

Both functions are holomorphic in \(q\in\mathcal Q\) and entire in \(h\). Their normalizations give

$$
D_{\rm r}(q,0)=-1,\qquad D_{\rm c}(q,0)=1.
\tag{6}
$$

In particular the normalization does not leave an arbitrary nonzero scalar in either matching equation.

## Exact trace formula

Put

$$
\Omega=
\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

At a common basepoint, the local monodromy has the form

$$
M_j=I+2\pi iN_j,
\qquad
N_j=c_j f_j f_j^{\mathsf T}\Omega,
\tag{7}
$$

where

$$
(c_{-1},c_{-q},c_q,c_1)=(h,-1,-h,1).
\tag{8}
$$

To verify (7), use a local fundamental matrix \(H(u)(I+R_j\log(u-j))\), with \(H(j)=I\) and determinant one. Its normalized analytic column is precisely (3). Conjugation by the connection matrix transports the elementary residue to (7). Thus this formula includes the connection matrices; it does not multiply bare residues from unrelated local frames.

For any two such vectors,

$$
\operatorname{tr}(N_iN_j)
=-c_ic_j\det[f_i,f_j]^2.
$$

Consequently

$$
\boxed{
\begin{aligned}
\operatorname{tr}(M_qM_1)
&=2-4\pi^2hD_{\rm r}(q,h)^2,\\
\operatorname{tr}(M_{-q}M_q)
&=2+4\pi^2hD_{\rm c}(q,h)^2.
\end{aligned}}
\tag{9}
$$

The first trace is unchanged if the common stem is moved around \(q\): such continuation adds a multiple of \(f_q\) to the other column and leaves its determinant unchanged. Thus (4) is compatible with the standard marked lasso system, even though the convenient evaluation point lies in the right interval.

## Modular matching

The [covering and character calculation](complex-gap-soft-character.md) fixes the target tuple, up to simultaneous conjugation, as

$$
(M_{-1},M_{-q},M_q,M_1)
=(L^{-1},L,T,T^{-1}),
$$

$$
T=
\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
L=
\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\tag{10}
$$

Its central pair has trace one and its two outer adjacent pairs are inverse matrices. Equations (9) therefore give the two necessary conditions

$$
\boxed{
D_{\rm r}(q,h)=0,\qquad
4\pi^2hD_{\rm c}(q,h)^2+1=0.}
\tag{11}
$$

They are also sufficient for the target monodromy conjugacy class. Indeed, the first condition makes \(M_q,M_1\) share a fixed line. Conjugate them to \(I+\alpha E_{12}\) and \(I+\beta E_{12}\), with \(\alpha,\beta\ne0\). Write \(K=M_{-q}\). The second condition says

$$
\operatorname{tr}(KM_q)=1,
\qquad \alpha K_{21}=-1.
$$

The global relation \(M_{-1}KM_qM_1=I\), together with \(\operatorname{tr}M_{-1}=2\), now gives

$$
(\alpha+\beta)K_{21}=0.
$$

Hence \(\beta=-\alpha\): the right pair is actually inverse, not merely a pair with trace two. The left pair is inverse as well. Normalize \(M_q=T\). Then \(K_{21}=-1\); the determinant and trace conditions write \(K\) as

$$
K=
\begin{pmatrix}
1+c&c^2\\-1&1-c
\end{pmatrix}.
$$

A translation conjugacy preserving \(T\) sets \(c=0\), giving \(K=L\). This proves (10).

The unsquared first condition in (11) matters. The trace difference \(\operatorname{tr}(M_qM_1)-2\) vanishes quadratically in \(D_{\rm r}\). Directly using that trace as a Newton coordinate introduces a spurious zero derivative at the desired character.

## Real-interval exclusion

Equations (11) have no solution with \(0<q<1\), even if \(h\) is initially allowed to be complex. This conclusion follows from the matching problem alone.

If \(D_{\rm r}=0\), a nonzero horizontal vector is analytic at both \(u=q\) and \(u=1\). Its first component \(y\) satisfies

$$
-(p(u)y'(u))'=h\,w(u)y(u),
$$

$$
p(u)=\frac{(1-u)(u+q)}{1+q}>0,
\qquad
w(u)=\frac{1+q}{(u-q)(u+1)}>0
\quad(q<u<1).
\tag{12}
$$

The analytic endpoint conditions imply \(y(q)=0\) and bounded \(y,y'\) at \(1\). Multiplication by \(\overline y\) and integration give

$$
\boxed{
h=
\frac{\displaystyle\int_q^1p(u)|y'(u)|^2\,du}
{\displaystyle\int_q^1w(u)|y(u)|^2\,du}>0.}
\tag{13}
$$

Both integrals converge: \(y=O(u-q)\) at the left endpoint, and \(p=O(1-u)\) at the right one. The boundary terms vanish. A constant \(y\) satisfying the left condition would make the entire horizontal vector zero, so the numerator is strictly positive.

For real \(q\) and this necessarily real positive \(h\), the normalized vectors in (5) are real on the central interval. Thus \(D_{\rm c}\) is real and

$$
\operatorname{tr}(M_{-q}M_q)
=2+4\pi^2hD_{\rm c}^2\ge2.
$$

It cannot equal the required value one. This excludes every real \(a>0\) in this marked connection problem. The [central-circle argument](complex-gap-central-coercivity.md) extends the exclusion to every \(q\in\mathcal Q\): the right-pair spectral sector forces a rotated positive energy identity that is incompatible with any unit-modulus central Floquet multiplier.

## Numerical interface

[complex_gap_soft_matching.py](complex_gap_soft_matching.py) evaluates (4)–(5) by analytic local series followed by complex ODE integration. It also computes low real-interval eigenvalues and offers a local two-complex-variable Newton diagnostic. The [stored diagnostic](complex_gap_soft_matching.json) includes evaluations at relative tolerances \(2\times10^{-10}\) and \(10^{-12}\). No Fredholm discretization is involved.

At \(q=0.5\), the first two positive solutions of \(D_{\rm r}=0\) are approximately

$$
h_1=0.9249580272,\qquad h_2=3.7582792617.
$$

Their central pair traces are approximately \(11238.39\) and \(2.65649\times10^8\), respectively. Satisfying the local analytic-pair condition therefore leaves a substantial global mismatch even in these simple examples. These numerical values illustrate (13); the exclusion proof does not depend on them.

Three initial complex Newton trials did not produce an accepted root. They moved toward \(q\) near \(-1\) with growing \(h\), and stopped with residuals of order \(10^{-1}\). They provide no zero-free enclosure and no soft-point candidate. The later analytic exclusion makes further root searches in \(\mathcal Q\) unnecessary; these records retain the numerical diagnostic that preceded the proof.

In a different continuation domain, a matched connection would still require inverse-moment reconstruction, the prescribed mass and cusp normalization, and the physical contour test. In the marked domain considered here, incompatibility of (11) already obstructs the necessary connection before those additional requirements arise.
