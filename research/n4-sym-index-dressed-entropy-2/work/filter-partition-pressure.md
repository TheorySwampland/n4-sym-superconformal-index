# Center completion and a finite neutral-insertion band

Date: 2026-10-28. Eleventh analytic batch. Status: the evaluated above-gravity gauge filter is completed by an explicit signed center current to a subgravity endpoint. A larger completed packet, containing order \(N^2\) neutral insertions, also has a subgravity original-window ceiling. The entire original entropy problem at the two small targets transfers to one exact finite neutral-insertion band. Its signed rate remains unknown. An exact Gaussian center frame and a completely integrated positive-center disk explain why the known strong-filter amplitude cannot simply be averaged over all centers. No full-index lower bound or counterexample is claimed. New derivations await independent review.

The unit entry, authoritative problem and input record, tenth continuation, and evaluated gauge-period record were read in full. The Markdown style skill is used. The two new companions are [the completed center homotopy](../tmp/filter-center-boundary.md) and [the Gaussian frame and center boundary](../tmp/filter-frame-wall.md). The neutral-insertion upper-tail reconstruction is coordinated with [the strength-reconstruction route](filter-strength-reconstruction.md). No numerical scan, review of an unchanged proof, report edit, or commit was performed.

## Result

Keep the exact physical source

\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),
\qquad
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)}.
\tag{1}
\]

Here \(X=(x,u,v,p)\), \(p_m(U)=\operatorname{Tr}U^m\), and every derivative and coefficient uses the physical substitution \(q=xuv/p\). The exact SU index is \(\mathcal I_N=\int_{SU(N)}e^{S_N}dU\).

The targets and fixed gravitational values are

\[
\alpha_B=(1,B,B,0),\qquad
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\]
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad
S_{544/3375}=\frac{8\pi\sqrt2}{75}.
\tag{2}
\]

Choose a sufficiently large \(M\) from [the evaluated gauge period](gauge-completed-period.md), and put

\[
\mathfrak q=e^{-1/(20M)},\qquad
a_m=\Lambda\mathfrak q^m.
\tag{3}
\]

The single fixed \(\Lambda\) is chosen sufficiently large after all external tori below are fixed. Let \(\Phi_N^1\) denote the known filter centered at the analytic positive moments \(z_m\), and set

\[
Q_N(U)=\sum_{m\ge1}\frac{a_m}{m}|p_m(U)|^2,
\qquad
\Phi_N^0(U)=e^{-Q_N(U)}.
\tag{4}
\]

There is an exact signed center current \(D_N=\mathcal I_N^{\Phi^0}-\mathcal I_N^{\Phi^1}\) whose coefficients \(d_N(a)\) satisfy

\[
\boxed{
s_-(d;\alpha_B)=s_+(d;\alpha_B)
=\mathfrak A_{M,\Lambda}>S_B+\frac B{40}.}
\tag{5}
\]

The completed sum has the much smaller ceiling

\[
\boxed{
s_+\!\left(c^{\Phi^1}+d;\alpha_B\right)
=s_+\!\left(c^{\Phi^0};\alpha_B\right)
\le h_{M,B}:=\frac{1+2B}{10M}<\frac{S_B}{2}.}
\tag{6}
\]

Thus this exact signed center completion loses more than
\(S_B/2+B/40\) in the original coefficient-window exponent relative to either high-rate summand. The exact residual at this stage is \(\mathcal I_N^{1-\Phi^0}\).

One can enlarge the controlled endpoint to a complete low-degree packet. Fix

\[
\eta=\frac B{100},\qquad K_N=\lfloor\eta N^2\rfloor,
\tag{7}
\]

and increase the already fixed \(M\), if needed, so that \(h_{M,B}<B/100\). There is a sufficiently large fixed \(\Theta>\eta\) such that the three nonnegative gauge filters

\[
\Psi_N^{\rm low}
=e^{-Q_N}\sum_{k=0}^{K_N}\frac{Q_N^k}{k!},
\]
\[
\Psi_N^{\rm band}
=e^{-Q_N}\sum_{k=K_N+1}^{\lceil\Theta N^2\rceil}
\frac{Q_N^k}{k!},
\qquad
\Psi_N^{\rm high}
=e^{-Q_N}\sum_{k>\lceil\Theta N^2\rceil}\frac{Q_N^k}{k!}
\tag{8}
\]

