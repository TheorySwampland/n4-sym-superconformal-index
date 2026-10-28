# Finite-density fifth-root packet

Date: 2026-10-28. This route does not establish a new original-index entropy equality. It bounds an actual summed global-string current below gravity at the benchmark, evaluates the exact transverse Gaussian phase margin, proves complete-source packet identities on a four-phase domain, and identifies the contact model for actual residue strings. The new derivations await independent review.

All old-unit material was read using git show at commit fa83ee2114784bf15feb4deebdc192b9a7d71d37. No current old-unit working-tree file and no cache result is used below. The [unit entry](../ENTRY.md), [problem](../input/81-n4-sym-index-dressed-entropy.md), and current source map were read first.

## Assigned exterior string remainder

The following is the completed analytic estimate from this route. It concerns an actual subcurrent of the exact scalar polynomial-extraction contour, rather than the value of the density on a lower-dimensional packet manifold.

Fix \(t=e^{-\beta}<9/20\), choose a sufficiently small fixed \(c>0\), and use
\[
x=\zeta e^{c/N+i\eta},\qquad |\eta|\le N^{-2},\qquad
|u|=|v|=|p|=t,\qquad q=xuv/p.
\tag{A1}
\]
The other physical radii stay strict. The scalar radius is exterior; the branch is the exact continuation supplied by the pinned [global string identity](../../n4-sym-index-dressed-entropy/work/scalar-chain-continuation.md), not the direct exterior gauge integral alone.

For a partition \(\lambda=(\ell_1,\ldots,\ell_k)\vdash N\), define
\[
B(\lambda)=\sum_{a=1}^k(\ell_a\bmod5),\qquad
D(\lambda)=N-k.
\tag{A2}
\]
Each remainder lies in \(\{0,1,2,3,4\}\). Let \(\mathcal E_N^{\rm str}\) be the signed sum of all exact global-string summands with \(B(\lambda)\le N/5\), including the original partition weights and full \(SU(N)\) scalar. On the scalar arc (A1),
\[
\boxed{
\sup_{\rm transverse\ phase}|\mathcal E_N^{\rm str}|
\le\exp\left[\frac{21}{25}N^2+O_{t,c}(N\log N)\right].}
\tag{A3}
\]
Every rank is included. An empty selected family contributes zero. The subfamily \(B(\lambda)=0\), consisting entirely of lengths divisible by five, has the stronger bound \(e^{O_{t,c}(N\log N)}\), and hence raw upper pressure at most zero. No nonvanishing statement about that signed subfamily is made.

Here is the complete-source proof. With
\[
g_m(x)=(1-x^m)h_m(x),\quad
G(x)=\sum_{m\ge1}\frac{g_m(x)}m,\quad
R_N(x;z)=\sum_{m\ge1}\frac{g_m(x)}mP_m(z)P_{-m}(z),
\]
the actual \(SU(N)\) summand is
\[
\frac{(-1)^{N-k}}{\prod_{\ell\ge1}m_\ell!}
(1-x)e^{-G(x)}x^{-N(N-1)/2}
\oint_{\mathbb T^k}
\det\left[\frac1{1-x^{\ell_a}v_a/v_b}\right]
e^{R_N(x;\mathcal O_\lambda(x,v))}
\prod_{a=1}^k\frac{dv_a}{2\pi i v_a}.
\tag{A4}
\]
The union \(\mathcal O_\lambda(x,v)\) contains the actual strings
\(v_a,xv_a,\ldots,x^{\ell_a-1}v_a\). Equation (A4) is a finite exact decomposition. Its signs, full source, analytic cycle remainder, and \(SU(N)\) subtraction are not replaced.

Freeze \(x=\zeta\) while keeping every center \(v_a\) on its assigned unit circle. For \(5\nmid m\), complete five-blocks in each string cancel, and
\[
|P_{\pm m}(\mathcal O_\lambda(\zeta,v))|\le B(\lambda).
\tag{A5}
\]
For \(5\mid m\), \(g_m(\zeta)=0\). Therefore
\[
|R_N(\zeta;\mathcal O_\lambda(\zeta,v))|
\le C_t B(\lambda)^2,\qquad
C_t=12\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2}.
\tag{A6}
\]
This sums the complete physical source before estimating any rank or composition. In particular it does not truncate the normal order or angular mode.

