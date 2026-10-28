# Physical coefficient completion of the marker pole jump

Date: 2026-10-28. Eleventh analytic batch, after commit `036ef08`. Status: an evaluated complete-source scalar jump, its exact cancellation after the original transverse coefficient is completed, and a finite signed divided-difference formula. The endpoint residual remains unestimated at gravity. The full entry, tenth continuation, and current singlet continuation notes were read. No numerical scan, independent review, new entropy cutoff, shared-report edit, or commit was performed.

## Result

The negative degree-marker pole is a pole of the stable product evaluated at a fixed physical fugacity tuple. It is absent from every completed original physical coefficient. More strongly, at each finite rank and fixed four-charge Gaussian strength, the stable product, finite index, and wall difference define entire functions of the marker with values in the original coefficient Hilbert space. The norm is taken after this completion.

There is a concrete large physical-contour return behind that distinction. At marker \(z=-1\), on

\[
u=v=-\frac14,\qquad p=\frac14,\qquad q=x/4,
\]

the full stable product has exactly one scalar pole inside \(|x|\le1/2\), at \(\xi=1/19\). Moving the scalar Cauchy circle across it gives the exact full-source jump

\[
\boxed{
J_K=225\,19^{K-1}\,
E(\xi,-1/4,-1/4,1/4)
\prod_{m\ge2}\left(1-(-1)^mf_m(\xi,-1/4,-1/4,1/4)\right)^{-1}.}
\tag{1}
\]

Its prefactor is positive, finite, and independent of \(K\). Thus \(K=N^2\) gives scalar-fiber rate \(\log19\). This is not an original four-charge rate.

After the original \(p^0,u^L,v^L\) extraction is completed, every scalar pole inside \(|x|<1\) disappears from this stable source at \(z=-1\). The complete interior-pole packet, including its physical-contour return, has exactly zero jump:

\[
\boxed{
\left(\oint_{|x|=\rho_+}-\oint_{|x|=\rho_-}\right)
\frac{dx}{2\pi i\,x^{K+1}}
[u^Lv^Lp^0]\mathcal S(-1;X)=0,
\qquad 0<\rho_-<\rho_+<1.}
\tag{2}
\]

This cancellation occurs within the completed stable coefficient itself; it does not require subtracting the finite-rank index. It evaluates an auxiliary pole packet, not the remaining holomorphic wall contribution.

The resulting four-charge stable coefficient has the explicit finite signed form (16) below. Its marker divided difference is therefore also finite and pole-free. The signs in that finite convolution, and the entire finite-rank wall component, still prevent a bound for \(P_N+Q_N\) at the gravitational rate. No improved endpoint ceiling follows here.

## Original marker and coefficient prescription

Keep the complete source and the unmarked SU factor:

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p,
\]
\[
E(X)=\operatorname{PE}[-f]=(1-x)e^{-G(X)},
\qquad G(X)=\sum_{m\ge1}g_m/m.
\tag{3}
\]

The actual marked index and stable product are

\[
\mathcal I_N(z;X)
=E(X)\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{z^mf_m(X)}m
|\operatorname{Tr}U^m|^2\right]dU,
\]
\[
\mathcal S(z;X)=E(X)\prod_{m\ge1}(1-z^mf_m(X))^{-1},
\qquad
\mathcal T_N(z;X)=\mathcal S(z;X)-\mathcal I_N(z;X).
\tag{4}
\]

The last equality is first the exact original Frobenius coefficient identity. Continuation of the evaluated functions is a separate operation. The required physical endpoint is \(z=1\).

Every monomial of \(f_m\) has original physical grade at least \(2m\), where

\[
j(a)=2(a_1+a_2+a_3)+3a_4.
\]

The factor \(E\) has nonnegative grade and is not marked. Consequently, for each original charge \(a\),

