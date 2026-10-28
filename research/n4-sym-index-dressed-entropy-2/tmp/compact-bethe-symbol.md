# Compact quotient symbol and hard spectrum

Date: 2026-10-28. Twelfth analytic batch. Status: a new quantitative hard-spectrum theorem, awaiting independent review. The complete compact-label determinant is not bounded here. The remaining uncontrolled factor has at most $144Q$ actual character modes. No numerical scan or unchanged-proof review was used.

The exact [Kronecker character formula](kronecker-standard-spectrum.md) has a useful second interpretation when the physical flavor is torsion. View it as a function of the dual character parameter. A minimal torsion cover, together with translations of its root-of-unity sectors, gives meromorphic symbols of total zero degree at most $T=144Q$. An explicit nonzero pole residue controls each analytic prefactor. Compact quotient geometry then bounds every eigenvalue except at most $T$ actual characters at total inverse cost $O_K(N\log^4N)=o(N^2)$.

## Statement

Retain the exact prime regulator and physical point

\[
L=\log4,\qquad \log^2N\le Q\le2\log^2N,\qquad Q\nmid N,
\]
\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\tag{1}
\]

Let $H=H_{m,n,r}\subset E_\tau$ be a standard subgroup of order $N$, and let

\[
\Lambda_H=\mathbb Z+\tau\mathbb Z+H
=\omega(\mathbb Z+\sigma\mathbb Z)
\tag{2}
\]

be its quotient lattice. Choose a reduced basis with $\sigma$ in a fixed compact subset $K$ of the standard modular fundamental region. The actual eigenvalue and determinant remain

\[
\Lambda_\chi=
\sum_{h\in H}(1-\chi(h)^{-1})
\left.z\partial_z\log
\frac{\theta_p(a^2z)\theta_p(z/a)^2}
{\theta_p(z/a^2)\theta_p(az)^2}\right|_{z=e^{2\pi ih}},
\qquad
\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi.
\tag{3}
\]

Put $T=144Q$. For every sufficiently large integer $N$, uniformly over all compact labels (2), there is a set of actual nontrivial characters

\[
\mathcal S_H\subset\widehat H\setminus\{1\},\qquad
|\mathcal S_H|\le T,
\tag{4}
\]

such that every $\chi\notin\mathcal S_H\cup\{1\}$ obeys

\[
\boxed{
|\Lambda_\chi|
\ge c_K\sqrt N\,
\exp\!\left[-C_K\{T^2+T\log(NT+e)\}\right].}
\tag{5}
\]

Here and below the constants depend only on the chosen compact set and the fixed physical base family, not on $N,Q,m,n,r$. Consequently

\[
\boxed{
\sum_{\chi\notin\mathcal S_H\cup\{1\}}
\log^+\frac{\sqrt N}{|\Lambda_\chi|}
\le C_K N\{T^2+T\log(NT+e)\}
=O_K(N\log^4N)=o(N^2).}
\tag{6}
\]

One may define the exceptional set intrinsically by the threshold on the right side of (5):

\[
\mathcal S_H=
\left\{\chi\ne1:
|\Lambda_\chi|<
c_K\sqrt N\,e^{-C_K\{T^2+T\log(NT+e)\}}\right\}.
\tag{6a}
\]

It is invariant under $\chi\mapsto\chi^{-1}$ because the exact spectrum obeys $\Lambda_\chi=\Lambda_{\chi^{-1}}$. The excluded set has at most $O(\log^2N)$ modes. It is a set of actual characters, rather than discarded aliases or formal limiting modes. Every character is still present in the exact factorization

\[
\mathscr D_H=
\left(\prod_{\chi\notin\mathcal S_H\cup\{1\}}\Lambda_\chi\right)
\left(\prod_{\chi\in\mathcal S_H}\Lambda_\chi\right).
\tag{7}
\]

The second product is not estimated by (6). Qualitative nonvanishing does not supply its missing rate.

## Compact lattice geometry

The covolume identity is

\[
|\omega|^2\operatorname{Im}\sigma
=\frac{\operatorname{Im}\tau}{N}.
\tag{8}
\]