The constant is explicitly below 21. At \(t\le9/20\),
\[
\begin{aligned}
\sum_{m\ge1}\frac{t^m}{m(1-t^m)^2}
&\le\frac{t}{(1-t)^2}
+\frac{-\log(1-t)-t}{(1-t^2)^2}\\
&<\frac{180}{121}+\frac{24000}{101761},
\end{aligned}
\]
where \(-\log(11/20)<3/5\). Multiplying the final rational bound by 12 gives a number below 21. Also \(\beta>4/5\) implies \(e^{-\beta}<9/20\). Thus the bound uses elementary inequalities for the whole series, without a numerical cutoff.

The exact string source changes by only \(O_{t,c}(N)\) along (A1), uniformly in the entire partition and all centers:
\[
R_N(x;\mathcal O_\lambda(x,v))
=R_N(\zeta;\mathcal O_\lambda(\zeta,v))+O_{t,c}(N).
\tag{A7}
\]
For the radial part, this is the pinned uniform radial-source theorem, equations (18)–(23) of the global-string note. The same elementary endpoint argument includes \(|\eta|\le N^{-2}\). In detail, for \(w=x^m\),
\[
(1-w)P_+(x)=\sum_a v_a^m(1-w^{\ell_a}),\qquad
(1-w^{-1})P_-(x)=\sum_a v_a^{-m}(1-w^{-\ell_a}).
\]
Changing \(x=\zeta\) to (A1) changes either endpoint sum by at most \(C_cm e^{2cm}\), because \(\sum_a\ell_a=N\). The negative-mode power sum remains at most \(N\) in modulus. The factor
\[
\frac{|1-\zeta^m|}{|1-x^{-m}|}
\]
is uniformly bounded: its numerator vanishes at multiples of five; otherwise the root separation controls \(m\le N\), while \(1-e^{-c}\) controls \(m>N\). The resulting mode error is \(O_c(mNe^{2cm})\). Multiplying by the exponentially decaying \(h_m\), retaining the \(O(m/N)\) change in \(h_m\), and choosing \(c\) below a fixed fraction of the transverse analytic width gives the full summed \(O(N)\) bound (A7). No signed integral is compared by dividing by an amplitude.

Every weighted Cauchy entry in (A4) satisfies
\[
\left|\frac1{1-x^{\ell_a}v_a/v_b}\right|
\le\frac1{e^{c\ell_a/N}-1}\le\frac N{c\ell_a}\le\frac Nc.
\tag{A8}
\]
Hadamard therefore gives at most \(k^{k/2}(N/c)^k=e^{O_c(N\log N)}\). The scalar \((1-x)e^{-G}\) is uniformly bounded on the stated transverse torus and root arc; \(x^{-N(N-1)/2}\) has logarithmic modulus \(O_c(N)\). The partition weights have modulus at most one, and the number of all partitions is at most the number \(2^{N-1}\) of compositions. Summing every selected partition gives (A3). All constants are uniform in the original three transverse phases.

The selected family contains a complete macroscopic deficit tail:
\[
B(\lambda)\le4k=4(N-D(\lambda)).
\]
Hence
\[
\boxed{D(\lambda)\ge\frac{19}{20}N
\ \Longrightarrow\ B(\lambda)\le\frac15N.}
\tag{A9}
\]
This removes the entire such tail in the assigned scalar arc, with no restriction on individual string lengths or multiplicities. It leaves the intermediate-deficit family and the rest of the scalar circle.

To transfer this estimate to the original four charges, insert the selected current into the exact exterior scalar integral for the polynomial part, restricted to (A1), and perform all three transverse Cauchy integrals. At a fixed window around \((5,3,3,0)\), the scalar extraction cost is only \(O(N)\), since \(\log|x|=c/N\). The transverse cost tends to \(6\beta N^2\). Consequently this actual polynomial-extraction error current has local coefficient upper rate
\[
\boxed{E_{\rm str}\le6\beta+\frac{21}{25}<S_0-\frac9{25}.}
\tag{A10}
\]
Indeed, \(S_0-6\beta=3\beta/2>6/5\). Polynomially many lattice coefficients in a fixed four-charge window do not change the exponent. The estimate holds for both all-rank upper limits.