\[
\boxed{
[X^a]\mathcal I_N(z;X),\quad
[X^a]\mathcal S(z;X),\quad
[X^a]\mathcal T_N(z;X)
\text{ are polynomials in }z
\text{ of degree at most }\lfloor j(a)/2\rfloor.}
\tag{5}
\]

This is the original coefficient prescription. A residue of \(\mathcal S(z;X)\) at one fixed, larger physical tuple cannot be inserted into (5) without the physical-contour transport required to return to that prescription.

There is an equivalent exact nilpotent calculation on the already used physical prefix. In the quotient by grades greater than \(J\), set

\[
M=\lfloor J/2\rfloor,
\qquad L_m=\lfloor J/(2m)\rfloor+1.
\]

Then

\[
\mathsf P_{j\le J}\mathcal S(z;X)
=\mathsf P_{j\le J}\left[
E(X)\prod_{m=1}^{M}
\sum_{r=0}^{L_m-1}z^{mr}f_m(X)^r
\right].
\tag{6}
\]

Indeed, every omitted geometric term has grade greater than \(J\). For a given mode, multiplying by \(1-(z^mf_m)^{L_m}\) cancels its marker poles while acting as the identity on this physical prefix. Equation (6) is an exact support identity, not an additional discarded entropy sector. The resulting counterterms can be exponentially large on a larger physical torus; their zero prefix coefficients do not authorize taking their modulus there.

## Entire function after Gaussian localization

The absence of marker poles persists without restricting to one physical grade. Fix \(N\), \(\kappa>0\), and a charge center \(\alpha\). Give an array its original norm

\[
\|v\|_{N,\kappa,\alpha}^2
=\sum_a|v(a)|^2
e^{-2\kappa|a-N^2\alpha|^2/N^2}.
\tag{7}
\]

For any compact marker disk \(|z|\le R\), choose a sufficiently large fixed grading weight \(\beta\). If \(F_m(\beta)=\|f_m\|_\beta\), the full physical source satisfies geometric decay in \(m\), and \(\beta\) can be chosen so that

\[
R^mF_m(\beta)\le2^{-m}\qquad(m\ge1).
\]

The complete degree series then obeys

\[
\sup_{|z|\le R}\|\mathcal S(z)\|_\beta
\le\|E\|_\beta\prod_{m\ge1}(1-2^{-m})^{-1}<\infty,
\]
\[
\sup_{|z|\le R}\|\mathcal I_N(z)\|_\beta
\le\|E\|_\beta
\exp\left[N^2\sum_{m\ge1}\frac{R^mF_m(\beta)}m\right]<\infty.
\tag{8}
\]

These bounds also dominate the sum of the absolute grading norms of the marked degree coefficients. The embedding into (7) has the finite bound

\[
\|v\|_{N,\kappa,\alpha}
\le\|v\|_\beta
\exp\left[N^2\left(\beta j(\alpha)
+\frac{21\beta^2}{4\kappa}\right)\right].
\tag{9}
\]

Thus the degree series converges normally in the original coefficient Hilbert space on every compact marker disk. The three coefficient-valued functions in (4) are entire at each finite \(N\). This statement does not claim a small large-rank norm on such disks; the evaluated disk-growth obstruction remains intact. It identifies the correct analytic object to which a localized continuation theorem would have to apply.

## Evaluated scalar-fiber jump

At \(z=-1\), put

\[
A=\frac{(1-u)(1-v)}{1-p},\qquad c=uv/p.
\]

The complete first-mode factor has the exact scalar form

\[
\frac1{1+f_1}
=\frac{1-cx}{(2-A)+(A-2c)x},
\qquad
\xi=\frac{A-2}{A-2c}.
\tag{10}
\]

At \(u=v=-1/4\), \(p=1/4\), this becomes

\[
A=\frac{25}{12},\qquad c=\frac14,
\qquad
\boxed{\frac1{1+f_1}=
\frac{12-3x}{19x-1},\qquad \xi=\frac1{19}.}
\tag{11}
\]