Since both the original base family and $K$ are compact,

\[
c_KN^{-1/2}\le|\omega|\le C_KN^{-1/2}.
\tag{9}
\]

Write the original periods in the quotient basis as

\[
1=\omega(a+b\sigma),\qquad
\tau=\omega(c+d\sigma),\qquad
M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in M_2(\mathbb Z),
\quad \det M=N.
\tag{10}
\]

The two singular values of $M$ are between $c_K\sqrt N$ and $C_K\sqrt N$. This follows by comparing the real coordinate matrices of the two compact period bases and using (9).

A character of $H=\Lambda_H/(\mathbb Z+\tau\mathbb Z)$ has unitary quotient-period multipliers

\[
\chi(\omega)=e^{2\pi iu},\qquad
\chi(\omega\sigma)=e^{2\pi iv},
\qquad
M\binom uv\in\mathbb Z^2.
\tag{11}
\]

Choose one representative $u,v\in[0,1)$, and put

\[
\eta_\chi=u\sigma-v\in E_\sigma.
\tag{12}
\]

Distinct actual characters have torus separation at least $c_K/\sqrt N$. Indeed their coordinate differences lie in $M^{-1}\mathbb Z^2$ modulo $\mathbb Z^2$, and the lower singular-value bound for $M^{-1}$ is $c_K/\sqrt N$. The same chosen representatives, regarded as points of $\mathbb C/(T\mathbb Z+T\sigma\mathbb Z)$, have at least this separation.

## Exact torsion sector

The physical section is exactly

\[
\alpha=\frac{-68Q+15}{144Q}+\frac{\tau}{2Q},
\qquad
T\alpha=(-68Q+15)+72\tau\in\mathbb Z+\tau\mathbb Z.
\tag{13}
\]

Write its unreduced quotient coordinate as

\[
z_0=\frac\alpha\omega=\frac{A_0+B_0\sigma}{T},
\qquad A_0,B_0\in\mathbb Z.
\tag{14}
\]

Equation (13), together with (11), gives

\[
A_0u+B_0v\in\mathbb Z,
\qquad
\xi_\chi=
\exp\!\left[\frac{2\pi i}{T}(A_0u+B_0v)\right]\in\mu_T.
\tag{15}
\]

Reduce $z_0$ to $z=(A+B\sigma)/T\pmod{\mathbb Z+\sigma\mathbb Z}$, taking $0\le A,B<T$. The phase in (15) must still use the unreduced $A_0,B_0$. Replacing it by the reduced coordinates would generally lose the torsion-sector statement.

The order $d_z$ of $z$ on $E_\sigma$ is divisible by $Q$. The $Q$-primary part of the original flavor point is nonzero, while the quotient kernel $H$ has order prime to $Q$. Thus the quotient is injective on that primary part. In particular $d_z\ge Q\ge5$ for all sufficiently large $N$, and neither $z$ nor $2z$ is a period.

Let

