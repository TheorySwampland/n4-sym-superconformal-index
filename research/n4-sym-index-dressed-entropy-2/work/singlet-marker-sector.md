# Sector continuation of the finite singlet marker

Date: 2026-10-28. Eleventh analytic batch, after commit 036ef08. Status: a controlled complex marker component of the original Gaussian norm, an exact charge normalization with an evaluated continued Schur-line pressure, and a quantified endpoint-kernel limitation. The original endpoint pressure remains unresolved. The full unit entry and tenth continuation were read. No numerical scan, new cutoff, independent review, shared-report edit, or delegation was used.

## Result

Let
\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\]
\[
a=\frac{51}{80},\qquad
\varepsilon_\star=\frac{467}{122880}.
\tag{1}
\]
The complete finite carrier \(\mathcal F_N(z)\) from [singlet-degree-continuation.md](singlet-degree-continuation.md) retains the original physical prefix, all specified diagram/cycle selections, the unmarked SU factor, and the four-charge Gaussian norm. Its known bound on \(0\le z\le a\) extends to an explicit complex ellipse:
\[
\boxed{
\limsup_N\frac1n\log
\left(1+\sup_{z\in\mathfrak E_{\varepsilon_\star/3}}
\|\mathcal F_N(z)\|_{\kappa,\alpha_\star}\right)
\le S_\star-\frac{\varepsilon_\star}{2},
\qquad \kappa\ge4096.}
\tag{2}
\]
The ellipse has foci \(0,a\), as defined below. A fixed rectangle in the positive marker half-plane then expresses the actual endpoint as one controlled left-edge contribution and one exact signed current on its other three edges. The full error relative to the original coefficient array remains below gravity by \(\varepsilon_\star/2\). The three-edge current is not estimated.

There is also an exact source-specific refinement of the marker zero. At a charge \(A=(A_1,A_2,A_3,A_4)\), put
\[
H(A)=A_2+A_3+A_4,\qquad
\ell(A)=A_1-H(A).
\]
For a charge in the original support, \(H(A)\ge0\), and the original marked coefficient can start only at ordinary degree
\[
\boxed{
D\ge \ell(A)-k(H(A)),\qquad
k(H)=\left\lfloor\frac{1+\sqrt{1+8H}}2\right\rfloor.}
\tag{3}
\]
At the target sequence, this is
\(D\ge(1-2b)n-O(N)\).
The resulting large power of \(z\) is partly automatic support suppression. Removing it changes the original Gaussian weight by an explicitly evaluated charge tilt.

That normalization admits an actual complete signed evaluation on a continued Schur family. For every fixed real \(0<z\le1\),
\[
\boxed{
\lim_N\frac1n\log
\left|\mathcal I_N\!\left(z;\frac{r_N}{z},zt,zt,zt\right)\right|
=\mathcal A(z,t)
:=\sum_{m\ge1}\frac{t^m(1-z^m)^2}{m(1-t^m)},}
\tag{4}
\]
where \(r_N=e^{-1/\log(N+e)}\), \(t=1/4\), and the dependent fugacity is \(q=r_Nt\). The entire source and unmarked SU factor are retained. The scalar fugacity \(r_N/z\) exceeds one for fixed \(z<1\) at large rank, so (4) is the analytic continuation of the charge-normalized marked family, not a strict original physical torus.

Finally, the exact minimum-norm endpoint kernel for degree-\(O(n)\) marker polynomials has an evaluated exponential norm. Even after the stronger zero (3), its normalized logarithmic cost exceeds \(79/75\) at the target coefficient. Thus a norm-only reconstruction from the initial real interval loses much more than the available subgravity margin. This is a continuation-kernel obstruction, not a lower bound for the index.

## Original polynomial and Gaussian space

The actual marked index is
\[
\mathcal I_N(z;X)
=E(X)\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{z^mf_m(X)}m
|\operatorname{Tr}U^m|^2\right]dU,
\qquad
E(X)=\exp\left[-\sum_m\frac{f_m(X)}m\right].
\tag{5}
\]
The SU factor is unmarked. The physical relation \(q=xuv/p\) is imposed throughout.