All other source modes remain. They are regular throughout \(|x|\le1/2\). To see this uniformly, for \(m\ge2\) put \(s=4^{-m}\le1/16\). The full physical bound gives

\[
|h_m|\le\frac{4s+2s^2}{(1-s)^2}\le\frac{22}{75},
\qquad |x^m|\le\frac14.
\]

Hence

\[
|f_m|\le\frac14+\frac54\frac{22}{75}
=\frac{37}{60}<1.
\]

The geometric mode tail also proves normal convergence. Therefore

\[
H(x)=E(x,-1/4,-1/4,1/4)
\prod_{m\ge2}(1-(-1)^mf_m(x,-1/4,-1/4,1/4))^{-1}
\]

is analytic and nonzero on this disk. At \(x=\xi\), every factor is real and positive. For any \(0<\rho_-<1/19\), residue calculus gives

\[
\left(\oint_{|x|=1/2}-\oint_{|x|=\rho_-}\right)
\frac{dx}{2\pi i\,x^{K+1}}\mathcal S(-1;X)
=\frac{225}{19^2}\,\xi^{-K-1}H(\xi),
\]

which is (1). In particular,

\[
\lim_{N\to\infty}\frac1{N^2}\log J_{N^2}=\log19.
\tag{12}
\]

This is an actual scalar Cauchy current with the full stable source and SU factor retained. The transverse fugacities have been evaluated, not coefficient-extracted.

## Why the transverse return is essential

The selected pole cannot simply be held fixed while returning to the original transverse coefficient germ. Along the explicit radial family

\[
u=v=-t,\qquad p=t,
\]

equation (10) gives

\[
\xi(t)=\frac{-1+4t+t^2}{1+3t^2}.
\tag{13}
\]

It tends to \(-1\) as \(t\downarrow0\), and

\[
\xi\left(\frac{\sqrt{21}-4}{5}\right)=-\frac12.
\]