\[
\Phi(z,\eta;\sigma)=
\frac{\theta_1'(0;\sigma)\theta_1(z+\eta;\sigma)}
{\theta_1(z;\sigma)\theta_1(\eta;\sigma)},
\qquad
F_z(\eta)=e^{2\pi iB\eta/T}\Phi(z,\eta;\sigma).
\tag{16}
\]

Define $F_{2z}$ by the same expression with $2B$, whether or not $2z$ is reduced. The functions $F_z,F_{2z}$ are unchanged when $z_0$ is replaced by $z_0+j+k\sigma$ and $B_0$ by $B_0+kT$: the theta multiplier $e^{-2\pi ik\eta}$ cancels the exponential multiplier. This is why one may use reduced $z$ in (16) while retaining the original phase (15).

The quasi-periods in the dual variable are roots of unity:

\[
F_z(\eta+1)=e^{2\pi iB/T}F_z(\eta),\qquad
F_z(\eta+\sigma)=e^{-2\pi iA/T}F_z(\eta).
\tag{17}
\]

Hence they are meromorphic elliptic functions on the enlarged torus

\[
E_{T\sigma}^{\rm cov}:=
\mathbb C/(T\mathbb Z+T\sigma\mathbb Z).
\tag{18}
\]

The notation in (18) means the displayed lattice, not the torus with periods $1,T\sigma$.

For a fixed $\xi\in\mu_T$, put

\[
C(z)=2E_1(2z;\sigma)-4E_1(z;\sigma),
\]
\[
G_\xi(\eta)=C(z)
-\xi^2F_{2z}(\eta)-\xi^{-2}F_{2z}(-\eta)
+2\xi F_z(\eta)+2\xi^{-1}F_z(-\eta).
\tag{19}
\]

The completed character trace, including every winding constant, gives exactly

\[
\boxed{
\Lambda_\chi=
\frac{G_{\xi_\chi}(\eta_\chi)}{2\pi i\omega}.}
\tag{20}
\]

To see the phase directly, the unitary Kronecker section is

\[
e^{2\pi iuz_0}\Phi(z_0,\eta_\chi)
=\xi_\chi F_z(\eta_\chi),
\tag{21}
\]

because $\eta_\chi=u\sigma-v$. Its value at $2z_0$ has the phase $\xi_\chi^2$; the inverse character gives the inverse phases. The untwisted second-dilation difference $C(z)$ is invariant under period shifts. Equation (20) therefore follows from the exact character formula without an asymptotic replacement.

## Pole residue and degree

Every possible pole of $G_\xi$ is simple and lies in

\[
\eta=s+t\sigma\pmod{T\mathbb Z+T\sigma\mathbb Z},
\qquad 0\le s,t<T.
\tag{22}
\]

There are $T^2$ such points. Set

\[
\rho_{s,t}=\exp\!\left[\frac{2\pi i}{T}(Bs-At)\right],
\qquad y=\xi\rho_{s,t}.
\]

The residue in the coordinate $\eta-(s+t\sigma)$ is

\[
\boxed{
\operatorname{Res}G_\xi
=-y^2+y^{-2}+2y-2y^{-1}
=-\frac{(y-1)^3(y+1)}{y^2}.}
\tag{23}
\]

For example, $F_z(\eta)$ has residue $\rho_{s,t}$, whereas $F_z(-\eta)$ has residue $-\rho_{s,t}^{-1}$. Equation (23) follows term by term from (19), so it retains the full cancellation of the four terms.

The values $\rho_{s,t}$ run through all $d_z$-th roots of unity. Since $d_z\ge5$, some $y$ has argument within $\pi/d_z\le\pi/5$ of $\pi/2$. At that pole the modulus in (23) is bounded below by an absolute positive constant; $1/2$ is sufficient. Thus every $G_\xi$ is nonconstant and nonzero, and its pole and zero degrees satisfy

\[
1\le d_\xi:=\deg\operatorname{Pole}(G_\xi)
=\deg\operatorname{Zero}(G_\xi)\le T^2.
\tag{24}
\]

No torsion-only assertion is made about the zeros. They may be the moving nontorsion zeros found in the earlier flavor-divisor analysis.

## Controlled analytic prefactor

Normalize the cover by $w=\eta/T\in E_\sigma$, and write $g_\xi(w)=G_\xi(Tw)$. Its pole set lies in $E_\sigma[T]$, whose distinct points have separation at least $c_K/T$. Equation (23) supplies one pole $p_*$ with residue

\[
|\operatorname{Res}_{p_*}g_\xi|\ge\frac1{2T}.
\tag{25}
\]

For completeness, use the periodic Green logarithm

\[
\gamma_\sigma(w)=
\log\left|\frac{\theta_1(w;\sigma)}{\theta_1'(0;\sigma)}\right|
-\frac{\pi(\operatorname{Im}w)^2}{\operatorname{Im}\sigma}.
\tag{26}
\]

Uniformly on the compact family, it has local expansion $\gamma_\sigma(w)=\log|w|+O_K(|w|^2)$, and

\[
\log\operatorname{dist}_{E_\sigma}(w,0)-C_K
\le\gamma_\sigma(w)\le C_K.
\tag{27}
\]

If $z_1,\ldots,z_{d_\xi}$ and $p_1,\ldots,p_{d_\xi}$ are the zero and pole divisors, with multiplicity, then

\[
\log|g_\xi(w)|=
c_\xi+\sum_j\gamma_\sigma(w-z_j)
-\sum_j\gamma_\sigma(w-p_j).
\tag{28}
\]

The difference of the two sides is harmonic on the compact torus and is therefore constant. At $p_*$, equations (25), (27), and the $c_K/T$ pole separation imply

\[
c_\xi\ge-C_K T^2\log(T+e).
\tag{29}
\]

Explicitly, the zero terms at $p_*$ are bounded above by $C_Kd_\xi$, and every other pole term is bounded below by $-\log T-C_K$. This is the normalization estimate missing from a bare zero-count argument.

If $w$ has distance at least $\varepsilon\le1/2$ from every zero of $g_\xi$, equations (27)–(29) give

\[
\boxed{
\log|g_\xi(w)|
\ge-C_KT^2\log\!\left(\frac{T+e}{\varepsilon}\right).}
\tag{30}
\]

This estimate is uniform in the actual flavor point and all $T$ sectors. Its proof uses the actual pole residue, rather than a chosen or assumed analytic prefactor.

## Minimal cover and sector translation

The preceding compact-cover argument already gives a quantitative estimate. Two further exact reductions improve its degree and its exceptional count. Write $\Lambda=\mathbb Z+\sigma\mathbb Z$, and define

\[
\rho(s+t\sigma)=e^{2\pi i(Bs-At)/T},\qquad
\Lambda_z=\ker(\rho:\Lambda\longrightarrow\mu_T).
\tag{31}
\]

Its image is $\mu_{d_z}$, so $[\Lambda:\Lambda_z]=d_z=:d\le T$. The actual minimal cover is

\[
\mathcal E_z=\mathbb C/\Lambda_z.
\tag{32}
\]

Each $G_\xi$ descends to this cover, with at most $d$ simple poles, represented by $\Lambda/\Lambda_z$. Equation (23) still supplies a pole with residue at least $1/2$ in the original $\eta$ coordinate. Furthermore,

\[
\boxed{G_\xi(\eta+\lambda)=G_{\xi\rho(\lambda)}(\eta),
\qquad\lambda\in\Lambda.}
\tag{33}
\]

Partition $\mu_T$ into its $g=T/d\le144$ cosets of $\mu_d$, choosing representatives $\xi_1,\ldots,\xi_g$. For each actual character, choose $j(\chi)$ and $\lambda_\chi\in\Lambda$ with
$\xi_\chi=\xi_{j(\chi)}\rho(\lambda_\chi)$, and set

\[
\widetilde\eta_\chi=\eta_\chi+\lambda_\chi\pmod{\Lambda_z}.
\tag{34}
\]

Then (20) is precisely

\[
\Lambda_\chi=
\frac{G_{\xi_{j(\chi)}}(\widetilde\eta_\chi)}{2\pi i\omega}.
\tag{35}
\]

Distinct translated sample points remain separated by at least $c_K/\sqrt N$ on $\mathcal E_z$: their reductions modulo the larger lattice $\Lambda$ are the original distinct character points (12). For each $j$, let $Z_j$ be the zero divisor of $G_{\xi_j}$ on $\mathcal E_z$. Including multiplicities,

\[
\sum_{j=1}^g\deg Z_j\le gd=T.
\tag{36}
\]

Thus the whole actual spectrum is sampled from meromorphic symbols with total zero degree at most $T$. The sector translation is essential for (36); treating all $T$ sectors independently loses two unnecessary powers of $T$.

## Minimal-cover normalization

Write a reduced basis

\[
\Lambda_z=\nu(\mathbb Z+\varsigma\mathbb Z),\qquad
t=\operatorname{Im}\varsigma.
\tag{37}
\]

Every nonzero vector of $\Lambda_z\subset\Lambda$ has length at least $c_K$. Its area is $d\operatorname{Im}\sigma$. Reduction and the area identity therefore give

\[
c_K\le|\nu|\le C_K\sqrt d,\qquad
\frac{\sqrt3}{2}\le t\le C_Kd.
\tag{38}
\]

In the coordinate $v=\eta/\nu$, each symbol has degree at most $d$, one pole residue of modulus at least $c_K/\sqrt d$, and pairwise pole separation at least $c_K/\sqrt d$.

The Green logarithm (26), now for the possibly noncompact reduced modulus $\varsigma$, obeys the elementary bounds

\[
\log\operatorname{dist}_{E_\varsigma}(v,0)-C
\le\gamma_\varsigma(v)
\le C(1+t).
\tag{39}
\]

The constant is absolute over the whole reduced fundamental region. Here is a direct proof. Choose a representative $v=x+iy$ with $|x|\le1/2$ and $|y|\le t/2$. The theta sine product gives

\[
\gamma_\varsigma(v)
=\log|\sin(\pi v)/\pi|-\frac{\pi y^2}{t}+O(1),
\tag{40}
\]

uniformly for $t\ge\sqrt3/2$. Its remaining product is bounded above and below because
$|e^{2\pi in\varsigma\pm2\pi iv}|
\le e^{-2\pi t(n-1/2)}$.
For $|y|\le1$, $|\sin(\pi v)|\ge c|v|$ and the quadratic subtraction is bounded. For $|y|\ge1$, the first term is $\pi|y|+O(1)$ and the subtraction is at most $\pi|y|/2$; the remaining expression dominates $\log|v|-C$. Since torus distance is at most $|v|$, this proves the lower bound. The upper bound follows from
$\pi|y|-\pi y^2/t\le\pi t/4$.

Apply the exact divisor identity (28) to each minimal-cover symbol. Its pole residue and pole separation, together with (38)–(39), bound its constant below by

\[
-C_K\{d^2+d\log(d+e)\}.
\tag{41}
\]

Indeed the zero terms at the anchor pole cost at most $Cd(1+t)$, while all other pole terms cost at most $Cd\log(d+e)$. If an $\eta$ point has distance at least $\rho\le c_K$ from every zero on $\mathcal E_z$, its normalized distance is at least $\rho/(C_K\sqrt d)$. A second use of (39) proves

\[
\boxed{
\log|G_{\xi_j}(\eta)|
\ge-C_K\{d^2+d\log[(d+e)/\rho]\}.}
\tag{42}
\]

This is the improved prefactor and hard-mode estimate. It permits the minimal cover to have cusp height $O(d)$; no fixed-shape assumption on that cover was inserted.

## Exceptional character count and determinant consequence

Take

\[
\rho_N=\frac{c_K}{4\sqrt N},
\tag{43}
\]

decreasing $c_K$ if necessary. Around every zero in $Z_j$, put a disk of radius $\rho_N$ in the original $\eta$ coordinate. For each $j$, a disk contains at most one of the translated samples assigned to $j$. By (36), at most $T$ actual characters lie in their assigned zero disks. Every other character obeys (5) by (42), (35), and (9). The intrinsic set (6a) is therefore contained in these disks, proving (4)–(6).

In particular, compact labels satisfy the exact reduction

\[
-\log|\mathscr D_H|
\le C_KN\{Q^2+Q\log(NQ+e)\}
+\sum_{\chi\in\mathcal S_H}
\log^+\frac{\sqrt N}{|\Lambda_\chi|}
-\frac{N-1}{2}\log N.
\tag{44}
\]

The harmless $O_K(N)$ normalization has been absorbed into the first term. Therefore the full compact determinant pressure follows if the remaining at most $144Q$-mode product has subquadratic inverse logarithmic cost. Equation (44) alone does not prove that additional statement.

There is also a distance-product version that makes the remaining normalization explicit. With zero multiplicities retained, set

\[
\Xi_H=
\prod_{\chi\ne1}\prod_{z_j\in Z_{j(\chi)}}
\min\left\{1,
\frac{\operatorname{dist}_{\mathcal E_z}
(\widetilde\eta_\chi,z_j)}{\rho_N}\right\}.
\tag{45}
\]

At most $T$ factors in (45) differ from one. Each zero disk contains at most one assigned sample, and the total zero degree is at most $T$. The same minimal-cover Green estimate, truncated at $\rho_N/|\nu|$, gives

\[
\boxed{
|\mathscr D_H|
\ge(c_K\sqrt N)^{N-1}
\exp[-C_KN\{T^2+T\log(NT+e)\}]\,\Xi_H.}
\tag{46}
\]

Qualitative isolation ensures $\Xi_H>0$, but does not estimate $-\log\Xi_H$. Every uncontrolled factor in (46) is an actual zero-to-character distance; no additional unknown analytic prefactor remains.

## Remaining limitation

The soft modes are near zeros of explicit meromorphic symbols with a controlled global prefactor. This is a sharper obstruction than uncontrolled cancellation in all $N-1$ eigenvalues: only a polylogarithmic number of actual modes can have a worse inverse cost than (5).

Nevertheless, the distance from one allowed character point to one moving nontorsion zero can be much smaller than the disk radius (43). A zero count and the prefactor bound do not give an arithmetic lower bound for that distance. The previously proved $N^{17}\operatorname{polylog}N$ determinant estimate is still too large even if applied to only $O(Q)$ modes. A complete residue-cluster argument would need to control the resulting soft-dimensional analytic factor, or an arithmetic argument would need a stronger lower bound for this now-explicit exceptional product.

No complete compact residue pressure, complete standard sum, original-cycle incidence, or four-charge coefficient conclusion is asserted.

## Growing quotient height

The same construction has an explicit height dependence and controls the hard spectrum throughout the growing-height transition region. This is a new extension of the preceding argument, not an independent review of it.

Keep the original base family (1), and let the quotient modulus be any reduced

\[
\sigma\in\mathcal F,\qquad
Y=\operatorname{Im}\sigma\ge\frac{\sqrt3}{2}.
\tag{47}
\]

There is no fixed upper bound on $Y$. The constants below depend only on the fixed original base family. For all sufficiently large $N$, there is an inversion-invariant set of actual nontrivial characters with

\[
|\mathcal S_{H,Y}|\le T=144Q
\tag{48}
\]

such that

\[
\boxed{
|\Lambda_\chi|
\ge c\sqrt{NY}\,
\exp[-C\{T^2Y+T\log(NTY+e)\}],
\qquad
\chi\notin\mathcal S_{H,Y}\cup\{1\}.}
\tag{49}
\]

As before, define the set by the actual modulus threshold on the right side of (49). Then

\[
\boxed{
\sum_{\chi\notin\mathcal S_{H,Y}\cup\{1\}}
\log^+\frac{\sqrt{NY}}{|\Lambda_\chi|}
\le CN\{T^2Y+T\log(NTY+e)\}.}
\tag{50}
\]

In particular, uniformly through all ranks and all labels in

\[
\frac{\sqrt3}{2}\le Y\le576Q\log(N+e),
\tag{51}
\]

the right side of (50) is

\[
O(NQ^3\log(N+e))
=O(N\log^7N)=o(N^2).
\tag{52}
\]

More generally the hard cost is subquadratic whenever $Q^2Y=o(N)$, with the displayed logarithmic term retained. The exceptional at most $144Q$ modes still require their own bound.

### Exact dual sampling lattice

Equation (8) now gives

\[
|\omega|\asymp(NY)^{-1/2}.
\tag{53}
\]

The base periods still satisfy (10), with integer determinant $N$. If
$M(u,v)^{\mathsf t}=(k_1,k_2)^{\mathsf t}\in\mathbb Z^2$, direct inversion gives the exact identity

\[
\boxed{
\eta=u\sigma-v
=\frac{(c+d\sigma)k_1-(a+b\sigma)k_2}{N}
=\frac{\tau k_1-k_2}{N\omega}.}
\tag{54}
\]

Here $a,b,c,d$ are the matrix entries in (10). Thus the full dual sampling lattice in the $\eta$ plane is

\[
\Gamma_{\rm dual}=(N\omega)^{-1}
(\mathbb Z+\tau\mathbb Z).
\tag{55}
\]

It contains $\Lambda=\mathbb Z+\sigma\mathbb Z$, since

\[
N\omega=d-b\tau,\qquad
N\omega\sigma=a\tau-c.
\tag{56}
\]

Its quotient by $\Lambda$ is exactly the $N$-point character group. The original base lattice has a uniformly bounded shape, so distinct samples have separation

\[
\operatorname{sep}(\Gamma_{\rm dual})
\ge c\sqrt{Y/N}.
\tag{57}
\]

This uses the actual two-dimensional lattice, rather than a coordinate-wise spacing estimate that would lose a power of $Y$. Also $N\Lambda_H\subset\mathbb Z+\tau\mathbb Z$, so every nonzero vector of $\Lambda_H$ has length at least $c/N$. Applied to its shortest reduced period $\omega$, this yields

\[
Y\le CN.
\tag{58}
\]

Consequently one may choose the zero-disk radius

\[
\rho_{N,Y}=c_0\sqrt{Y/N}
\tag{59}
\]

with an absolute sufficiently small $c_0$, so that $\rho_{N,Y}\le c$ and each disk contains at most one assigned sample. The translations (34) preserve this separation modulo the minimal cover, exactly as before.

### Minimal-cover height and normalization

Let $D=d_z\le T$ be the order of the quotient flavor. Its minimal cover $\Lambda_z\subset\Lambda$ has index $D$ and area $DY$. Because $\sigma$ is reduced, every nonzero vector of $\Lambda$ has length at least one. A reduced basis

\[
\Lambda_z=\nu(\mathbb Z+\varsigma\mathbb Z),
\qquad t=\operatorname{Im}\varsigma
\tag{60}
\]

therefore satisfies

\[
1\le|\nu|\le C\sqrt{DY},
\qquad
\frac{\sqrt3}{2}\le t\le DY.
\tag{61}
\]

The possible pole points are the $D$ classes of $\Lambda/\Lambda_z$. Distinct poles have separation at least one in the $\eta$ plane, hence at least $c/\sqrt{DY}$ in the normalized coordinate $v=\eta/\nu$. The anchor residue (23) is still at least $1/2$ in the $\eta$ coordinate, and therefore at least $c/\sqrt{DY}$ in the $v$ coordinate. The degree is at most $D$.

The Green estimate (39) applies over the full reduced region. Its anchor calculation now gives a divisor constant bounded below by

\[
-C\{D^2Y+D\log(DY+e)\}.
\tag{62}
\]

The zero terms at the anchor pole cost at most $CD(1+t)\le CD^2Y$, and the other pole terms and residue cost at most $CD\log(DY+e)$. If a sample avoids the disks (59), its normalized distance from every zero is at least

\[
\frac{\rho_{N,Y}}{|\nu|}
\ge\frac{c}{\sqrt{ND}}.
\tag{63}
\]

The height cancels in this normalized distance. The remaining divisor terms therefore give

\[
\boxed{
\log|G_{\xi_j}(\widetilde\eta_\chi)|
\ge-C\{D^2Y+D\log(NDY+e)\}.}
\tag{64}
\]

The total zero degree after sector translation remains exactly bounded by $T$, independently of $Y$. Thus at most $T$ actual samples enter the assigned zero disks. Combining (64), (35), and (53) proves (48)–(50).

### Complete retained determinant factor

Define, with minimal-cover zero multiplicities retained,

\[
\Xi_{H,Y}=
\prod_{\chi\ne1}\prod_{z_j\in Z_{j(\chi)}}
\min\left\{1,
\frac{\operatorname{dist}_{\mathcal E_z}
(\widetilde\eta_\chi,z_j)}{\rho_{N,Y}}\right\}.
\tag{65}
\]

At most $T$ factors differ from one. The same truncated Green estimate proves

\[
\boxed{
|\mathscr D_H|
\ge(c\sqrt{NY})^{N-1}
\exp[-CN\{T^2Y+T\log(NTY+e)\}]\,\Xi_{H,Y}.}
\tag{66}
\]

In the entire transition range (51), every part of (66) except $\Xi_{H,Y}$ has subquadratic inverse cost. This includes every hard mode and every regulator dependence. It does not estimate the complete determinant, because the at most $144Q$ actual zero-to-character distances in (65) may still have a large total logarithmic cost.