At every fixed original physical charge, the coefficient of (5) is a polynomial in \(z\), of degree at most \(j(A)/2\), where
\[
j(A)=2(A_1+A_2+A_3)+3A_4.
\]
The existing finite carrier \(\mathcal F_N(z)\), before its overall minus sign, is therefore a vector-valued polynomial of degree
\[
M_N\le\lfloor3n/2\rfloor.
\]
It lives in the original Hilbert space with norm
\[
\|v\|_{\kappa,\alpha_\star}^2
=\sum_{A\in\mathbb Z^4}|v(A)|^2
e^{-2\kappa|A-n\alpha_\star|^2/n}.
\tag{6}
\]
The coefficient prefix is the one already justified in the carrier theorem. No new physical or auxiliary source selection is made here.

The saved exact decomposition is
\[
c_N(z)=e_N(z)-\mathcal F_N(z),
\]
with
\[
\limsup_N\sup_{0\le z\le1}
\frac1n\log(1+\|e_N(z)\|_{\kappa,\alpha_\star})
\le\frac7{15}.
\tag{7}
\]
The saved initial interval estimate gives
\[
\limsup_N\frac1n\log
\left(1+\sup_{0\le z\le a}\|\mathcal F_N(z)\|_{\kappa,\alpha_\star}\right)
\le S_\star-\varepsilon_\star.
\tag{8}
\]
All statements use fixed \(\kappa\ge4096\) before the rank limit. The existing uniform upper estimates also permit the uniform versions stated below.

## Exact support behind the marker zero

Use the original transverse grade \(H\) and excess \(\ell=A_1-H\). The complete physical letter is
\[
f=\frac{x+u+v-xu-xv-uv-p-q+2pq}{(1-p)(1-q)}.
\tag{9}
\]
In its original geometric expansion, the only monomials of positive excess \(\ell\) are \(xq^s\), \(s\ge0\), each with excess one. Indeed a derivative \(p^rq^s\) changes excess by \(-r\); every other numerator letter has nonpositive excess. Hence
\[
f=\frac{x}{1-q}+f_{\ell\le0},
\qquad
E=(x;q)_\infty E_{\ell\le0},
\tag{10}
\]
where every monomial of \(E_{\ell\le0}=\operatorname{PE}[-f_{\ell\le0}]\) has nonpositive excess and nonnegative transverse grade.

A term choosing \(k\) factors from
\[
(x;q)_\infty=\prod_{s\ge0}(1-xq^s)
\]
has excess \(k\) and transverse grade at least \(0+1+\cdots+(k-1)=k(k-1)/2\). Therefore every monomial of \(E\) with transverse grade \(H\) has excess at most \(k(H)\).

Every monomial of an ordinary degree-\(D\) cycle product \(f_\nu\) has excess at most \(D\). Transverse grades are nonnegative and add under the complete SU convolution. Thus
\[
[X^A]E f_\nu\ne0
\quad\Longrightarrow\quad
\ell(A)\le D+k(H(A)),
\]
which proves (3), including all physical derivative levels.

For
\[
b_N=\lfloor bn\rfloor,\qquad
A_N=(n,b_N,b_N,0),\qquad D_N=n+2b_N,
\]
the coefficient polynomial has maximal degree \(D_N\) and begins no earlier than
\[
L_N^{\rm phys}=n-2b_N-k(2b_N)
=(1-2b)n-O(N).
\tag{11}
\]
This stronger zero is a support consequence of the unmarked SU factor, not a new cutoff of the retained source.

## Charge normalization and the scalar reference

The physical substitution
\[
X_z=\left(\frac{x}{z},zu,zv,zp\right)
\tag{12}
\]
keeps \(q=xuv/p\) fixed. Every original monomial is multiplied by \(z^{-\ell(A)}\). Consequently
\[
\mathcal I_N(z;X_z)
=\sum_A z^{-\ell(A)}c_N(z;A)X^A
\tag{13}
\]
in its initial common domain, and coefficientwise under the continuations specified below.