Moreover, \(\xi'(t)=4(1-t)(1+3t)/(1+3t^2)^2>0\) for \(0<t<1\). Thus this radial transport crosses the outer scalar contour before reaching the displayed \(t=1/4\) fiber. A contour prescription that returns to the original germ must include the corresponding return cycle or its equivalent deformation; the residue in (1) is not a globally transported coefficient by itself.

The missing angular extraction is visible even on that fiber. With \(u=v=-1/4\) and variable \(p\),

\[
\xi(p)=\frac{p(32p-7)}{27p-2},\qquad
q\big|_{x=\xi(p)}=
\frac{32p-7}{16(27p-2)}.
\]

At \(p=1/4\),

\[
p\,\partial_p\log\xi(p)^{-1}=-\frac{144}{19}\ne0.
\]

The scalar-fiber action therefore does not satisfy the original zero-angular-charge stationarity equation. Its candidate stationary points instead solve \(p=q\), namely

\[
p=\frac{8\pm5i\sqrt5}{108}.
\]

No contour incidence or asymptotic contribution of those points is asserted. The calculation only makes explicit why the \(p^0\) completion cannot be omitted.

## Complete transverse source

The complete return can be characterized without following each pole on the larger torus. Define

\[
\mathcal S_L(z;x)=[u^Lv^Lp^0]\mathcal S(z;X),
\qquad L\ge0,
\]

with the original physical expansion \(q=xuv/p\). Factor every stable denominator as

\[
\frac1{1-z^mf_m}
=\frac1{1-(zx)^m}
\sum_{k_m\ge0}
\left(\frac{z^mg_m}{1-(zx)^m}\right)^{k_m}.
\]

Let \(\mathbf k=(k_1,k_2,\ldots)\) have finite support, and set

\[
w(\mathbf k)=\sum_{m\ge1}mk_m,
\qquad
B_{L,\mathbf k}(x)
=[u^Lv^Lp^0]e^{-G(X)}\prod_mg_m(X)^{k_m}.
\]

Every regular-source monomial has positive transverse grade
\(a_2+a_3+a_4\). Its \(m\)-th Adams version has transverse grade at least \(m\), so only \(w(\mathbf k)\le2L\) can contribute. The full source support inequality from [scalar-window-filter.md](scalar-window-filter.md), equations (30)–(31), applies to these products and gives

\[
\deg_x B_{L,\mathbf k}\le3L.
\]

The same inequality applies to all terms of \(e^{-G}\); no derivative or Adams mode is omitted. Consequently the exact completed expression is

\[
\boxed{
\mathcal S_L(z;x)
=\frac{1-x}{(zx;zx)_\infty}
\sum_{w(\mathbf k)\le2L}
\frac{z^{w(\mathbf k)}B_{L,\mathbf k}(x)}
{\prod_{m\le2L}(1-(zx)^m)^{k_m}}.}
\tag{14}
\]

The sum is finite at each fixed original transverse charge. Its scalar partition factor retains every scalar mode. The order \(w(\mathbf k)\) counts regular-source insertions after scalar resummation; it is not the original ordinary diagram degree and is not identified with that degree's retained packet. Formula (14) is an exact coefficient identity, not a truncation of the physical source.

In particular, \(\mathcal S_L(z;x)\) is analytic for \(|zx|<1\). At \(z=-1\), all its scalar poles lie on the unit circle. Equation (2) follows directly. A transported contribution from the pole giving (1) must be combined with any other scalar residues and the transverse return cycles; their full completed interior-jump sum is zero. The selected fiber alone has no separately defined original four-charge coefficient array in this argument. The return cannot be discarded merely because the first residue was explicit.

This is stronger than the evaluated-tuple statement that \(\mathcal S\) and \(\mathcal T_N\) share a marker principal part: the stable contribution alone has an exactly vanishing completed original-charge interior jump. It does not imply that the stable coefficient or the finite-wall coefficient at the marker endpoint is zero.

## Finite signed divided difference

Put

\[
Q_{L,\mathbf k}(x)=(1-x)B_{L,\mathbf k}(x)
=\sum_{j=0}^{3L+1}q_{L,\mathbf k,j}x^j,
\]
\[
c_{\mathbf k}(r)
=[y^r]\frac1{(y;y)_\infty}
\prod_{m\le2L}(1-y^m)^{-k_m},
\qquad c_{\mathbf k}(r)=0\quad(r<0).
\tag{15}
\]

The scalar numbers \(c_{\mathbf k}(r)\) are nonnegative, while the completed physical coefficients \(q_{L,\mathbf k,j}\) retain their signs. Equation (14) gives the original four-charge coefficient exactly:

\[
s_{K,L}(z):=[x^Ku^Lv^Lp^0]\mathcal S(z;X),
\]
\[
\boxed{
s_{K,L}(z)
=\sum_{w(\mathbf k)\le2L}
\sum_{0\le j\le\min\{K,3L+1\}}
q_{L,\mathbf k,j}\,c_{\mathbf k}(K-j)
\,z^{K+w(\mathbf k)-j}.}
\tag{16}
\]

This has degree at most \(K+2L\), in agreement with the general physical-grade statement (5). At the small target, \(K=N^2\), \(L=\lfloor544N^2/3375\rfloor\), one has \(3L+1<K\) eventually, so the entire regular scalar polynomial is retained in (16).

For \(d\ge0\), let

\[
[d]_z=\begin{cases}
1+z+\cdots+z^{d-1},&d\ge1,\\
0,&d=0.
\end{cases}
\]

The complete marker divided difference is therefore

\[
\boxed{
\frac{s_{K,L}(1)-s_{K,L}(z)}{1-z}
=\sum_{\mathbf k,j}
q_{L,\mathbf k,j}c_{\mathbf k}(K-j)
[K+w(\mathbf k)-j]_z.}
\tag{17}
\]

The right side also specifies its regular value at \(z=1\). It replaces the apparent marker principal parts by a finite signed scalar convolution. Its signs are taken before any physical Gaussian norm. No estimate of that signed sum is obtained by taking the positive scalar factors \(c_{\mathbf k}\) separately.

## Holomorphic ambiguity left by pole data

Pole matching, the initial real-marker bound, and the known top-degree packet do not by themselves determine the remaining entire component. This can be quantified at the actual center, while keeping the listed scalar analytic diagnostics intact.

Write \(n=N^2\), \(L_N=\lfloor544n/3375\rfloor\), \(D_N=n+2L_N\), and let

\[
\Delta(x,u,v)=(x-u)(x-v)(u-v).
\]

For sufficiently large \(N\), define the symmetric homogeneous polynomial

\[
H_N(X)=\Delta(x,u,v)^2
\left[
x^{n-2}u^{L_N-2}v^{L_N-2}
+u^{n-2}v^{L_N-2}x^{L_N-2}
+v^{n-2}x^{L_N-2}u^{L_N-2}
\right].
\]

It has physical grade \(2D_N\), vanishes on \(u=v\), and has coefficient \(-6\) at \(x^nu^{L_N}v^{L_N}\). Consider the possible entire addition

\[
\delta\mathcal I_N(z;X)
=\lfloor e^{n/2}\rfloor\,z^{D_N-1}E(X)H_N(X).
\tag{18}
\]

This is not asserted to be another gauge index. It tests only what can follow from the stated analytic and coefficient data. It preserves the unmarked SU factor, electric permutation symmetry, the degree-origin zero through degree \(N\), the physical degree bound, and the exact maximal-degree packet at grade \(2D_N\). It changes no principal part in the marker. Because \(H_N=0\) on \(u=v\), it also leaves the previously evaluated negative physical family and its complete marker-disk diagnostic unchanged.

The original Gaussian norm of (18) at \(z=1\) has exact rate \(1/2\). The lower bound follows from the displayed target coefficient and the vacuum coefficient of \(E\). The upper bound follows from the rank-independent strict grading norm of \(E\), the finite number of shifted monomials in \(H_N\), and Gaussian square completion. This rate lies above \(S_\star\) and below \(81/100\).

On the controlled initial interval \(0\le z\le z_0=51/80\), the same added term has negative norm rate. Indeed, with \(c=1+1088/3375>13/10\),

\[
\log(80/51)>\frac{58}{131},
\qquad
\frac12+c\log z_0<-\frac{99}{1310}<0.
\tag{19}
\]

Thus this entire ambiguity is invisible to the initial subgravity estimate, the matched marker poles, the known top coefficient, and the displayed negative-fiber growth test. The actual rank-wall character assembly imposes more information and is not replaced by (18). The calculation identifies precisely why the listed pole and continuation data alone cannot imply an endpoint bound below gravity.

## Remaining endpoint residual

At the original endpoint, the stable coefficient array has zero local and complete Gaussian rate. The saved finite-carrier identity consequently gives, at the exact target grade,

\[
P_N+Q_N
=\mathsf P_{j=2D_N}\mathcal T_N(1)
+\mathsf P_{j=2D_N}(e_N-\mathcal S(1)),
\]

where the last array has Gaussian upper rate at most \(7/15\) for \(\kappa\ge4096\). This retains the original four charges and their Gaussian center.

The evaluated zero jump in (2) does not remove that entire wall term. After the physical coefficient is completed, no marker principal part remains to determine it; the endpoint still depends on the signed finite-rank coefficient assembly. Equations (14)–(17) give an exact source completion and divided-difference interface, while (18)–(19) show the size of the holomorphic information not supplied by pole matching.

The independent complete endpoint cap below \(81/100\) is unchanged. No original-index entropy equality, improved endpoint residual rate, new-density lower bound, or counterexample is established here.