sum exactly to one through every rank. Their actual signed original coefficient arrays therefore obey

\[
c_N=c_N^{\rm low}+c_N^{\rm band}+c_N^{\rm high}.
\tag{9}
\]

The complete low packet has

\[
\boxed{
s_+(c^{\rm low};\alpha_B)
\le h_{M,B}+\eta\log2
<\frac B{50}<S_B.}
\tag{10}
\]

For every prescribed \(L>0\), one can choose the same fixed upper cutoff \(\Theta\) so that, in all sufficiently small fixed target windows,

\[
\boxed{
\sum_{a\in W_{N,\epsilon}(\alpha_B)}
|c_N^{\rm high}(a)|
\le \exp[-L N^2+o(N^2)].}
\tag{11}
\]

This is a bound on the actual coefficients before the add-one convention. Consequently, with \(b_B=B/50\),

\[
\boxed{
\max\{s_\pm(c;\alpha_B),b_B\}
=\max\{s_\pm(c^{\rm band};\alpha_B),b_B\}.}
\tag{12}
\]

In particular, the original equality at either target holds if and only if it holds for the exact finite band in (8). That band's signed rate is not evaluated. It retains the full physical source, every gauge configuration, and every contact that a later contour change might cross.

## Entire center transport

The center family is

\[
\Phi_N(t;U)=\int_0^{2\pi}
\exp\!\left[
-\sum_{m\ge1}\frac{a_m}{m}
(p_m-Nt z_me^{im\psi})
(p_{-m}-Nt z_me^{-im\psi})
\right]\frac{d\psi}{2\pi}.
\tag{13}
\]

For complex \(t\), both center coordinates carry \(t\), with no complex conjugation of that parameter. The family is entire in \(t\). For real \(0\le t\le1\), it is a positive filter at most one, and the center density is the strictly positive convex combination \((1-t)+t\rho\).

At finite rank,

\[
D_N(X)
=-\int_0^1dt\int_{SU(N)}
\partial_t\Phi_N(t;U)e^{S_N(X,U)}dU
=\mathcal I_N^{\Phi^0}(X)-\mathcal I_N^{\Phi^1}(X).
\tag{14}
\]

Equivalently, a closed center contour enclosing both \(0\) and \(1\) gives

\[
D_N(X)
=-\frac1{2\pi i}\oint
\frac{\mathcal I_N^{\Phi(t)}(X)}{t(t-1)}\,dt.
\tag{15}
\]

Both residues are retained. No asymptotic for arbitrary complex centers is used to justify this identity, and no gauge or scalar contour is moved. The exact complement decomposition is

\[
1-\Phi_N^1=(\Phi_N^0-\Phi_N^1)+(1-\Phi_N^0).
\tag{16}
\]

The first term is a signed gauge weight and need not be nonnegative. The second is nonnegative. The [center companion](../tmp/filter-center-boundary.md) proves the uniform real-center amplitude, the complete signed gauge pressure, and the original four-charge triangle argument establishing (5). The endpoint estimate needed for (6) is particularly elementary and is also the input for the larger packet.

## A common strict torus for the endpoint and marker disk

Take

\[
r=e^{-1/(10M)},\qquad
|x|=|u|=|v|=r,\qquad
|p|=|q|=r^{3/2}.
\tag{17}
\]

All four independent external phases are retained. Every physical radius is strictly below \(\mathfrak q\). Physical balance puts the letter into the exact form

\[
f=\frac{x+u+v-xu-xv-uv-p-q+2xuv}{(1-p)(1-q)}.
\]

Thus

\[
|f_m(X)|\le C_Mr^m,\qquad
C_M=\frac{10}{(1-r^{3/2})^2},
\tag{18}
\]

uniformly on the complete torus. Choose \(\Lambda\ge2C_M\), in addition to the previous strong-filter requirements. Since \(r<\mathfrak q\),

\[
|f_m(X)|\le a_m/2
\quad\hbox{in every mode on (17)}.
\tag{19}
\]

This enlargement of the fixed strength preserves the known witness rate, which is proved for every sufficiently large fixed \(\Lambda\).

Define the exact neutral marker

\[
H_N(\zeta;X)
=\int_{SU(N)}
e^{S_N(X,U)}e^{-(1-\zeta)Q_N(U)}dU
=\sum_{k\ge0}\zeta^k H_{N,k}(X).
\tag{20}
\]