The marked scalar reference is now exactly \(x\). The full marked letter becomes
\[
\boxed{
z f(X_z)
=z-\frac{(z-x)(1-zu)(1-zv)}
{(1-zp)(1-q)},}
\tag{14}
\]
with the analogous Adams identity in every mode. It has a regular \(z=0\) value \(x/(1-q)\). The transformed unmarked SU factor is
\[
E(X_z)
=\prod_{s\ge0}\left(1-\frac{xq^s}{z}\right)
E_{\ell\le0}(X_z).
\tag{15}
\]
At each fixed transverse grade \(H\), its negative marker order is at most \(k(H)\). The full function need not have a uniformly finite pole order at \(z=0\); the statement is chargewise.

This normalization is not an isometry of the original Gaussian norm. For real \(0<z\le1\), put
\[
\gamma=-\log z,\qquad v=(1,-1,-1,-1),\qquad |v|^2=4.
\]
Completing the original four-charge square gives the exact identity
\[
\boxed{
\|z^{-\ell(\cdot)}c_N(z)\|_{\kappa,\alpha}
=e^{\,n[\gamma\,v\cdot\alpha+\gamma^2/\kappa]}
\|c_N(z)\|_{\kappa,\alpha+\gamma v/(2\kappa)}.}
\tag{16}
\]
Thus the scalar-fixed form keeps the original coefficient labels but has a nontrivial diagonal charge tilt. At the target,
\[
v\cdot\alpha_\star=1-2b>\frac23,
\qquad
-\log a>\log(3/2)>\frac25.
\]
Already the leading normalization cost at \(z=a\) exceeds \(4n/15\), far more than the margin in (8). The known initial estimate therefore cannot be reused for the normalized family by discarding this factor or by silently changing the Gaussian center.

## Evaluated normalized Schur-line pressure