Equation (A10) is not an upper bound on the whole polynomial part or on the index. It removes only the selected exact string family in this root arc. Other roots, the proper rational part, the complementary string family, and the rest of the exterior circle remain in the exact decomposition. It gives no new original-index equality density and no benchmark lower rate.


## Finite parameter and Gaussian margin

Use
\[
\beta=\frac{\pi}{\sqrt{15}},\quad
\zeta=e^{2\pi i/5},\quad
p=e^{-\beta-i\pi/5},\quad
x=\zeta e^{-\delta},\quad
u=v=\zeta^2p,\quad q=e^{-\delta}p.
\tag{1}
\]
The relation \(q=xuv/p\) holds exactly, and every physical fugacity is strict for \(\delta>0\). This is a path in the original parameter space, not an identification of independent charge variables.

The additive endpoint is
\[
\Delta_1=\frac15,\quad
\Delta_2=\Delta_3=\frac3{10}+\frac{i}{2\sqrt{15}},\quad
\sigma=\tau=-\frac1{10}+\frac{i}{2\sqrt{15}}.
\tag{2}
\]
For \(\mathcal F=-\pi i\Delta_1\Delta_2\Delta_3/(\sigma\tau)\), with \(\tau=\Delta_1+\Delta_2+\Delta_3-\sigma-1\), direct differentiation gives
\[
\mathcal F_*=\frac{\pi\sqrt{15}}{10}+\frac{7\pi i}{10},\qquad
P_0=\frac{3\beta}{2}>0,\qquad P_0+6\beta=\frac{\pi\sqrt{15}}2=:S_0.
\tag{3}
\]
The formal onset charge is \((4,3,3,0)\); the target \((5,3,3,0)\) has first-scalar displacement one.

Holding the first electric phase fixed, let
\[
H_3=-\frac1{4\pi^2}
\partial^2_{(\Delta_2,\Delta_3,\sigma)}\mathcal F.
\]
Its exact real and imaginary parts at (2) are
\[
\operatorname{Re}H_3=\frac{15\sqrt{15}}{32\pi}
\begin{pmatrix}8&7&-4\\7&8&-4\\-4&-4&8\end{pmatrix},
\qquad
\operatorname{Im}H_3=\frac{15}{32\pi}
\begin{pmatrix}-24&-25&4\\-25&-24&4\\4&4&-8\end{pmatrix}.
\tag{4}
\]
The real integer matrix has positive eigenvalues
\(1,(23-\sqrt{177})/2,(23+\sqrt{177})/2\). Moreover,
\[
\det H_3=\frac{3375(11\sqrt{15}-45i)}{256\pi^3},\quad
\det\operatorname{Re}H_3=\frac{556875\sqrt{15}}{4096\pi^3},
\]
\[
\boxed{\kappa_3=
\left(\frac{\det\operatorname{Re}H_3}{|\det H_3|}\right)^{1/2}
=\frac{\sqrt{165}}{16}.}
\tag{5}
\]
Thus local Gaussian degeneracy is not the finite-density obstruction. A completed full-index amplitude error smaller than this margin, together with a transverse phase-exterior gap, would suffice for the selected-root Gaussian extraction. Neither analytic input follows from (5). This calculation used exact symbolic differentiation of the displayed rational action, without a numerical parameter scan.

## Complete pair kernel

Use
\[
\Gamma(z;p,q)=\prod_{a,b\ge0}
\frac{1-p^{a+1}q^{b+1}/z}{1-p^aq^bz},
\qquad
\theta(z;Q)=(z;Q)_\infty(Q/z;Q)_\infty.
\tag{6}
\]
The Haar-included pair kernel and exact abelian factor are
\[
K_x(z)=
\frac{\Gamma(xz)\Gamma(x/z)
\Gamma(uz)\Gamma(u/z)\Gamma(vz)\Gamma(v/z)}
{\Gamma(z)\Gamma(1/z)},
\]
\[
I_1(x,u,v;p,q)
=(p;p)_\infty(q;q)_\infty
\Gamma(x;p,q)\Gamma(u;p,q)\Gamma(v;p,q).
\tag{7}
\]
All gammas in the pair kernel have the original nomes \((p,q)\), and \(pq=xuv\). The \(SU(N)\) density is \(I_1^{N-1}\prod_{i<j}K_x(z_i/z_j)\), before its trace constraint, Weyl normalization, and contour integrations.