It is entire in \(\zeta\) at every finite rank because

\[
0\le Q_N(U)\le N^2 A_\Lambda,\qquad
A_\Lambda=\sum_{m\ge1}\frac{a_m}{m}
=-\Lambda\log(1-\mathfrak q)<\infty.
\tag{21}
\]

Its coefficient is the complete original-source insertion

\[
H_{N,k}(X)
=\int_{SU(N)}
e^{S_N(X,U)}e^{-Q_N(U)}
\frac{Q_N(U)^k}{k!}\,dU.
\tag{22}
\]

No physical source mode or charge is marked or truncated. The integer \(k\) is the degree of the full gauge-neutral quadratic insertion.

For \(|\zeta|\le1/2\), (19) gives

\[
\operatorname{Re}\{f_m-(1-\zeta)a_m\}
\le |f_m|-a_m/2\le0.
\]

Normalized Haar measure and the exact SU subtraction consequently give the finite-rank full-disk bound

\[
\boxed{
\sup_{\substack{X\ {\rm on}\ (17)\\|\zeta|\le1/2}}
|H_N(\zeta;X)|
\le C_0,\qquad
C_0=(1-r)^{-C_M}.}
\tag{23}
\]

In particular \(H_N(0;X)=\mathcal I_N^{\Phi^0}(X)\), proving the endpoint bound without a saddle approximation.

## Completed low-degree packet

Cauchy's formula on the entire marker circle \(|\zeta|=1/2\) yields

\[
\sup_{X\ {\rm on}\ (17)}|H_{N,k}(X)|\le C_0\,2^k.
\]

Summing every degree through \(K_N\) gives

\[
\sup_{X\ {\rm on}\ (17)}
|\mathcal I_N^{\rm low}(X)|
\le 2C_0\,2^{K_N}
\le2C_0e^{\eta(\log2)N^2}.
\tag{24}
\]

This controls the complete signed sum, while its exact unitary multiplier is the positive Poisson cumulative probability in (8).

On the original charge window, the external Cauchy factor is at most

\[
\exp\left[
N^2\left\{h_{M,B}+\frac{9\epsilon}{20M}\right\}
\right].
\tag{25}
\]

The \(O_\epsilon(N^8)\) lattice points cost zero quadratic rate. Equations (24)–(25) prove (10), taking all integer ranks before shrinking the window.

The larger signed completion

\[
\widetilde D_N
=D_N+\sum_{k=1}^{K_N}H_{N,k}
=\mathcal I_N^{\rm low}-\mathcal I_N^{\Phi^1}
\tag{26}
\]

also has exactly the witness's original-window rate:

\[
\boxed{
s_-(\widetilde d;\alpha_B)=s_+(\widetilde d;\alpha_B)
=\mathfrak A_{M,\Lambda}.}
\tag{27}
\]

Indeed the complete low packet has an exponent strictly below that of the known witness, so the two window triangle inequalities apply exactly as in the center companion. Its cancellation with the witness leaves the fully included \(O(N^2)\)-degree packet:

\[
\boxed{
s_+\!\left(c^{\Phi^1}+\widetilde d;\alpha_B\right)
<B/50.}
\tag{28}
\]

This strengthens the endpoint cancellation (6). It still does not control the remaining positive-filter current \(1-\Psi_N^{\rm low}\).

## Complete high-degree tail

For \(y\in[0,A_\Lambda N^2]\), the multiplier

\[
e^{-y}\sum_{k>\lceil\Theta N^2\rceil}\frac{y^k}{k!}
\]

is a Poisson upper tail. For every fixed \(\Theta>A_\Lambda\), the elementary exponential-moment bound gives

\[
0\le\Psi_N^{\rm high}(U)
\le\exp[-N^2J(\Theta\mid A_\Lambda)],
\]
\[
J(\Theta\mid A_\Lambda)
=\Theta\log\frac{\Theta}{A_\Lambda}-\Theta+A_\Lambda.
\tag{29}
\]

This bound covers all degrees above the cutoff together, on every original gauge configuration.

Let

\[
C_R=\sum_{m\ge1}\frac{C_Mr^m}{m}
=C_M\log\frac1{1-r}.
\tag{30}
\]

On the whole torus (17), the original source obeys
\(|e^{S_N}|\le e^{(N^2+1)C_R}\). The complete tail therefore satisfies