Take the base variables
\[
x=r_N,\qquad u=v=p=t,\qquad q=xt,\qquad t=\frac14.
\tag{17}
\]
After (12), \(u'=v'=p'=zt\), so the exact Schur cancellation gives, in every mode,
\[
\boxed{
z^m f_m(X_z)
=x^m+\frac{t^m(x^m-z^m)^2}{1-x^mt^m}.}
\tag{18}
\]
This is the full physical marked source. No short-mode truncation appears.

The unmarked SU factor has the exact convergent continuation
\[
\boxed{
E(X_z)
=\frac{(x/z;xt)_\infty(zt;xt)_\infty}
{(xt;xt)_\infty^2}.}
\tag{19}
\]
To obtain it, on this Schur line the unmarked letter is
\[
f_m(X_z)=
\frac{(x/z)^m+(zt)^m-2(xt)^m}{1-(xt)^m}.
\]
Taking its plethystic exponential gives (19).

For \(|x|<z\), (18)–(19) are the original marked integral on a strict scalar torus. Both sides continue holomorphically in \(x\) to \(|x|<1\): the marked gauge source in (18) has scalar radius \(|x|<1\), and (19) converges because \(|xt|<1\). Its isolated zeros are harmless for analytic continuation. Thus evaluation at \(x=r_N>z\) for fixed \(z<1\) is justified, while explicitly leaving the original strict scalar chamber.

For fixed \(0<z\le1\), the SU factor has logarithm \(o(n)\) and is eventually nonzero. If \(z\notin\{t^j:j\ge0\}\), it tends to a nonzero finite product. If \(z=t^j\), exactly one limiting factor in the first Pochhammer product vanishes:
\[
1-\frac{x(xt)^j}{z}=1-x^{j+1}.
\]
All remaining factors tend to nonzero limits. Hence
\[
E(X_z)=C_j(t)(1-r_N^{j+1})(1+o(1)),
\qquad C_j(t)\ne0,
\tag{20}
\]
and its logarithmic cost is only \(O(\log\log N)\). Possible isolated finite-rank zeros do not persist at large rank for a fixed \(z\).

For real \(x=r_N\) and \(0<z\le1\), the complete additional source in (18) is nonnegative:
\[
B_{N,m}(z,t)
=\frac{t^m(r_N^m-z^m)^2}{1-r_N^mt^m}\ge0,
\qquad
B_{N,m}\longrightarrow
\frac{t^m(1-z^m)^2}{1-t^m}.
\tag{21}
\]
It has a uniform geometric majorant. The complete positive-source pressure theorem in [singlet-short-resummation.md](singlet-short-resummation.md), equations (21)–(23), therefore evaluates the full gauge integral. Together with (19)–(20), it proves (4) through every integer rank.

The evaluated rate also has the closed product form
\[
\boxed{
\mathcal A(z,t)
=\log\frac{(zt;t)_\infty^2}
{(t;t)_\infty(z^2t;t)_\infty}.}
\tag{22}
\]
It is strictly positive for \(0<z<1\) and zero at \(z=1\). At the initial interval endpoint,
\[
\mathcal A(a,1/4)>
\frac{(1-a)^2}{3}=\frac{841}{19200}.
\tag{23}
\]
Near \(z=1\), after the rank limit,
\[
\frac{\mathcal A(z,t)}{(1-z)^2}
\longrightarrow
\sum_{m\ge1}\frac{m t^m}{1-t^m}.
\tag{24}
\]

This is an actual complete signed rate of the analytically continued normalized family, with its original SU factor. It is not an original four-charge localized lower bound. In particular, (16) must still be respected before relating the normalized family to a Gaussian coefficient target.

## A controlled complex marker component

For \(\eta>0\), let \(\mathfrak E_\eta\) be the closed Bernstein ellipse with foci \(0,a\):
\[
\left(\frac{\operatorname{Re}z-a/2}{(a/2)\cosh\eta}\right)^2
+\left(\frac{\operatorname{Im}z}{(a/2)\sinh\eta}\right)^2
\le1.
\tag{25}
\]
Expand the actual Hilbert-valued polynomial \(\mathcal F_N(z)\) in Chebyshev polynomials on \([0,a]\). If
\[
M_E=\sup_{0\le s\le a}\|\mathcal F_N(s)\|_{\kappa,\alpha_\star},
\]
the constant Chebyshev coefficient has norm at most \(M_E\), and every other coefficient has norm at most \(2M_E\). On (25),
\[
|T_j(2z/a-1)|\le e^{j\eta}.
\]
Therefore, at every finite rank,
\[
\boxed{
\sup_{z\in\mathfrak E_\eta}
\|\mathcal F_N(z)\|_{\kappa,\alpha_\star}
\le(2M_N+1)e^{M_N\eta}M_E.}
\tag{26}
\]
There is no sourcewise modulus or gauge replica substitution in (26): it applies to the completely assembled coefficient vector in the same Gaussian Hilbert space.

Taking \(\eta=\varepsilon_\star/3\), equations (8), (26), and \(M_N/n\le3/2\) prove (2). The rightmost real point of this controlled ellipse is
\[
a\cosh^2(\varepsilon_\star/6).
\]
This is a genuine complex neighborhood of the initial interval, but it extends only slightly beyond that interval.

Now set
\[
\eta=\varepsilon_\star/3,\qquad
x_L=a/2,\qquad
h=\frac a4\sinh\eta,\qquad R=\frac98,
\]
and let \(\Gamma\) be the positively oriented boundary of
\[
x_L\le\operatorname{Re}z\le R,\qquad
|\operatorname{Im}z|\le h.
\tag{27}
\]
This fixed rectangle lies entirely in \(\operatorname{Re}z>0\), encloses \(z=1\), and has its whole left edge inside \(\mathfrak E_\eta\).

Define one completed left-edge coefficient array and one completed remaining boundary array by
\[
\mathcal L_N
=\frac1{2\pi i}\int_{\Gamma_L}
\frac{\mathcal F_N(z)}{z-1}\,dz,
\qquad
\mathcal R_N
=\frac1{2\pi i}\int_{\Gamma\setminus\Gamma_L}
\frac{\mathcal F_N(z)}{z-1}\,dz.
\tag{28}
\]
The three remaining edges are kept as one signed current. Cauchy's formula gives
\[
\mathcal F_N(1)=\mathcal L_N+\mathcal R_N.
\]
The Cauchy kernel has only a rank-independent cost. In particular,
\[
\|\mathcal L_N\|_{\kappa,\alpha_\star}
\le\frac{h}{\pi(1-a/2)}
\sup_{z\in\Gamma_L}\|\mathcal F_N(z)\|_{\kappa,\alpha_\star}.
\]
Thus
\[
\boxed{
\limsup_N\frac1n\log(1+\|\mathcal L_N\|_{\kappa,\alpha_\star})
\le S_\star-\varepsilon_\star/2.}
\tag{29}
\]

Returning to the original endpoint coefficient array,
\[
\boxed{
c_N=\widetilde e_N-\mathcal R_N,\qquad
\widetilde e_N=e_N(1)-\mathcal L_N.}
\tag{30}
\]
Since \(S_\star-7/15>1/150>\varepsilon_\star/2\), the entire new error satisfies
\[
\boxed{
\limsup_N\frac1n\log(1+\|\widetilde e_N\|_{\kappa,\alpha_\star})
\le S_\star-\varepsilon_\star/2.}
\tag{31}
\]
It has the same local-window upper cap by Cauchy–Schwarz and the original Gaussian window estimate. The corresponding two clipped identities therefore transfer the original equality test to the one signed three-edge current in (28).

The finite physical coefficient projection and SU convolution are completed before this marker contour is used. In particular, the part of \(\Gamma\) with \(\operatorname{Re}z>1\) evaluates a finite polynomial; it is not inserted into an uncontinued infinite gauge or scalar series. All physical modes capable of entering the existing prefix remain included.

## Exact endpoint-kernel cost

The complex component (29) does not itself give a small norm for \(\mathcal R_N\). The size of direct extrapolation from the initial interval can be evaluated exactly.

Let
\[
\mathcal V_{L,M}=\{z^L p(z):\deg p\le M-L\}.
\]
Equip this marker space with \(L^2([0,a],ds)\). The orthonormal basis
\[
\phi_k(s)
=a^{-L-1/2}\sqrt{2k+2L+1}\,
s^L P_k^{(0,2L)}(2s/a-1),
\qquad 0\le k\le M-L,
\tag{32}
\]
follows from [Jacobi orthogonality](https://dlmf.nist.gov/18.3). Its scalar endpoint kernel is
\[
K_{L,M}(s)=\sum_{k=0}^{M-L}\phi_k(1)\phi_k(s).
\]
For every polynomial \(F\) in this space with values in the original Gaussian Hilbert space,
\[
F(1)=\int_0^a K_{L,M}(s)F(s)\,ds.
\tag{33}
\]
Its \(L^2\) norm is the smallest possible among all kernels reproducing this evaluation: any other reproducing kernel has the same orthogonal projection onto \(\mathcal V_{L,M}\). Taking a fixed Hilbert vector times \(K_{L,M}\) attains the operator norm.

Write \(K=M-L\) and \(w=2/a-1\). The [finite Jacobi formula](https://dlmf.nist.gov/18.5#E8) becomes
\[
P_k^{(0,2L)}(w)
=a^{-k}\sum_{j=0}^k
\binom{k}{j}\binom{k+2L}{j}(1-a)^j.
\tag{34}
\]
All terms are positive, and this value increases with \(k\). Hence
\[
a^{-L-1/2}\sqrt{2M+1}\,P_K^{(0,2L)}(w)
\le\|K_{L,M}\|_2
\]
\[
\le
a^{-L-1/2}\sqrt{(K+1)(2M+1)}\,P_K^{(0,2L)}(w).
\tag{35}
\]

Suppose \(M/n\to m\) and \(L/n\to\lambda<m\). Stirling's formula applied directly to the positive finite sum (34) gives the exact rate
\[
\boxed{
\lim_N\frac1n\log\|K_{L,M}\|_2
=\mathcal J_a(m,\lambda),}
\tag{36}
\]
\[
\mathcal J_a(m,\lambda)
=-m\log a+
\max_{0\le s\le m-\lambda}
\left[
(m-\lambda)\mathfrak h\!\left(\frac{s}{m-\lambda}\right)
+(m+\lambda)\mathfrak h\!\left(\frac{s}{m+\lambda}\right)
+s\log(1-a)
\right],
\tag{37}
\]
where \(\mathfrak h(y)=-y\log y-(1-y)\log(1-y)\). The maximum is explicit and unique:
\[
s_*=
\frac{\sqrt{(1-a)(m^2-a\lambda^2)}-(1-a)m}{a}.
\tag{38}
\]
The rate therefore requires no numerical optimization.

For a rank-wall zero \(L=N+1\), \(\lambda=0\), and
\[
\mathcal J_a(m,0)
=m\,\operatorname{arccosh}(2/a-1)
=m\log\frac{109+8\sqrt{145}}{51}.
\tag{39}
\]
The order-\(N\) zero does not reduce the quadratic continuation cost.

For the actual grade \(j=2D_N\), put \(m=1+2b\). Even retaining the existing common cycle-count zero \(L/n\to1/25\),
\[
\boxed{\mathcal J_a(m,1/25)>\frac{157}{100}.}
\tag{40}
\]
Even retaining the stronger charge-specific zero (11),
\[
\boxed{\mathcal J_a(m,1-2b)>\frac{79}{75}>1.}
\tag{41}
\]
For an elementary check, evaluate (37) at \(s=(m-\lambda)/2\). Its bracket is at least
\((m-\lambda)\log(4\sqrt{1-a})\).
Here
\[
-\log a>\frac25,\qquad
\log(4\sqrt{1-a})>\log(12/5)>\frac56.
\]
Use \(m>13/10\), \(m-1/25>63/50\) for (40), and \(m-(1-2b)=4b>16/25\) for (41).

These are norms of exact endpoint-evaluation kernels for the stated polynomial spaces, acting componentwise in the original coefficient Hilbert space. They are not lower bounds for the original endpoint vector, and the actual source can impose additional restrictions beyond those polynomial spaces. They show that combining only the initial norm cap with polynomiality and the marker zero incurs a quadratic loss far larger than \(\varepsilon_\star\). A successful signed reconstruction must use additional correlations of the actual source with the kernel, rather than its operator norm alone.

## Harmonic precision on the enclosing rectangle

There is an equally explicit limitation for a two-constants argument on (27). Let \(\omega_\Gamma\) be the harmonic measure at \(z=1\) of the controlled left edge. Comparing with the semi-infinite strip of height \(2h\) gives
\[
\boxed{
\omega_\Gamma
\le\frac4\pi\arctan
\exp\left[-\frac{\pi(1-a/2)}{2h}\right]
\le\frac4\pi
\exp\left[-\frac{\pi(1-a/2)}{2h}\right].}
\tag{42}
\]
The first expression is the Fourier-series solution for unit boundary value on the left edge of that strip; adding a right absorbing edge can only reduce its harmonic measure.

The constants are fixed before rank. Since
\(\eta<1/750\), \(h<1/2250\), and \(1-a/2>2/3\), one may use the coarse explicit bound
\[
\omega_\Gamma<2e^{-2250}.
\tag{43}
\]
If a future argument supplies a uniform rate \(B\) on the other three edges, subharmonicity of the logarithm of the augmented Hilbert norm gives only
\[
\text{endpoint upper rate}
\le
\omega_\Gamma(S_\star-\varepsilon_\star/2)
+(1-\omega_\Gamma)B.
\tag{44}
\]
To make this below \(S_\star\), that uniform boundary input must already satisfy
\[
B<S_\star+
\frac{\omega_\Gamma}{1-\omega_\Gamma}\frac{\varepsilon_\star}{2}.
\tag{45}
\]
No such boundary estimate is established here. Equations (42)–(45) quantify why the controlled left edge is a useful exact subtraction but does not propagate the small rate through the enclosing sector by a uniform modulus argument.

## Remaining signed current

The original equality test is now represented by the exact three-edge current (28), with the full controlled coefficient/Gaussian error (31). Its signed rate remains unknown. The complete source, finite-rank wall, original SU factor, and four-charge localization have not been replaced by a positive source Gram or diagonal replica trace.

The support normalization identifies automatic marker suppression and evaluates a full continued Schur-line family, but (16) prevents treating that normalization as an entropy-preserving removal of a scalar factor. The endpoint-kernel and harmonic-measure calculations show the quantitative loss in two norm-only continuation strategies.

No endpoint bound below gravity, new original-index lower rate, or entropy counterexample follows. Any further sector argument must control the remaining signed boundary correlation or provide new source-specific growth information on its enclosing contour.