Cyclotomic multiplication is exact:
\[
\prod_{a=0}^4\Gamma(\zeta^az;p,q)=\Gamma(z^5;p^5,q^5).
\tag{8}
\]
It follows by multiplying each five-term numerator and denominator in (6). Set
\[
(X,U,V,P,Q)=(x^5,u^5,v^5,p^5,q^5),\qquad Z=z^5.
\]
Then
\[
\boxed{\mathcal B(Z):=\prod_{a=0}^4K_x(\zeta^az)
=K_{X;U,V,P,Q}(Z).}
\tag{9}
\]
The right side is the complete powered pair kernel, with \(XUV=PQ\). This is valid before any transverse specialization.

At \(x=\zeta\), the right side is meromorphically one. Equivalently, in
\[
f_m-1=-\frac{(1-x^m)(1-u^m)(1-v^m)}
{(1-p^m)(1-q^m)},
\tag{10}
\]
the sum of five rotations removes all modes except multiples of five, and those vanish. Thus every transverse derivative of the root identity vanishes as an identity of meromorphic germs. This exact tangential statement is not an evaluation of the retained unpacketized rank.

## Four-phase upper bound for exact orbits

The parent route supplied the following extension of the special-slice calculation. Assume
\[
x=\zeta e^{-\delta+i\eta},\quad
|\eta|\le\delta/2,\quad 0<5\delta\le1,
\]
\[
|u|,|v|,|p|,|q|\le t<1,\qquad q=xuv/p.
\tag{11}
\]
The three independent transverse phases are unrestricted, and nearby independent radii are permitted whenever these strict bounds hold. Put
\[
X=Re^{i\phi},\qquad h=-\log R=5\delta,\qquad
\tau_0=t^5.
\]
Separate only the exact scalar reference in (9):
\[
\mathcal B(Z)=
\frac{(1-Z)(1-Z^{-1})}{(1-XZ)(1-X/Z)}
\exp\left[\sum_{m\ge1}\frac{g'_m}{m}(Z^m+Z^{-m})\right],
\tag{12}
\]
\[
g'_m=(1-X^m)h'_m,\qquad
h'_m=
\frac{U^m+V^m-P^m-Q^m+(X^m-1)(UV)^m}
{(1-P^m)(1-Q^m)}.
\tag{13}
\]
Every source mode is retained. Uniformly on this domain,
\[
|h'_m|\le
H_m(\tau_0):=\frac{4\tau_0^m+2\tau_0^{2m}}{(1-\tau_0^m)^2},
\qquad
A_{\tau_0}:=\sum_{m\ge1}H_m(\tau_0)
\le\frac{6\tau_0}{(1-\tau_0)^3}.
\tag{14}
\]
Also \(|1-X^m|\le m\sqrt{h^2+\phi^2}\), by integrating the exponential along its radial parameter. The complete regular factor in (12) therefore costs at most
\(\exp[2\sqrt{h^2+\phi^2}A_{\tau_0}]\) on \(|Z|=1\).

The scalar pair has modulus at most \(R^{-1}\) if
\(\cos\phi\ge\operatorname{sech}h\). With \(c=\cos\arg Z\), this is equivalent to
\[
|\cosh(h-i\phi)-c|\ge1-c.
\tag{15}
\]
The difference of the squares is affine in \(c\). If
\(\cosh h\cos\phi\ge1\), its minimum occurs at \(c=1\), where it is nonnegative. Under (11), \(|\phi|\le h/2\), \(h\le1\), and the elementary bounds
\[
\cos(h/2)\ge1-h^2/8\ge\operatorname{sech}h
\]
verify the sufficient condition. Consequently
\[
\boxed{
|\mathcal B(Z)|
\le \exp\left[h+2\sqrt{h^2+\phi^2}A_{\tau_0}\right]
\le \exp\left[5\delta(1+\sqrt5 A_{\tau_0})\right],
\quad |Z|=1.}
\tag{16}
\]
This includes the scalar collision zero and the entire source. At the benchmark, \(t=e^{-\beta}\) gives \(\tau_0<1/54\), so the final bound is less than \(e^{7\delta}\). The same numerical constant holds on a sufficiently small open neighborhood of the transverse radii.

Suppose a configuration has \(M\) exact five-orbits and \(R_0=N-5M\) other eigenvalues, all on the unit circle. There are \(MR_0\) packet–single factors and \(5\binom M2\) powered factors from packet–packet interactions. Hence
\[
\boxed{
|\mathcal B^{\rm cross}_{N,M}|
\le\exp\left[\frac{7}{10}N^2\delta\right]}
\tag{17}
\]
at the benchmark radii and in the stated neighborhood. We used
\[
MR_0+5\binom M2
=MN-\frac52M^2-\frac52M\le\frac{N^2}{10}.
\]
For \(\delta_N\to0\), the complete cross interaction has zero quadratic upper pressure, uniformly in all packet centers and populations. At \(\delta_N=\beta/N^2\), its bound is rank independent. This estimate concerns exact \(\zeta\)-orbits, not actual \(x\)-strings.

## Exact self factor with the full \(SU(N)\) scalar

Cyclotomic multiplication also determines the self factor without a square-root ambiguity. As \(z\to1\), (8) and
\[
\Gamma(z;p,q)\sim
\frac{1}{(1-z)(p;p)_\infty(q;q)_\infty}
\]
give
\[
\prod_{a=1}^4\Gamma(\zeta^a;p,q)
=\frac{(p;p)_\infty(q;q)_\infty}
{5(P;P)_\infty(Q;Q)_\infty}.
\tag{18}
\]
The numerator of \(K_x(\zeta)K_x(\zeta^2)\) has one gamma factor at each nonzero fifth-root rotation of each flavor. Equation (8) then proves
\[
\boxed{
I_1(x,u,v;p,q)K_x(\zeta)K_x(\zeta^2)
=5I_1(X,U,V;P,Q).}
\tag{19}
\]
This is valid with all transverse variables independent.

Write \(C_x=5I_1(X,U,V;P,Q)\). A complete five-orbit contains five internal pairs of each separation type \(\zeta^{\pm1}\) and \(\zeta^{\pm2}\). Therefore the original special-unitary density on the packet manifold is exactly
\[
\boxed{
I_1^{N-1}\prod_{i<j}K_x(z_i/z_j)
=C_x^{5M}\mathcal B^{\rm cross}_{N,M}
\left[I_1^{R_0-1}\prod_{1\le i<j\le R_0}K_x(w_i/w_j)\right].}
\tag{20}
\]
The trace constraint remains to be imposed. If \(R_0=0\), the residual factor is \(I_1^{-1}\), not an \(SU(0)\) index.

Since the coarse abelian index is
\[
I_1(X,U,V;P,Q)=\frac{\exp G'}{1-X},
\qquad G'=\sum_{m\ge1}\frac{g'_m}{m},
\]
equations (13)–(14) imply
\[
|G'|\le\sqrt{h^2+\phi^2}A_{\tau_0}=O_t(\delta).
\tag{21}
\]
On the cone (11), \(|1-X|\asymp\delta\), and hence
\[
|C_x|\le C_t\delta^{-1}e^{C_t\delta}.
\tag{22}
\]
At \(\delta_N=\beta/N^2\), every packet self factor and its exact Cartan normalization together cost only \(e^{O_t(N\log N)}\), uniformly through all integer ranks. Equations (17), (20), and (22) give a full-source pointwise reduction of the density on this manifold. They do not estimate its missing gauge-normal integral.

## Positive special slice

On (1), \(U=V=P=-e^{-5\beta}\), \(X=e^{-5\delta}>0\), and \(Q=XP\). Gamma reflection and \(\Gamma(Pz;P,Q)=\theta(z;Q)\Gamma(z;P,Q)\) reduce (9) to
\[
\boxed{
\mathcal B_\delta(Z)
=\frac{\theta(Z;Q)\theta(1/Z;Q)}
{\theta(XZ;Q)\theta(X/Z;Q)}
=\frac{|\theta(Z;Q)|^2}{|\theta(XZ;Q)|^2}\ge0
\quad (|Z|=1).}
\tag{23}
\]
The denominator has no zero on this circle for \(\delta>0\). At \(Z=1\), the numerator vanishes; this contact is retained.

A sharper bound follows directly from the theta product. With \(h=5\delta\) and \(r=|P|\),
\[
\mathcal B_\delta(Z)=
\frac{|1-Z|^2}{|1-e^{-h}Z|^2}
\prod_{n\ge1}
\frac{|1-P^ne^{-nh}Z|^4}
{|1-P^ne^{-(n+1)h}Z|^2|1-P^ne^{-(n-1)h}Z|^2}.
\tag{24}
\]
The first factor is at most \(e^h\), since
\[
|1-XZ|^2-X|1-Z|^2=(1-X)^2.
\]
For \(f_n(t)=\log|1-P^ne^{-t}Z|^2\),
\[
|f_n''(t)|\le\frac{2r^n}{(1-r^n)^2},\qquad t\ge0.
\]
The integrated second-difference formula bounds each logarithm in the product. Thus
\[
0\le\mathcal B_\delta(Z)
\le\exp\left[5\delta+\frac{50r}{(1-r)^3}\delta^2\right]
\le\boxed{e^{5\delta+\delta^2}}.
\tag{25}
\]
The last step uses \(r<e^{-4}<1/54\) and
\(50\cdot54^2/53^3<1\). This holds for every \(\delta>0\), including the contact zero, and sums all regulator orders.

The coarse abelian factor on this slice is
\[
I_1(X,P,P;P,XP)=\frac{(Q;Q)_\infty^2}{\theta(X;Q)}>0.
\tag{26}
\]
Consequently the full packet multiplier in (20) is positive here. Moreover,
\(C_x=\delta^{-1}[1+O(\delta)]\). Away from the theta divisor,
\[
\log\mathcal B_\delta(Z)
=5\delta-25\delta^2(Z\partial_Z)^2\log\theta(Z;P)
+O(\delta^3).
\tag{27}
\]
The first normal derivative is constant; the later derivatives retain the contact kernel. Equation (27) is not uniform at \(Z=1\), whereas the complete bound (25) is.

## Actual residue string and its contact model

An actual scalar residue string has ratios \(x^j=\zeta^je^{-j\delta}\). This radial displacement cannot be removed uniformly at contacts. For arbitrary balanced independent transverse variables, the exact string factor is
\[
\boxed{
\mathcal T_x(z):=\prod_{j=0}^4K_x(x^jz)
=\frac{\Gamma(Xz)\Gamma(Xuvz)\Gamma(uz)\Gamma(vz)}
{\Gamma(z)\Gamma(uvz)\Gamma(Xuz)\Gamma(Xvz)},
\qquad X=x^5.}
\tag{28}
\]
Every gamma in (28) retains the original nomes \((p,q)\). The first chiral factor telescopes against the vector factors. Gamma reflection gives
\[
\Gamma(u x^{-j}/z)=\Gamma(vx^{j+1}z)^{-1},
\quad
\Gamma(v x^{-j}/z)=\Gamma(ux^{j+1}z)^{-1},
\]
so both remaining flavors telescope too. No source or regulator order was omitted.

Set
\[
x=\zeta\rho,\quad \rho=e^{-\delta},\qquad
z=\zeta e^{i\delta y},\quad y\in\mathbb R.
\tag{29}
\]
Clearing the simple gamma zero at its argument \(pq\) in the ratio
\(\Gamma(Xuvz)/\Gamma(uvz)\) isolates the exact factor
\[
\frac{1-pq/(Xuvz)}{1-pq/(uvz)}
=\frac{1-\rho^{-4}e^{-i\delta y}}
{1-\rho e^{-i\delta y}}.
\tag{30}
\]
All remaining ratios in (28), including the zero-cleared ratio, tend to one uniformly over compact \(y\)-intervals and over all independent transverse phases at fixed strict physical radii. Indeed, \(z\to\zeta\ne1\) avoids the vector pole; \(uz,vz\) remain between the nearest zero and pole radii; the single zero at \(pq\) was removed exactly, and every other translate remains radially separated. Normal convergence of the gamma products proves
\[
\boxed{
\mathcal T_{\zeta e^{-\delta}}
(\zeta e^{i\delta y})
=\frac{iy-4}{iy+1}+O_t(\delta).}
\tag{31}
\]
In particular,
\[
\mathcal T_{\zeta e^{-\delta}}(\zeta)=-4+O_t(\delta),\qquad
\left|\frac{iy-4}{iy+1}\right|
=\sqrt{\frac{y^2+16}{y^2+1}}.
\tag{32}
\]
Thus a uniform pointwise bound
\(\sup_{|z|=1}|\mathcal T_x(z)|\le e^{C\delta}\) is false. The complete contact layer changes both magnitude and phase. Its negative central value persists for independent transverse perturbations; it is not an artifact of the positive special slice.

For a length-\(d\) string approaching a primitive \(d\)-th root, the same calculation gives \((iy-(d-1))/(iy+1)\), with central value \(-(d-1)\). For every \(d\ge3\), a vanishing-cost pointwise replacement by exact root orbits therefore fails.

A contact interval has shrinking width. Its complete signed normal integration, or the exact sum of contact residues, could still compensate the pointwise amplification. Conversely, replacing that integration by a modulus loses the sign visible in (31). Equations (28)–(32) identify the completed local factor that such a calculation must retain; they do not assign its incidence or estimate its integrated current.


The unit-center contact obstruction is contour dependent. On the radially balanced single-string circle \(z=\rho^{-2}Z\), \(|Z|=1\), the exact scalar string factor instead is
\[
\frac{(1-\rho^{-2}Z)(1-\zeta\rho^{-2}/Z)}
{(1-\rho^3Z)(1-\zeta\rho^3/Z)}.
\]
Each ratio has modulus at most \(\rho^{-5/2}\), and hence the product is at most \(e^{5\delta}\). Its complete regular exponent is exactly
\[
\sum_{m\ge1}\frac{(1-X^m)h_m}{m}
\left(z^m+x^{-4m}z^{-m}\right),
\]
whose modulus is at most
\[
10\delta\sum_{m\ge1}H_m(t)e^{2\delta m}=O_t(\delta)
\]
on any sufficiently small fixed scalar interval. Thus the complete balanced single-string interaction does admit an \(e^{O_t(\delta)}\) pointwise bound. At its shifted contact \(z=\zeta\rho^{-2}e^{i\delta y}\), the rational limit becomes \((iy-2)/(iy+3)\), with modulus at most one. Equation (32) therefore does not rule out a suitable assigned center-contour deformation. The globally assigned low-residual-current estimate (A3) uses the original center tori and needs no such deformation.


## Exact inherited obstruction and remaining step

The pinned [endpoint theorem](../../n4-sym-index-dressed-entropy/work/scalar-endpoint-amplitude.md) needs a sharp complete-index pressure bound and a nonzero three-variable amplitude on the inward interval \(e^{-\varepsilon N}\le\delta\le N^{-K}\). Once supplied, its rank convolution, complete scalar-root Laurent algebra, and polynomial transfer need \(P_0>0\), which holds at the benchmark by (3). The Hessian condition is also explicit and nondegenerate by (5).

The pinned [finite-temperature source note](../../n4-sym-index-dressed-entropy/work/finite-beta-source.md) already proves the obstruction to its particular pure-core completion. At \(s=2\), decay of the actual endpoint moment error requires \(D>4/15\), while avoiding the first chiral wall requires \(D<1/10\). In the general onset family, room exists only if \(s>2+\sqrt5\), and that is merely necessary. The same note already certifies the complete source sum \(a_*<0.014595\) and a small-chart sourced bound \(1.6e^{-0.3678N^2}\). Small modular nomes therefore do not fix the pure compact baseline.

The pinned [basic Bethe-sector note](../../n4-sym-index-dressed-entropy/work/finite-beta-basic-bethe-sector.md) evaluates an actual full-source isolated benchmark sector with nonzero signed rate \(P_0\). It leaves the complementary Bethe current open. That sector is not identified with the retained scalar quotient or with the packet manifold (20).

The strongest result here is the actual summed global-string error bound (A3)–(A10), which includes the entire deficit tail D at least 19N/20 on the specified root arc. The exact-orbit identities and actual-string contact model explain the distinction between this assigned current and a bare packet manifold. A new original-index equality still requires a globally assigned contour or residue current whose complete signed normal integration and contacts are controlled. Other roots, the polynomial part, all four original charges, and all-rank extraction must then remain in the final argument. No new benchmark coefficient-window lower rate, matching complete upper rate, or new original-index equality density is asserted.