\[
|\mathcal I_N^{\rm high}(X)|
\le\exp\left[
N^2\{C_R-J(\Theta\mid A_\Lambda)\}+C_R
\right].
\tag{31}
\]

Combining (25) and (31) yields the original coefficient-window upper exponent

\[
C_R+h_{M,B}+\frac{9\epsilon}{20M}
-J(\Theta\mid A_\Lambda).
\tag{32}
\]

For any prescribed \(L>0\), choose

\[
\Theta\ge e^2A_\Lambda+C_R+h_{M,B}+L+1.
\tag{33}
\]

Then \(\log(\Theta/A_\Lambda)\ge2\), so
\(J(\Theta\mid A_\Lambda)\ge\Theta+A_\Lambda\).
For sufficiently small fixed windows, (32) is less than \(-L\), which proves (11). The upper cutoff is fixed before rank grows.

The exact finite band (8) is consequently the sole retained current in the target-equivalence statement (12), up to the explicitly controlled low and high packets. This equivalence transfers both the all-rank lower and upper local rates above \(b_B\); it does not turn an insertion degree into a physical charge.

## What the exact Gaussian frame does and does not complete

The [frame companion](../tmp/filter-frame-wall.md) constructs an honest all-mode Gaussian resolution without infinite-dimensional Lebesgue measure. Let \(Z_m\) be independent centered complex Gaussians with

\[
\mathbb E|Z_m|^2=\frac{m}{N^2a_m}.
\]

The directly defined integrable kernel is

\[
\mathcal R_N(U,Z)
=\exp\left[
2N\operatorname{Re}\sum_{m\ge1}
\frac{a_m}{m}p_m(U)\overline{Z_m}
-Q_N(U)
\right].
\tag{34}
\]

The linear series converges absolutely almost surely, and
\(\mathbb E_Z\mathcal R_N(U,Z)=1\). Therefore

\[
\boxed{
\mathcal I_N(X)
=\mathbb E_Z\int_{SU(N)}
e^{S_N(X,U)}\mathcal R_N(U,Z)\,dU.}
\tag{35}
\]

Common-rotation averaging can be inserted into (34) before using the existing U-integral normalization. The full physical source and SU factor remain.

Typical \(Z_m\) are not analytic moment sequences, and the normalization
\(\exp[-N^2\sum_m a_m|Z_m|^2/m]\) of a literal all-mode centered filter vanishes almost surely. This blocks a literal integration of the already normalized filter formula. It does not block a direct analysis of (34): the effective linear-source moments

\[
d_m=\frac{a_m Z_m}{1+a_m-f_m}
\]

have an analytic norm of order \(N^{-1}\), with a Gaussian macroscopic tail bound.

The companion proves the direct conditional extension. Write \(w_m=a_mZ_m\), and let \(w_m^+,w_m^-\) be independent analytic slots. For sufficiently small fixed \(\varepsilon_*>0\), the complete normalized U-eigenvalue integral

\[
\mathcal J_N(w^+,w^-;X)
=e^{-\sum_m f_m/m}\int_{U(N)}
\exp\left[
\sum_{m\ge1}\frac{
-(a_m-f_m)p_mp_{-m}
+N(w_m^+p_{-m}+w_m^-p_m)}m
\right]dU
\]

obeys

\[
\boxed{
\mathcal J_N(w^+,w^-;X)
=G_\Lambda(X)
\exp\left[
N^2\sum_{m\ge1}
\frac{w_m^+w_m^-}{m(1+a_m-f_m)}
\right]
\left[1+O(e^{-cN})\right],}
\tag{35a}
\]

uniformly on the whole fixed external neighborhood and on
\(\sum_m e^{2\sigma m}|w_m^\pm|^2/m\le\varepsilon_*^2\).
This U integral equals the SU integral with common-rotation averaging of the linear slots; the unaveraged SU conditional integral is not substituted. The rotation average preserves (35) because the physical source and the Gaussian law are invariant under that rotation.

The proof uses the effective moments \(d^\pm=w^\pm/(1+a-f)\) directly. The real linear-source equilibrium stays near the uniform density. With
\(h_m=(d_m^+-\overline{d_m^-})/(2i)\) and
\(\gamma_m=\operatorname{Re}(1/(a_m-f_m))\), the complete auxiliary comparison has shift cost

\[
\sum_m\frac{|h_m|^2}{m}(1+\gamma_m^{-1})
\le3\varepsilon_*^2.
\]

After fixing the entire exterior and tail partition, the positive signed annulus gap at zero source persists on a sufficiently small fixed ball and absorbs this cost. Thus (35a) includes the complete gauge integral and every auxiliary field region. It is holomorphic in both slots and does not require \(Z\) to be a physical density.

The actual Gaussian \(w=aZ\) lies in this ball with probability
\(1-O(e^{-c_*N^2})\). This supplies the typical conditional amplitude requested by the frame approach, while leaving the source-reweighted rare region below.

The remaining issue is the source reweighting of those rare fields. Formally inserting the known full-support amplitude changes the \(m\)-th quadratic center exponent to

\[
K_m(X)|Z_m|^2,\qquad
K_m(X)=\frac{a_m(f_m(X)-1)}{m(1+a_m-f_m(X))}.
\tag{36}
\]

At the rational witness,

\[
F_1=f_1-1=\frac{128-240i}{169},
\qquad
\operatorname{Re}K_1>0
\quad\Longleftrightarrow\quad
a_1>\frac{578}{169}.
\tag{37}
\]

The strong-filter regime obeys this inequality. Its nominal full-center Gaussian average therefore diverges; typical effective-field smallness does not justify deleting the macroscopic center region.

This obstruction has a completed signed example, not only a divergent formal expression. Use the actual positive density centers

\[
z_1=z,\qquad z_{m>1}=0,\qquad |z|\le R<1/2,
\]

and integrate the entire disk with the finite-head Gaussian normalization:

\[
\mathcal J_N^R(X)
=\frac{N^2a_1}{\pi}
\int_{|z|\le R}\mathcal I_N^{\Phi_z}(X)\,d^2z.
\tag{38}
\]

Its original gauge multiplier is between zero and one; the exact complementary multiplier is retained. On any compact external neighborhood where \(\operatorname{Re}K_1>0\), uniformity over this strictly positive center disk and the exact radial integral give

\[
\boxed{
\mathcal J_N^R(X)
=G_\Lambda(X)\frac{a_1}{K_1(X)}
e^{N^2K_1(X)R^2}
\left[1+O(e^{-cN})\right].}
\tag{39}
\]

The omitted lower endpoint in the leading expression is exactly the term
\(-G_\Lambda a_1/K_1\); it is exponentially smaller in this stated region. Thus the full signed disk pressure is \(R^2\operatorname{Re}K_1>0\), carried by the center boundary. There is no four-charge entropy claim for this separate disk packet.

The companion also proves a quantitative coverage limitation. If every center density in a family satisfies \(\rho_z\ge\delta>0\), any exact resolution of unity using those filters must have total variation at least

\[
\exp\left[
N^2\delta^2 A_\Lambda
\right].
\tag{40}
\]

The missing coverage persists on an open weighted-moment neighborhood of a clumped positive density. Hence a compact uniformly positive center family with subquadratic normalization cannot exhaust the original gauge cycle. This concerns real physical centers; it does not rule out a different complex contour with its full boundary current included.

## Remaining signed contribution

The completed center transport provides an explicit above-gravity current that cancels the original evaluated witness below gravity. The neutral marker then removes every degree \(k\le\eta N^2\) at a subgravity ceiling and every degree \(k>\Theta N^2\) at an arbitrarily negative coefficient error rate.

The exact remaining current is

\[
\boxed{
\mathcal I_N^{\rm band}(X)
=\int_{SU(N)}e^{S_N(X,U)}
e^{-Q_N(U)}
\sum_{\lfloor\eta N^2\rfloor<k\le\lceil\Theta N^2\rceil}
\frac{Q_N(U)^k}{k!}\,dU.}
\tag{41}
\]

It is a complete finite sum of actual signed gauge integrals, with a nonnegative multiplier at most one. Its pressure and original four-charge coefficient rate remain unestimated. The Gaussian frame supplies an exact alternative representation, but its macroscopic effective-field region and center boundary remain essential. The moderate first-mode interval
\(297/169<a_1<578/169\) reverses the nominal sign in (37) while retaining \(\operatorname{Re}(a_1-f_1)>0\); the strong-filter theorem does not establish an amplitude there. That possible continuation is left to the independent strength route.

No original scalar pole was crossed in this record. All original modes, the SU subtraction, the four independent charge variables, the complete center boundary, and the specified order of limits are retained. The universal entropy equality remains unresolved.
